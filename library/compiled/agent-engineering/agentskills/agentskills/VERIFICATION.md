# Verification and reconciliation

Commit `83021e2be457a9b6679148719c1f6074f0ad975e`  
Tree `4887e8fa23c1fc0aaf43343b2016c182e1238c52`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 142 |
| Support paths | 116 |
| Entrypoints | 26 |
| Extracted unreviewed | 22 |
| Directories | 59 |
| Generated excluded | 0 |
| Blobs | 142 |
| Distinct blobs | 138 |
| Duplicate groups | 4 |
| Duplicate paths | 4 |
| Lfs pointers | 0 |
| Symlinks | 1 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 28 |
| External | 1 |
| Needing review | 4 |
| Review records | 4 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 1
- needs description — 3

[Machine report](verification.json) · [Start](START.md)
