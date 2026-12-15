# Verification and reconciliation

Commit `70ddb44b10ae224e8ae03e4c8a046c41957a7462`  
Tree `6959ce50278183513dc679ccbb287275a856a525`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 3,922 |
| Support paths | 3,775 |
| Entrypoints | 147 |
| Extracted unreviewed | 119 |
| Directories | 450 |
| Generated excluded | 0 |
| Blobs | 3,922 |
| Distinct blobs | 3,798 |
| Duplicate groups | 95 |
| Duplicate paths | 124 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 2 |
| Unknown files | 54 |
| Resources | 151 |
| External | 0 |
| Needing review | 29 |
| Review records | 29 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- contents not inspected — 2
- needs description — 24
- unclassified file format — 6
- unreviewed skill role — 3

[Machine report](verification.json) · [Start](START.md)
