# Milestone acceptance criteria

M0 deliverable 8. Each milestone has **implementation criteria** (what must be built and true at the gate) and **operational criteria** (what must keep working afterwards, and how anyone can check). Every criterion names its evidence. A milestone closes only when all its criteria pass or a failure is recorded with the owner's acceptance. Every gate also re-runs the baseline audit and the lexical benchmark and records the numbers in [PROGRESS.md](PROGRESS.md).

Criteria that apply at every gate:

- **G-1** No file under an acquired snapshot, and no provenance record, is modified. Evidence: `git diff --stat <previous gate>..<gate>` limited to `extracted/`, `reverse-engineering/upstream/` and root ZIPs shows only additions from new acquisitions.
- **G-2** The eight foundational files still exist and still route an agent correctly. Evidence: each opens and its links resolve.
- **G-3** Indexed paths resolve 100%; relationship and route references dangle 0. Evidence: audit report.
- **G-4** AGENTS.md plus START.md stay at or under 5,120 bytes. Evidence: audit report.
- **G-5** The decision register, progress register and handoff are current. Evidence: they name the gate commit.

## M0 Foundation and operational readiness

| ID | Implementation criterion | Evidence | Result |
|---|---|---|---|
| AC-0.1 | A specification reconciles the action plan with the repository and covers architecture, invariants, lifecycle, identity, evidence, retrieval, access modes, dependencies, weaknesses, sequencing and assumptions | [SPECIFICATION.md](SPECIFICATION.md) | pass |
| AC-0.2 | The baseline is measured at a named commit by a read-only tool, reruns identically, confirms or corrects each of the plan's findings, and lists every uncovered unit with what it is | [BASELINE.md](BASELINE.md), [audit JSON](baseline/audit-a4fe0af6.json); rerun compared with `cmp` | pass |
| AC-0.3 | A canonical schema is valid JSON Schema, accepts a correct record, rejects placeholder and incomplete ones, maps legacy evidence labels, and every catalog artifact has a named owner and write rule | [SCHEMA.md](SCHEMA.md), [resource.schema.json](schema/resource.schema.json); eight negative and two positive cases run in session | pass |
| AC-0.4 | The roadmap covers every phase of the action plan, with dependencies, critical path and owner gates | [ROADMAP.md](ROADMAP.md) | pass |
| AC-0.5 | Consequential M0 decisions are recorded with rationale and status; owner-reserved decisions carry a recommendation and a default | [DECISIONS.md](DECISIONS.md) | pass |
| AC-0.6 | The progress register shows every deliverable's status with evidence and the next action | [PROGRESS.md](PROGRESS.md) | pass |
| AC-0.7 | The benchmark was frozen before its first run, the lexical baseline is recorded and reproducible, and the agent protocol is specified | commit `36418ccb` precedes the scorer; [EVALUATION.md](EVALUATION.md); baseline JSON | pass |
| AC-0.8 | Every milestone M0 to M8 has implementation and operational criteria | this file | pass |
| AC-0.9 | Nothing outside `catalog/program/` changes except two additions to START.md; no catalog record, derived view, workflow or upstream file changes | `git diff --stat a4fe0af6..<M0 commit>` | pass |
| AC-0.10 | A new session in any environment can resume from [README.md](README.md) without this conversation | README names state, commands and next action | pass |
| AC-0.11 | No agents launched, no scheduled automation created, no M1 work started | session record in PROGRESS.md | pass |

| ID | Operational criterion | How to check |
|---|---|---|
| OC-0.1 | Both tools run on Python 3's standard library alone and execute nothing from the collection | read the imports; each run takes under a second on this repository |
| OC-0.2 | Both tools degrade rather than fail in a shallow clone | the audit reports `freshness.available: false` |
| OC-0.3 | Rerunning either tool at the same commit gives identical bytes | `cmp` two runs |

## M1 Coverage restoration

