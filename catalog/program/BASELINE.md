# Verified repository baseline and catalog coverage report

M0 deliverable 2. Measured at commit `a4fe0af652258558596dece77593f7d1940475d2` (the head of `main` on December 14, 2026) by [baseline_audit.py](tools/baseline_audit.py). The full machine-readable result is [audit-a4fe0af6.json](baseline/audit-a4fe0af6.json). Rerunning the script at the same commit reproduces it byte for byte.

Every number below is **verified** (measured from Git objects or a recorded command) unless it is marked otherwise. Evidence labels follow the vocabulary in [SPECIFICATION.md](SPECIFICATION.md#evidence-vocabulary).

## Where the action plan's baseline stands now

The action plan audited commit `8494c252`. Five commits have landed since. One acquired nine phonesthetic source trees, one catalogued them with five external references, one was an automatic ZIP extraction, and one added the qualification discovery route. The plan's specific findings still hold.

| Plan finding at `8494c252` | Status at `a4fe0af6` |
|---|---|
| Nine acquisitions missing from the catalog | **Confirmed.** All nine are still uncatalogued: Material Maker, glTF-Validator, meshoptimizer, PlayCanvas Editor MCP Server, Dexie.js, Yuka, Awesome PlayCanvas, KTX-Software and KTX-Software-CTS. |
| 152 skills with only the generic `specialist` label | **Confirmed.** 152 of 294 skill records carry `specialist` and nothing else. |
| 21 skill candidates needing better descriptions | **Confirmed.** 21 records of kind `candidate` have description basis `path only` and the placeholder text "See source; individual capability not reviewed." Another 36 path-only records are fixtures, examples or templates, where a thin description is acceptable. |
| Eight foundational components to preserve | **Confirmed present and unchanged in role.** M0 adds files beside them and one routing row to START.md. |
| Qualitative scores (onboarding 9, navigation 9, indexing 8, token efficiency 8, labeling 6, cross-resource 7, freshness 4, maintenance 3, overall 7) | **Not re-scored.** They are judgements, not measurements, and the plan says so. M0 replaces them with the measurements in this report and the retrieval benchmark. Where the evidence bears on a score it is noted in the findings below. |

## The repository

| Measure | Value |
|---|---:|
| Tracked files (blobs) | 47,827 |
| Uncompressed tracked bytes | 909,359,919 |
| Files outside `catalog/`, `.github/` and the three root guides | 47,779 |
| Catalog files | 40 |
| Repository size reported by GitHub | 457,288 KB |
| Branches on the remote | `main`, `claude/great-wozniak-u7i8nx`, `qep/qualification-discovery` (all three at `a4fe0af6` when M0 began) |

Three acquisitions account for more than half of the bytes: KTX-Software (323.5 MB, 2,011 files), KTX-Software-CTS (220.3 MB, 28,470 files) and Material Maker (128.2 MB, 2,948 files). No tracked file exceeds 40 MB.

## Coverage by acquisition unit

The catalog describes resources, not files, so coverage is counted by *acquisition unit*: a root ZIP, a top-level directory under `extracted/`, or one upstream repository snapshot under `reverse-engineering/upstream/` or `extracted/phonesthetic/`. This matches how material actually enters the repository. A unit is covered when a registry collection's path equals it, contains it, or sits inside it.

| Kind | Units | Covered | Not covered |
|---|---:|---:|---:|
| Source snapshot | 32 | 23 | 9 |
| Original archive (covered through its extraction) | 6 | 6 | 0 |
| Provenance or index record (supporting file, not a resource) | 4 | n/a | n/a |
| Derived extraction of an upstream test fixture | 1 | 0 | 1 |

### The ten uncovered units

Each identification below is *upstream-documented*: it comes from the unit's own README, read at this commit. None of this is a catalog record yet; cataloging is M1.

| Unit | Files | What its README says it is | License per provenance record |
|---|---:|---|---|
| `extracted/material-maker` | 2,948 | Godot-based tool for procedural textures and painting 3D models with a node graph | MIT; bundled parts may differ |
| `extracted/glTF-Validator` | 924 | Validates glTF 2.0 and GLB assets and writes a JSON report | Apache-2.0 |
| `extracted/meshoptimizer` | 118 | C/C++ mesh optimization library plus the `gltfpack` command-line tool | MIT |
| `extracted/editor-mcp-server` | 53 | MCP server that lets AI agents automate the PlayCanvas Editor | MIT |
| `extracted/Dexie.js` | 817 | Wrapper library for IndexedDB, the browser's built-in database | Apache-2.0 |
| `extracted/yuka` | 366 | JavaScript game-AI library: steering, navigation, perception, fuzzy logic, state- and goal-driven agents | MIT |
| `extracted/awesome-playcanvas` | 9 | Curated list of PlayCanvas tools, tutorials, demos and games | CC0-1.0 |
| `extracted/KTX-Software` | 2,011 | Khronos library and tools for the KTX GPU texture container | Mixed, mostly Apache-2.0; one restricted decoder file omitted at acquisition; 112 files are Git LFS pointers, not the assets themselves |
| `extracted/KTX-Software-CTS` | 28,470 | Conformance test suite for the KTX command-line tools | Apache-2.0 |
| `extracted/reverse-engineering/…/gtfs--86437ea791c4` | 7 | Not a resource. The ZIP workflow extracted a transit-data test fixture that ships inside the magnus919 snapshot (see finding F-04) | Inherits the snapshot's MIT |

Provenance for the first nine is recorded in [GAME-DEV-SOURCES.PROVENANCE.tsv](../../extracted/GAME-DEV-SOURCES.PROVENANCE.tsv) and [material-maker.PROVENANCE.md](../../extracted/material-maker.PROVENANCE.md). All nine record an exact upstream commit and tree hash.

## Catalog integrity

| Check | Result |
|---|---|
| Collection records | 17 (15 with local snapshots, 2 index-only) |
| Skill records | 294 |
| `SKILL.md` files in the tree | 294, every one indexed, none duplicated |
| Indexed paths that do not resolve | 0 |
| Collection and topic shards consistent with the registry | 17 and 8 shards, 0 discrepancies |
| Relationship edges | 22, between 24 nodes; 0 dangling; every one marked "proposed relationship; not integration-tested" |
| Intent routes | 10, with 0 invalid references |
| Collections no route can reach | 2, both index-only (`specialized`, `wpank`) |

Description quality, by the basis each skill record declares:

| Basis | Records |
|---|---:|
| upstream README excerpt | 212 |
| path only | 57 (21 candidates, 36 fixtures, examples or templates) |
| methodology summary | 15 |
| skill excerpt | 8 |
| SKILL.md front matter | 2 |

## Findings

Each finding is **verified** unless labelled. Severity reflects the effect on the plan's mission, not on the code.

**F-01 · High · The catalog is blind to nine acquisitions, and nothing warns a reader.** The nine game-development units hold 35,716 files and none has a record. START.md, the manifest and DISCOVERY.md say nothing about them; only a sentence in MAINTENANCE.md mentions pending game-development review. The benchmark shows the cost: queries whose answers sit in those units score 0.07 recall at ten results, against 0.96 for queries answerable from catalogued material. M0 adds a one-line notice to START.md pointing here; it does not catalog anything.

**F-02 · High · The freshness check cannot find a new repository unless it contains a `SKILL.md`.** [check_index.py](../check_index.py) reports new `SKILL.md` files precisely, but every other new file lands in one undifferentiated list. At this commit it prints 35,725 paths, about 3.8 MB of output. That is enough to exhaust an agent's context, and it names no resource. None of the nine missing acquisitions contains a `SKILL.md`, so the precise half of the check reports nothing missing.

**F-03 · High · GitHub's recursive tree API now truncates this repository.** A read-only call for the tree at `a4fe0af6` returned 44,806 entries with `truncated: true`. At the audited commit `3ba0ae19` it returned all 10,940. Any agent that inventories the repository through a GitHub connector rather than a clone now sees an incomplete tree without necessarily knowing it. INVENTORY.md and QUALIFICATION.md both still assume an untruncated tree. The catalog has to carry the inventory itself, unit by unit, because the platform no longer will.

**F-04 · Medium · The ZIP extractor treats archives inside acquired source snapshots as transfers.** [extract_zips.py](../../.github/scripts/extract_zips.py) extracts every tracked ZIP outside `extracted/` and `.github/`. `reverse-engineering/upstream/magnus919/agent-skills/raleigh/tests/fixtures/gtfs.zip` is an upstream test fixture, but the run triggered by commit `29637f72` extracted it into `extracted/reverse-engineering/…` as commit `68842e86`. The derivative is small and harmless, and M0 leaves it in place. The pattern will repeat for any future snapshot acquired outside `extracted/` that ships a ZIP.

**F-05 · Medium · No validation runs anywhere automatically.** The repository has four workflows, all with `contents: write`: three one-shot acquisition workflows and the ZIP extractor. None validates the catalog. `main` has no branch protection (the API answers "Branch not protected"). Commits pushed by workflows with the default token do not trigger other push workflows, so a future validation workflow triggered by push would not see what the extractor and acquisition workflows commit. *Platform behavior documented by GitHub; not re-tested in this session.*

**F-06 · Medium · Derived indexes have no generator.** The manifest says shards are derived from the registry, and they are consistent today, but no script in the repository produces them. Every acquisition so far has updated the registry, seventeen collection shards, eight topic shards, the manifest and five Markdown views by hand. Consistency currently depends on care, not on construction.

**F-07 · Medium · The legacy record shape cannot carry what the plan needs.** Collection records have no license, upstream commit, verification level or review date as fields; license and provenance live in free text under `availability`. Skill records have no explicit `id` (it is derived from collection and path), store tags as one comma-joined string where collections use a list, and embed the path in the identity, so a path move changes the ID. Three different baseline commits are in play (`a46fcd54` in the registry, `3ba0ae19` in the manifest, `d1f58852` for the phonesthetic supplement).

**F-08 · Medium · Acquired sources carry their own agent instructions.** Eighteen upstream files are named the way agent hosts look for instructions: thirteen `AGENTS.md`, three `CLAUDE.md`, one `GEMINI.md` and one `llms.txt`. Claude Code documents that it loads a nested `CLAUDE.md` when it reads files in that subtree, so an agent browsing `extracted/phonesthetic/bootphon/phonemizer/` may receive that project's instructions as context. The root guide already says upstream instructions are untrusted data, which is the right mitigation; the risk is that the warning and the injected text arrive in the same context. *Platform behavior documented by Anthropic; not reproduced in this session.*

**F-09 · Low · The freshness tools fail on a shallow clone.** `check_index.py` needs the audited commit in local history. In a depth-1 clone it stops with "Cannot compare source snapshots". Several cloud agent environments start from shallow clones. The M0 audit script reports freshness as unavailable instead of failing.

**F-10 · Low · Coverage by path is ambiguous for index-only records.** The `specialized` and `wpank` collections both point at the whole `reverse-engineering/` directory, so by path they "cover" six unrelated snapshots. They describe external references with no local source. The `learn` collection's upstream repository is itself named `SKILL.md`, so `reverse-engineering/upstream/garyblankenship/SKILL.md/` is a directory, which can mislead tools that glob for skill files.

**F-11 · Low · Small staleness in human views.** INVENTORY.md links its audited commit and tree to the repository's former name (two links); GitHub redirects them today. `AGENTS.md` and `CLAUDE.md` are byte-identical copies, which is intentional but means any edit must be made twice.

**F-12 · Observation · The onboarding path is lean.** AGENTS.md plus START.md is 3,876 bytes, inside the plan's roughly 5 KB target. Reading the manifest as well brings it to 13,581 bytes, and the manifest grows with every collection. A full registry lookup costs 157,344 bytes.

**F-13 · Observation for the owner · Public tags name private projects.** Some registry tags name the owner's own projects. The root guide asks that confidential project context stay out of this public repository. Project names alone may be fine; M0 records the question rather than deciding it.

## How the evidence bears on the plan's scores

The plan's low marks for freshness (4) and automated maintenance (3) are, if anything, generous given F-01, F-02, F-05 and F-06. Onboarding (9) holds for agents with a full clone but weakens for connector-based agents (F-03). Machine-readable indexing (8) holds for integrity (zero broken paths, zero dangling references) and is weaker on schema (F-07). Token-efficient retrieval (8) holds for onboarding (F-12) but not for the maintenance check (F-02). Semantic labeling (6) matches the 152 specialist-only and 57 path-only records.

## Reproduce

```text
python3 catalog/program/tools/baseline_audit.py --rev a4fe0af6 --out audit.json
python3 catalog/program/benchmarks/run_baseline.py --rev a4fe0af6 --out bench.json
gh api "repos/sonomaserena/a-common-place/git/trees/<commit>?recursive=1" --jq '{truncated, n: (.tree|length)}'
```

Both scripts read Git objects and catalog JSON only. They execute nothing from the collection and need no network or dependencies beyond Python 3. The third command is the only one that contacts GitHub.
