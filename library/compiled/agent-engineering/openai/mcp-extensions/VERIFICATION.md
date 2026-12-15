# Verification and reconciliation

Commit `8ffe0f651cf6118f666f6c3e76904b1d98a86ae9`  
Tree `807e62094969f05fe29672da02bbae46754b71ed`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 322 |
| Support paths | 205 |
| Entrypoints | 117 |
| Extracted unreviewed | 33 |
| Directories | 51 |
| Generated excluded | 0 |
| Blobs | 322 |
| Distinct blobs | 319 |
| Duplicate groups | 2 |
| Duplicate paths | 3 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 1 |
| Resources | 121 |
| External | 0 |
| Needing review | 85 |
| Review records | 85 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- needs description — 83
- unclassified file format — 1
- unreviewed skill role — 2

[Machine report](verification.json) · [Start](START.md)
