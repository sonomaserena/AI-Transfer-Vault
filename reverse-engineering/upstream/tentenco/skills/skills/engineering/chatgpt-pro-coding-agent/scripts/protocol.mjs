import { createHash, randomUUID } from "node:crypto";

export const PROJECT = Object.freeze({
  id: "g-p-6a6dc574a6848191962b3e91895353c1",
  name: "[EK] chatgpt-pro-coding-agent-0801",
  url: "https://chatgpt.com/g/g-p-6a6dc574a6848191962b3e91895353c1/project"
});

export const RUN_STATES = Object.freeze([
  "PREPARED",
  "NOT_SENT",
  "SENT",
  "UNKNOWN",
  "GENERATING",
  "COMPLETED",
  "CODEX_VERIFIED",
  "INCOMPLETE"
]);

const TRANSITIONS = Object.freeze({
  PREPARED: ["NOT_SENT", "INCOMPLETE"],
  NOT_SENT: ["SENT", "UNKNOWN", "INCOMPLETE"],
  SENT: ["GENERATING", "COMPLETED", "UNKNOWN", "INCOMPLETE"],
  UNKNOWN: ["SENT", "GENERATING", "COMPLETED", "INCOMPLETE"],
  GENERATING: ["COMPLETED", "UNKNOWN", "INCOMPLETE"],
  COMPLETED: ["CODEX_VERIFIED", "INCOMPLETE"],
  CODEX_VERIFIED: [],
  INCOMPLETE: []
});

export function sha256(text) {
  return createHash("sha256").update(String(text), "utf8").digest("hex");
}

export function normalizeText(text) {
  return String(text || "").replaceAll("\\_", "_").replace(/\s+/g, " ").trim();
}

export function isProjectHome(url) {
  return String(url || "").replace(/\/$/, "") === PROJECT.url;
}

export function createRunManifest({
  title,
  taskType = "coding",
  packetText,
  packetPath,
  requiredModel = null,
  now = new Date(),
  uuid = randomUUID()
}) {
  if (!title?.trim()) throw new Error("Run title is required");
  if (!packetText?.trim()) throw new Error("A non-empty task packet is required");
  const timestamp = now.toISOString().replace(/[-:.TZ]/g, "").slice(0, 14);
  const suffix = uuid.replaceAll("-", "").slice(0, 10).toUpperCase();
  const taskId = `chatgpt-pro-${timestamp}-${suffix.toLowerCase()}`;
  const sentinel = `CHATGPT_PRO_RESULT_${timestamp}_${suffix}`;
  const createdAt = now.toISOString();
  return {
    schema_version: 1,
    task: {
      id: taskId,
      title: title.trim(),
      type: taskType,
      sentinel,
      required_model: requiredModel || null
    },
    project: { ...PROJECT },
    context: {
      packet_path: packetPath || null,
      packet_sha256: sha256(packetText),
      packet_chars: packetText.length,
      sealed: false,
      sealed_at: null
    },
    protocol: {
      state: "PREPARED",
      dispatch_rule: "send-once-recover-on-unknown",
      created_at: createdAt,
      updated_at: createdAt
    },
    browser: {
      engine: "daijro/camoufox",
      tab_id: null,
      conversation_url: null,
      pre_send: null,
      dispatch: null
    },
    result: {
      assistant_sha256: null,
      assistant_chars: null,
      sentinel_verified: false,
      completed_at: null
    },
    verification: {
      codex_verified: false,
      summary: null,
      verified_at: null
    },
    events: [{ at: createdAt, state: "PREPARED", evidence: { packet_sha256: sha256(packetText) } }]
  };
}

export function sealManifest(manifest, packetText, packetPath, now = new Date()) {
  if (manifest?.protocol?.state !== "PREPARED") {
    throw new Error(`Packet sealing requires PREPARED; found ${manifest?.protocol?.state}`);
  }
  if (!String(packetText).includes(manifest.task.id) || !String(packetText).includes(manifest.task.sentinel)) {
    throw new Error("Final packet must contain the generated task ID and sentinel before sealing");
  }
  const next = structuredClone(manifest);
  const at = now.toISOString();
  next.context.packet_path = packetPath || next.context.packet_path;
  next.context.packet_sha256 = sha256(packetText);
  next.context.packet_chars = packetText.length;
  next.context.sealed = true;
  next.context.sealed_at = at;
  next.protocol.updated_at = at;
  next.events.push({
    at,
    state: next.protocol.state,
    type: "PACKET_SEALED",
    evidence: { packet_sha256: next.context.packet_sha256, packet_chars: packetText.length }
  });
  return next;
}

