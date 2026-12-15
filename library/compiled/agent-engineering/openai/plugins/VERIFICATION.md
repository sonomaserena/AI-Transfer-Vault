# Verification and reconciliation

Commit `f1e9f247fde289ff8b320112856b0e2dc3f24921`  
Tree `b94f91093e6ab1f4af58cb04cbdcda4cff9c301b`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 1,830 |
| Support paths | 1,525 |
| Entrypoints | 305 |
| Extracted unreviewed | 160 |
| Directories | 625 |
| Generated excluded | 0 |
| Blobs | 1,830 |
| Distinct blobs | 1,806 |
| Duplicate groups | 12 |
| Duplicate paths | 24 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 10 |
| Resources | 306 |
| External | 0 |
| Needing review | 138 |
| Review records | 138 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- needs description — 11
- unclassified file format — 4
- unreviewed skill role — 127

[Machine report](verification.json) · [Start](START.md)
