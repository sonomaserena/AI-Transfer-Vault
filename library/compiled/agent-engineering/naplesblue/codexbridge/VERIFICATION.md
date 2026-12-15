# Verification and reconciliation

Commit `fbe4fc72c172155ad70757fd8826bd1501649ad9`  
Tree `64132548c7598ae24ebc8ce46b94cb5827dc0d29`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 64 |
| Support paths | 11 |
| Entrypoints | 53 |
| Extracted unreviewed | 14 |
| Directories | 8 |
| Generated excluded | 0 |
| Blobs | 64 |
| Distinct blobs | 64 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 54 |
| External | 0 |
| Needing review | 39 |
| Review records | 39 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- needs description — 39

[Machine report](verification.json) · [Start](START.md)
