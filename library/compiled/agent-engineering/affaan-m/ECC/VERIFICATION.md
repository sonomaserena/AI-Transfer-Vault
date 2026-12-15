# Verification and reconciliation

Commit `bf100d562a6643406a67a0ec3c63a6b68058112f`  
Tree `8720e3107dab6b2865dd4cef6e44bcb2f5e6b9c4`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 4,994 |
| Support paths | 2,051 |
| Entrypoints | 2,943 |
| Extracted unreviewed | 1,502 |
| Directories | 1,818 |
| Generated excluded | 0 |
| Blobs | 4,994 |
| Distinct blobs | 4,652 |
| Duplicate groups | 313 |
| Duplicate paths | 342 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 34 |
| Resources | 2,968 |
| External | 6 |
| Needing review | 1,463 |
| Review records | 1,463 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 6
- needs description — 360
- unclassified file format — 14
- unreadable metadata — 1
- unreviewed skill role — 1,092

[Machine report](verification.json) · [Start](START.md)
