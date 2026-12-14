# Canonical metadata schema and source-of-truth contracts

M0 deliverable 3. The machine-readable schema is [resource.schema.json](schema/resource.schema.json), JSON Schema draft 2020-12, version 1.0.0. This page explains it and states who owns every catalog file.

Status: **adopted for new records from M1**. No record using it exists yet; writing records is M1's work.

## What a resource record is

One file, `catalog/resources/<id>.json`, describing one acquisition unit at the level a person would name it: Material Maker, not Material Maker's shader folder. It is the action plan's L1 knowledge record. It should let an agent decide whether a resource is relevant, what it needs, how far to trust the description, and where to start reading, all in about two kilobytes.

The schema follows the action plan's illustrative record and adds what the baseline showed was missing: exact source identity, license evidence, an honest verification level, legacy IDs, and an explicit exclusion state.

## Fields

| Field | Required | Meaning |
|---|---|---|
| `schema_version` | yes | Always `1.0.0` for this version |
| `id` | yes | Permanent slug, lowercase with hyphens, 3–64 characters |
| `legacy_ids` | yes | Earlier `collection:` and `skill:` IDs that pointed here; empty for new resources |
| `name` | yes | Human name |
| `type` | yes | software, library, tool, skill, skill-collection, dataset, reference, test-suite, methodology, curated-list, index-only |
| `status` | yes | active, index-only, superseded or excluded |
| `exclusion_reason` | when excluded | Why this unit is deliberately not a discovery target |
| `summary` | yes | 20–300 characters; enough for a first relevance call. The schema rejects paths, "See source…", "not reviewed", "TBD" and "TODO" |
| `capabilities` | yes | What it does, specifically. Free text in M1; terms from the M3 vocabulary afterwards |
| `domains` | yes | Disciplines it serves |
| `discover_when` | yes | Goals a person might state when this is the answer |
| `inputs`, `outputs`, `environments` | no | What goes in, what comes out, where it runs |
| `location.root` | yes | Snapshot path; null only when index-only |
| `location.entrypoint` | yes | First file to read; must resolve |
| `location.key_paths` | no | A few further paths, each with a reason |
| `source.*` | yes | Upstream URL, commit, tree, archive hash, how and when acquired, provenance file, modifications made at acquisition |
| `license.*` | yes | SPDX expression or null, the license file read, reuse notes |
| `verification.*` | yes | Level, paths actually read, commit reviewed at, reviewer, test evidence |
| `limitations`, `dependencies` | yes | Empty list means none known, not none |
| `related` | yes | Typed links to other records with evidence; may be empty |
| `extensions` | no | Namespaced type-specific fields |

Unknown facts stay visible: a license nobody has established is `"spdx": null`, not omitted and not guessed. The schema enforces the field's presence and allows the null.

## Verification levels

| Level | Means | Legacy `basis` values it replaces |
|---|---|---|
| `unreviewed` | Detected, nothing read | none yet |
| `path-only` | Described from its path or name | `path only` |
| `upstream-documented` | Description taken from the resource's own README, front matter or docs | `upstream README excerpt`, `SKILL.md front matter`, `skill excerpt` |
| `source-reviewed` | Someone read the relevant source and confirmed the description | `methodology summary` where the summary was written from reading the skill |
| `tested` | A recorded test supports a capability claim; `verification.tests` must name it | none yet |
| `owner-confirmed` | The owner has accepted the record | none yet |

A level describes the record, not the resource's quality. "Upstream-documented" means "the upstream says so", nothing more.

## Relationship types

Records and `relationships.json` share one type list. The action plan's ten types are adopted. The catalog's four existing types are kept so that no existing edge has to be rewritten, and one type is added for split resources.

| Type | Meaning | Note |
|---|---|---|
| complements | Different responsibilities that fit together | existing and plan |
| depends_on | Requires the target | plan |
| integrates_with | Documented working integration | plan; needs evidence beyond a README claim to be marked tested |
| alternative_to | Comparable function | plan; existing `overlaps` is the same idea |
| extends | Adds capabilities to the target | plan |
| enables | Makes a capability possible | plan |
| optimizes | Improves the target's performance or size | plan |
| shares_domain | Same discipline, no functional link | plan |
| potential_synergy | Untested opportunity | plan; existing `transfer` is a cross-domain case of it |
| incompatible_with | Documented conflict | plan |
| part_of | Component or companion of the target | added, e.g. KTX-Software-CTS to KTX-Software |
| feeds | Output of one is input to the other | existing; kept |
| transfer | Cross-domain adaptation hypothesis | existing; kept |
| overlaps | Similar responsibilities | existing; kept |

## Example

Illustrative only, for Material Maker. It validates against the schema (checked in the M0 session with the `jsonschema` package, which the repository does not depend on), but it is **not** a catalog record and is not stored as one. Its facts come from the unit's README and provenance file.

