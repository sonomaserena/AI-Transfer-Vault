# Decision register

M0 deliverable 5. Consequential decisions for the knowledge-infrastructure program, newest last. Each records what was decided, why, what it affects and its status. Routine, reversible choices are not recorded. A decision is changed by adding a new entry that supersedes it, never by editing the old one.

Status values: **adopted** (in force), **proposed** (in force for planning, open to the owner's objection at review), **owner decision** (waiting on the owner, with a recommendation and a default), **superseded**.

---

## D-001 Program documents live in `catalog/program/`

**Adopted, M0.** The program's specification, registers, schema, benchmarks and tools sit in one folder under `catalog/`. `check_index.py` treats everything outside `catalog/`, `.github/` and the three root guides as acquired source, so a new top-level folder would show up as a source change. Keeping the folder inside `catalog/` also keeps the repository root as it is. Affects: every later milestone's documentation.

## D-002 Nine milestones, with evaluation at every gate

**Adopted, M0.** The action plan's phases 1–7 and 9 become M1–M8; the baseline and the start of phase 8 are M0. Evaluation is not a milestone of its own because the plan asks for it throughout. See [ROADMAP.md](ROADMAP.md).

## D-003 The canonical schema comes first; M1 catalogs in it directly

**Adopted, M0.** The plan defines the canonical record in Phase 4, after cataloging in Phase 1. Doing it in that order means writing nine records twice. Schema v1.0.0 is published in M0 and M1 uses it for the nine uncatalogued resources, projecting them into the legacy registry so existing readers are unaffected. Affects: M1, M4.

## D-004 One JSON file per resource under `catalog/resources/`

**Adopted, M0, for use from M1.** Alternatives considered: extending `registry.json` (one 157 KB file that every reader loads whole and every contributor edits at once) or Markdown with front matter (harder to validate). Per-resource JSON keeps a record near two kilobytes, makes diffs readable, avoids edit collisions between contributors, and validates with a standard schema. `registry.json` stays, first as the curated home of skills and legacy collections, later as a generated projection. Affects: M1, M2, M4, M6.

## D-005 Permanent slug IDs, with legacy IDs kept as aliases

**Adopted, M0.** Existing IDs (`collection:<id>`, `skill:<collection>:<path>`) embed paths or short codes and break when paths move. New records get a permanent slug; every earlier ID that pointed at the resource goes in `legacy_ids`, so routes, relationships and saved prompts that cite old IDs still resolve. Affects: M1, M4, M5.

## D-006 Catalog at the level of the acquisition unit

**Adopted, M0.** One record per acquired repository, archive or curated set, never per file, test fixture or generated artifact, as the action plan asks. KTX-Software-CTS gets its own record (`type: test-suite`) linked to KTX-Software with `part_of`, because it was acquired separately and is a distinct thing to look for. The nine phonesthetic snapshots stay inside the existing phonesthetic collection, whose shard already has per-repository rights records; M4 decides whether they become separate records. Affects: M1 coverage arithmetic.

## D-007 Leave the stray fixture extraction in place and exclude it by record

**Proposed, M0.** `extracted/reverse-engineering/…/gtfs--86437ea791c4/` is the ZIP workflow's extraction of an upstream test fixture ([F-04](BASELINE.md#findings)). It is not a resource. M0 does not delete it because deletion is irreversible in effect for anyone holding the old path, and nothing is harmed by its presence. M1 records it with `status: excluded` and a reason, which satisfies the plan's rule that every exclusion is explained. Whether to delete it later is in D-013.

## D-008 Benchmark design: path-based gold, frozen versions, two arms

**Adopted, M0.** Gold answers are repository paths rather than catalog IDs, so the benchmark survives catalog restructuring. A query set is frozen before its first run, and a change means a new version. A deterministic lexical arm gives a repeatable floor and regression alarm; an agent arm, pinned to a catalog revision, measures what an AI actually achieves. Evidence that the freeze preceded the run: the query set was committed (`36418ccb`) before the scorer existed. See [EVALUATION.md](EVALUATION.md).

## D-009 R-precision reported beside precision@5

**Adopted, M0.** The plan's target of 80% precision in the top five cannot be reached by a query with one correct answer, whose ceiling is 20%. R-precision, which asks how many of the right answers appear in the first *n* results where *n* is the number of right answers, measures the same intent without the ceiling. The metric was added after the first scoring run and is documented as such; no query or label changed. Final targets are set at the M1 gate.

## D-010 No embeddings or retrieval services until a benchmark shows a need

**Adopted, M0, from the action plan.** Lexical search over well-written records plus curated intent routes is the default. Any proposal for vector stores, embedding models or hosted search must show, on the current frozen benchmark, a gap that better records and synonyms did not close, and needs owner approval if it costs money or adds infrastructure.

## D-011 Freshness means no uncatalogued unit at the head of `main`

**Adopted, M0.** The plan's "within one validated merge cycle" assumes pull requests, but acquisitions land as direct commits from workflows and uploads. Freshness is therefore defined by state, not by cycle: at any commit on `main`, the validator finds no acquisition unit without a record or exclusion. Because workflow commits do not trigger other push workflows, M2 must run the check inside the acquisition workflows as well as in CI. Affects: M1, M2.

## D-012 Keep the catalog's existing relationship types alongside the plan's

**Adopted, M0.** The four existing types (`feeds`, `complements`, `transfer`, `overlaps`) stay valid so no edge is rewritten. The plan's ten types are adopted, and `part_of` is added for split resources. Equivalences are documented in [SCHEMA.md](SCHEMA.md#relationship-types); M5 decides whether to normalize old edges with aliases.

## D-013 Decisions reserved for the owner

**Owner decision.** Each comes with a recommendation and the default that applies if the owner says nothing.

| Question | Recommendation | Default meanwhile |
|---|---|---|
| Change the ZIP extractor to skip archives inside recorded snapshots (finding F-04) | Approve in M2; it modifies existing automation | Extractor unchanged |
| Delete the stray fixture extraction | Keep it; an exclusion record is enough | Kept |
| Add a validation workflow and branch protection on `main` | Approve in M2, with the check required for pull requests and run inside acquisition workflows | Validation available as a local command only |
| Set a repository size budget for future acquisitions | Agree a budget (for example 2 GB total) before the next KTX-scale acquisition | No budget; size reported at each gate |
| Run the agent benchmark in other model families | The owner runs the protocol in ChatGPT and one more family at the M1 and M7 gates | Only environments the program can reach are tested, and reports say so |
| Keep project-name tags in the public catalog (finding F-13) | The owner judges; names alone are probably fine | Unchanged |

## D-014 M0 adds a freshness notice to START.md but catalogs nothing

**Adopted, M0.** An agent following START.md today has no way to learn that nine acquisitions are missing from the catalog. M0 adds one routing row for maintainers and one sentence warning of the known gap, pointing to the coverage report. That is disclosure of measured state, not cataloging; no record or derived file changes.
