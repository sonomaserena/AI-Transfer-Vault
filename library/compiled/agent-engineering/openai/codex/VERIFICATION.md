# Verification and reconciliation

Commit `78b91c3706b9437bf5558f95cc897a9259c477ce`  
Tree `c1f0d5cde4f76039520a96a8a0c81decf8f0ff2d`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 11,271 |
| Support paths | 5,256 |
| Entrypoints | 6,015 |
| Extracted unreviewed | 139 |
| Directories | 1,165 |
| Generated excluded | 0 |
| Blobs | 11,271 |
| Distinct blobs | 11,218 |
| Duplicate groups | 34 |
| Duplicate paths | 53 |
| Lfs pointers | 0 |
| Symlinks | 1 |
| Submodules | 0 |
| Archives | 4 |
| Unknown files | 2,106 |
| Resources | 6,023 |
| External | 0 |
| Needing review | 5,880 |
| Review records | 5,880 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- contents not inspected — 4
- needs description — 5,864
- unclassified file format — 51
- unreviewed skill role — 7

[Machine report](verification.json) · [Start](START.md)