```json
{
 "schema_version": "1.0.0",
 "id": "material-maker",
 "legacy_ids": [],
 "name": "Material Maker",
 "type": "software",
 "status": "active",
 "summary": "Godot-based desktop tool that builds procedural textures and paints 3D models through a graph of connected nodes.",
 "capabilities": ["procedural texture generation", "node-based material authoring", "3D model painting"],
 "domains": ["game development", "3D art"],
 "discover_when": ["generate seamless textures", "create procedural materials"],
 "environments": ["desktop", "Godot Engine"],
 "location": {"root": "extracted/material-maker", "entrypoint": "extracted/material-maker/README.md"},
 "source": {
  "upstream": "https://github.com/RodZill4/material-maker",
  "commit": "8ab66fa760e241a125cfcacf54a204778d349f51",
  "tree": "bc7fd96ed56bfacbf1baa01e5d7df0cf02b5cfec",
  "archive_sha256": null,
  "acquired_via": ".github/workflows/acquire-material-maker.yml",
  "provenance_record": "extracted/material-maker.PROVENANCE.md",
  "modifications": []
 },
 "license": {"spdx": "MIT", "evidence": "extracted/material-maker/LICENSE.md", "reuse_notes": ["Bundled components may carry separate terms."]},
 "verification": {"level": "upstream-documented", "basis": ["extracted/material-maker/README.md", "extracted/material-maker.PROVENANCE.md"], "reviewed_commit": "a4fe0af652258558596dece77593f7d1940475d2", "reviewer": "Claude Code session"},
 "limitations": [],
 "dependencies": ["Godot Engine"],
 "related": []
}
```

The M0 session also confirmed that the schema rejects a placeholder summary, a bare path as summary, an exclusion without a reason, a `tested` level without test evidence, a missing license block, an active record without a root, a malformed ID and an unknown field, and that it accepts an explicitly unknown license.

## Source-of-truth contracts

Each file has one owner and one way of being written. "Curated" files are written by people or by agents acting with CURATE authority. "Generated" files are written only by the generator, from M2. "Immutable" files are never edited after acquisition.

| Artifact | Authority for | Owner | Written by | Until M2 | Validation |
|---|---|---|---|---|---|
| Git tree at a commit | What exists, paths, bytes | Git | acquisitions | same | n/a |
| Snapshots under `extracted/`, `reverse-engineering/upstream/`, root ZIPs | Content | immutable | acquisition workflows and uploads | same | tree or SHA-256 matches provenance |
| Provenance files (`*.PROVENANCE.*`, `ACQUISITION.tsv`, `MANIFEST.json`) | Origin, commit, tree, license claimed at acquisition | append-only | acquisition workflows; manual rows by curators | same | every active unit has one |
| `catalog/resources/<id>.json` (from M1) | Resource-level metadata | curated | curators | curated | schema; paths resolve; IDs unique; coverage |
| `catalog/registry.json` collections | Legacy collection view | generated from records (M2 on) | generator | curated, kept consistent by hand and checked by the M1 validator | projection matches records |
| `catalog/registry.json` skills | Skill-level records | curated until M4 migration | curators | curated | paths resolve; every `SKILL.md` indexed |
| `catalog/index/collections/*.json`, `topics/*.json` | Navigation shards | generated (M2 on) | generator | curated | match registry |
| `catalog/index/manifest.json` counts and shard list | Inventory summary | generated (M2 on) | generator | curated | counts match tree and registry |
| `catalog/index/manifest.json` audit fields | Which commit was reviewed | curated | curators | curated | commit exists |
| `catalog/index/intents.json` | Intent routing | curated | curators | curated | every reference resolves |
| `catalog/index/relationships.json` | Relationship graph | curated | curators | curated | endpoints resolve; status present |
| `SKILLS.md`, `INVENTORY.md` tables | Human views of records | generated (M2 on) | generator | curated | match records |
| `COLLECTIONS.md`, `DISCOVERY.md`, `RELATIONSHIPS.md`, `OPPORTUNITIES.md`, `PHONESTHETIC.md`, `QUALIFICATION.md` | Narrative views | curated | curators | curated | links resolve |
| `AGENTS.md`, `CLAUDE.md`, `START.md` | Onboarding | curated; owner approval for policy changes | curators | curated | size budget; the two root guides stay identical |
| `catalog/program/*` | Program governance and evidence | curated | the program steward | curated | this page's links resolve |
| `catalog/program/benchmarks/queries.json` | Benchmark definition | frozen per version | new version only | frozen | gold paths resolve at the frozen revision |
| `.github/workflows/*`, `.github/scripts/*` | Automation | owner | owner-approved changes only | same | workflow review |

**The rule that protects curated knowledge.** The generator reads curated files and records; it never writes them. If a generated file and a curated file disagree, the validator fails and a person decides. Tools may draft records for review but must mark them `unreviewed` and may not set any higher verification level.

**Legacy compatibility.** The `registry.json` shape does not change. New fields live only in resource records. When the generator projects a record into the registry, it fills the legacy fields (`capability` from `summary`, `availability` from license and status, `tags` from domains and capabilities, `first_step` from the entrypoint) so existing readers see the same shape as today.
