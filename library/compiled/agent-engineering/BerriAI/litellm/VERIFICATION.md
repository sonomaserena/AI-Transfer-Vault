# Verification and reconciliation

Commit `f37055093a7a2d3fb635641438c45058ae05f847`  
Tree `0394fc2a9a843ac8bf46f099403b9d2140234c42`

Every tracked leaf is assigned once or explicitly marked as compiler output. Directory tree IDs are recorded separately. JSON and YAML agree. Resource IDs and review membership reconcile.

This verifies structure only. Inspect the [review queue](REVIEW.md) for missing descriptions, unknown formats and inaccessible content. External references, archives, submodules, symlink targets and LFS payloads are never traversed.

| Measure | Count |
|---|---:|
| Paths | 17,750 |
| Support paths | 12,501 |
| Entrypoints | 5,249 |
| Extracted unreviewed | 219 |
| Directories | 3,370 |
| Generated excluded | 0 |
| Blobs | 17,750 |
| Distinct blobs | 16,578 |
| Duplicate groups | 69 |
| Duplicate paths | 1,172 |
| Lfs pointers | 0 |
| Symlinks | 2 |
| Submodules | 0 |
| Archives | 181 |
| Unknown files | 93 |
| Resources | 5,254 |
| External | 2 |
| Needing review | 5,033 |
| Review records | 5,033 |
| Imported collections | 0 |
| Acquisition records | 0 |

## Review reasons

Counts overlap.

- contents not inspected — 181
- external reference not inspected — 2
- missing skill frontmatter — 2
- needs description — 5,012
- unclassified file format — 14
- unreviewed skill role — 12

[Machine report](verification.json) · [Start](START.md)
