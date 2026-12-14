import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const skillDir = resolve(dirname(fileURLToPath(import.meta.url)), "..");

test("skill publishes its routed workflow and renderer", () => {
  for (const relative of [
    "SKILL.md",
    "agents/openai.yaml",
    "references/browser-routing.md",
    "references/model-selection.md",
    "references/evaluation-protocol.md",
    "references/report-schema.md",
    "scripts/render-report.mjs",
    "evals/evals.json",
  ]) {
    assert.doesNotThrow(() => readFileSync(resolve(skillDir, relative)), relative);
  }
});

test("browser order preserves user preference and the ChatGPT origin override", () => {
  const skill = readFileSync(resolve(skillDir, "SKILL.md"), "utf8");
  const positions = ["ego lite", "`agent-browser`", "eligible specialized adapters", "raw Playwright"]
    .map((needle) => skill.indexOf(needle));
  assert.ok(positions.every((position) => position >= 0), positions);
  assert.deepEqual([...positions].sort((a, b) => a - b), positions);
  assert.match(skill, /chatgpt\.com.*must use.*daijro\/camoufox/s);
  assert.match(skill, /do not send ChatGPT traffic through ego-browser, agent-browser, Chrome CDP, or standalone Playwright/);
});

test("loopback bridge reuse verifies identity and preserves unrelated services", () => {
  const routing = readFileSync(resolve(skillDir, "references/browser-routing.md"), "utf8");
  assert.match(routing, /verify the endpoint identity/);
  assert.match(routing, /preserve that service and start the workspace bridge on an unused loopback port/);
  assert.match(routing, /never copy connector tokens or credential-bearing URLs/);
});

test("evaluation contract requires best-model evidence, blind judging, challenge, and simple archive names", () => {
  const skill = readFileSync(resolve(skillDir, "SKILL.md"), "utf8");
  for (const required of [
    "highest-capability model",
    "shuffled anonymous IDs",
    "adversarial challenge",
    "YYYY-MM-DD_Title/YYYY-MM-DD_Title.html",
    "Do not run product conversations in parallel",
    "UNKNOWN",
  ]) assert.ok(skill.includes(required), required);
});

test("skill requires a separate evidence-grounded best-answer deliverable", () => {
  const skill = readFileSync(resolve(skillDir, "SKILL.md"), "utf8");
  const protocol = readFileSync(resolve(skillDir, "references/evaluation-protocol.md"), "utf8");
  const schema = readFileSync(resolve(skillDir, "references/report-schema.md"), "utf8");
  for (const required of [
    "separate local frontier synthesis pass",
    "not a copy of the winner",
    "YYYY-MM-DD_Title-best-answer.html",
  ]) assert.ok(skill.includes(required), required);
  assert.match(protocol, /answer the user rather than summarize the competition/);
  assert.match(protocol, /winning the comparison does not make every winner claim true/);
  assert.match(schema, /"schema_version": "1\.1"/);
  assert.match(schema, /"best_answer"/);
});

test("quantitative response limits use a reproducible precommitted counter", () => {
  const protocol = readFileSync(resolve(skillDir, "references/evaluation-protocol.md"), "utf8");
  assert.match(protocol, /Precommit deterministic counters/);
  assert.match(protocol, /Unicode code points after removing whitespace/);
  assert.match(protocol, /Never choose the counter after seeing which candidate it benefits/);
});

test("latest explicit model pins override best-available heuristics and URL ambiguity", () => {
  const skill = readFileSync(resolve(skillDir, "SKILL.md"), "utf8");
  const protocol = readFileSync(resolve(skillDir, "references/model-selection.md"), "utf8");
  assert.match(skill, /latest explicit model pin wins/);
  assert.match(protocol, /later correction replaces an earlier best-available instruction/);
  assert.match(protocol, /Explicit prose wins over a conflicting URL value/);
  assert.match(protocol, /even when its name contains `Flash`, `Fast`, `Lite`/);
});

test("evals exercise routing, ambiguous send, blinding, incomplete evidence, and model selection", () => {
  const payload = JSON.parse(readFileSync(resolve(skillDir, "evals/evals.json"), "utf8"));
  assert.equal(payload.skill_name, "agent-research-eval");
  assert.ok(payload.evals.length >= 8);
  const expected = payload.evals.map((item) => item.expected_output).join("\n");
  for (const required of ["Camoufox", "UNKNOWN", "identities", "inconclusive", "model picker", "best-answer HTML"]) {
    assert.ok(expected.includes(required), required);
  }
});
