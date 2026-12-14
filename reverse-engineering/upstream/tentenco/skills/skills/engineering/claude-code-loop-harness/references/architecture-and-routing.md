# Architecture and routing

## Decision table

| Need | Primitive | Why | Avoid when |
|---|---|---|---|
| One bounded task | Normal agent turn | Lowest coordination cost | The result cannot fit or be verified in one context |
| Finite task until a testable condition holds | `/goal` | Fresh evaluator checks the condition after turns | The trigger is time or an external recurring event |
| Guaranteed lifecycle enforcement | Hook | Deterministic trigger | The action requires open-ended reasoning rather than enforcement |
| Repeat a check every few minutes in the current session | `/loop` | Local, lightweight scheduling | The session may close or the task is a one-time fan-out |
| Durable local or cloud schedule | Desktop task or Routine | Survives beyond an open session | The task is an immediate finite batch |
| A few focused side investigations | Subagents | Context isolation with low coordination overhead | Workers must coordinate peer-to-peer or total scale is large |
| A handful of long-running peers | Agent team | Shared tasks and peer messaging | Work can be enumerated deterministically up front |
| A known large finite set with stages and cross-checks | Dynamic workflow | The script holds sequence, parallelism, loops, and results | A small agent can do the job or the budget is unknown |
| Several agents edit the same repository concurrently | Worktrees plus one of the above | Prevents file clobbering | Used as a substitute for coordination or verification |

## Reference architecture

```text
Human owner
  -> frozen task contract
  -> planner/router
      -> pilot slice
      -> deterministic orchestration
          -> discovery workers (read-only)
          -> implementation workers (isolated writes)
          -> independent verifiers (read-only)
          -> adversarial challenger
      -> deduplicator/synthesizer
      -> acceptance checks
      -> human gate
      -> apply/merge/deploy
      -> run receipt + harness lesson
```

The coordinator owns budgets and state transitions. Workers own scoped work. Verifiers own evidence. Only the human gate authorizes consequential external effects.

## Example config

```json
{
  "title": "audit-auth-routes",
  "objective": "Find missing authentication checks and produce verified findings",
  "primitive": "dynamic-workflow",
  "scope": ["src/routes"],
  "acceptanceChecks": ["every reported finding has a file and line", "an independent verifier reproduces it"],
  "budgets": {
    "maxAgents": 12,
    "maxConcurrency": 4,
    "maxRounds": 3,
    "maxMinutes": 45,
    "maxTokens": 1500000
  },
  "writes": {
    "enabled": false,
    "isolated": true
  },
  "verification": {
    "independent": true,
    "noProgressRounds": 2
  },
  "humanGates": ["apply_changes", "push", "merge", "deploy", "delete", "external_message"],
  "stopConditions": ["acceptance_checks_pass", "budget_exhausted", "two_no_progress_rounds", "unsafe_or_ambiguous"]
}
```

## Budget rules

- `maxConcurrency <= maxAgents`.
- `maxRounds` and `maxMinutes` must be positive finite numbers.
- Set `maxTokens` whenever the runtime exposes usage or the provider bills by token.
- A pilot should use no more than 20% of the approved full-run budget.
- More than 25 agents or a projected 1.5 million tokens is a large run in current Claude Code documentation; treat that as a review threshold, not permission.
- Scale breadth only when items are independent. Scale verification redundancy only when the cost of error justifies it.

## Structured worker result

```json
{
  "taskId": "route-017",
  "status": "complete",
  "claims": [
    {
      "claim": "Route lacks an authentication check",
      "evidence": ["src/routes/admin.ts:42"],
      "confidence": 0.82
    }
  ],
  "artifacts": [],
  "errors": [],
  "followUps": []
}
```

Do not return full exploratory transcripts to the coordinator unless an auditor explicitly requests them. Return durable evidence and a compact structured outcome.
