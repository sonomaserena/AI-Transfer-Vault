# Verification and reconciliation

Commit `44cef62623a6f346e3fa0721b40929d345237213`  
Tree `6f66507f3dc6143da59ee34887ec66f72bce70b9`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 296 |
| Support paths | 217 |
| Entrypoints | 79 |
| Extracted unreviewed | 30 |
| Directories | 39 |
| Generated excluded | 0 |
| Blobs | 296 |
| Distinct blobs | 295 |
| Duplicate groups | 1 |
| Duplicate paths | 1 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 82 |
| External | 0 |
| Needing review | 51 |
| Review records | 51 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- needs description — 47
- unreviewed skill role — 4

[Machine report](verification.json) · [Start](START.md)
