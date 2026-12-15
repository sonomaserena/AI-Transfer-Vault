# Verification and reconciliation

Commit `ad84f6ef46aca0af094e604118f0f514aade0394`  
Tree `8a3ab3730bd4510f58aa2fdaf25abf7efa9d6a4a`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 347 |
| Support paths | 262 |
| Entrypoints | 85 |
| Extracted unreviewed | 50 |
| Directories | 66 |
| Generated excluded | 0 |
| Blobs | 347 |
| Distinct blobs | 320 |
| Duplicate groups | 4 |
| Duplicate paths | 27 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 3 |
| Resources | 328 |
| External | 237 |
| Needing review | 275 |
| Review records | 275 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 237
- needs description — 28
- unclassified file format — 3
- unreviewed skill role — 10

[Machine report](verification.json) · [Start](START.md)
