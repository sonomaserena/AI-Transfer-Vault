import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const skillDir = resolve(dirname(fileURLToPath(import.meta.url)), "..");

test("skill publishes required protocol resources", () => {
  for (const relative of [
    "agents/openai.yaml",
    "references/run-protocol.md",
    "references/camofox-chatgpt.md",
    "scripts/protocol.mjs",
    "scripts/run-manifest.mjs"
  ]) {
    assert.doesNotThrow(() => readFileSync(resolve(skillDir, relative)));
  }
});

test("skill contract keeps Camoufox, fixed Project, send-once states, and sentinel", () => {
  const skill = readFileSync(resolve(skillDir, "SKILL.md"), "utf8");
  for (const required of [
    "daijro/camoufox",
    "g-p-6a6dc574a6848191962b3e91895353c1",
    "NOT_SENT",
    "SENT",
    "UNKNOWN",
    "latest Assistant turn",
    "CODEX_VERIFIED"
  ]) assert.ok(skill.includes(required), required);
  assert.ok(!skill.includes("Codex Chrome"));
  assert.ok(!skill.includes("OpenCLI"));
});

test("evals cover Project routing, ambiguous dispatch, and Assistant-only completion", () => {
  const payload = JSON.parse(readFileSync(resolve(skillDir, "evals/evals.json"), "utf8"));
  const expected = payload.evals.map((item) => item.expected_output).join("\n");
  for (const required of ["configured Project", "UNKNOWN", "latest Assistant turn", "CODEX_VERIFIED"]) {
    assert.ok(expected.includes(required), required);
  }
});
