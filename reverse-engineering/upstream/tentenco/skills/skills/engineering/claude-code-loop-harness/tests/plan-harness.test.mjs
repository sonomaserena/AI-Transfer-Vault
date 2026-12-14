import assert from "node:assert/strict";
import test from "node:test";

import { buildPlan, validateConfig } from "../scripts/plan-harness.mjs";

function validConfig() {
  return {
    title: "audit-auth-routes",
    objective: "Find and verify missing authentication checks",
    primitive: "dynamic-workflow",
    scope: ["src/routes"],
    acceptanceChecks: ["every claim has a reproducible file and line"],
    budgets: { maxAgents: 12, maxConcurrency: 4, maxRounds: 3, maxMinutes: 45, maxTokens: 1_000_000 },
    writes: { enabled: false, isolated: true },
    verification: { independent: true, noProgressRounds: 2 },
    humanGates: ["apply_changes", "push", "merge", "deploy", "delete", "external_message"],
    stopConditions: ["acceptance_checks_pass", "budget_exhausted", "two_no_progress_rounds"],
  };
}

test("builds a deterministic bounded plan", () => {
  const one = buildPlan(validConfig());
  const two = buildPlan(validConfig());
  assert.equal(one.contractHash, two.contractHash);
  assert.equal(one.budgets.pilotMaxAgents, 2);
  assert.equal(one.budgets.pilotMaxTokens, 200_000);
  assert.equal(one.controls.independentVerification, true);
  assert.deepEqual(one.stateMachine.slice(-3), ["APPLY", "LEARN", "COMPLETE"]);
});

test("rejects unbounded or internally inconsistent budgets", () => {
  const config = validConfig();
  config.budgets.maxRounds = Infinity;
  config.budgets.maxConcurrency = 20;
  const { errors } = validateConfig(config);
  assert.ok(errors.some((value) => value.includes("maxRounds")));
  assert.ok(errors.some((value) => value.includes("maxConcurrency")));
});

test("rejects unsafe concurrent writes", () => {
  const config = validConfig();
  config.writes = { enabled: true, isolated: false };
  config.humanGates = [];
  const { errors } = validateConfig(config);
  assert.ok(errors.some((value) => value.includes("concurrent writers")));
  assert.ok(errors.some((value) => value.includes("apply_changes")));
});

test("requires an independent verifier for workflows", () => {
  const config = validConfig();
  config.verification.independent = false;
  assert.throws(() => buildPlan(config), /independent=true/);
});

test("warns on large plans and undeclared consequential actions", () => {
  const config = validConfig();
  config.budgets.maxAgents = 100;
  config.budgets.maxTokens = 3_000_000;
  config.humanGates = ["apply_changes"];
  const { errors, warnings } = validateConfig(config);
  assert.deepEqual(errors, []);
  assert.ok(warnings.some((value) => value.includes("large agent plan")));
  assert.ok(warnings.some((value) => value.includes("large token plan")));
  assert.ok(warnings.some((value) => value.includes("deploy")));
});
