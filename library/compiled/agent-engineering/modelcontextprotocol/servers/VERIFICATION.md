# Verification and reconciliation

Commit `172e0d52ae4add9ce7bbade3bfa842fce34157ce`  
Tree `fd71024647509f99ef31d3e900ad2909c69df741`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 495 |
| Support paths | 261 |
| Entrypoints | 234 |
| Extracted unreviewed | 27 |
| Directories | 58 |
| Generated excluded | 0 |
| Blobs | 495 |
| Distinct blobs | 485 |
| Duplicate groups | 6 |
| Duplicate paths | 10 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 4 |
| Resources | 251 |
| External | 14 |
| Needing review | 218 |
| Review records | 218 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 14
- needs description — 190
- unclassified file format — 4
- unreviewed skill role — 11

[Machine report](verification.json) · [Start](START.md)
