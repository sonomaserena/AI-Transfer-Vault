# Delivery, verification, and continuation

## Verify the claims that matter

Scale checks to the actual change. A text correction does not require rerunning every interaction, while new HTML rendering deserves a security and layout check. Do not write tests that simply repeat the implementation's expected wording.

| Area | Meaningful check |
|---|---|
| Evidence | Trace a material claim to its source; confirm selected variant, currency, destination and date |
| Calculations | Independently hand-calculate one representative case and a relevant boundary |
| Budget update | Confirm all views use the new total and allocations add correctly |
| Tasks | Validate dependencies; inspect evidence for tasks reported done |
| Photos | Actual images decode; filters and lightbox preserve the right source |
| Documents | Table, link, nested list and code render; unsafe markup does not execute or trigger app actions |
| Mobile | Read the actual page at a narrow viewport; no whole-page overflow; wide table scroll is local |
| State | Rebuild/reload preserves the founder's notes, scenarios and task updates |
| Portability | Open the delivered file independently; verify promised offline behavior and original downloads |
| Scope | Drafts, assumptions, missing integrations and absent actual metrics remain honestly labeled |

Inspect a real browser rendering, not only a DOM snapshot or a build exit code, for visible layout changes. Use a screenshot only when it helps visual inspection; avoid repeatedly collecting the same proof. After checks pass, broaden testing only if a new failure or unresolved concern warrants it.

## A bounded implementation loop

If the user wants ongoing execution, use a loop that performs work:

`read current state → choose a ready task → inspect evidence → execute authorized work → verify → update status → save handoff`

Do not call a script that merely rebuilds files an autonomous business operator. State who executes the work, what the runner can actually do, how it stops, and which actions require external evidence. Do not launch indefinite background calls or spending without a specified authorization and bound.

When one task needs a login, quote, physical sample, or user decision, continue other useful authorized tasks. Do not manufacture completion to remove a dependency. Maintain the active objective and FIFO queue across long sessions or context resets.

## Handoff

Use [the handoff template](../assets/handoff.md) as a starting point. Include:

- Current objective, completed scope, and queue.
- User-confirmed decisions and still-provisional choices.
- Canonical data and generated deliverable paths.
- Actual verification, dated observations, known gaps, and browser handoff state if relevant.
- Next concrete action and the evidence or input needed.
- What must survive continuation: user edits, authorization limits, supplier identity deduplication, and original-vs-concept image labels.

When sharing the skill or a reusable template publicly, extract the process. Exclude the original founder's private budget, account identity, cookies, unpublished negotiations, screenshots containing personal information, and unrelated project files unless explicitly authorized for that publication. A tutorial example can be synthetic if clearly labeled.

## Worked transformations from common failures

These are generalized patterns, not research results for a particular business.

**A social post shows a small product and mentions training later.** The research initially focuses only on cheaper suppliers. Revisit the source: capture first purchase, customer relationship, adjacent products, personal services, and learning offers. Add opportunity hypotheses for later stages without claiming the reference store sells the author's training product.

**The founder asks to see actual products.** Add a small, sourced gallery linked to seller identity and selected variants. Keep the generated brand prototype under a separate concept label. A gallery without provenance does not satisfy supplier research.

**A marketplace badge says "20,000+ sold."** Record a baseline, scope, and date. Do not divide by twelve to invent monthly sales. If the founder asks about momentum, schedule comparable revisits or seek aggregate period data; label the current limitation.

**The founder confirms a market and increases the budget.** Change the decision from provisional to confirmed, update the model and all visible copies, and show a proposed staged allocation. Keep order-size and profitability assumptions unchanged unless evidence supports changing them. Preserve transaction authorization boundaries.

**The document modal displays pipes and brackets.** Replace the heading-only text transform with a sanitized Markdown renderer. Test actual tables and links, code escaping, mobile scrolling, original downloads, and offline packaging. Retain the existing visual language.

**A first product sells; the founder wants overseas expansion.** Evaluate what the sales actually establish: buyer, channel, contribution, fulfillment and repeat window. Define the local gate and one next-market experiment. Do not copy the local shipping assumptions or call the business proven from a few payments.

## Lightweight forward checks for this skill

Before publishing a modified version, reason through these bounded scenarios without external mutations:

1. A physical-product post with unaudited revenue, duplicate factory listings, mixed-SKU sales, and no budget answer: produce a traceable research plan and working assumptions, not a purchase.
2. A SaaS idea with a confirmed buyer but unknown usage cost: adapt delivery and economics to usage/support; do not add supplier MOQ or package photography sections.
3. An existing Dashboard with notes and a newly confirmed budget: update canonical decisions and displays without reinitializing state.
4. A requested public skill distilled from private business work: publish methods and generic resources without the private research bundle.

If delegation is explicitly authorized and useful, an independent evaluator can run one scenario in an isolated workspace. Otherwise use focused local validation; do not spawn agents just because the skill is being created.
