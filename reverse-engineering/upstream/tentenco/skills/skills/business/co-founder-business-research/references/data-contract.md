# Working data contract

Adapt names to an existing application. These are responsibilities, not a required database or framework. The starter uses JSON because it is easy to inspect, validate, and embed in a portable report.

## Separate research, decisions, and state

| Register | Responsibility |
|---|---|
| `project.json` | Scope, language, currency, market, confirmed budget, authorizations |
| `sources.json` | URLs, identities, observation dates, source type, evidence paths |
| `claims.json` | Claims linked to sources, evidence level, limitations, implications |
| `offers.json` | Proposed offers, specifications, test prices, fulfillment, evidence gaps |
| `suppliers.json` | Optional physical-goods identities, selected variants, quotes, samples |
| `assets.json` | Local files, source URLs, rights status, concept/reference/verified classification |
| `financial.json` | Planning scenarios and cost inputs with provenance |
| `experiments.json` | Questions, cohorts, budgets, windows, criteria, observed results |
| `tasks.json` | Dependencies, owner, acceptance, execution status, evidence |
| `decisions.json` | Dated user choices and agent proposals; superseded assumptions |
| `state.json` | User notes, task overrides, saved financial inputs, revision |
| `metrics.json` | Real reconciled observations; empty until connected or supplied |

Stable IDs let a photo, supplier, claim, decision, and task point to the same evidence without duplicating its text. Do not reuse an ID for a different entity. Keep historical observation dates when refreshing current values.

## Minimal records

The following records are illustrative formats, not collected evidence. Null means unknown, not zero.

```json
{
  "id": "SRC-001",
  "url": "https://example.com/product",
  "publisher": "Example supplier",
  "source_type": "seller_listing",
  "observed_at": null,
  "product_id": null,
  "variant": null,
  "evidence_path": null
}
```

```json
{
  "id": "CLM-001",
  "statement": "Selected variant price still needs observation",
  "source_ids": ["SRC-001"],
  "evidence_level": "unknown",
  "value": null,
  "currency": null,
  "unit": "per selected pack",
  "scope": {"sku": null, "quantity": null, "destination": null, "period": null},
  "limitations": ["Starting price is not a confirmed landed quote"],
  "next_check": "Select the comparable variant and destination"
}
```

For a budget, retain `confirmed_total`, `proposed_allocations`, `authorizations`, and actual spend as separate concepts. A proposed allocation must add to the stated budget, or explain the unallocated balance. An authorization should identify the originating user instruction and limits; do not infer one from a successful login.

## Decision updates

Store `id`, `date`, `subject`, `value`, `status`, `origin`, `reason`, `supersedes`, and any affected records. Useful statuses are `confirmed`, `proposed`, `superseded`, and `open`.

When a founder answers an earlier question, record it against that question even if the conversation has moved on. Update the model and visible copy; do not ask the same question again. Keep assumptions that remain uncertain, such as price, tax, conversion, shipping, or the destination of a future overseas launch.

The total budget can be confirmed while a specific purchase is not. Reflect both facts clearly. Do not leave a completed market decision in a permanent "pending" state merely because an unrelated payment decision remains open; separate the tasks if necessary while preserving their real acceptance conditions.

## Tasks and evidence

Each task needs at least:

```json
{
  "id": "TASK-001",
  "title": "Compare equivalent delivery quotes",
  "kind": "external",
  "owner": "Research partner",
  "depends_on": [],
  "status": "todo",
  "acceptance": "Comparable scope, currency, validity and destination from real replies",
  "artifacts": [],
  "evidence": [],
  "next_action": "Prepare recipient-specific requests for missing fields"
}
```

Use `local` for deliverables that can be verified in the workspace, and `external` for actual contact, transaction, fulfillment, interview, or observed operating result. An external research observation can be accepted when the source was actually inspected; a local report cannot stand in for a supplier reply or a customer interview.

Check dependencies for missing IDs and cycles. A done task with unmet dependencies needs explanation or correction; do not silently hide it. A complete RFQ draft and a sent RFQ are separate tasks. Record `completed_at` and `reported_by` when accepting completion.

## State preservation

Keep user state independent of generated data. A rebuild must not erase notes, filters that should persist, selected scenarios, task evidence, or real metrics. For a local server, use validation and revision-aware writes. For browser storage, provide export/import and disclose that it is local to the browser.

Before applying a data migration, capture the current state and compare after the change. Test canceling an import as well as confirming it when the import feature exists. Never put test orders or fake revenue into the real metrics file; use isolated fixtures.

The initializer creates empty registers, not a validated business. After initiation, edit the canonical records and build from them; do not rerun bootstrap scripts as an update mechanism.
