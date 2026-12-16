# Index maintenance

Run the [library refresh](../library/README.md#maintenance) for the current compiler inventory and subject directory. The following steps maintain the separate Skill House compatibility routes.

The audited Git snapshot for the legacy discovery index is `3ba0ae19381bbfe74e620d398f70f587bec46189`. The canonical legacy records are in [registry.json](registry.json). The discovery views are derived or curated; they must not silently replace source evidence.

The manifest also records directory-specific reviews in `supplemental_audits`. The checker compares each listed directory to its own commit. Keep these directories disjoint. Historical blob and skill counts describe their original snapshots. The phonesthetic supplement leaves earlier game development and Material Maker changes pending review. The agent-engineering collection is registered here but its files are held in satellite repositories, so it has no supplemental audit and no skill records in the registry or topic shards: the compiler's A Common Place profile requires every registered skill path to exist in this repository. Its skill records live in the [member indexes](index/members/), with one additional skill kind, `variant`, for translated or harness-adapter copies of a canonical skill named in `variant_of`; count and route to the canonical copy. Repository Compiler libraries for those repositories are generated and held in the satellites: refresh them outside any repository and replace whole folders, as described in [the collection page](AGENT-ENGINEERING.md#compiled-libraries). For changes to the library network itself (new satellites, re-pinning, visibility changes, affiliates), follow the [federation guide](FEDERATION.md#maintenance) and run `python3 catalog/check_federation.py`.

## After every acquisition or significant source change

1. Check for unindexed changes: run `python3 catalog/check_index.py` from a full checkout (or compare Git trees/commits through the GitHub connector). No dependencies or external services.
2. Review added/modified primary documentation, manifests, license and provenance. Record missing or ambiguous evidence, and distinguish fixture/example/template from candidate resource. Do not execute third-party code.
3. Update the canonical collection and skill records, existing collection and skill Markdown indexes, inventory and applicable shards. Preserve existing stable IDs: collection IDs are legacy registry IDs; skill IDs are `skill:<collection>:<original path>`. If a path is renamed, record its former ID as an alias rather than silently repointing relationships.
4. Add relevant capability labels and synonyms; check existing connections for duplicates or conflicts. For each proposed relationship require two source paths, a mechanism, practical handoff, and a verification requirement. Promote a relationship to verified only when a test result is recorded.
5. Update the intent routes, opportunity notes and manifest with the newly audited source commit and counts. Check that each indexed path resolves, all relationships and routes reference valid IDs, and that new entries are discoverable through at least one route or shard. Record actual coverage and omissions.

## Refresh policy

Git is the source of truth for current paths. A missing catalog entry is a discovery gap, not evidence of absence. If the source-change check reports new files, continue to offer existing results with a freshness warning and search the changed paths directly. This initial implementation uses a manual/read-only check, not automatic semantic indexing. The existing ZIP extraction automation is unchanged.

A future scheduled or push-triggered check can generate a reviewable index-drift report. A future curator agent can enrich semantic records in a branch; human approval should govern adoption, external calls, or material changes. The extraction workflow may create commits with GitHub's workflow token; such commits generally do not trigger other push workflows, so any later automation must account for extraction completion.
