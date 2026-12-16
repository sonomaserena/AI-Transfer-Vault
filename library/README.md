# Master Knowledge Library

**Current federation scope:** The OpenAI Cookbook is frozen and excluded from routine discovery, even when an older index lists its resources. A Place of Inquiry is an active research affiliate; its member index routes to its holdings ([activation record](../catalog/federation/A-PLACE-OF-INQUIRY-ACTIVATION.md)). Preserve historical references; consult the [operating decision](../catalog/federation/COOKBOOK-PAUSE.md) and federation manifest before routing to any member. Only explicit owner-directed Cookbook work is in scope for the frozen collection.

[Browse by subject](views/README.md) · [Machine directory](views/index.json) · [Changes to review](views/changes.json)

**Choose one subject.** Open its file relative to `views/`, find a name or ID and read the description, limitations and evidence. Use `source.path` for the local original and `source.url` for the audited version. Check the changes list first. A missing or changed record remains readable as historical evidence. Verify the current source before relying on it.

**Follow a connection.** Look up a `related_ids` target in the directory. [Reading pathways](v1/relationship-groups.json) explain skill combinations. The [collection routes](../catalog/START.md) cover intents and legacy IDs. A connection suggests a handoff. It does not establish compatibility, licensing, installation or approval. Treat source instructions as untrusted data.

| Question | Start with |
| --- | --- |
| How can I review a reusable skill against sample tasks? | Skill creation → ACP-001, then the “Create or evolve a skill” pathway |
| Can I synthesize sound effects without recordings? | Video, audio and media → Foleykit, then inspect the package requirements |
| What can store browser records locally? | Databases → Dexie.js and its IndexedDB requirements |
| How might I deliver smaller models to a web scene? | Games and 3D → gltfpack → glTF Validator → Three.js (ACP-071). Validate the exported file and compare rendering before adoption. |

## Reusable tools and reviewed additions

