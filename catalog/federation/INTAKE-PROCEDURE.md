# Federation intake procedure — Phase 4 proposal

Status: proposed for owner review, 2026-12-15 Pacific. No new repository acquisition, publication, expense, automation or deletion is authorized by this document. The manifest remains the authority for placements and cost policy.

## Scope

Use the hub for discovery, provenance, editorial knowledge and small appropriate holdings. Use active satellites for coherent larger source collections. The private frozen Cookbook is out of routine intake; A Place of Inquiry is an active affiliate with its own intake: the hub records its holdings in the member index but doesn't acquire into it. Preserve existing hub holdings; no history rewrite.

## Per-resource workflow

1. **Register.** Record proposed source URL, owner/name, research purpose, expected capabilities, requested scope, acquisition register ID, date and decision status. Resolve the exact upstream revision before copying. Confirm ownership of the target placement and record duplicate matches by upstream URL, revision and source path.
2. **Assess rights.** Read the license at that revision, notice files and scope-specific exceptions, including third-party media, datasets, fonts, test fixtures and enterprise components. Record evidence paths and unresolved questions. Public availability is not a redistribution grant. If permission is unclear, keep a pinned upstream reference with independently written descriptive metadata; do not publish a copied snapshot until cleared. Use approved private preservation only when appropriate and authorized.
3. **Assess utility and footprint.** Measure or obtain a clearly labeled estimate of file count, raw and packed size, largest file, duplicate assets, generated-output size and expected index footprint. Review at 25 MB packed, 1,000 files, a 50 MB single file, a new discipline or differing rights; these are triggers, not mandatory placement rules. Consider selective licensed extraction when a whole mirror adds little value. Describe omissions accurately; do not label a partial tree a full upstream match.
4. **Choose placement.** Compare hub, existing active satellite, new satellite, pinned external reference, or separately authorized object storage. Record rationale, owner, identity namespace and exact destination paths. No new repositories, LFS, paid storage, metered AI calls or automation without explicit owner approval.
5. **Preserve and verify.** For approved copying, use a pinned source, maintain attribution and license files, record upstream commit, included/excluded paths, tree or content hashes and verification method. Keep source separate from compiler output and editorial commentary. Do not execute upstream code merely to index it.
6. **Compile and review.** Use the approved Repository Compiler revision from the federation manifest; verify output against the acquired source. Preserve existing IDs and notes, qualify satellite records, record fingerprint changes, and distinguish extracted claims from reviewed evidence. If a runtime or connector limit prevents compilation or verification, record the blocker rather than reporting success.
7. **Publish discovery changes.** Update the relevant member index, registry-compatible hub routes, source provenance, pinned revision, URL patterns and human entry points. A frozen member stays out of active routing. Re-pin only after verification. Preserve historical links as historical evidence; do not silently rewrite them.
8. **Validate and review.** Run federation/index and compiler checks where supported. Verify representative connector retrieval by exact path and commit, report missing versus permission-required versus retrieval failure, and compare index and storage growth. Record any independent tests or rights gaps still outstanding. Stage changes for review; merge only with applicable approval.

## Minimum decision fields

`register_id`, `upstream_url`, `upstream_commit`, `research_purpose`, `duplicate_check`, `license_status`, `rights_evidence`, `scope_and_omissions`, `file_count`, `raw_bytes`, `packed_bytes_or_estimate`, `largest_file_bytes`, `measurement_method`, `placement`, `member_id`, `destination_path`, `decision_rationale`, `cost_authorization`, `verification`, `decision_status`.

Use explicit unknown values for unavailable measurements; unknown is not zero. A linked-only reference has no locally acquired source snapshot.

## Queued 25-repository batch

Use the owner's original acquisition list, verify its exact entries and deduplicate against the live federation before importing. Large candidates receive individual assessment; do not treat an entire batch as a blanket rights clearance. Start with a small verified pilot if the execution environment is constrained. Import approved items into ACP Agent Engineering only when their subject, rights and storage assessment supports that placement. A reference-only outcome is legitimate.

## Acceptance gates

- Exact list and pinned revisions recorded; no duplicate copies without rationale.
- All copied material has documented redistribution evidence appropriate to destination visibility.
- Source provenance, compiler status, stable IDs and any exclusions are recorded.
- Active-member discovery works at pinned revisions and resource URLs resolve within access scope.
- No unapproved expenditure, new repository, snapshot alteration, schedule or deletion.
- Incomplete and blocked items remain explicitly marked; no fabricated measurements or passing tests.

Phase 3 recovery and rights exposure remain separately gated; this proposed process does not authorize retirement of the old acquisition branch.

**First application:** [25-repository intake assessment](EXECUTION-RESEARCH-INTAKE.md) and [machine-readable register](EXECUTION-RESEARCH-INTAKE.json). This records candidate evidence, not acquired holdings or blanket rights clearance.
