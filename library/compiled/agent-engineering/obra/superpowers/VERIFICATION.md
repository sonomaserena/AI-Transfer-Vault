# Verification and reconciliation

Commit `522986dabe61efd8bee711a6ffe30df679cf6195`  
Tree `b8e2f53fa53e93aa5e7c6372770a9ad97ec6cf33`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 239 |
| Support paths | 164 |
| Entrypoints | 75 |
| Extracted unreviewed | 47 |
| Directories | 72 |
| Generated excluded | 0 |
| Blobs | 239 |
| Distinct blobs | 239 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 9 |
| Resources | 86 |
| External | 3 |
| Needing review | 38 |
| Review records | 38 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 3
- needs description — 20
- unclassified file format — 4
- unreviewed skill role — 15

[Machine report](verification.json) · [Start](START.md)
