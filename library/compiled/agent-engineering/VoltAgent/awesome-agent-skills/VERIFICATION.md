# Verification and reconciliation

Commit `5bf3e6921d9067e6245488203f15d9c342c04844`  
Tree `5708b69284ebda86ad93b6259c95040514af0f96`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 4 |
| Support paths | 2 |
| Entrypoints | 2 |
| Extracted unreviewed | 1 |
| Directories | 0 |
| Generated excluded | 0 |
| Blobs | 4 |
| Distinct blobs | 4 |
| Duplicate groups | 0 |
| Duplicate paths | 0 |
| Lfs pointers | 0 |
| Symlinks | 0 |
| Submodules | 0 |
| Archives | 0 |
| Unknown files | 0 |
| Resources | 327 |
| External | 325 |
| Needing review | 325 |
| Review records | 325 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- external reference not inspected — 325

[Machine report](verification.json) · [Start](START.md)
