# Verification and reconciliation

Commit `c5c210cfad1c438fc9874df457d1d545b6737538`  
Tree `4db872e910791a314f6e626991b76014a51e47cb`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 684 |
| Support paths | 584 |
| Entrypoints | 100 |
| Extracted unreviewed | 62 |
| Directories | 214 |
| Generated excluded | 0 |
| Blobs | 684 |
| Distinct blobs | 641 |
| Duplicate groups | 16 |
| Duplicate paths | 43 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 100 |
| External | 0 |
| Needing review | 38 |
| Review records | 38 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- needs description — 2
- unreviewed skill role — 36

[Machine report](verification.json) · [Start](START.md)
