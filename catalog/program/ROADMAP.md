# Milestone roadmap and dependency map

M0 deliverable 4. It turns the action plan's nine phases into nine milestones, M0 to M8, ordered by what each needs from the one before. Phase 8 of the plan, evaluation, is not a milestone of its own: the benchmark runs at every gate. Acceptance criteria for each milestone are in [ACCEPTANCE.md](ACCEPTANCE.md); the reasons for the ordering are in [DECISIONS.md](DECISIONS.md) and in section 11 of the [specification](SPECIFICATION.md#11-sequencing-problems-in-the-action-plan-resolved).

## Milestones

| Milestone | Plan phase | Priority | What it delivers | Needs first | Owner gate |
|---|---|---|---|---|---|
| **M0** Foundation and readiness | Baseline, Phase 8 start | P0 | Specification, baseline, schema and contracts, roadmap, registers, benchmark, acceptance criteria | nothing | review of this package before M1 |
| **M1** Coverage restoration | Phase 1 | P0 | A read-only validator with unit-level coverage; schema v1 records for the nine uncatalogued resources and an exclusion record for the stray extraction; the registry, shards, manifest and Markdown views updated to match; a compact drift report in place of the 3.8 MB path dump; START.md guidance for connector agents | M0 | none beyond normal CURATE authority |
| **M2** Maintenance automation | Phase 2 | P0 | An idempotent generator for every derived file; a CI workflow that validates pull requests and pushes; validation called from acquisition workflows; the ZIP extractor told to skip archives inside recorded snapshots; a review queue for drafted records; maintenance commands documented | M1 | **yes**: any change to existing workflows, any new workflow, and branch protection |
| **M3** Capability vocabulary | Phase 3 | P1 | A controlled capability and domain vocabulary with synonyms; the 21 path-only candidates described from source; the 152 specialist-only skills given specific capabilities; rules for extending the vocabulary | M1 (M2 helpful) | none |
| **M4** Knowledge records | Phase 4 | P1 | The 17 legacy collections migrated to resource records with `legacy_ids`; skills carried as a record extension; freshness and review fields on everything; registry collections generated | M2, M3 | none |
| **M5** Relationship graph | Phase 5 | P1 | Relationship types normalized; endpoints validated against records; new edges for the game-development resources and multi-resource workflows; evidence and confidence on every edge; tested and proposed edges clearly separated | M4 | none |
| **M6** Retrieval | Phase 6 | P1 | A small standard-library search tool over records, intents and relationships with synonym expansion, ranking, source paths, relevance reasons and a context budget; embeddings considered only if the benchmark shows a need | M3, M4 (M5 for relationship expansion) | yes, before any paid service or new infrastructure |
| **M7** Agent interoperability | Phase 7 | P2 | Onboarding reviewed and kept under its size budget; connector, clone and shallow-clone guidance; citation conventions; a safe contribution procedure for agents; cross-model evaluation in at least three model families | M6 | **yes**: the owner runs or authorizes the other model families |
| **M8** Continuous knowledge development | Phase 9 | P3 | Capability gap register; underused-resource and redundancy reports; a reviewable process for the proposed LEARN mode; periodic audits | M5, M6, M7 | **yes**: any scheduled automation |

## Dependency map

```mermaid
flowchart LR
  M0[M0 Foundation] --> M1[M1 Coverage]
  M1 --> M2[M2 Automation]
  M1 --> M3[M3 Vocabulary]
  M2 --> M4[M4 Records]
  M3 --> M4
  M4 --> M5[M5 Graph]
  M3 --> M6[M6 Retrieval]
  M4 --> M6
  M5 -.optional.-> M6
  M6 --> M7[M7 Interoperability]
  M5 --> M8[M8 Continuous development]
  M6 --> M8
  M7 --> M8
  OA{{Owner approvals}} -.workflows and branch protection.-> M2
  OA -.model access.-> M7
  OA -.schedules.-> M8
  EV[[Benchmark at every gate]] -.-> M1 & M2 & M3 & M4 & M5 & M6 & M7 & M8
```

The same map as text, for readers that do not render diagrams: M0 enables M1. M1 enables M2 and M3, which can run side by side. M4 needs both M2 and M3. M5 needs M4. M6 needs M3 and M4, and uses M5 if it is ready. M7 needs M6. M8 needs M5, M6 and M7.

**Critical path:** M0 → M1 → M2 → M4 → M6 → M7. M3 runs beside M2 and joins at M4; M5 runs beside M6.

## Why this order

**M1 before everything else.** Connector-based agents can no longer see the full tree, so for them the catalog is the inventory. Until the nine resources are in it, they do not exist to those agents.

**Schema in M0, not M4.** Cataloging nine resources in the old shape and migrating them later is double work. M1 writes them once, in the new shape, and projects them into the old one.

**A validator in M1, not only in M2.** M1's acceptance criteria (every in-scope unit covered, no broken paths) cannot be shown without a check that counts by unit. The M1 validator is read-only and small. M2 wraps it in generation and CI.

**M2 before M4.** Migrating seventeen collections by hand into two formats would recreate the drift problem the generator is meant to end.

**M3 beside M2.** Vocabulary work is curation, not tooling. It does not wait on CI, and M4 needs its terms.

**Retrieval after records.** A search tool over the current registry would be tuned to placeholder descriptions. Better descriptions first, then search.

## Risks to the schedule

| Risk | Effect | Mitigation |
|---|---|---|
| Owner approval for workflow changes is slow or declined | M2 ships validation as a local command without CI enforcement | M2 acceptance distinguishes "validator available" from "validator enforced"; the second waits on the owner |
| Another large acquisition lands during M1 | The coverage target moves | The M1 validator reports new units immediately; M1 closes against the commit it started from, plus anything that arrived, listed |
| KTX-scale acquisitions continue | Repository size approaches GitHub's guidance | M2 adds a size line to the coverage report; a size budget is an owner decision ([D-013](DECISIONS.md#d-013-decisions-reserved-for-the-owner)) |
| Only one model family available to the program | Cross-model target unmet | Keep the agent protocol runnable by the owner in any chat; M7 records which families were actually tested |
| Retrieval targets set before data | Targets prove unreachable or trivial | Final targets are set at the M1 gate from measured results ([EVALUATION.md](EVALUATION.md#targets)) |
