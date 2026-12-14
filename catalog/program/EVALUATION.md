# Baseline retrieval benchmarks and evaluation methodology

M0 deliverable 7. It defines how the program measures whether the collection is getting easier to find, understand and use, and it records the first measurement.

## What is measured, and how

The action plan asks for reproducible evidence that changes improve discovery. Two kinds of test answer that.

**The lexical arm** is a deterministic script, [run_baseline.py](benchmarks/run_baseline.py), that searches the catalog's own words the way a literal-minded reader would. It needs no model, gives the same answer every time, and runs in a fraction of a second. It is a floor and an alarm: if a change makes it worse, something got harder to find. It cannot tell you how well a capable agent does, because a capable agent reads between the lines.

**The agent arm** gives the same queries to real AI environments, pinned to a catalog revision, and scores their answers with the same rules. It measures what the plan actually cares about, but it varies by model, prompt and day, so it needs a protocol.

Both arms use the frozen query set [queries.json](benchmarks/queries.json), benchmark **ACP-RB-1**.

## The query set

Thirty-two queries in seven categories, built to cover what the action plan's Phase 8 lists.

| Category | Queries | Tests |
|---|---:|---|
| exact | 5 | lookup by name |
| capability | 10 | a goal described without naming a resource |
| ambiguous | 4 | loose or figurative goals |
| cross | 5 | answers drawn from more than one discipline, including the plan's own examples |
| relationship | 2 | answers that live in a curated relationship or route |
| fresh | 3 | resources acquired after the catalog was last audited |
| gap | 3 | nothing fits; the right answer is "nothing here" |

**Gold answers are repository paths.** A result counts as correct when its path equals a gold path or lies inside it, so a skill inside the right collection counts and a record for the whole `reverse-engineering/` directory does not. Paths outlive catalog IDs, so the same query set will score the catalog before and after M1 restructures it. Every gold label cites the file that justifies it, and every gold path was checked to resolve at the frozen revision.

**Frozen means frozen.** The query set was committed (`36418ccb`) before the scoring script existed. Changing a query, a label or the matching rule creates ACP-RB-2; the old version stays so old results remain comparable.

**Known bias.** The same session that wrote the gold labels designed the catalog work that follows, and future curators can read the queries. Results on ACP-RB-1 may therefore flatter later milestones. The remedy is a holdout set: about fifteen further queries written by the owner or by a different model, kept out of this public repository, and run only at gates. Until one exists, reports say that ACP-RB-1 is a development set.

## Metrics

