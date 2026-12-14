#!/usr/bin/env node

import { createHash } from "node:crypto";
import { readFileSync, writeFileSync } from "node:fs";
import { resolve } from "node:path";

export const PRIMITIVES = new Set([
  "single-agent",
  "subagents",
  "agent-team",
  "goal",
  "hook",
  "loop",
  "routine",
  "dynamic-workflow",
]);

const CONSEQUENTIAL_GATES = ["push", "merge", "deploy", "delete", "external_message"];

function finitePositive(value) {
  return Number.isFinite(value) && value > 0;
}

function stable(value) {
  if (Array.isArray(value)) return value.map(stable);
  if (value && typeof value === "object") {
    return Object.fromEntries(Object.keys(value).sort().map((key) => [key, stable(value[key])]));
  }
  return value;
}

function sha256(value) {
  return createHash("sha256").update(JSON.stringify(stable(value))).digest("hex");
}

export function validateConfig(config) {
  const errors = [];
  const warnings = [];
  if (!config || typeof config !== "object" || Array.isArray(config)) errors.push("config must be a JSON object");
  if (!String(config?.title || "").trim()) errors.push("title is required");
  if (!String(config?.objective || "").trim()) errors.push("objective is required");
  if (!PRIMITIVES.has(config?.primitive)) errors.push(`primitive must be one of: ${[...PRIMITIVES].join(", ")}`);
  if (!Array.isArray(config?.acceptanceChecks) || config.acceptanceChecks.length === 0) {
    errors.push("at least one acceptanceChecks entry is required");
  }
  if (!Array.isArray(config?.stopConditions) || config.stopConditions.length === 0) {
    errors.push("at least one stopConditions entry is required");
  }

  const budgets = config?.budgets || {};
  for (const field of ["maxAgents", "maxConcurrency", "maxRounds", "maxMinutes"]) {
    if (!finitePositive(budgets[field])) errors.push(`budgets.${field} must be a finite positive number`);
  }
  if (finitePositive(budgets.maxAgents) && finitePositive(budgets.maxConcurrency)
      && budgets.maxConcurrency > budgets.maxAgents) {
    errors.push("budgets.maxConcurrency cannot exceed budgets.maxAgents");
  }
  if (budgets.maxTokens !== undefined && !finitePositive(budgets.maxTokens)) {
    errors.push("budgets.maxTokens must be a finite positive number when provided");
  }
  if (budgets.maxAgents > 25) warnings.push("large agent plan: require explicit cost review before launch");
  if (budgets.maxTokens > 1_500_000) warnings.push("large token plan: pilot a representative slice first");

  const verification = config?.verification || {};
  if (config?.primitive === "dynamic-workflow" && verification.independent !== true) {
    errors.push("dynamic-workflow requires verification.independent=true");
  }
  if (!finitePositive(verification.noProgressRounds)) {
    errors.push("verification.noProgressRounds must be a finite positive number");
  }
  if (finitePositive(verification.noProgressRounds) && finitePositive(budgets.maxRounds)
      && verification.noProgressRounds > budgets.maxRounds) {
    errors.push("verification.noProgressRounds cannot exceed budgets.maxRounds");
  }

  const writes = config?.writes || {};
  if (writes.enabled === true && budgets.maxConcurrency > 1 && writes.isolated !== true) {
    errors.push("concurrent writers require writes.isolated=true");
  }

  const gates = new Set(Array.isArray(config?.humanGates) ? config.humanGates : []);
  if (writes.enabled === true && !gates.has("apply_changes")) {
    errors.push("write-enabled plans require an apply_changes human gate");
  }
  for (const gate of CONSEQUENTIAL_GATES) {
    if (!gates.has(gate)) warnings.push(`human gate not declared for ${gate}; the action must remain disabled`);
  }

  if (["loop", "routine"].includes(config?.primitive)
      && !config.stopConditions.some((condition) => /budget|expiry|cancel|complete|no.progress/i.test(condition))) {
    errors.push("recurring plans require a budget, expiry, cancellation, completion, or no-progress stop condition");
  }
  if (config?.primitive === "dynamic-workflow" && budgets.maxAgents < 5) {
    warnings.push("a workflow with fewer than 5 agents may be cheaper as ordinary subagents");
  }

  return { errors, warnings };
}

export function buildPlan(config) {
  const { errors, warnings } = validateConfig(config);
  if (errors.length) {
    const error = new Error(`Invalid harness config:\n- ${errors.join("\n- ")}`);
    error.validation = { errors, warnings };
    throw error;
  }
  const budgets = config.budgets;
  return {
    schemaVersion: "1.0",
    contractHash: sha256(config),
    title: config.title,
    objective: config.objective,
    primitive: config.primitive,
    scope: config.scope || [],
    stateMachine: [
      "CONTRACT", "PILOT", "PLAN", "FAN_OUT", "VERIFY", "SYNTHESIZE",
      "HUMAN_GATE", "APPLY", "LEARN", "COMPLETE",
    ],
    budgets: {
      ...budgets,
      pilotMaxAgents: Math.max(1, Math.floor(budgets.maxAgents * 0.2)),
      pilotMaxTokens: budgets.maxTokens === undefined
        ? null
        : Math.max(1, Math.floor(budgets.maxTokens * 0.2)),
    },
    controls: {
      independentVerification: config.verification.independent === true,
      noProgressRounds: config.verification.noProgressRounds,
      isolatedWrites: config.writes?.isolated === true,
      humanGates: config.humanGates || [],
      stopConditions: config.stopConditions,
    },
    acceptanceChecks: config.acceptanceChecks,
    warnings,
  };
}

function main() {
  const input = process.argv[2];
  const output = process.argv[3];
  if (!input) throw new Error("usage: node scripts/plan-harness.mjs CONFIG.json [PLAN.json]");
  const config = JSON.parse(readFileSync(resolve(input), "utf8"));
  const plan = buildPlan(config);
  const rendered = `${JSON.stringify(plan, null, 2)}\n`;
  if (output) writeFileSync(resolve(output), rendered, "utf8");
  else process.stdout.write(rendered);
}

if (process.argv[1] && import.meta.url === new URL(`file://${resolve(process.argv[1])}`).href) {
  try {
    main();
  } catch (error) {
    process.stderr.write(`${error.message}\n`);
    process.exitCode = 1;
  }
}
