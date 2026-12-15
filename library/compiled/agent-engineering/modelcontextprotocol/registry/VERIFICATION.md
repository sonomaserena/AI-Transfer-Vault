# Verification and reconciliation

Commit `58bd856d19abef0dee5322dfafbeff9395b0e229`  
Tree `ec1b03447318457f6fcb1ef42b8bb1b9a839d181`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 757 |
| Support paths | 643 |
| Entrypoints | 114 |
| Extracted unreviewed | 83 |
| Directories | 109 |
| Generated excluded | 0 |
| Blobs | 757 |
| Distinct blobs | 755 |
| Duplicate groups | 2 |
| Duplicate paths | 2 |
| Lfs pointers | 0 |
| Symlinks | 1 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 3 |
| Resources | 122 |
| External | 0 |
| Needing review | 37 |
| Review records | 37 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- needs description — 37
- unclassified file format — 3

[Machine report](verification.json) · [Start](START.md)
