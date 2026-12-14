#!/usr/bin/env node

import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from "node:fs";
import { basename, dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { createRunManifest, sealManifest, transitionManifest } from "./protocol.mjs";

function parseArgs(argv) {
  const [command = "show", ...rest] = argv;
  const options = {};
  for (let index = 0; index < rest.length; index += 1) {
    const key = rest[index];
    if (!key.startsWith("--")) throw new Error(`Unexpected argument: ${key}`);
    const value = rest[index + 1];
    if (value === undefined || value.startsWith("--")) options[key.slice(2)] = true;
    else {
      options[key.slice(2)] = value;
      index += 1;
    }
  }
  return { command, options };
}

function taipeiDate(now = new Date()) {
  const parts = new Intl.DateTimeFormat("en-CA", {
    timeZone: "Asia/Taipei",
    year: "numeric",
    month: "2-digit",
    day: "2-digit"
  }).formatToParts(now);
  const values = Object.fromEntries(parts.map((part) => [part.type, part.value]));
  return `${values.year}-${values.month}-${values.day}`;
}

function safeTitle(value) {
  return String(value || "ChatGPT-Pro-Run")
    .normalize("NFKC")
    .replace(/[\\/:*?"<>|]/g, "-")
    .replace(/\s+/g, "-")
    .replace(/-+/g, "-")
    .replace(/^-|-$/g, "") || "ChatGPT-Pro-Run";
}

export function loadManifest(path) {
  return JSON.parse(readFileSync(resolve(path), "utf8"));
}

export function saveManifest(path, manifest) {
  const target = resolve(path);
  mkdirSync(dirname(target), { recursive: true });
  const temporary = `${target}.tmp`;
  writeFileSync(temporary, `${JSON.stringify(manifest, null, 2)}\n`, { mode: 0o600 });
  renameSync(temporary, target);
  return target;
}

function nextManifestPath(root, title, now = new Date()) {
  const date = taipeiDate(now);
  const folder = resolve(root, "output", `${date}_${safeTitle(title)}`);
  mkdirSync(folder, { recursive: true });
  const stem = `ChatGPT-Pro-Run-Manifest（執行狀態與驗證證據）_${date}`;
  let candidate = resolve(folder, `${stem}.json`);
  let duplicate = 2;
  while (existsSync(candidate)) candidate = resolve(folder, `${stem}-${String(duplicate++).padStart(2, "0")}.json`);
  return candidate;
}

export function prepareManifest({ root, title, taskType, packet, requiredModel, now = new Date() }) {
  const packetPath = resolve(packet);
  const packetText = readFileSync(packetPath, "utf8");
  const manifest = createRunManifest({
    title,
    taskType,
    packetText,
    packetPath,
    requiredModel: requiredModel || null,
    now
  });
  const path = nextManifestPath(resolve(root || "."), title, now);
  saveManifest(path, manifest);
  return { path, manifest };
}

function evidenceFromOptions(options) {
  const evidence = {};
  for (const [key, value] of Object.entries(options)) {
    if (["manifest", "state", "summary"].includes(key)) continue;
    evidence[key.replaceAll("-", "_")] = value;
  }
  return evidence;
}

export function main(argv = process.argv.slice(2)) {
  const { command, options } = parseArgs(argv);
  if (command === "prepare") {
    if (!options.title || !options.packet) throw new Error("prepare requires --title and --packet");
    const result = prepareManifest({
      root: options.root || ".",
      title: options.title,
      taskType: options["task-type"] || "coding",
      packet: options.packet,
      requiredModel: options["required-model"] || null
    });
    console.log(`Manifest: ${result.path}`);
    console.log(`Task ID: ${result.manifest.task.id}`);
    console.log(`Sentinel: ${result.manifest.task.sentinel}`);
    console.log(`Packet SHA-256: ${result.manifest.context.packet_sha256}`);
    return;
  }
  if (!options.manifest) throw new Error(`${command} requires --manifest`);
  const path = resolve(options.manifest);
  const manifest = loadManifest(path);
  if (command === "show") {
    console.log(JSON.stringify(manifest, null, 2));
    return;
  }
  if (command === "seal") {
    if (!options.packet) throw new Error("seal requires --packet");
    const packetPath = resolve(options.packet);
    const packetText = readFileSync(packetPath, "utf8");
    const next = sealManifest(manifest, packetText, packetPath);
    saveManifest(path, next);
    console.log(`Packet sealed: ${next.context.packet_sha256}`);
    console.log(`Manifest: ${path}`);
    return;
  }
  if (command === "transition") {
    if (!options.state) throw new Error("transition requires --state");
    const next = transitionManifest(manifest, options.state, evidenceFromOptions(options));
    saveManifest(path, next);
    console.log(`State: ${manifest.protocol.state} -> ${next.protocol.state}`);
    console.log(`Manifest: ${path}`);
    return;
  }
  if (command === "mark-verified") {
    if (!options.summary) throw new Error("mark-verified requires --summary");
    let next = transitionManifest(manifest, "CODEX_VERIFIED", { summary: options.summary });
    next.verification.codex_verified = true;
    next.verification.summary = options.summary;
    next.verification.verified_at = next.protocol.updated_at;
    saveManifest(path, next);
    console.log(`State: ${manifest.protocol.state} -> CODEX_VERIFIED`);
    console.log(`Manifest: ${path}`);
    return;
  }
  throw new Error(`Unknown command: ${command}`);
}

const invokedPath = process.argv[1] ? resolve(process.argv[1]) : "";
if (invokedPath === fileURLToPath(import.meta.url)) {
  try {
    main();
  } catch (error) {
    console.error(`ERROR: ${error.message}`);
    process.exitCode = 1;
  }
}