function assertSafeEvidence(evidence) {
  const serialized = JSON.stringify(evidence || {});
  if (/\b(?:password|cookie|authorization|access[_-]?token|api[_-]?key|client[_-]?secret)\b/i.test(serialized)) {
    throw new Error("Run evidence must not contain credentials or auth material");
  }
}

export function transitionManifest(manifest, nextState, evidence = {}, now = new Date()) {
  if (!RUN_STATES.includes(nextState)) throw new Error(`Unknown run state: ${nextState}`);
  const current = manifest?.protocol?.state;
  if (!TRANSITIONS[current]?.includes(nextState)) {
    throw new Error(`Invalid run-state transition: ${current} -> ${nextState}`);
  }
  assertSafeEvidence(evidence);
  const next = structuredClone(manifest);
  const at = now.toISOString();
  next.protocol.state = nextState;
  next.protocol.updated_at = at;
  next.events.push({ at, state: nextState, evidence });
  return next;
}

export function recordEvent(manifest, type, evidence = {}, now = new Date()) {
  assertSafeEvidence(evidence);
  const next = structuredClone(manifest);
  const at = now.toISOString();
  next.protocol.updated_at = at;
  next.events.push({ at, state: next.protocol.state, type, evidence });
  return next;
}

export function verifyPreSend({ snapshot, chatState, manifest }) {
  if (!manifest?.context?.sealed) throw new Error("Pre-send check failed: final task packet is not sealed");
  if (!isProjectHome(snapshot?.url) || !isProjectHome(chatState?.url)) {
    throw new Error("Pre-send check failed: browser is not on the fixed ChatGPT Project home");
  }
  const expectedComposer = `New chat in ${PROJECT.name}`;
  const surface = `${snapshot?.snapshot || ""}\n${snapshot?.text || ""}`;
  if (!surface.includes(expectedComposer) || chatState?.composer?.label !== expectedComposer) {
    throw new Error("Pre-send check failed: project-specific composer was not verified");
  }
  const composerText = String(chatState?.composer?.text || "");
  if (!composerText.includes(manifest.task.id) || !composerText.includes(manifest.task.sentinel)) {
    throw new Error("Pre-send check failed: task ID or sentinel is missing from the rendered composer");
  }
  if (!chatState?.controls?.send_visible) {
    throw new Error("Pre-send check failed: Send control is not visible");
  }
  const checkedModels = (chatState?.model?.checked || []).map((item) => normalizeText(item.label));
  if (manifest.task.required_model) {
    const required = normalizeText(manifest.task.required_model).toLowerCase();
    if (!checkedModels.some((label) => label.toLowerCase().includes(required))) {
      throw new Error(`Pre-send check failed: required model not visibly checked (${manifest.task.required_model})`);
    }
  }
  return {
    project_verified: true,
    composer_verified: true,
    task_id_verified: true,
    sentinel_verified: true,
    send_visible: true,
    checked_models: checkedModels,
    observed_url: chatState.url
  };
}

export function findSnapshotRef(snapshotText, labels) {
  const accepted = Array.isArray(labels) ? labels : [labels];
  for (const line of String(snapshotText || "").split("\n")) {
    if (!accepted.some((label) => line.toLowerCase().includes(String(label).toLowerCase()))) continue;
    const match = line.match(/\[(e\d+)\]\s*$/);
    if (match) return match[1];
  }
  return null;
}

export function classifyDispatch(chatState, manifest) {
  const sentinel = manifest.task.sentinel;
  const latestUser = String(chatState?.messages?.user?.at(-1) || "");
  const submittedTurnVisible = latestUser.includes(sentinel);
  const generating = Boolean(chatState?.controls?.stop_visible);
  const conversationCreated = /https:\/\/chatgpt\.com\/(?:g\/[^/]+\/)?c\//.test(String(chatState?.url || ""));
  const composerCleared = !String(chatState?.composer?.text || "").trim();
  return {
    state: submittedTurnVisible || generating || (conversationCreated && composerCleared) ? "SENT" : "UNKNOWN",
    evidence: {
      submitted_turn_visible: submittedTurnVisible,
      generating,
      conversation_created: conversationCreated,
      composer_cleared: composerCleared,
      observed_url: chatState?.url || null
    }
  };
}

export function inspectCompletion(chatState, manifest) {
  const assistant = String(chatState?.messages?.assistant?.at(-1) || "");
  const normalized = normalizeText(assistant);
  const sentinelFound = normalized.includes(manifest.task.sentinel);
  const generating = Boolean(chatState?.controls?.stop_visible);
  return {
    complete: Boolean(assistant && sentinelFound && !generating),
    generating,
    assistant_present: Boolean(assistant),
    sentinel_found: sentinelFound,
    assistant_chars: assistant.length,
    assistant_sha256: assistant ? sha256(assistant) : null
  };
}
