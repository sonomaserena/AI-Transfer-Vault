# Skill

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## board-ops

res-9b79b74e58b85841aaca · 2 files · review · source metadata

.claude/skills/board-ops/SKILL.md

gh recipes for the Servers V2 project board (#43): add an issue's card, move its Status, set or change its Priority, delete a card, and recover from a deleted single-select option. Use when moving a card between columns; when setting Status or Priority; when an option ID is rejected; before editing a board field's options; or when cards lost their Status or Priority.

Review — unreviewed skill role

## client-smoke

res-463dc1da9faabeefa720 · 2 files · review · source metadata

.claude/skills/client-smoke/SKILL.md

Drive a locally built server with a real client: the Inspector CLI (scripted), the Inspector web UI (through Playwright) and an LLM client. Use when smoke-testing a server change; when calling a tool, reading a resource or getting a prompt from the command line; when choosing a protocol era; or when the Inspector CLI will not connect to, or misreads, a server command.

Review — unreviewed skill role

## issue-create

res-dd17322de15f73a36e43 · 2 files · review · source metadata

.claude/skills/issue-create/SKILL.md

Create a tracked issue in this repo end to end — duplicate check, v2 label, type label, server-scope label, milestone, board card, Status and Priority. Use when asked to file, create, open or raise an issue; when picking its labels or its milestone; when checking whether one already exists; or when work discovered mid-task needs an issue of its own.

Review — unreviewed skill role

## issue-triage

res-684cee86a62daf94be3f · 2 files · review · source metadata

.claude/skills/issue-triage/SKILL.md

Triage this repo's inflow — sweep unboarded issues onto the Servers V2 board (#43) as Incoming, score Priority with the rubric and post the score, classify outside PRs and spam (server listings, new servers, duplicates, no-ops) and close them with their canned comments, and run the board audit. Use for "triage new issues" or "triage the PRs"; when scoring an issue's Priority; when answering or closing an outside PR; or when auditing the board for drift.

Review — unreviewed skill role

## local-dev

res-95a120fd6d27886c1214 · 2 files · review · source metadata

.claude/skills/local-dev/SKILL.md

Install, build and run a server from this checkout. Use when starting a server locally over stdio, SSE or Streamable HTTP; when pointing npx, uvx or an MCP client config at the local build; when a running server still shows old code, or dist is missing; when setting up a git worktree; or when adding an overrides pin.

Review — unreviewed skill role

## pr-flow

res-17d892ee9cdc7d991962 · 2 files · review · source metadata

.claude/skills/pr-flow/SKILL.md

Take an issue through to a PR in this repo and close it out after merge. Use when asked to open, create or submit a PR; when naming a branch; when signing off commits or repairing a missing Signed-off-by; when recording client evidence for a PR; when requesting a Copilot review, answering its comments or deciding whether to run another round; or when closing out after a merge.

Review — unreviewed skill role

## pre-push-gate

res-3adefbb0df60afe58a03 · 2 files · review · source metadata

.claude/skills/pre-push-gate/SKILL.md

Run this repo's pre-push gate and fix it when it goes red. Use when npm run local:gate fails or a stage of it does (verify:install-fresh, a root guard, lint, typecheck, ruff, pyright, pytest, verify:skills:cli, the boot smoke); when the gate says it is waiting on the gate lease; or when checking whether a gate run really passed.

Review — unreviewed skill role

## project-structure

res-fe3b1ce89fa98e91680b · 2 files · review · source metadata

.claude/skills/project-structure/SKILL.md

Find where code lives in this repo's seven servers and decide where a new file goes. Use when choosing the file or directory for a new tool, resource, prompt, transport, helper module, command-line flag or root script; when a server's layout is unclear; or when asking whether code belongs in a server's entry file or a module of its own.

Review — unreviewed skill role

## release

res-140a5ca4cb06c7ba6a65 · 1 file · review · source metadata

.claude/skills/release/SKILL.md

Cut a milestone release: the release issue, the preparation PRs on v2/main (audit, changesets Version Packages, Python CalVer), the pure v2/main to main merge PR with its release ledger, then the GitHub Release a maintainer publishes.

Review — unreviewed skill role

## security-advisory

res-c3568aa85d110d87d148 · 2 files · review · source metadata

.claude/skills/security-advisory/SKILL.md

Take a privately reported vulnerability through this repo's security advisory flow: board it as a draft card, check whether the code is this repo's server or the SDK underneath, accept or reject, fix it in the private fork, release, publish, then turn the card into public tracking. Use when a vulnerability is reported privately; when deciding whether an advisory is ours to fix or belongs to an SDK; when looking up or creating its private fork; when answering a reporter; or when a GHSA-titled board card needs handling.

Review — unreviewed skill role

## testing

res-b1da981924f7a8ebe7d2 · 2 files · review · source metadata

.claude/skills/testing/SKILL.md

Write, place and run tests for a server in this repo. Use when choosing between driving the server through an MCP client and calling its functions directly; when writing a protocol-level test for a TypeScript or Python server; when choosing the command that runs one suite or a coverage report; or when a test is skipped or passes against a stale build.

Review — unreviewed skill role

