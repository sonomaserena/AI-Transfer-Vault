import assert from "node:assert/strict";
import test from "node:test";
import {
  PROJECT,
  classifyDispatch,
  createRunManifest,
  findSnapshotRef,
  inspectCompletion,
  sealManifest,
  transitionManifest,
  verifyPreSend
} from "../scripts/protocol.mjs";

const now = new Date("2026-08-01T01:02:03.000Z");
const uuid = "12345678-1234-1234-1234-1234567890ab";

function prepared(requiredModel = null) {
  return createRunManifest({
    title: "Protocol Test",
    taskType: "coding",
    packetText: "draft packet",
    packetPath: "/tmp/task.md",
    requiredModel,
    now,
    uuid
  });
}

function sealed(requiredModel = null) {
  const manifest = prepared(requiredModel);
  const packet = `${manifest.task.id}\n${manifest.task.sentinel}\nfinal packet`;
  return sealManifest(manifest, packet, "/tmp/task.md", now);
}

function browserEvidence(manifest) {
  return {
    snapshot: {
      url: PROJECT.url,
      snapshot: `- textbox "New chat in ${PROJECT.name}" [e1]\n- button "Send prompt" [e2]`,
      text: PROJECT.name
    },
    chatState: {
      url: PROJECT.url,
      composer: {
        label: `New chat in ${PROJECT.name}`,
        text: `${manifest.task.id}\n${manifest.task.sentinel}`
      },
      controls: { send_visible: true, stop_visible: false },
      model: { checked: [{ label: "GPT-5.6 Sol Pro" }] },
      messages: { user: [], assistant: [] }
    }
  };
}

test("manifest uses deterministic task ID, sentinel, and sealed packet hash", () => {
  const manifest = prepared();
  assert.equal(manifest.protocol.state, "PREPARED");
  assert.match(manifest.task.sentinel, /^CHATGPT_PRO_RESULT_/);
  assert.equal(manifest.context.sealed, false);
  const final = sealed();
  assert.equal(final.context.sealed, true);
  assert.equal(final.events.at(-1).type, "PACKET_SEALED");
  assert.notEqual(final.context.packet_sha256, manifest.context.packet_sha256);
});

test("packet cannot seal without generated identifiers", () => {
  assert.throws(() => sealManifest(prepared(), "missing metadata", "/tmp/task.md"), /task ID and sentinel/);
});

test("run-state transitions reject duplicate dispatch", () => {
  let manifest = sealed();
  manifest = transitionManifest(manifest, "NOT_SENT", {});
  manifest = transitionManifest(manifest, "SENT", {});
  assert.throws(() => transitionManifest(manifest, "SENT", {}), /Invalid run-state transition/);
  assert.throws(() => transitionManifest(manifest, "NOT_SENT", {}), /Invalid run-state transition/);
});

test("pre-send verifies fixed Project, sealed packet, composer, model, and Send", () => {
  const manifest = sealed("Pro");
  const evidence = verifyPreSend({ ...browserEvidence(manifest), manifest });
  assert.equal(evidence.project_verified, true);
  assert.deepEqual(evidence.checked_models, ["GPT-5.6 Sol Pro"]);
});

test("pre-send rejects global chat and an unsealed packet", () => {
  const manifest = sealed();
  const global = browserEvidence(manifest);
  global.snapshot.url = "https://chatgpt.com/";
  global.chatState.url = "https://chatgpt.com/";
  assert.throws(() => verifyPreSend({ ...global, manifest }), /fixed ChatGPT Project/);
  const draft = prepared();
  assert.throws(() => verifyPreSend({ ...browserEvidence(draft), manifest: draft }), /not sealed/);
});

test("dispatch is SENT only with observable submission evidence", () => {
  const manifest = sealed();
  const unknown = browserEvidence(manifest).chatState;
  assert.equal(classifyDispatch(unknown, manifest).state, "UNKNOWN");
  unknown.messages.user.push(`submitted ${manifest.task.sentinel}`);
  assert.equal(classifyDispatch(unknown, manifest).state, "SENT");
});

test("completion requires sentinel in latest Assistant turn after generation stops", () => {
  const manifest = sealed();
  const state = browserEvidence(manifest).chatState;
  state.messages.user.push(manifest.task.sentinel);
  state.messages.assistant.push("ordinary answer without sentinel");
  assert.equal(inspectCompletion(state, manifest).complete, false);
  state.messages.assistant.push(`${manifest.task.sentinel}\nfinal answer`);
  assert.equal(inspectCompletion(state, manifest).complete, true);
  state.controls.stop_visible = true;
  assert.equal(inspectCompletion(state, manifest).complete, false);
});

test("snapshot ref lookup uses the fresh accessible label", () => {
  const snapshot = '- button "Pause" [e1]\n- button "Send prompt" [e2]';
  assert.equal(findSnapshotRef(snapshot, ['button "Send prompt"']), "e2");
});

test("manifest evidence rejects credential-bearing fields", () => {
  const manifest = sealed();
  assert.throws(
    () => transitionManifest(manifest, "NOT_SENT", { authorization: "Bearer hidden" }),
    /must not contain credentials/
  );
});
