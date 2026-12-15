# Verification and reconciliation

Commit `7df7a417be7200bd0e25f66e8d8860f020835c3b`  
Tree `2c0d9b7feed56aaa30b466b4038b5f4ed48fdf76`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 1,035 |
| Support paths | 724 |
| Entrypoints | 311 |
| Extracted unreviewed | 144 |
| Directories | 295 |
| Generated excluded | 0 |
| Blobs | 1,035 |
| Distinct blobs | 1,016 |
| Duplicate groups | 11 |
| Duplicate paths | 19 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 10 |
| Unknown files | 71 |
| Resources | 315 |
| External | 0 |
| Needing review | 168 |
| Review records | 168 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- contents not inspected — 10
- needs description — 124
- unclassified file format — 14
- unreviewed skill role — 32

[Machine report](verification.json) · [Start](START.md)
