import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import test from "node:test";
import { fileURLToPath } from "node:url";

const skillDir = resolve(dirname(fileURLToPath(import.meta.url)), "..");

test("skill ships the reusable harness package", () => {
  for (const relative of [
    "SKILL.md",
    "agents/openai.yaml",
    "evals/evals.json",
    "references/architecture-and-routing.md",
    "references/loop-patterns.md",
    "references/boris-source-map.md",
    "scripts/plan-harness.mjs",
  ]) assert.doesNotThrow(() => readFileSync(resolve(skillDir, relative)), relative);
});

test("skill separates loop, goal, hook, workflow, routine, and worktree concepts", () => {
  const skill = readFileSync(resolve(skillDir, "SKILL.md"), "utf8");
  for (const term of ["`/loop`", "`/goal`", "Stop hook", "Dynamic workflows", "Routines", "Worktrees"])
    assert.ok(skill.includes(term), term);
  assert.match(skill, /not large fan-out by itself/);
});

test("skill requires bounded pilot, independent verification, receipts, and human gates", () => {
  const skill = readFileSync(resolve(skillDir, "SKILL.md"), "utf8");
  for (const phrase of [
    "Pilot before scaling",
    "A worker may not mark its own output verified",
    "Require explicit human approval",
    "Required run receipt",
    "two rounds with no measurable progress",
  ]) assert.ok(skill.includes(phrase), phrase);
});

test("source map clearly separates confirmation, inference, and unknowns", () => {
  const source = readFileSync(resolve(skillDir, "references/boris-source-map.md"), "utf8");
  for (const phrase of ["Confirmed publicly", "Inferred design pattern", "Unknown:", "algebra for agents"])
    assert.ok(source.includes(phrase), phrase);
  assert.match(source, /Do not attribute these exact implementation details to Boris/);
});
