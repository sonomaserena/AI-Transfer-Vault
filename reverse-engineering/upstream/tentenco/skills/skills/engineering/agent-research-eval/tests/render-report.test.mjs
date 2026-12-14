import assert from "node:assert/strict";
import { mkdtempSync, readFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";

import {
  calculateTotal,
  renderBestAnswerHtml,
  renderHtml,
  safeTitle,
  validateReport,
  writeArchive,
  writeReport,
} from "../scripts/render-report.mjs";

function fixture() {
  return {
    schema_version: "1.1",
    title: "Agent Benchmark",
    date: "2026-08-21",
    locale: "zh-TW",
    status: "partial",
    question: "Compare <script>alert('question')</script> safely.",
    prompt_sha256: "a".repeat(64),
    method: "Frozen prompt, sequential collection, and blind judging.",
    generated_at: "2026-08-21T12:00:00+08:00",
    judge: {
      runtime: "Codex",
      model: "frontier-test-model",
      frontier_status: "verified",
      blind: true,
      challenge_completed: true,
    },
    criteria: [
      { id: "correctness", label: "Correctness", weight: 60, description: "Factual accuracy." },
      { id: "usefulness", label: "Usefulness", weight: 40, description: "Decision value." },
    ],
    answers: [
      {
        id: "A",
        provider: "Provider A",
        product: "Product A",
        model: "Model A",
        model_selection: {
          requested: "best_available",
          selected_label: "Model A",
          selection_basis: "Highest-capability selectable model.",
          reasoning_mode: "high",
          verified: true,
        },
        status: "collected",
        adapter: "ego-browser",
        fallback_reason: "",
        captured_at: "2026-08-21T10:00:00+08:00",
        conversation_url: "https://example.com/chat?token=secret&thread=42",
        answer: "Useful answer <script>alert('answer')</script>.",
        citations: [
          { label: "Safe source", url: "https://example.com/source" },
          { label: "Unsafe source", url: "javascript:alert(1)" },
        ],
        scores: [
          { criterion_id: "correctness", score: 4.5, rationale: "Accurate with a minor gap." },
          { criterion_id: "usefulness", score: 4, rationale: "Actionable." },
        ],
        strengths: ["Specific"],
        weaknesses: ["One gap"],
      },
      {
        id: "B",
        provider: "Provider B",
        product: "Product B",
        model: "not_exposed",
        model_selection: {
          requested: "best_available",
          selected_label: "Auto",
          selection_basis: "Model picker was unavailable.",
          reasoning_mode: "not_exposed",
          verified: false,
        },
        status: "failed",
        adapter: "agent-browser",
        answer: "",
        note: "Login required.",
        citations: [],
        strengths: [],
        weaknesses: [],
      },
    ],
    verdict: {
      status: "winner",
      winner_ids: ["A"],
      summary: "A remained strongest after challenge.",
      challenge: "The missing detail did not change the result.",
      synthesis: "Use A with the noted caveat.",
    },
    best_answer: {
      status: "complete",
      title: "Best <script>alert('title')</script> answer",
      answer: "Synthesized answer <script>alert('synthesis')</script> with corrected evidence.",
      method: "Combined supported candidate strengths after challenge.",
      source_candidate_ids: ["A"],
      citations: [
        { label: "Used source", url: "https://example.com/best-source?token=secret&item=1" },
        { label: "Unsafe synthesis source", url: "javascript:alert(1)" },
      ],
      uncertainties: ["One unresolved point."],
      limitations: ["Single-run evidence."],
    },
    limitations: ["Product B could not be collected."],
  };
}

test("safeTitle creates a compact cross-platform archive component", () => {
  assert.equal(safeTitle("  AI / Research: Eval  "), "AI-Research-Eval");
});

test("renderer calculates normalized totals and escapes untrusted HTML", () => {
  const report = fixture();
  validateReport(report);
  assert.equal(calculateTotal(report.criteria, report.answers[0].scores), 86);
  const html = renderHtml(report);
  assert.match(html, /86\.0/);
  assert.match(html, /&lt;script&gt;alert/);
  assert.ok(!html.includes("<script>"));
  assert.ok(!html.includes("token=secret"));
  assert.ok(!html.includes('href="javascript:'));
  assert.match(html, /Model selection:/);
});

test("best-answer renderer escapes synthesis content and sanitizes evidence links", () => {
  const html = renderBestAnswerHtml(fixture());
  assert.match(html, /Synthesized answer &lt;script&gt;/);
  assert.ok(!html.includes("<script>"));
  assert.ok(!html.includes("token=secret"));
  assert.ok(!html.includes('href="javascript:'));
  assert.match(html, /A · Product A · Model A/);
  assert.match(html, /One unresolved point/);
});

test("writer creates scorecard and best-answer siblings without overwriting prior runs", () => {
  const root = mkdtempSync(join(tmpdir(), "agent-research-eval-"));
  const first = writeArchive(fixture(), root);
  const second = writeArchive(fixture(), root);
  assert.match(first.scorecardPath, /2026-08-21_Agent-Benchmark\/2026-08-21_Agent-Benchmark\.html$/);
  assert.match(first.bestAnswerPath, /2026-08-21_Agent-Benchmark\/2026-08-21_Agent-Benchmark-best-answer\.html$/);
  assert.match(second.scorecardPath, /2026-08-21_Agent-Benchmark-02\/2026-08-21_Agent-Benchmark-02\.html$/);
  assert.match(second.bestAnswerPath, /2026-08-21_Agent-Benchmark-02\/2026-08-21_Agent-Benchmark-02-best-answer\.html$/);
  assert.match(readFileSync(first.scorecardPath, "utf8"), /Agent Benchmark/);
  assert.match(readFileSync(first.bestAnswerPath, "utf8"), /Consolidated response/);

  const compatibilityRoot = mkdtempSync(join(tmpdir(), "agent-research-eval-compat-"));
  assert.match(writeReport(fixture(), compatibilityRoot), /2026-08-21_Agent-Benchmark\.html$/);
});

test("validator rejects scorecards whose weights do not total 100", () => {
  const report = fixture();
  report.criteria[0].weight = 59;
  assert.throws(() => validateReport(report), /weights must total 100/);
});

test("schema 1.1 requires a sourced, non-verbatim best answer", () => {
  const missing = fixture();
  delete missing.best_answer;
  assert.throws(() => validateReport(missing), /best_answer must be an object/);

  const unsourced = fixture();
  unsourced.best_answer.source_candidate_ids = [];
  assert.throws(() => validateReport(unsourced), /at least one collected source candidate/);

  const copied = fixture();
  copied.best_answer.answer = copied.answers[0].answer;
  assert.throws(() => validateReport(copied), /must not copy candidate A verbatim/);
});

test("historical schema 1.0 remains scorecard-only compatible", () => {
  const report = fixture();
  report.schema_version = "1.0";
  delete report.best_answer;
  validateReport(report);
  assert.match(renderHtml(report), /Final ranking/);
  const root = mkdtempSync(join(tmpdir(), "agent-research-eval-v1-"));
  const archive = writeArchive(report, root);
  assert.equal(archive.bestAnswerPath, null);
  assert.match(readFileSync(archive.scorecardPath, "utf8"), /Final ranking/);
});
