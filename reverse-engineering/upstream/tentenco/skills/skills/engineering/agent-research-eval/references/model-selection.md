# Best-available model selection

Use this protocol separately inside every candidate product immediately before submitting the frozen prompt. First resolve whether the product has a user-pinned model. Only an unpinned product uses "best available," meaning the highest-capability model currently selectable in the user's existing account for this task—not the newest name remembered by the agent and not automatically the most expensive tool mode.

## Selection order

1. If the user's latest explicit instruction names an exact model, require that visible selectable label even when its name contains `Flash`, `Fast`, `Lite`, or another lower-tier cue. If it is unavailable, stop that candidate and report the mismatch instead of substituting silently. A later correction replaces an earlier best-available instruction for that product.
2. Treat a `model=` value in a user-supplied URL as a pin when no accompanying instruction requests automatic or best-available selection. Explicit prose wins over a conflicting URL value. If neither clearly wins and the run has not started, resolve the ambiguity before Send; never infer the preference after seeing an answer.
3. Otherwise classify the frozen question by its dominant need: deep reasoning, coding, current research, multimodal understanding, long context, or another product-declared specialty.
4. Open the product's current model picker and inspect selectable choices. Prefer an explicit model that the UI describes as most capable, highest reasoning, Pro, Opus, or the top task-relevant tier.
5. For unpinned selection, prefer the strongest standard model over labels such as Mini, Nano, Haiku, Flash, Fast, Lite, Instant, or Economy. Use a lower tier only when it is the highest option actually selectable, and state that limitation.
6. Avoid `Auto` when a stronger explicit model can be selected and verified. If Auto is the only supported route, record `selected_label: Auto`, `verified: false`, and do not claim a specific underlying model.
7. After selection, re-read the composer/header and record the exact visible label. A picker option seen before clicking is not proof that it remained selected.

The product UI and account state are the authority for availability. Official current product documentation may clarify ambiguous labels, but never claim access based on documentation alone.

## Reasoning and tool modes

Model choice, reasoning effort, web search, deep research, agent mode, and connectors are separate settings.

- Select the strongest normal reasoning setting available when it is part of ordinary model inference and appropriate to the task.
- Do not enable Deep Research, Agent Mode, paid connectors, computer use, or another consequential/tool-using mode unless the user requested it or the run contract explicitly includes the same class of capability for all candidates.
- Keep web/search access aligned across candidates when possible. If one product cannot match the setting, record the uncontrolled difference in the report.
- A product-generated or navigation-only URL default such as `model=...flash` or `reasoningMode=none` is only initial state for an unpinned run. Preserve a user-pinned model value, while still treating reasoning effort and tool modes as separate settings.

## Evidence record

For each candidate, store:

```json
{
  "requested": "best_available or exact user-pinned label",
  "selected_label": "Exact visible UI label",
  "selection_basis": "Why this was the highest-capability eligible option",
  "reasoning_mode": "Exact visible setting, default, or not_exposed",
  "verified": true
}
```

Do not purchase an upgrade, exhaust scarce credits on a specialty mode, or change account settings merely to reach a disabled model. When the top advertised model is locked, select the best currently usable option and make the account limitation visible.

This protocol produces a best-of-each-product comparison, not a compute-matched scientific benchmark. State that distinction in the method and limitations.
