#!/usr/bin/env node

import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { basename, dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const ANSWER_STATUSES = new Set(["collected", "refused", "failed", "skipped", "unknown"]);
const BEST_ANSWER_STATUSES = new Set(["complete", "partial", "unavailable"]);
const VERDICT_STATUSES = new Set(["winner", "tie", "inconclusive"]);
const RUN_STATUSES = new Set(["complete", "partial"]);
const SCHEMA_VERSIONS = new Set(["1.0", "1.1"]);
const SENSITIVE_QUERY_KEY = /(access|auth|code|credential|jwt|key|secret|session|sig|ticket|token)/i;

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

function isObject(value) {
  return value !== null && typeof value === "object" && !Array.isArray(value);
}

function requiredText(value, path) {
  assert(typeof value === "string" && value.trim(), `${path} must be a non-empty string`);
  return value.trim();
}

function textOr(value, fallback = "") {
  return typeof value === "string" ? value : fallback;
}

function stringList(value, path) {
  if (value === undefined) return [];
  assert(Array.isArray(value), `${path} must be an array`);
  value.forEach((item, index) => assert(typeof item === "string", `${path}[${index}] must be a string`));
  return value;
}

export function localDate(date = new Date()) {
  const parts = new Intl.DateTimeFormat("en", {
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
  }).formatToParts(date);
  const get = (type) => parts.find((part) => part.type === type)?.value;
  return `${get("year")}-${get("month")}-${get("day")}`;
}

export function safeTitle(value) {
  const normalized = String(value || "agent-research-eval").normalize("NFKC").trim();
  return normalized
    .replace(/[^\p{L}\p{N}._-]+/gu, "-")
    .replace(/-+/g, "-")
    .replace(/^[-._]+|[-._]+$/g, "")
    .slice(0, 96) || "agent-research-eval";
}

export function calculateTotal(criteria, scores) {
  const scoreByCriterion = new Map(scores.map((item) => [item.criterion_id, item.score]));
  const raw = criteria.reduce((sum, criterion) => {
    return sum + criterion.weight * scoreByCriterion.get(criterion.id) / 5;
  }, 0);
  return Math.round(raw * 10) / 10;
}

export function validateReport(input) {
  assert(isObject(input), "report root must be an object");
  assert(SCHEMA_VERSIONS.has(input.schema_version), 'schema_version must be "1.0" or "1.1"');
  requiredText(input.title, "title");
  requiredText(input.question, "question");
  requiredText(input.method, "method");
  assert(RUN_STATUSES.has(input.status), "status must be complete or partial");

  if (input.date !== undefined) {
    assert(/^\d{4}-\d{2}-\d{2}$/.test(input.date), "date must use YYYY-MM-DD");
    const parsed = new Date(`${input.date}T00:00:00Z`);
    assert(!Number.isNaN(parsed.valueOf()) && parsed.toISOString().startsWith(input.date), "date must be valid");
  }
  if (input.prompt_sha256 !== undefined && input.prompt_sha256 !== "") {
    assert(/^[a-f0-9]{64}$/.test(input.prompt_sha256), "prompt_sha256 must be 64 lowercase hexadecimal characters");
  }

  assert(isObject(input.judge), "judge must be an object");
  requiredText(input.judge.runtime, "judge.runtime");
  requiredText(input.judge.model, "judge.model");
  requiredText(input.judge.frontier_status, "judge.frontier_status");
  assert(typeof input.judge.blind === "boolean", "judge.blind must be boolean");
  assert(typeof input.judge.challenge_completed === "boolean", "judge.challenge_completed must be boolean");

  assert(Array.isArray(input.criteria) && input.criteria.length > 0, "criteria must be a non-empty array");
  const criterionIds = new Set();
  let weightTotal = 0;
  input.criteria.forEach((criterion, index) => {
    assert(isObject(criterion), `criteria[${index}] must be an object`);
    const id = requiredText(criterion.id, `criteria[${index}].id`);
    assert(!criterionIds.has(id), `duplicate criterion id: ${id}`);
    criterionIds.add(id);
    requiredText(criterion.label, `criteria[${index}].label`);
    requiredText(criterion.description, `criteria[${index}].description`);
    assert(Number.isFinite(criterion.weight) && criterion.weight > 0, `criteria[${index}].weight must be positive`);
    weightTotal += criterion.weight;
  });
  assert(Math.abs(weightTotal - 100) < 1e-9, `criterion weights must total 100, got ${weightTotal}`);

  assert(Array.isArray(input.answers) && input.answers.length > 0, "answers must be a non-empty array");
  const answerIds = new Set();
  input.answers.forEach((answer, answerIndex) => {
    assert(isObject(answer), `answers[${answerIndex}] must be an object`);
    const id = requiredText(answer.id, `answers[${answerIndex}].id`);
    assert(!answerIds.has(id), `duplicate answer id: ${id}`);
    answerIds.add(id);
    requiredText(answer.provider, `answers[${answerIndex}].provider`);
    requiredText(answer.product, `answers[${answerIndex}].product`);
    requiredText(answer.model, `answers[${answerIndex}].model`);
    requiredText(answer.adapter, `answers[${answerIndex}].adapter`);
    assert(ANSWER_STATUSES.has(answer.status), `answers[${answerIndex}].status is invalid`);
    assert(isObject(answer.model_selection), `answers[${answerIndex}].model_selection must be an object`);
    requiredText(answer.model_selection.requested, `answers[${answerIndex}].model_selection.requested`);
    requiredText(answer.model_selection.selected_label, `answers[${answerIndex}].model_selection.selected_label`);
    requiredText(answer.model_selection.selection_basis, `answers[${answerIndex}].model_selection.selection_basis`);
    requiredText(answer.model_selection.reasoning_mode, `answers[${answerIndex}].model_selection.reasoning_mode`);
    assert(typeof answer.model_selection.verified === "boolean", `answers[${answerIndex}].model_selection.verified must be boolean`);

    if (answer.citations !== undefined) {
      assert(Array.isArray(answer.citations), `answers[${answerIndex}].citations must be an array`);
      answer.citations.forEach((citation, citationIndex) => {
        assert(isObject(citation), `answers[${answerIndex}].citations[${citationIndex}] must be an object`);
        requiredText(citation.label, `answers[${answerIndex}].citations[${citationIndex}].label`);
        requiredText(citation.url, `answers[${answerIndex}].citations[${citationIndex}].url`);
      });
    }
    stringList(answer.strengths, `answers[${answerIndex}].strengths`);
    stringList(answer.weaknesses, `answers[${answerIndex}].weaknesses`);

    if (answer.status === "collected") {
      requiredText(answer.answer, `answers[${answerIndex}].answer`);
      assert(Array.isArray(answer.scores), `answers[${answerIndex}].scores must be an array`);
      assert(answer.scores.length === criterionIds.size, `answers[${answerIndex}] must have one score per criterion`);
      const scoredCriteria = new Set();
      answer.scores.forEach((score, scoreIndex) => {
        assert(isObject(score), `answers[${answerIndex}].scores[${scoreIndex}] must be an object`);
        const criterionId = requiredText(score.criterion_id, `answers[${answerIndex}].scores[${scoreIndex}].criterion_id`);
        assert(criterionIds.has(criterionId), `unknown criterion id ${criterionId} in answer ${id}`);
        assert(!scoredCriteria.has(criterionId), `duplicate score for ${criterionId} in answer ${id}`);
        scoredCriteria.add(criterionId);
        assert(Number.isFinite(score.score) && score.score >= 0 && score.score <= 5, `score for ${criterionId} in answer ${id} must be 0–5`);
        requiredText(score.rationale, `answers[${answerIndex}].scores[${scoreIndex}].rationale`);
      });
    }
  });

  assert(isObject(input.verdict), "verdict must be an object");
  assert(VERDICT_STATUSES.has(input.verdict.status), "verdict.status must be winner, tie, or inconclusive");
  requiredText(input.verdict.summary, "verdict.summary");
  requiredText(input.verdict.challenge, "verdict.challenge");
  assert(Array.isArray(input.verdict.winner_ids), "verdict.winner_ids must be an array");
  input.verdict.winner_ids.forEach((id, index) => {
    assert(typeof id === "string" && answerIds.has(id), `verdict.winner_ids[${index}] must name an answer`);
    const answer = input.answers.find((item) => item.id === id);
    assert(answer.status === "collected", `winner ${id} must have collected status`);
  });
  if (input.verdict.status === "winner") {
    assert(input.verdict.winner_ids.length === 1, "winner verdict must name exactly one winner");
  }
  if (input.verdict.status === "tie") {
    assert(input.verdict.winner_ids.length >= 2, "tie verdict must name at least two tied answers");
  }

  if (input.schema_version === "1.1") {
    assert(isObject(input.best_answer), "best_answer must be an object for schema version 1.1");
    const bestAnswer = input.best_answer;
    assert(BEST_ANSWER_STATUSES.has(bestAnswer.status), "best_answer.status must be complete, partial, or unavailable");
    requiredText(bestAnswer.title, "best_answer.title");
    requiredText(bestAnswer.method, "best_answer.method");
    assert(Array.isArray(bestAnswer.source_candidate_ids), "best_answer.source_candidate_ids must be an array");
    const sourceIds = new Set();
    bestAnswer.source_candidate_ids.forEach((id, index) => {
      assert(typeof id === "string" && answerIds.has(id), `best_answer.source_candidate_ids[${index}] must name an answer`);
      assert(!sourceIds.has(id), `duplicate best_answer source candidate id: ${id}`);
      sourceIds.add(id);
      const answer = input.answers.find((item) => item.id === id);
      assert(answer.status === "collected", `best_answer source ${id} must have collected status`);
    });
    if (bestAnswer.status === "complete" || bestAnswer.status === "partial") {
      const synthesized = requiredText(bestAnswer.answer, "best_answer.answer");
      assert(sourceIds.size > 0, "best_answer must name at least one collected source candidate");
      input.answers
        .filter((answer) => answer.status === "collected")
        .forEach((answer) => assert(synthesized !== answer.answer.trim(), `best_answer must not copy candidate ${answer.id} verbatim`));
    }
    if (bestAnswer.citations !== undefined) {
      assert(Array.isArray(bestAnswer.citations), "best_answer.citations must be an array");
      bestAnswer.citations.forEach((citation, index) => {
        assert(isObject(citation), `best_answer.citations[${index}] must be an object`);
        requiredText(citation.label, `best_answer.citations[${index}].label`);
        requiredText(citation.url, `best_answer.citations[${index}].url`);
      });
    }
    stringList(bestAnswer.uncertainties, "best_answer.uncertainties");
    stringList(bestAnswer.limitations, "best_answer.limitations");
  }

  stringList(input.limitations, "limitations");
  if (input.routes !== undefined) assert(Array.isArray(input.routes), "routes must be an array");
  return input;
}

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function safeUrl(value) {
  if (typeof value !== "string" || !value.trim()) return null;
  try {
    const url = new URL(value);
    if (!new Set(["http:", "https:"]).has(url.protocol)) return null;
    url.username = "";
    url.password = "";
    for (const key of [...url.searchParams.keys()]) {
      if (SENSITIVE_QUERY_KEY.test(key)) url.searchParams.delete(key);
    }
    return url.toString();
  } catch {
    return null;
  }
}

function renderLink(url, label) {
  const safe = safeUrl(url);
  const text = escapeHtml(label || url || "link");
  return safe
    ? `<a href="${escapeHtml(safe)}" target="_blank" rel="noreferrer noopener">${text}</a>`
    : `<span class="unsafe-link">${text}</span>`;
}

function renderList(items, emptyText = "None recorded") {
  if (!Array.isArray(items) || items.length === 0) return `<p class="muted">${escapeHtml(emptyText)}</p>`;
  return `<ul>${items.map((item) => `<li>${escapeHtml(item)}</li>`).join("")}</ul>`;
}

function statusLabel(value) {
  return String(value || "unknown").replaceAll("_", " ");
}

export function renderHtml(report) {
  validateReport(report);
  const date = report.date || localDate();
  const criterionById = new Map(report.criteria.map((criterion) => [criterion.id, criterion]));
  const totals = new Map();
  for (const answer of report.answers) {
    if (answer.status === "collected") totals.set(answer.id, calculateTotal(report.criteria, answer.scores));
  }
  const ranking = report.answers
    .filter((answer) => totals.has(answer.id))
    .sort((left, right) => totals.get(right.id) - totals.get(left.id) || left.id.localeCompare(right.id));
  const winners = new Set(report.verdict.winner_ids);
  const routes = report.routes || report.answers.map((answer) => ({
    product: answer.product,
    model: answer.model_selection.selected_label,
    adapter: answer.adapter,
    state: answer.status.toUpperCase(),
    note: answer.fallback_reason || "",
  }));

  const rankingRows = ranking.map((answer, index) => `
    <tr>
      <td><span class="rank">${index + 1}</span></td>
      <td><strong>${escapeHtml(answer.id)} · ${escapeHtml(answer.product)}</strong><br><span class="muted">${escapeHtml(answer.provider)} · ${escapeHtml(answer.model)}</span></td>
      <td class="score">${totals.get(answer.id).toFixed(1)}</td>
      <td>${winners.has(answer.id) ? '<span class="pill winner">Winner</span>' : '<span class="pill">Scored</span>'}</td>
    </tr>`).join("");

  const unscoredRows = report.answers
    .filter((answer) => !totals.has(answer.id))
    .map((answer) => `
    <tr>
      <td>—</td>
      <td><strong>${escapeHtml(answer.id)} · ${escapeHtml(answer.product)}</strong><br><span class="muted">${escapeHtml(answer.provider)} · ${escapeHtml(answer.model)}</span></td>
      <td class="score">—</td>
      <td><span class="pill ${escapeHtml(answer.status)}">${escapeHtml(statusLabel(answer.status))}</span></td>
    </tr>`).join("");

  const criterionCards = report.criteria.map((criterion) => `
    <article class="criterion">
      <div><strong>${escapeHtml(criterion.label)}</strong><span>${criterion.weight}%</span></div>
      <p>${escapeHtml(criterion.description)}</p>
    </article>`).join("");

  const routeRows = routes.map((route) => `
    <tr>
      <td>${escapeHtml(textOr(route.product, "Unknown product"))}</td>
      <td>${escapeHtml(textOr(route.model, "not_recorded"))}</td>
      <td><code>${escapeHtml(textOr(route.adapter, "not_recorded"))}</code></td>
      <td>${escapeHtml(statusLabel(route.state))}</td>
      <td>${escapeHtml(textOr(route.note, ""))}</td>
    </tr>`).join("");

  const answerSections = report.answers.map((answer) => {
    const scoreRows = answer.status === "collected"
      ? answer.scores.map((item) => {
        const criterion = criterionById.get(item.criterion_id);
        return `
          <tr>
            <td>${escapeHtml(criterion.label)}</td>
            <td class="score">${item.score.toFixed(1)} / 5</td>
            <td>${escapeHtml(item.rationale)}</td>
          </tr>`;
      }).join("")
      : `<tr><td colspan="3" class="muted">No score: ${escapeHtml(statusLabel(answer.status))}</td></tr>`;
    const citations = Array.isArray(answer.citations) && answer.citations.length
      ? `<ol>${answer.citations.map((citation) => `<li>${renderLink(citation.url, citation.label)}</li>`).join("")}</ol>`
      : '<p class="muted">No citations captured.</p>';
    const conversation = answer.conversation_url
      ? `<p class="meta-line">Conversation: ${renderLink(answer.conversation_url, "open safe URL")}</p>`
      : "";
    const selection = answer.model_selection;
    const answerText = answer.status === "collected"
      ? `<pre>${escapeHtml(answer.answer)}</pre>`
      : `<p class="muted">${escapeHtml(textOr(answer.note, `Candidate ended as ${answer.status}.`))}</p>`;
    return `
      <article class="answer-card" id="answer-${escapeHtml(answer.id)}">
        <header>
          <div>
            <p class="eyebrow">Candidate ${escapeHtml(answer.id)}</p>
            <h3>${escapeHtml(answer.product)} <span>${escapeHtml(answer.model)}</span></h3>
          </div>
          <div class="answer-total">${totals.has(answer.id) ? `${totals.get(answer.id).toFixed(1)}<small>/100</small>` : "—"}</div>
        </header>
        <p class="meta-line">${escapeHtml(answer.provider)} · ${escapeHtml(answer.adapter)} · ${escapeHtml(statusLabel(answer.status))}${answer.captured_at ? ` · ${escapeHtml(answer.captured_at)}` : ""}</p>
        <p class="model-proof"><strong>Model selection:</strong> ${escapeHtml(selection.selected_label)} · ${escapeHtml(selection.reasoning_mode)} · ${selection.verified ? "verified" : "unverified"}<br><span>${escapeHtml(selection.selection_basis)}</span></p>
        ${answer.fallback_reason ? `<p class="callout">Fallback: ${escapeHtml(answer.fallback_reason)}</p>` : ""}
        ${conversation}
        <table class="scores"><thead><tr><th>Criterion</th><th>Score</th><th>Rationale</th></tr></thead><tbody>${scoreRows}</tbody></table>
        <div class="two-col">
          <section><h4>Strengths</h4>${renderList(answer.strengths)}</section>
          <section><h4>Weaknesses</h4>${renderList(answer.weaknesses)}</section>
        </div>
        <details><summary>Full captured answer</summary>${answerText}</details>
        <details><summary>Captured citations</summary>${citations}</details>
      </article>`;
  }).join("");

  const generatedAt = textOr(report.generated_at, new Date().toISOString());
  const winnerText = report.verdict.winner_ids.length ? report.verdict.winner_ids.join(", ") : "No winner";
  const promptHash = textOr(report.prompt_sha256, "not recorded");

  return `<!doctype html>
<html lang="${escapeHtml(textOr(report.locale, "en"))}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="referrer" content="no-referrer">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
  <title>${escapeHtml(report.title)} · Agent Research Eval</title>
  <style>
    :root { color-scheme: light; --ink:#18211d; --muted:#66736d; --paper:#f4f0e8; --card:#fffdf8; --line:#d7d4ca; --accent:#0b6b4f; --accent-soft:#dceee6; --warm:#c85832; }
    * { box-sizing:border-box; }
    body { margin:0; background:var(--paper); color:var(--ink); font:16px/1.65 ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; }
    main { width:min(1120px,calc(100% - 32px)); margin:0 auto; padding:56px 0 80px; }
    h1,h2,h3,h4,p { margin-top:0; } h1 { max-width:900px; font-size:clamp(2.3rem,6vw,5.5rem); line-height:.96; letter-spacing:-.055em; margin-bottom:24px; } h2 { font-size:1.7rem; margin:0 0 18px; } h3 { font-size:1.25rem; margin:0; } h3 span { color:var(--muted); font-weight:500; } h4 { margin-bottom:8px; }
    .eyebrow { color:var(--accent); font-size:.76rem; font-weight:800; letter-spacing:.14em; text-transform:uppercase; margin-bottom:8px; }
    .lead { max-width:850px; font-size:1.15rem; } .muted,.meta-line { color:var(--muted); } code { background:#ece8de; padding:.12rem .35rem; border-radius:4px; overflow-wrap:anywhere; }
    .hero { border-bottom:1px solid var(--line); padding-bottom:36px; margin-bottom:36px; }
    .hero-grid,.two-col { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:18px; }
    .fact { background:var(--card); border:1px solid var(--line); border-radius:14px; padding:16px 18px; } .fact b { display:block; font-size:.75rem; color:var(--muted); text-transform:uppercase; letter-spacing:.08em; }
    section.block { margin:46px 0; }
    .verdict { background:var(--ink); color:#fff; border-radius:22px; padding:28px; } .verdict .eyebrow { color:#8ce1bf; } .verdict strong { color:#8ce1bf; }
    .callout { border-left:3px solid var(--warm); padding:8px 12px; background:#f8e8df; }
    .model-proof { border-left:3px solid var(--accent); padding:8px 12px; background:var(--accent-soft); } .model-proof span { color:#315d4e; }
    table { width:100%; border-collapse:collapse; background:var(--card); border:1px solid var(--line); } th,td { text-align:left; vertical-align:top; padding:12px 14px; border-bottom:1px solid var(--line); } th { color:var(--muted); font-size:.74rem; letter-spacing:.08em; text-transform:uppercase; } tr:last-child td { border-bottom:0; } .score { font-variant-numeric:tabular-nums; font-weight:800; white-space:nowrap; }
    .rank { display:grid; place-items:center; width:30px; height:30px; border-radius:50%; color:#fff; background:var(--ink); }
    .pill { display:inline-flex; padding:3px 9px; border-radius:999px; background:#ece8de; font-size:.78rem; text-transform:capitalize; } .pill.winner { color:#07543e; background:var(--accent-soft); font-weight:800; } .pill.failed,.pill.unknown { color:#8b3218; background:#f8e0d6; }
    .criteria { display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:12px; } .criterion { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:16px; } .criterion div { display:flex; gap:12px; justify-content:space-between; } .criterion span { color:var(--accent); font-weight:800; } .criterion p { color:var(--muted); margin:8px 0 0; }
    .answer-card { background:var(--card); border:1px solid var(--line); border-radius:20px; padding:24px; margin:18px 0; } .answer-card > header { display:flex; justify-content:space-between; gap:20px; align-items:start; } .answer-total { color:var(--accent); font-size:2.2rem; font-weight:850; line-height:1; } .answer-total small { color:var(--muted); font-size:.8rem; } .scores { margin:20px 0; }
    details { border-top:1px solid var(--line); padding:14px 0; } summary { cursor:pointer; font-weight:750; } pre { margin:14px 0 0; padding:18px; border-radius:10px; background:#eeebe2; color:var(--ink); font:inherit; white-space:pre-wrap; overflow-wrap:anywhere; }
    a { color:var(--accent); text-underline-offset:3px; } .unsafe-link { color:var(--muted); text-decoration:line-through; } footer { color:var(--muted); border-top:1px solid var(--line); padding-top:24px; margin-top:52px; font-size:.86rem; }
    @media (max-width:720px) { main { width:min(100% - 20px,1120px); padding-top:32px; } .hero-grid,.two-col { grid-template-columns:1fr; } .answer-card { padding:18px; } table { display:block; overflow-x:auto; } th,td { min-width:120px; } }
    @media print { body { background:#fff; } main { width:100%; padding:20px; } details { break-inside:avoid; } details[open] summary { display:none; } a { color:inherit; } }
  </style>
</head>
<body>
<main>
  <header class="hero">
    <p class="eyebrow">Agent Research Eval · ${escapeHtml(date)}</p>
    <h1>${escapeHtml(report.title)}</h1>
    <p class="lead">${escapeHtml(report.question)}</p>
    <div class="hero-grid">
      <div class="fact"><b>Run status</b>${escapeHtml(report.status)}</div>
      <div class="fact"><b>Verdict</b>${escapeHtml(report.verdict.status)} · ${escapeHtml(winnerText)}</div>
      <div class="fact"><b>Local judge</b>${escapeHtml(report.judge.runtime)} · ${escapeHtml(report.judge.model)} (${escapeHtml(report.judge.frontier_status)})</div>
      <div class="fact"><b>Prompt SHA-256</b><code>${escapeHtml(promptHash)}</code></div>
    </div>
  </header>

  <section class="block verdict">
    <p class="eyebrow">Final adjudication</p>
    <h2>${escapeHtml(report.verdict.status)} · <strong>${escapeHtml(winnerText)}</strong></h2>
    <p>${escapeHtml(report.verdict.summary)}</p>
    <h3>Adversarial challenge</h3>
    <p>${escapeHtml(report.verdict.challenge)}</p>
    ${report.verdict.synthesis ? `<h3>Judge synthesis</h3><p>${escapeHtml(report.verdict.synthesis)}</p>` : ""}
  </section>

  <section class="block">
    <p class="eyebrow">Scorecard</p>
    <h2>Final ranking</h2>
    <table><thead><tr><th>Rank</th><th>Candidate</th><th>Total</th><th>Result</th></tr></thead><tbody>${rankingRows}${unscoredRows}</tbody></table>
  </section>

  <section class="block">
    <p class="eyebrow">Precommitted rubric</p>
    <h2>Evaluation criteria</h2>
    <div class="criteria">${criterionCards}</div>
  </section>

  <section class="block">
    <p class="eyebrow">Collection evidence</p>
    <h2>Browser routes</h2>
    <p>${escapeHtml(report.method)}</p>
    <table><thead><tr><th>Product</th><th>Selected model</th><th>Adapter</th><th>State</th><th>Note</th></tr></thead><tbody>${routeRows}</tbody></table>
  </section>

  <section class="block">
    <p class="eyebrow">Answer review</p>
    <h2>Candidate details</h2>
    ${answerSections}
  </section>

  <section class="block">
    <p class="eyebrow">Caveats</p>
    <h2>Limitations</h2>
    ${renderList(report.limitations)}
  </section>

  <footer>Generated locally at ${escapeHtml(generatedAt)}. Candidate answers are archived as evidence, not endorsed as fact.</footer>
</main>
</body>
</html>`;
}

export function renderBestAnswerHtml(report) {
  validateReport(report);
  assert(isObject(report.best_answer), "best_answer is required to render the best-answer report");
  const date = report.date || localDate();
  const bestAnswer = report.best_answer;
  const generatedAt = textOr(report.generated_at, new Date().toISOString());
  const answerById = new Map(report.answers.map((answer) => [answer.id, answer]));
  const sourceLabels = bestAnswer.source_candidate_ids.map((id) => {
    const answer = answerById.get(id);
    return `${id} · ${answer.product} · ${answer.model}`;
  });
  const citations = Array.isArray(bestAnswer.citations) && bestAnswer.citations.length
    ? `<ol>${bestAnswer.citations.map((citation) => `<li>${renderLink(citation.url, citation.label)}</li>`).join("")}</ol>`
    : '<p class="muted">No citations recorded for the synthesis.</p>';
  const answerText = bestAnswer.status === "unavailable"
    ? '<p class="unavailable">No defensible synthesized answer was available for this run.</p>'
    : `<div class="answer-text">${escapeHtml(bestAnswer.answer)}</div>`;

  return `<!doctype html>
<html lang="${escapeHtml(textOr(report.locale, "en"))}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="referrer" content="no-referrer">
  <meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
  <title>${escapeHtml(bestAnswer.title)} · ${escapeHtml(report.title)}</title>
  <style>
    :root { color-scheme:light; --ink:#17211d; --muted:#65716c; --paper:#f2f0e9; --card:#fffef9; --line:#d6d3c8; --accent:#0a6c50; --soft:#dceee6; --warn:#9a4124; }
    * { box-sizing:border-box; }
    body { margin:0; background:var(--paper); color:var(--ink); font:17px/1.75 ui-sans-serif,system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif; }
    main { width:min(920px,calc(100% - 32px)); margin:0 auto; padding:60px 0 84px; }
    h1,h2,p { margin-top:0; } h1 { max-width:820px; margin-bottom:24px; font-size:clamp(2.4rem,7vw,5.2rem); line-height:.98; letter-spacing:-.05em; } h2 { margin-bottom:14px; font-size:1.45rem; }
    .eyebrow { margin-bottom:10px; color:var(--accent); font-size:.76rem; font-weight:850; letter-spacing:.14em; text-transform:uppercase; }
    .lead { max-width:800px; font-size:1.08rem; color:#34413b; white-space:pre-wrap; }
    .facts { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:14px; margin-top:30px; }
    .fact,.panel,.answer { border:1px solid var(--line); border-radius:16px; background:var(--card); }
    .fact { padding:15px 17px; } .fact b { display:block; color:var(--muted); font-size:.72rem; letter-spacing:.09em; text-transform:uppercase; }
    .answer { margin:42px 0 22px; padding:30px; border-top:5px solid var(--accent); box-shadow:0 16px 40px rgb(23 33 29 / 7%); }
    .answer-text { white-space:pre-wrap; overflow-wrap:anywhere; }
    .unavailable { color:var(--warn); font-weight:750; }
    .panel { margin:18px 0; padding:24px; } .panel p:last-child { margin-bottom:0; }
    .method { padding:14px 16px; border-left:3px solid var(--accent); background:var(--soft); white-space:pre-wrap; }
    ul,ol { padding-left:1.35rem; } li + li { margin-top:7px; } .muted { color:var(--muted); }
    a { color:var(--accent); text-underline-offset:3px; overflow-wrap:anywhere; } .unsafe-link { color:var(--muted); text-decoration:line-through; }
    footer { margin-top:50px; padding-top:22px; border-top:1px solid var(--line); color:var(--muted); font-size:.84rem; }
    @media (max-width:640px) { main { width:calc(100% - 20px); padding-top:32px; } .facts { grid-template-columns:1fr; } .answer,.panel { padding:20px; } }
    @media print { body { background:#fff; } main { width:100%; padding:20px; } .answer { box-shadow:none; } }
  </style>
</head>
<body>
<main>
  <header>
    <p class="eyebrow">Best supported answer · ${escapeHtml(date)}</p>
    <h1>${escapeHtml(bestAnswer.title)}</h1>
    <p class="lead">${escapeHtml(report.question)}</p>
    <div class="facts">
      <div class="fact"><b>Synthesis status</b>${escapeHtml(bestAnswer.status)}</div>
      <div class="fact"><b>Local synthesizer</b>${escapeHtml(report.judge.runtime)} · ${escapeHtml(report.judge.model)} (${escapeHtml(report.judge.frontier_status)})</div>
    </div>
  </header>

  <article class="answer">
    <p class="eyebrow">Consolidated response</p>
    ${answerText}
  </article>

  <section class="panel">
    <p class="eyebrow">Synthesis method</p>
    <p class="method">${escapeHtml(bestAnswer.method)}</p>
    <h2>Candidate inputs</h2>
    ${renderList(sourceLabels, "No candidate inputs recorded.")}
  </section>

  <section class="panel">
    <p class="eyebrow">Evidence</p>
    <h2>Citations used</h2>
    ${citations}
  </section>

  <section class="panel">
    <p class="eyebrow">Caveats</p>
    <h2>Unresolved uncertainties</h2>
    ${renderList(bestAnswer.uncertainties, "None recorded.")}
    <h2>Limitations</h2>
    ${renderList(bestAnswer.limitations, "None recorded.")}
  </section>

  <footer>Generated locally at ${escapeHtml(generatedAt)}. This is the local frontier judge's evidence-grounded synthesis, not a verbatim candidate answer.</footer>
</main>
</body>
</html>`;
}

function chooseArchive(outputRoot, date, title) {
  const base = `${date}_${safeTitle(title)}`;
  for (let index = 1; index < 1000; index += 1) {
    const stem = index === 1 ? base : `${base}-${String(index).padStart(2, "0")}`;
    const directory = join(outputRoot, stem);
    if (!existsSync(directory)) return { directory, stem };
  }
  throw new Error(`could not find an unused archive name for ${base}`);
}

export function writeArchive(report, outputRoot) {
  validateReport(report);
  const root = resolve(outputRoot);
  if (!existsSync(root)) mkdirSync(root, { recursive: true });
  const date = report.date || localDate();
  const { directory, stem } = chooseArchive(root, date, report.title);
  const normalized = { ...report, date };
  const scorecardHtml = renderHtml(normalized);
  const bestAnswerHtml = report.best_answer ? renderBestAnswerHtml(normalized) : null;
  mkdirSync(directory, { recursive: false });
  const scorecardPath = join(directory, `${stem}.html`);
  const bestAnswerPath = bestAnswerHtml ? join(directory, `${stem}-best-answer.html`) : null;
  writeFileSync(scorecardPath, scorecardHtml, { encoding: "utf8", flag: "wx" });
  if (bestAnswerPath) writeFileSync(bestAnswerPath, bestAnswerHtml, { encoding: "utf8", flag: "wx" });
  return { directory, scorecardPath, bestAnswerPath };
}

export function writeReport(report, outputRoot) {
  return writeArchive(report, outputRoot).scorecardPath;
}

function parseArgs(argv) {
  const options = {};
  for (let index = 0; index < argv.length; index += 1) {
    const token = argv[index];
    if (token === "--input" || token === "--output-root") {
      const value = argv[index + 1];
      assert(value && !value.startsWith("--"), `${token} requires a value`);
      options[token.slice(2)] = value;
      index += 1;
    } else if (token === "--help" || token === "-h") {
      options.help = true;
    } else {
      throw new Error(`unknown argument: ${token}`);
    }
  }
  return options;
}

function usage() {
  return [
    "Usage: node render-report.mjs --input REPORT.json [--output-root OUTPUT_DIR]",
    "",
    "Creates a dated scorecard and, for schema 1.1, a sibling best-answer HTML without overwriting prior runs.",
  ].join("\n");
}

function main() {
  try {
    const args = parseArgs(process.argv.slice(2));
    if (args.help) {
      process.stdout.write(`${usage()}\n`);
      return;
    }
    assert(args.input, "--input is required");
    const inputPath = resolve(args.input);
    const report = JSON.parse(readFileSync(inputPath, "utf8"));
    const outputRoot = args["output-root"] ? resolve(args["output-root"]) : resolve(process.cwd(), "output");
    if (!existsSync(outputRoot)) mkdirSync(outputRoot, { recursive: true });
    const archive = writeArchive(report, outputRoot);
    process.stdout.write(`${archive.scorecardPath}\n`);
    if (archive.bestAnswerPath) process.stdout.write(`${archive.bestAnswerPath}\n`);
  } catch (error) {
    process.stderr.write(`agent-research-eval: ${error.message}\n`);
    process.exitCode = 1;
  }
}

const currentFile = fileURLToPath(import.meta.url);
if (process.argv[1] && resolve(process.argv[1]) === currentFile) main();