| ID | Implementation criterion | Evidence |
|---|---|---|
| AC-1.1 | A validator checks schema compliance, path resolution, ID uniqueness, legacy-ID aliasing, route and relationship references, and unit-level coverage, and prints a summary of under 4 KB however large the drift | validator source and its output on the gate commit |
| AC-1.2 | Every source-snapshot unit is covered by a collection record or a schema-v1 resource record, or is excluded by a record with a reason. Target: 100% | validator coverage report |
| AC-1.3 | The nine named acquisitions each have a schema-v1 record whose summary, license, source commit and tree come from their README, license file and provenance record, at verification level `upstream-documented` or higher | records and their `verification.basis` paths |
| AC-1.4 | The stray fixture extraction has an exclusion record | record with `status: excluded` |
| AC-1.5 | The new resources appear in the registry's collection list, the manifest, the collection shards and the Markdown views, and each is reachable from at least one intent route | validator; audit `collections_unreachable_from_routes` lists only index-only records |
| AC-1.6 | START.md tells connector-based agents that the recursive tree is truncated and the catalog is the inventory; the M0 freshness notice is removed once the gap is closed | START.md diff |
| AC-1.7 | The lexical benchmark is re-run. Hypothesis to test, not a pass condition: documented-route recall@10 rises from 0.44 to at least 0.85 and "fresh" queries from 0.00 to at least 0.67 | gate benchmark JSON |
| AC-1.8 | Final retrieval targets for M6 are set from measured results and recorded as a decision | DECISIONS.md |

| ID | Operational criterion | How to check |
|---|---|---|
| OC-1.1 | The validator exits non-zero on any uncovered unit, broken path or dangling reference, and zero on a clean tree | run it on the gate commit, then on a scratch copy with one record deleted |
| OC-1.2 | It runs in a shallow clone and through a plain checkout with no network | run in a depth-1 clone |
| OC-1.3 | A newly acquired repository without any `SKILL.md` is reported by name | scratch test with an added directory |

## M2 Maintenance automation

| ID | Implementation criterion | Evidence |
|---|---|---|
| AC-2.1 | A generator writes every file the contracts mark as generated, from records and curated inputs, and touches nothing else | generator source; diff after a run |
| AC-2.2 | Running the generator twice without input changes produces no diff | two runs, empty `git diff` |
| AC-2.3 | Curated files survive generation byte for byte | hash curated files before and after |
| AC-2.4 | A review queue holds tool-drafted records at level `unreviewed`, outside the published catalog | queue folder and validator rule |
| AC-2.5 | Maintenance commands and procedure are documented in MAINTENANCE.md | MAINTENANCE.md |
| AC-2.6 | With owner approval: CI validates pull requests and pushes to `main`; acquisition workflows run the validator before committing; the ZIP extractor skips archives inside recorded snapshots | workflow files; one passing and one deliberately failing CI run |

| ID | Operational criterion | How to check |
|---|---|---|
| OC-2.1 | An acquisition that lands without a record turns CI red within the same workflow run | test acquisition on a branch |
| OC-2.2 | A validation failure names the unit and the missing field in one line each | read the failing log |
| OC-2.3 | If owner approval for CI is not given, the gate records "validator available, not enforced" rather than passing AC-2.6 | PROGRESS.md |

## M3 Capability vocabulary

| ID | Implementation criterion | Evidence |
|---|---|---|
| AC-3.1 | A vocabulary file lists capabilities and domains, each with a definition and synonyms, and rules for adding terms without duplicates | vocabulary file; duplicate check |
| AC-3.2 | The 21 path-only candidate skills have descriptions written from reading their `SKILL.md`, at level `source-reviewed` | registry diff; basis paths |
| AC-3.3 | No candidate skill relies on `specialist` alone; each has at least one specific capability term | validator rule |
| AC-3.4 | Synonym queries resolve: each benchmark capability query, rephrased with a synonym from the vocabulary, retrieves the same gold | benchmark variant run |

| ID | Operational criterion | How to check |
|---|---|---|
| OC-3.1 | The validator rejects capability terms not in the vocabulary, with a pointer to the add-a-term rule | add an unknown term in a scratch record |

## M4 Knowledge records

