# Verification and reconciliation

Commit `d7f43d63690854c5f0541ea1aaa2afa8ab5a50fd`  
Tree `eec061a783ef1ee3c592e64e6487380bfd900912`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 1,928 |
| Support paths | 1,694 |
| Entrypoints | 234 |
| Extracted unreviewed | 127 |
| Directories | 357 |
| Generated excluded | 0 |
| Blobs | 1,928 |
| Distinct blobs | 1,795 |
| Duplicate groups | 14 |
| Duplicate paths | 133 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 1 |
| Unknown files | 10 |
| Resources | 239 |
| External | 1 |
| Needing review | 109 |
| Review records | 109 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- contents not inspected — 1
- external reference not inspected — 1
- needs description — 80
- unclassified file format — 4
- unreviewed skill role — 26

[Machine report](verification.json) · [Start](START.md)