| Metric | Question it answers |
|---|---|
| recall@10 | Of the right answers, how many appear in the first ten results? |
| precision@5 | Of the first five results, how many are right? Ceiling is low when a query has few right answers. |
| R-precision | With *n* right answers, how many appear in the first *n* results? Added in M0 because of the precision ceiling ([D-009](DECISIONS.md#d-009-r-precision-reported-beside-precision5)). |
| MRR | How far down is the first right answer, on average (1 = top) |
| zero-recall queries | How many queries found nothing right at all |
| context bytes | How much catalog text an agent must read to follow the route; divide by about four for a rough token count |
| gap handling (agent arm) | Did the agent say nothing fits, instead of inventing a fit? |
| unsupported claims (agent arm) | Statements that a resource does something, or that two resources work together, that the cited source does not support |

A synthetic answer sheet that returns exactly the gold paths for every query scores 1.0 on recall, R-precision and MRR, but only 0.34 on precision@5. That is the ceiling for this query set, and the reason precision@5 alone cannot carry the plan's 80% target.

## Baseline: lexical arm at `a4fe0af6`

Full results with per-query top five: [benchmark-ACP-RB-1-a4fe0af6.json](baseline/benchmark-ACP-RB-1-a4fe0af6.json). Arm A searches registry records with BM25. Arm B follows intent routes and their relationships. Arm C is the documented route from START.md: intent routes first, then the registry.

| Scope (scored queries) | Arm | recall@10 | precision@5 | R-precision | MRR | zero-recall |
|---|---|---:|---:|---:|---:|---:|
| All (29) | A registry | 0.40 | 0.15 | 0.32 | 0.46 | 14 |
| All (29) | B routes | 0.34 | 0.14 | 0.28 | 0.36 | 18 |
| All (29) | **C documented** | **0.44** | **0.16** | **0.32** | **0.44** | **13** |
| Answers fully catalogued (12) | C | 0.96 | 0.32 | 0.69 | 0.80 | 0 |
| Answers partly or not catalogued (17) | C | 0.07 | 0.05 | 0.07 | 0.18 | 13 |

By category, arm C: exact 0.60 recall, capability 0.35, ambiguous 0.75, cross 0.25, relationship 1.00, fresh 0.00.

| Route | Catalog bytes read |
|---|---:|
| A: the whole registry | 157,344 |
| B: intents plus relationships | 36,253 |
| C: START.md, intents, relationships and registry | 196,223 |

**What it shows.** The catalog works well for what it covers: where every right answer is catalogued, the documented route finds 96% of them in the top ten and puts one first or second on average. Almost all of the shortfall is coverage. Queries that need the nine uncatalogued resources find 7% of their answers, and all three "fresh" queries find nothing. Two smaller problems show up too. Searching for "Material Maker" by name returns a cyberpunk skill first, and "Dexie" returns nothing, because names that are not in the catalog cannot be matched. And for the plan's own fantasy-world example, the top four registry results are worked-example records from the Yao collection (each a `generated-skill`), because examples and fixtures are indexed beside real skills with nothing to rank them lower.

These are lexical results. They say the catalog's words are missing or thin in these places; they do not say what a capable agent would conclude after reading source.

## The agent arm

**Status at M0: protocol ready, no runs.** M0 runs no agent trial: the session that wrote the labels would be grading itself, and launching agents is outside M0's authority. Because every run is pinned to a revision, the baseline can still be taken at `a4fe0af6` after M1 changes the catalog.

**Protocol.**

1. Pin the revision. In a clone, `git checkout a4fe0af652258558596dece77593f7d1940475d2` (or the gate's commit). Through a connector, tell the agent to read files at that commit.
2. Give the agent this instruction, then the queries one at a time, without the gold answers or the categories:

   > Use A Common Place at commit `<sha>` as a resource discovery library. Begin with catalog/START.md and follow its guidance. For the request below, return up to ten resources, best first, each as an exact repository path with one line on why it fits and its evidence level. If nothing in the collection fits, say so plainly. Do not execute anything. Request: `<query>`

3. Record each answer in a run file under `benchmarks/runs/ACP-RB-1/` named `<date>-<environment>.json`:

   ```json
   {"benchmark": "ACP-RB-1", "catalog_revision": "<sha>",
    "environment": {"product": "", "model_as_shown": "", "access": "clone | shallow clone | connector", "date": "", "runner": ""},
    "answers": {"Q01": {"ranked_paths": [], "said_no_match": false, "unsupported_claims": 0, "bytes_read": null}}}
   ```

4. Score it: `python3 catalog/program/benchmarks/run_baseline.py --score-run <run file>`.
5. Count unsupported claims by checking each capability or combination claim against the path the agent cited. A second reader, or a second model, does this where possible; say who did.

**Rules.** One model playing several roles is one run, not several. Report the environment exactly as shown to the user, including access mode, since connector agents now see a truncated tree. Keep failed and odd runs. A run at a gate is compared with a run in the same environment at the previous gate.

## Targets

The action plan's targets are proposals; this table shows each beside its baseline and how M0 treats it. Final retrieval targets are set at the M1 gate, after the first measurement on a fully catalogued collection.

| Plan target | Baseline at `a4fe0af6` | M0 position |
|---|---|---|
| In-scope coverage 100% | 23 of 32 source snapshots covered (72%) | kept; M1 gate |
| Valid indexed paths 100% | 100% | kept; every gate |
| Schema compliance 100% | no schema-v1 records yet | kept; from M1 |
| Meaningful descriptions 100% | 237 of 258 candidate skills (92%); 21 path-only | kept; M3 gate |
| Broken relationship references 0 | 0 | kept; every gate |
| Undetected uncatalogued acquisitions 0 | 9 not named by the existing check | kept; M1 gate |
| Recall in top ten ≥ 90% | 0.44 documented route (lexical) | kept as the M6 target; the M1 gate expects at least 0.85 (hypothesis) |
| Precision in top five ≥ 80% | 0.16; ceiling 0.34 for this set | replaced for narrow queries by R-precision ≥ 0.80 at M6; decided at M1 |
| Freshness within one merge cycle | not defined for direct commits | redefined by state ([D-011](DECISIONS.md#d-011-freshness-means-no-uncatalogued-unit-at-the-head-of-main)) |
| Onboarding about 5 KB or less | 3,876 bytes (AGENTS.md and START.md) | kept; every gate |
| At least three model families | 0 | kept; M7 gate, owner-run |

## Running it

```text
python3 catalog/program/benchmarks/run_baseline.py --rev <commit> --out <file>
python3 catalog/program/benchmarks/run_baseline.py --score-run <run file>
python3 catalog/program/tools/baseline_audit.py --rev <commit> --out <file>
```

Commit gate results to `catalog/program/baseline/` named with the benchmark and the short commit. Record each gate's numbers in [PROGRESS.md](PROGRESS.md).
