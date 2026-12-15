# Foundation integration checks

## Identity and provenance

The incoming publication and GitHub main shared commit `29571584b54366346cf1ad39a97b8e6c46bdc676` and tree `22a9a1c037968723a45b4b50386387b0484507ad`. No intervening changes. Repository Compiler [80c9ac6](https://github.com/sonomaserena/Repository-Compiler/commit/80c9ac6bb2c29acea4520a40b78c0da47023b678) rebuilt the 47,829 paths and 2,504 identities with the supplied enrichment. The 34 Resource Book and 294 Skills Book patches were exact subsets. After separating the 328 nested book records, the supplied registry equaled the entire parsed rebuild. Both supplied JSON/YAML pairs agreed. All incoming library manifest hashes matched.

[The Skills Book](../catalog/skills-book/The_Skills_Book_v1.0.md) already matched byte-for-byte. The Resource Book and inventory are verbatim. The incoming knowledge archive SHA-256 is `51409881b51cecf3ec01b1f442ad30bffbf67782e6ef8a3ace2cab9c0a510c62`. [Compiler checksums](v1/compiler-checksums.json) describe the external baseline reconstruction. They do not control files in this checkout.

## Integration delta

- All existing IDs, categories and summaries survive. Navigation changes altered four group fingerprints (README, AGENTS, CLAUDE and catalog). [Reviewed overrides](updates.json) apply only to the current compilation. The discovery catalog's detailed v1 citation remains pinned, so [changes](views/changes.json) reports it as changed. The original entrypoint still resolves.
- The new library documentation is maintenance material. It adds structural records without increasing the 292 independent resources. The full compiler registry, inventory, category lists, audit delta and duplicate sets are reproducible externally. The tracked view manifest uses the compiler's exclusion convention for derived files only.
- The [95 flagged records](v1/phase-i-review.json) remain unchanged. Reasons overlap across 70 with unknown formats, 12 external references, nine archives, four with LFS pointers and one metadata warning. The legacy checker still reports 35,725 paths since its older audits, with no missing indexed paths or unindexed skills. Those audits were not advanced.

## Scope of testing

Compared Git paths, modes, object IDs, directory trees, stable IDs, source links, relationships, category membership, compiler JSON/YAML and preserved editorial fields. Compared fresh and incremental builds including hidden checksums and repeated generation of the 26 subject files. A disposable checkout with a synthetic README produced one additional review candidate. No acquisition entered the repository.

The [Skill House reader](https://github.com/sonomaserena/The-Skill-House/blob/2cfb7053cf045ddcf729e6c502e4d8a36225d652/scripts/asc/knowledge.py) resolved 311 starting points against Git blobs and routed all ten intents. The compiler's original pilot expects unenriched category labels, so it ran against the plain baseline. Enriched checks used the supplied categories and independently exercised the same reader.

Subject lookup found Anthropic Skill Creator, Foleykit and Dexie.js. The gltfpack record points to glTF Validator and Three.js. These are retrieval examples and a proposed workflow. They do not measure overall semantic accuracy. No acquired software was installed or executed, and no new qualification, compatibility or rights claims were made.
