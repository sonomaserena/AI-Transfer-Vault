# Verification and reconciliation

Commit `936df9d5573ee7a03466ae98edea64580bb7c873`  
Tree `f2f4ca4b513e3cb4eb6e01ba3e5fccfc901f41db`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 1,763 |
| Support paths | 915 |
| Entrypoints | 848 |
| Extracted unreviewed | 274 |
| Directories | 274 |
| Generated excluded | 0 |
| Blobs | 1,763 |
| Distinct blobs | 1,729 |
| Duplicate groups | 4 |
| Duplicate paths | 34 |
| Lfs pointers | 0 |
| Symlinks | 1 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 3 |
| Resources | 867 |
| External | 15 |
| Needing review | 590 |
| Review records | 590 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 15
- needs description — 555
- unclassified file format — 3
- unreviewed skill role — 18

[Machine report](verification.json) · [Start](START.md)