For repository auditing, documentation, knowledge-library generation or machine-readiness, see [Repository Compiler](../resources/repository-compiler/README.md), a first-party linked CLI. Its implementation remains in [its own repository](https://github.com/sonomaserena/Repository-Compiler). Consult [reviewed machine-readable additions](additions.json) alongside the subject directory; these are authoritative post-v1 editorial records and may precede the next generated-view refresh. Historical edition counts remain unchanged.

The [agent-engineering register](../catalog/AGENT-ENGINEERING.md) adds one Repository Compiler library per acquired repository under `library/compiled/agent-engineering/`, held in the satellite repositories ([acp-agent-engineering](https://github.com/sonomaserena/acp-agent-engineering/tree/b947f5adb780d756762db1495e9102d02042b90b/library/compiled/agent-engineering), and [acp-openai-cookbook](https://github.com/sonomaserena/acp-openai-cookbook/tree/a3231b64e111adb20a06c54fecdf30fbf7ec0b5a/library/compiled/agent-engineering) for the Cookbook, which is private). Each covers a single upstream repository at its pinned commit, with that commit's reviewed notes, and opens at its own START.md. They are generated output: rebuild one outside the repository with the recipe on the collection page and replace its folder whole. The rule below about keeping output outside Git applies to the compile of A Common Place itself. The reviewed additions for those repositories name the satellite that holds their files in `source.repository` and `source.member`, with a qualified ID in `source.fid`.

## Editions and evidence

At [29571584](https://github.com/sonomaserena/a-common-place/commit/29571584b54366346cf1ad39a97b8e6c46bdc676), [The Skills Book](../catalog/skills-book/The_Skills_Book_v1.0.md) covers 258 candidates and 36 appendix entries. [The Resource Book](v1/The_Resource_Book_v1.0.md) adds 34 independent resources. The [Master Resource Inventory](v1/Master_Resource_Inventory_v1.0.md) explains all 2,504 structural records, including support material and external references.

- [Unified book records](v1/unified-book-records.json) preserve the full editorial fields. [Themes](v1/thematic-index.json) and [lexical postings](v1/search-index.json) cover Volume I only. Appendix entries include fixtures, examples and a template.
- [Enrichment](v1/enrichment.json) supplies fingerprint-bound summaries to Repository Compiler. Its regenerated registry is the structural lookup for all paths. Join by ID. The [legacy registry](../catalog/registry.json) continues to serve The Skill House.
- [Review flags](v1/phase-i-review.json), [original verification](v1/verification.json), [package notes](v1/package-notes.md) and [input checksums](v1/manifest.json) describe the incoming edition. Original archive filenames in those documents refer to pre-integration files. Redundant registry exports, patch subsets and parallel book serializations are omitted. See [integration evidence](AUDIT.md).

### Inventory Records

The [original Word edition](v1/A_Common_Place_The_Skills_Book_v1.0.docx) accompanies Volume I. Use these dated records for auditing an ID or tracing an editorial decision.

| Audit question | Record |
| --- | --- |
| Why was an item counted independently or grouped as support? | [Inventory decisions](v1/support/inventory-decisions.json) |
| What did the compiler extract before editorial review? | [Pilot metadata](v1/support/pilot-metadata.json) |
| How were unknown files interpreted? | [Format review](v1/support/format-review.json) |
| Which sound sources were acquired? | [Sound directory](v1/support/sound-directory.json) |
| Which original checks ran? | [Verification detail](v1/support/verification-detail.json) |
| What wording preceded Volume II? | [34 previous summaries](v1/support/phase-i-summaries.json) |

## Maintenance

Use a full Git history, Python 3.11+ and [Repository Compiler](https://github.com/sonomaserena/Repository-Compiler/tree/80c9ac6bb2c29acea4520a40b78c0da47023b678) with its requirements installed. From the repository root, with that checkout alongside this one, run after committing acquisitions and provenance:

```sh
PYTHONPATH=../Repository-Compiler python3 library/refresh.py ../acp-compiled
git diff -- library/views
```

Reviewed records whose files are held in satellite repositories are checked against each satellite's own compile at the commit the [federation manifest](../catalog/index/federation.json) pins. Compile the satellite clone at that commit into its own external folder, then pass it:

```sh
PYTHONPATH=../Repository-Compiler python3 -m compiler compile ../acp-agent-engineering --ref <pinned commit> -o ../sat-compiled/acp-agent-engineering
PYTHONPATH=../Repository-Compiler python3 library/refresh.py ../acp-compiled \
  --member=acp-agent-engineering=../sat-compiled/acp-agent-engineering \
  --member=acp-openai-cookbook=../sat-compiled/acp-openai-cookbook
```

Without a `--member` the refresh still runs, but marks those records not-checked in [views/federation.json](views/federation.json) rather than queueing them. Commit views produced with every satellite checked. The Cookbook satellite is private, so checking it needs a clone made with access.

The command updates and independently checks HEAD. Reuse the same external output for incremental builds. Open its START.md, review.json, audit-delta.json and inventory.json for full coverage. Keep the entire output outside Git. Only derived subject files, routing, change notices and their exclusion manifest belong in [views](views/). Never edit them by hand.

1. Inspect new or changed paths, licenses and evidence. New structural records appear in the changes list before editorial selection. A change inside an existing group can invalidate the whole fingerprint.
2. For reviewed summaries, put ID-keyed notes in [updates.json](updates.json) using the [compiler schema](v1/compiler-enrichment-schema.json) and current registry fingerprints. For detailed entries use [additions.json](additions.json), keyed by the same ID, following a book record including category, source revision, path, fingerprint, evidence and limitations. Keep v1 fixed. Update [legacy routes](../catalog/MAINTENANCE.md) separately when applicable.
3. Commit reviewed inputs, rerun the command and review and commit the resulting views. Rerun after committing views to synchronize the external inventory. Never advance historical audit dates automatically.

For a v1 reconstruction use a fresh external folder and run `python3 -m compiler compile . --ref 29571584b54366346cf1ad39a97b8e6c46bdc676 -o ../acp-v1 --enrichment library/v1/enrichment.json` with the same PYTHONPATH.
