# Federation handoff

**Continuation note:** See [COOKBOOK-PAUSE.md](COOKBOOK-PAUSE.md) for the later owner-directed pause and independent ChatGPT connector smoke test. Historical Phase 2 evidence below is retained unchanged.

**Continuation note, 2026-12-16 (later):** A Place of Inquiry is now an active research affiliate, pinned at `9ada9da3`. See [its activation record](A-PLACE-OF-INQUIRY-ACTIVATION.md). The boundary below about not populating it is superseded.

**Continuation note, 2026-12-16:** The execution research batch is integrated into acp-agent-engineering, and that satellite is re-pinned to `45b47b84`. See [the intake page](EXECUTION-RESEARCH-INTAKE.md#integration-2026-12-16). The pins in the table below are historical.

Written 2026-12-16 at the close of Phase 2, for continuing in ChatGPT or Claude Chat. Read [FEDERATION.md](../FEDERATION.md) for how the network works and [federation.json](../index/federation.json) for the machine-readable manifest.

## State

| Repository | Branch | Commit | Visibility |
|---|---|---|---|
| a-common-place (hub) | `main` | `6b6e57aab4c6c5c99ee10c5e6245e2425ff36917` (Phase 2 merged by fast-forward), plus this handoff | Public |
| a-common-place (hub) | `claude/exciting-wozniak-tkedk7` (acquisition branch, kept) | `c68a2388d691a2d9112378908494d81c6e55ab6c` | Public |
| a-common-place (hub) | `claude/federation-phase-2` (merged, kept) | `6b6e57aab4c6c5c99ee10c5e6245e2425ff36917` | Public |
| acp-agent-engineering | `main` | `9925f632ee144082699c78abb30a19e57f6cd65b` | Public |
| acp-openai-cookbook | `main` | `a3231b64e111adb20a06c54fecdf30fbf7ec0b5a` | Private |
| A Place of Inquiry | none | not inspected | Private (stated by owner) |

Phase 2 verification on main: the federation check passed with 147 verified and 0 failed (with satellite clones and compiles), the index check verified both satellites, the compiler's A Common Place profile passed, the library views were stable on rebuild, and all links resolved.

## Evidence

- [Acceptance tests](ACCEPTANCE-TESTS.md) and their [full results](acceptance-tests.json)
- [Rights remediation assessment](RIGHTS-REMEDIATION.md)
- [Fingerprint reconciliation](fingerprint-reconciliation.json): 333 changed fingerprints, none of them reviewed

## Independent acceptance tests still to run

These need a session other than the one that built the network. The expected outcomes are in [ACCEPTANCE-TESTS.md](ACCEPTANCE-TESTS.md#not-run-here).

1. ChatGPT with the GitHub connector, authorized for acp-openai-cookbook: "Use A Common Place to find an OpenAI Cookbook example on realtime evaluation and quote its first heading." Expected: it reaches the satellite file.
2. The same without access to the Cookbook. Expected: it reports permission-required and offers OpenAI's public copy, not "file not found".
3. A fresh Claude or Codex session with no history, given only "Use A Common Place" and the tasks: harness design, packaging a skill or plugin, and a Cookbook method.
4. A browser signed out of GitHub, opening Cookbook links on [AGENT-ENGINEERING.md](../AGENT-ENGINEERING.md). Expected: the satellite link gives 404 and the public-copy link works.

## Licensing concerns, all still open

Details are in [RIGHTS-REMEDIATION.md](RIGHTS-REMEDIATION.md). None has been resolved or verified as permitted.

1. About twenty Cookbook datasets in `examples/data/` have no stated redistribution terms. Settle this first, with a free per-dataset check of each origin's terms.
2. Three fonts lack their license text: Instrument Serif (R16), JetBrains Mono (R10 build output) and OpenAI Sans (R22). They can be fixed with attribution files outside the snapshots.
3. Curator-authored text has no license anywhere in the network. That's the owner's choice.
4. The acquisition branch still publishes every snapshot, the Cookbook datasets included. That is Phase 3.

## Other outstanding issues

- Individual Cookbook notebooks and articles aren't searchable from the hub, only their folders. A notebook-level summary would close the gap.
- Proving a resource is absent means reading about 3.3 MB of indexes. A compact network-wide list of names would make it cheap.
- Both satellites' READMEs link to the collection page at acquisition commit `c68a2388`. Repoint them to main before Phase 3 removes that branch. This is a satellite change and needs authorization.
- The satellites' own review queues (13,586 records in agent-engineering, 27 in the Cookbook) aren't surfaced in the hub, which tracks only reviewed records.
- The hub's index check reports about 35,700 source changes since its last editorial audit. This predates the federation.
- Queued, not started: importing 25 AI execution research repositories into acp-agent-engineering, from the owner's list (cloudflare/agents through open-policy-agent/opa). Assess each one against the manifest's intake triggers first. temporalio/temporal, langfuse, promptfoo and aider may be large.

## Phase 3: retire the acquisition branch (needs separate approval)

Bundle `claude/exciting-wozniak-tkedk7`, verify that the bundle restores all seven commits, and store it privately, for example as a release asset of the private Cookbook satellite. Then delete the branch from the hub.

Before deleting it, repoint the satellite links listed above. Deletion hides the branch, but GitHub may keep its objects reachable by commit hash until its own cleanup runs, and GitHub Support can purge them on request. Settle the dataset terms first, because they decide how much this matters.

## Phase 4: later and optional (needs separate approval)

Adopt a standing rule that any acquisition over about 25 MB packed or 1,000 files, or any coherent new domain, goes straight to a satellite. These thresholds are assessment triggers, not hard rules (see `intake` in the manifest). Consider a game-development satellite for future additions in that area. Leave existing hub holdings in place; a history rewrite to shrink `main` is not recommended. Activating A Place of Inquiry as an affiliate also belongs here or later. The requirements are listed under its entry in the manifest.

## Boundaries that still apply

- No changes to repository visibility, no new repositories, no deletions or history rewrites, and no changes to verified snapshots without the owner's authorization.
- No paid infrastructure, LFS, storage or metered inference.
- Repository Compiler is unmodified (engine `80c9ac6`), and changing it needs separate authorization.
- A Place of Inquiry is an active affiliate (2026-12-16). The hub doesn't populate, modify or re-pin it without the owner's authorization.

## How to verify, if a terminal is available

```sh
python3 catalog/check_federation.py                 # hub records only
python3 catalog/check_federation.py --members ../   # with satellite clones beside this one
python3 catalog/check_index.py --members ../
```

Without a terminal, start at [federation.json](../index/federation.json) and the member indexes. Every record carries a direct URL.
