# Verification and reconciliation

Commit `e8177df1c5aa01e95d723a9824a152fa6298e6a8`  
Tree `9a949cb7fb61beeee5b77390dd29bf376c8ff530`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 66 |
| Support paths | 10 |
| Entrypoints | 56 |
| Extracted unreviewed | 9 |
| Directories | 15 |
| Generated excluded | 0 |
| Blobs | 66 |
| Distinct blobs | 66 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 58 |
| External | 1 |
| Needing review | 48 |
| Review records | 48 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 1
- needs description — 47

[Machine report](verification.json) · [Start](START.md)
