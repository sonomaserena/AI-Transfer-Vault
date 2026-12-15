# A Common Place — Master Knowledge Library v1.0

Unified machine-readable edition of Volume I (The Skills Book) and Volume II (The Resource Book), reconciled against the Phase I Master Resource Inventory. Pinned source revision `29571584b54366346cf1ad39a97b8e6c46bdc676`. Both human-readable books remain unchanged. This package covers 258 candidate skills, 34 independent non-skill resources and 36 appendix records (328 detailed records), alongside the 2,504-record repository registry.

## Start here

- For discovery across both volumes, start with `unified-book-records.json` (records keyed by stable ID, with category, capabilities and provenance). Use `unified-registry.json` for the wider repository inventory. The dedicated functional, thematic and lexical indexes below are skill-focused; non-skill resources are included in the unified records.

- `functional-index.json`: quick candidate discovery by functional category; each entry points to its category shard. Filter classification `Candidate` and check qualification before reuse.
- `skills-book.json` / `skills-book.yaml`: equivalent full records (258 candidates, 27 fixtures, 8 examples and 1 template).
- `thematic-index.json`: original book organization. `relationship-groups.json`: original practical pathways and cross-reference groups, with the full source guidance. Co-reference is not a dependency or tested integration.
- `search-index.json`: lexical lookup; look up query tokens, intersect or rank ID matches, and fetch the relevant shard. It is not semantic/vector search.
- `unified-book-records.json`: 328 book records (292 independent inventory entries and 36 appendix records), including the unchanged 34 Resource Book entries. `unified-registry.json` / `.yaml`: candidate augmented 2,504-record registry; preserve outside compiler-managed output. It is an editorial sidecar view, not an exact compiler-generated artifact.

Each skill candidate's capability statement is its existing purpose verbatim; no invented capabilities. Existing source metadata is recorded as declared, not verified. Examples are proposals. Separate dependency requirements are null because the Skills Book does not systematically establish them; consult boundaries and original entrypoints. Source fingerprints refer to the audited resource grouping; links are pinned to the audited commit. Review flags remain in `phase-i-review.json`.

## Compiler integration

The archived v0.1.0 compiler schema permits only `summary`, `by`, `fingerprint`, `category`, and `evidence` in enrichment records. The earlier Volume II patch included nested `resource_book` data and would fail that validator. This package preserves those full records in the unified editorial sidecar and supplies a corrected `resource-book-compatible-patch.json` plus a combined `enrichment.json` (all 2,504 existing records, strict schema). The skills patch is the 294-record subset; the book's summaries already exist in Phase I, so they are retained verbatim. No compiler development required.

Use a fresh output directory outside the source checkout and outside this package. Keep the detailed files outside compiler-managed outputs; never manually insert them into the compiler output manifest. Example with paths adapted to your local checkout:

```sh
repo-compiler compile /path/to/a-common-place --ref 29571584b54366346cf1ad39a97b8e6c46bdc676 -o /path/to/new-compiled-output --enrichment /path/to/this-package/enrichment.json
repo-compiler check /path/to/a-common-place --ref 29571584b54366346cf1ad39a97b8e6c46bdc676 -o /path/to/new-compiled-output
```

Before adoption reconcile generated resource IDs and fingerprints against the detailed sidecar and verify any updated source revision. Keep the original `catalog/` and downstream consumers intact. Do not replace the authoritative catalog with the candidate augmented registry. No live compilation or repository modifications performed in this task.

`verification.json` records the checks performed here. See the Skills Book for maintenance rules and original provenance.
