# Report data contract

Pass one UTF-8 JSON object to `scripts/render-report.mjs`. The renderer validates the fields below, recomputes scores, escapes candidate and synthesis text, and writes separate standalone scorecard and best-answer HTML reports in one archive folder.

## Minimal complete example

```json
{
  "schema_version": "1.1",
  "title": "AI Research Answer Eval",
  "date": "2026-08-21",
  "locale": "zh-TW",
  "status": "complete",
  "question": "The exact frozen question sent to every candidate.",
  "prompt_sha256": "64 lowercase hexadecimal characters",
  "method": "Same prompt and settings; sequential collection; blind local judging.",
  "judge": {
    "runtime": "Codex",
    "model": "exposed model label or current-model",
    "frontier_status": "verified",
    "blind": true,
    "challenge_completed": true
  },
  "criteria": [
    {
      "id": "correctness",
      "label": "Correctness and evidence",
      "weight": 60,
      "description": "Factual accuracy and support."
    },
    {
      "id": "usefulness",
      "label": "Usefulness",
      "weight": 40,
      "description": "Completeness and decision value."
    }
  ],
  "answers": [
    {
      "id": "A",
      "provider": "Provider name revealed after judging",
      "product": "Product name",
      "model": "Displayed model label or not_exposed",
      "model_selection": {
        "requested": "best_available",
        "selected_label": "Displayed model label or not_exposed",
        "selection_basis": "Why this was the highest-capability eligible option",
        "reasoning_mode": "Exact visible setting, default, or not_exposed",
        "verified": true
      },
      "status": "collected",
      "adapter": "ego-browser",
      "fallback_reason": "",
      "captured_at": "2026-08-21T10:00:00+08:00",
      "conversation_url": "https://example.com/safe-conversation-url",
      "answer": "Exact captured assistant answer.",
      "citations": [
        { "label": "Primary source", "url": "https://example.com/source" }
      ],
      "scores": [
        { "criterion_id": "correctness", "score": 4.5, "rationale": "Accurate with one minor gap." },
        { "criterion_id": "usefulness", "score": 4, "rationale": "Direct and actionable." }
      ],
      "strengths": ["Specific strength"],
      "weaknesses": ["Specific weakness"]
    }
  ],
  "verdict": {
    "status": "winner",
    "winner_ids": ["A"],
    "summary": "Why the final result survived challenge.",
    "challenge": "Strongest counterargument and its effect on scoring.",
    "synthesis": "Optional local-judge summary of the adjudication; this is not the best-answer deliverable."
  },
  "best_answer": {
    "status": "complete",
    "title": "Best supported answer",
    "answer": "A fresh answer to the user's original question, synthesized after adjudication.",
    "method": "Combined supported strengths across candidates and resolved conflicts against independently verified evidence.",
    "source_candidate_ids": ["A"],
    "citations": [
      { "label": "Evidence actually used", "url": "https://example.com/source" }
    ],
    "uncertainties": ["A material fact that remains uncertain."],
    "limitations": ["A boundary of the synthesis process."]
  },
  "limitations": ["Any uncontrolled setting, missing model label, or evidence gap."],
  "routes": [
    { "product": "Product name", "adapter": "ego-browser", "state": "COLLECTED", "note": "" }
  ]
}
```

For schema version 1.1 the renderer writes:

```text
output/YYYY-MM-DD_Title/YYYY-MM-DD_Title.html
output/YYYY-MM-DD_Title/YYYY-MM-DD_Title-best-answer.html
```

Version 1.0 remains readable for historical scorecard-only archives. New runs must use 1.1.

## Validation rules

- `schema_version` is `1.1` for new two-report runs. Historical `1.0` inputs remain valid and produce only the scorecard.
- `date` is `YYYY-MM-DD`; omit it to use the host's local date.
- `status` is `complete` or `partial`.
- `prompt_sha256` must be a SHA-256 hex digest when present.
- criterion IDs are unique, each weight is positive, and weights total exactly 100.
- answer IDs are unique. `status` is `collected`, `refused`, `failed`, `skipped`, or `unknown`.
- every answer records a `model_selection` object. A collected answer with unverified selection is allowed only when the report discloses the limitation; never relabel it as verified.
- every `collected` answer has exactly one score for every criterion; scores are numbers from 0 through 5.
- uncollected answers do not need scores and are shown without a total.
- `verdict.status` is `winner`, `tie`, or `inconclusive`; every `winner_ids` value names a collected answer.
- Version 1.1 requires `best_answer`. Its `status` is `complete`, `partial`, or `unavailable`.
- `best_answer.title` and `best_answer.method` are always required. `answer` is required for `complete` and `partial`; `unavailable` may omit it.
- `best_answer.source_candidate_ids` contains unique IDs of collected candidates that informed the synthesis. It must be non-empty for `complete` and `partial`.
- `best_answer.citations` contains only sources actually used by the synthesized answer. `uncertainties` and `limitations` are string arrays.
- The synthesized answer must be fresh local-judge work, not a verbatim copy of a collected candidate. The agent enforces this semantic rule before rendering.
- URLs are optional. The renderer links only `http:` and `https:` values and renders other schemes as plain text.
- all prose fields are plain text. Do not insert HTML for formatting; it will be escaped.

Unknown extra fields are ignored so evidence collectors may keep richer local data without changing the renderer.
