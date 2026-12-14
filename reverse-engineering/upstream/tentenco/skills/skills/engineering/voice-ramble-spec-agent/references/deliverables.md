# Deliverable Schemas

Use these schemas as a menu, not as a requirement to produce every section. Select the smallest artifact set that preserves decisions, supports verification, and prevents the implementing agent from relying on the raw ramble.

## File routing

For a substantial new product or feature, prefer:

```text
docs/discovery/idea-brief.md
docs/specs/product-prd.md
docs/specs/agent-handoff.md
```

For a bounded change, one confirmed spec plus a short handoff may be enough. Reuse an existing project convention when one exists. Do not create parallel documentation trees merely to match these example paths.

Recommended status labels are `Draft`, `Confirmed`, `Superseded`, and `Stale`. Record the confirmation date or conversation reference when useful.

## Idea brief

Use an idea brief when the raw context contains meaningful motivation, rejected approaches, or uncertainties that should inform the specification without contaminating the handoff.

- Status and source
- One-sentence product or problem definition
- Background and motivation
- Target users and situations
- Desired outcome and success signals
- Known constraints
- Relevant examples or references
- Rejected or superseded approaches, with reason when known
- Confirmed decisions
- Inferences awaiting confirmation
- Conflicts and transcription uncertainties
- Open questions

Do not turn inferred motivations into facts.

## Product or feature specification

Select the relevant sections:

1. Executive summary
2. Problem statement
3. Target users
4. Goals and success metrics
5. Non-goals
6. Core user journey
7. User stories (`US-001`)
8. Functional requirements (`FR-001`)
9. Non-functional requirements (`NFR-001`)
10. Inputs, outputs, data, roles, and permissions
11. Technical constraints or architecture decisions
12. MVP scope and explicitly deferred scope
13. Failure modes and edge cases
14. Privacy and security requirements
15. Acceptance criteria (`AC-001`)
16. Risks and mitigations
17. Decision log (`DEC-001`)
18. Assumptions (`ASM-001`)
19. Remaining open questions (`OQ-001`)

### Requirement quality

- State observable behavior, not aspirations such as "fast," "intuitive," or "robust" without a measurable definition.
- Give each requirement one primary obligation. Split independently testable obligations.
- Link acceptance criteria to the requirements they verify.
- Include priority only when it affects scope or sequence.
- Mark recommendations as recommendations until the user accepts them.

Example:

```markdown
### FR-003 — Preserve transcript uncertainty

The system must display uncertain names, numbers, URLs, and technical terms in a review list before freezing the specification.

### AC-005 — Uncertain terms require resolution

Given a transcript containing a low-confidence product name, when the draft specification is produced, then the name appears under transcription uncertainties and is not recorded as a confirmed decision.

Verifies: FR-003
```

## Decision log

Each material decision should record:

- ID
- Decision
- Status: `Confirmed`, `Recommended`, `Deferred`, or `Superseded`
- Rationale
- Source: user statement, verified external constraint, or agent recommendation
- Consequences or linked requirement IDs

Only user-approved choices or externally established constraints may be `Confirmed`. When a decision changes, preserve its history only in the spec or decision log; remove the obsolete choice from the execution handoff.

## Agent handoff

The handoff should be executable without the transcript and compact enough that the implementing agent can identify scope immediately.

1. **Mission** — one paragraph describing the implementation outcome.
2. **Source of truth** — exact confirmed spec path or embedded section, status, and version/date.
3. **Repository context** — only facts obtained from relevant read-only inspection.
4. **Required deliverables** — concrete artifacts or behavior.
5. **Allowed areas** — files or modules that may change, when known.
6. **Protected areas** — files, data, APIs, or behavior that must not change.
7. **Constraints** — product, technical, security, privacy, cost, and schedule constraints that affect implementation.
8. **Implementation sequence** — ordered dependencies, not speculative coding detail.
9. **Verification commands** — project-valid commands; never invent a command without labeling it for confirmation.
10. **Acceptance checklist** — pass/fail checks linked to `AC-*` or `FR-*` IDs.
11. **Known risks and assumptions** — only those the implementer must account for.
12. **Explicitly deferred work** — prevents accidental scope expansion.
13. **Definition of done** — completion conditions, including tests and reported deviations.

If a blocking `OQ-*` remains, the handoff is not execution-ready. If a non-blocking open question remains, state the safe default or the point at which implementation must pause for a decision.
