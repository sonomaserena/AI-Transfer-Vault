# Implementation progress register

M0 deliverable 6. One line per deliverable or work item, with its evidence. Update it at every gate and whenever an item changes state. Status values: **done**, **in progress**, **not started**, **blocked** (with the blocker), **waiting on owner**.

## Gate measurements

| Gate | Commit | Units covered | Uncovered | Broken paths | Dangling refs | Recall@10 (route C) | R-precision (C) | Fresh recall (C) | Onboarding bytes | Agent-arm runs |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| M0 baseline | `a4fe0af6` | 23 of 32 | 9 + 1 derived | 0 | 0 | 0.44 | 0.32 | 0.00 | 3,876 | 0 |

## M0 Foundation and operational readiness: done, awaiting review

| # | Deliverable | Status | Evidence |
|---|---|---|---|
| 1 | Master architecture and implementation specification | done | [SPECIFICATION.md](SPECIFICATION.md) |
| 2 | Verified repository baseline and catalog coverage report | done | [BASELINE.md](BASELINE.md), [audit JSON](baseline/audit-a4fe0af6.json), [baseline_audit.py](tools/baseline_audit.py) |
| 3 | Canonical metadata schema and source-of-truth contracts | done | [SCHEMA.md](SCHEMA.md), [resource.schema.json](schema/resource.schema.json) |
| 4 | Milestone roadmap and dependency map | done | [ROADMAP.md](ROADMAP.md) |
| 5 | Decision register | done | [DECISIONS.md](DECISIONS.md), D-001 to D-014 |
| 6 | Implementation progress register | done | this file |
| 7 | Baseline retrieval benchmarks and evaluation methodology | done for the lexical arm; agent arm specified, not yet run | [EVALUATION.md](EVALUATION.md), [queries.json](benchmarks/queries.json), [run_baseline.py](benchmarks/run_baseline.py), [baseline JSON](baseline/benchmark-ACP-RB-1-a4fe0af6.json) |
| 8 | Milestone-specific implementation and operational acceptance criteria | done | [ACCEPTANCE.md](ACCEPTANCE.md) |

**How M0 was done.** One Claude Code session, working on branch `claude/great-wozniak-u7i8nx` from `main` at `a4fe0af6`. It read the action plan, the onboarding layer, every catalog index, the workflows and extraction script, the provenance records and the nine uncatalogued READMEs; it wrote and ran the two tools; it made one read-only GitHub API call per tree check and per branch-protection and workflow-run query. It launched no agents and created no scheduled automation. It changed no catalog record, derived view, workflow or upstream file. The schema tests used the `jsonschema` package available in the session; the repository does not depend on it.

**Verification performed.** Audit and benchmark each run twice with byte-identical output. Schema checked as valid draft 2020-12 and exercised with two valid and eight invalid records. Every gold and evidence path in the query set checked to resolve at `a4fe0af6`. The benchmark scorer checked against a synthetic perfect answer sheet (recall 1.0, precision@5 0.34) and an empty one (all zeros). Shallow-clone behaviour of `check_index.py` reproduced. Not verified: any agent-arm run, any claim marked *documented by GitHub* or *documented by Anthropic* in the baseline.

## Backlog by milestone

| Milestone | Status | First action |
|---|---|---|
| M1 Coverage restoration | not started; ready once M0 is reviewed | Write the read-only validator (AC-1.1), then the nine records starting with the smallest units (awesome-playcanvas, editor-mcp-server, meshoptimizer) |
| M2 Maintenance automation | not started | Needs M1; workflow changes wait on owner approval (D-013) |
| M3 Capability vocabulary | not started | Can begin beside M2 once M1 records exist |
| M4 Knowledge records | not started | Needs M2 and M3 |
| M5 Relationship graph | not started | Needs M4 |
| M6 Retrieval | not started | Needs M3 and M4 |
| M7 Agent interoperability | not started | Needs M6; cross-model runs wait on the owner |
| M8 Continuous development | not started | Needs M5 to M7; schedules wait on the owner |

## Open items carried forward

| Item | Owner | Status |
|---|---|---|
| Owner review of the M0 package | owner | waiting on owner |
| Owner decisions listed in D-013 | owner | waiting on owner |
| First agent-arm run at `a4fe0af6` in any environment | owner or an authorized session that did not write the labels | not started |
| Private holdout query set | owner | not started; optional but recommended |