| ID | Implementation criterion | Evidence |
|---|---|---|
| AC-4.1 | All 17 legacy collections have schema-v1 records with their old IDs in `legacy_ids` | validator |
| AC-4.2 | Skills are represented through a documented record extension without losing any of the 294 skill records or their IDs | count and ID comparison before and after |
| AC-4.3 | Registry collections are generated from records; every existing reader of `registry.json` still finds the fields it used | field comparison against the M0 registry |
| AC-4.4 | Every record names the commit it was reviewed at | validator |
| AC-4.5 | An agent can decide relevance from a record alone for the benchmark queries, measured as agent-arm recall with records only versus records plus source | agent-arm runs |

| ID | Operational criterion | How to check |
|---|---|---|
| OC-4.1 | Records whose source changed since their reviewed commit are reported as stale | change a file in a scratch copy |

## M5 Relationship graph

| ID | Implementation criterion | Evidence |
|---|---|---|
| AC-5.1 | Every relationship has a type from the shared list, evidence paths, a status (proposed, tested) and a confidence | validator |
| AC-5.2 | Every endpoint resolves to a record or a legacy ID alias | validator |
| AC-5.3 | Tested edges cite a recorded test; all others say proposed | validator rule |
| AC-5.4 | At least five documented multi-resource workflows exist, each built from relationships | RELATIONSHIPS.md or OPPORTUNITIES.md |
| AC-5.5 | Cross-category benchmark queries improve against the M4 gate | benchmark comparison |

| ID | Operational criterion | How to check |
|---|---|---|
| OC-5.1 | When a record is superseded or excluded, its relationships are flagged for review | scratch test |

## M6 Retrieval

| ID | Implementation criterion | Evidence |
|---|---|---|
| AC-6.1 | A standard-library search tool returns ranked records with source paths and a one-line reason for each, from a natural-language query | tool and sample output |
| AC-6.2 | It honours a context budget in bytes and never loads the whole repository | test with a small budget |
| AC-6.3 | It expands synonyms from the vocabulary and, optionally, one hop of relationships | tests |
| AC-6.4 | The targets set at M1 are met on ACP-RB-1 and on the holdout set if one exists | gate benchmark JSON |
| AC-6.5 | Any proposal for embeddings or a service shows a benchmark gap that better records did not close, and has owner approval if it costs money | decision record |

| ID | Operational criterion | How to check |
|---|---|---|
| OC-6.1 | Search over the full catalog finishes in under two seconds on a laptop-class machine | timed run |

## M7 Agent interoperability

| ID | Implementation criterion | Evidence |
|---|---|---|
| AC-7.1 | Onboarding stays under the G-4 budget and gives clone, shallow-clone and connector agents a working route | onboarding files; one run per access mode |
| AC-7.2 | Model-specific guides point to the canonical entry point and repeat no policy that could drift | diff of guides |
| AC-7.3 | A contribution procedure lets an agent propose records safely: drafts only, validator passes, human or authorized review | procedure document; one exercised contribution |
| AC-7.4 | The agent arm has been run in at least three model families at the same revision, with results recorded as they were | run files |
| AC-7.5 | Citation conventions are defined and the agent-arm runs follow them | sample answers |

| ID | Operational criterion | How to check |
|---|---|---|
| OC-7.1 | Unsupported-claim counts from agent runs are recorded and do not rise between gates | run files |

## M8 Continuous knowledge development

| ID | Implementation criterion | Evidence |
|---|---|---|
| AC-8.1 | A capability gap register exists and gap queries feed it | register |
| AC-8.2 | Underused and redundant resources are reported from usage evidence, not guesses | report and its inputs |
| AC-8.3 | The LEARN mode, if adopted, writes only reviewable proposals with evidence | procedure and an exercised example |
| AC-8.4 | Any periodic audit or schedule exists only with a recorded owner approval | decision record |

| ID | Operational criterion | How to check |
|---|---|---|
| OC-8.1 | A validated discovery reaches the catalog through the same validator and review as any other change | trace one discovery end to end |
