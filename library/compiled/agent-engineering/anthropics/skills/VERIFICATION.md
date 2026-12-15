# Verification and reconciliation

Commit `eab359a9dfb38b84a179fe0c2b9c77bdb64918cb`  
Tree `73544834b4d484aff40eb7d647af264b20655250`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 463 |
| Support paths | 430 |
| Entrypoints | 33 |
| Extracted unreviewed | 14 |
| Directories | 93 |
| Generated excluded | 0 |
| Blobs | 463 |
| Distinct blobs | 347 |
| Duplicate groups | 53 |
| Duplicate paths | 116 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 1 |
| Unknown files | 117 |
| Resources | 33 |
| External | 0 |
| Needing review | 19 |
| Review records | 19 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- contents not inspected — 1
- needs description — 1
- unclassified file format — 3
- unreviewed skill role — 18

[Machine report](verification.json) · [Start](START.md)
