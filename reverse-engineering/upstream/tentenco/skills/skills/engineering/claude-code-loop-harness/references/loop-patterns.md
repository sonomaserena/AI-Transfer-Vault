# Loop patterns and operating rules

## Three different loops

### Agentic work loop

`observe -> act -> verify -> repeat`

Use inside any agent task. The verifier should be concrete: tests, type checks, screenshots, truth tables, reproduction steps, source citations, or another independent agent.

### Scheduled `/loop`

`wait -> inject prompt -> run one agent turn -> choose/schedule next wait`

Examples:

```text
/loop 5m check the current PR; fix authorized CI failures and report what changed
/loop check whether the deploy completed; vary the next interval based on observed progress
/loop 20m /review-pr 1234
```

A bare `/loop` runs the built-in maintenance prompt, or `.claude/loop.md` when present. Current official constraints include an open session, a one-minute minimum, up to 50 scheduled tasks per session, low-priority enqueueing between turns, and automatic expiry after seven days. Recheck the official docs before relying on version-specific details.

Do not use `/loop` for durable automation that must survive a closed session. Use a Routine, Desktop scheduled task, CI, or another external scheduler.

### Finite convergence loop

`attempt -> independent check -> classify failure -> revise -> stop on pass/no-progress/budget`

Use `/goal`, a Stop hook, or a dynamic workflow depending on who must hold the loop. Always include a maximum round count and a no-progress rule.

## Dynamic workflow shapes

### Map -> verify -> reduce

1. Enumerate independent items.
2. Run one scoped worker per item or batch.
3. Run an independent verifier for every claim or changed unit.
4. Drop refuted claims and label unverified ones.
5. Rank and deduplicate the survivors.

Best for audits, migrations, and multi-source research.

### Competing plans -> adversarial challenge -> selection

1. Generate several plans from independent contexts.
2. Have challengers identify failure modes and missing constraints.
3. Score against the frozen task contract.
4. Synthesize one plan without averaging away disagreements.

Best for architecture or consequential decisions.

### Fix until check passes

1. Run a deterministic checker.
2. Assign only the observed failures.
3. Re-run the checker.
4. Stop on pass, budget exhaustion, or two no-progress rounds.

Best for compilation, tests, migrations, and measurable performance targets.

## Recurring maintenance pattern

Recurring work should be boring, narrow, verifiable, and reversible. Good candidates include flaky-test diagnosis, stale experiment cleanup, dead-code evidence collection, PR rebasing, or feedback clustering. Avoid autonomous feature strategy, production deployment, or broad refactors without review.

For every recurring job:

- require a single-sentence objective
- define the evidence it must attach
- make outputs idempotent or deduplicated
- record the last successful checkpoint
- make retries bounded
- ensure overlapping runs cannot race
- route proposed changes through code review and a human gate
- tune the routine when repeated failures reveal a pattern

## Failure controls

| Failure | Control |
|---|---|
| Token furnace | pilot, size guideline, hard budget, token telemetry, stop button |
| Duplicate work | stable task IDs, shared ledger, deduplication before dispatch |
| Context pollution | isolated workers, structured outcomes, orchestration state in code |
| Agent spawning agents without bound | parent-only spawn authority or total-agent semaphore |
| Conflicting edits | worktree/sandbox per writer and serialized integration |
| Self-approval bias | independent verifier with frozen criteria |
| Goal drift | immutable task contract hash attached to every task |
| False completion | deterministic acceptance checks and a fresh evaluator |
| Expensive resume | small tasks, checkpoints, ordered durable results |
| Unsafe side effects | least privilege, allowlists, human approval, recoverable actions |

## Operating maxim

The harness is the product under development. If a run fails, first improve its contract, evidence, routing, isolation, or verifier. Do not hide a structural failure by manually polishing one output.
