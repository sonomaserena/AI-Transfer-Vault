# Skill

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## agents-md-checker

res-becff96c3719cfc6f3d7 · 10 files · review · source metadata

skills/agents-md-checker/SKILL.md

Checks which instruction files (AGENTS.md, CLAUDE.md, GEMINI.md, Cursor rules, Copilot instructions) each coding agent loads from a repo, what gets cut or skipped, and whether the commands those files document still work. Use when the user asks whether Claude Code, Codex, Gemini CLI, Cursor, OpenCode, Copilot, or Aider reads their AGENTS.md or CLAUDE.md; why an agent ignores or truncates part of a context file; whether the build, test, or lint commands and paths in AGENTS.md are stale; or wants to audit context files across agents. Reads local files and makes no network calls; runs documented

Review — unreviewed skill role

## claim-check

res-ce49c18b938c4d25db30 · 12 files · review · source metadata

skills/claim-check/SKILL.md

Claim checker that audits a coding agent's statements that tests pass or a build is clean against its own session transcripts: whether a matching run happened before the claim, whether it passed, and whether code changed after it. Use when the user asks whether the agent really ran the tests, how often it said tests passed without proof, or whether "all tests pass" was true; wants to catch false or stale success claims; asks whether the agent deleted, skipped, or xfailed failing tests or loosened assertions in the current diff; or wants a Stop hook that sends the agent back to rerun tests befo

Review — unreviewed skill role

## guardrail-tester

res-b48efd585cdb3149fabd · 13 files · review · source metadata

skills/guardrail-tester/SKILL.md

Guardrail tester that checks whether the permission rules and PreToolUse hooks already set up in Claude Code, Codex, Gemini CLI, OpenCode, or Cursor stop a battery of dangerous commands, including wrapped, reordered, and full-path forms that slip past prefix rules, and measures prompt friction on the latest tool calls. Use when the user asks whether deny rules or hooks block force pushes, rm -rf, secret reads, or downloads piped into a shell; wants to test or audit guardrails, or find a bypass in permission settings or exec policy; asks how many prompts or blocks the rules cause; or just insta

Review — unreviewed skill role

## harness-test-drive

res-e30d55df99f03282a6d4 · 11 files · review · source metadata

skills/harness-test-drive/SKILL.md

Test-drives coding agents (Claude Code, Codex, Gemini CLI) on tasks mined from the user's own git history: each agent gets a past commit message in a fresh copy of the repo, and the repo's own tests score how many tasks it completes, dollars per task, minutes, and change size. Use when the user asks which coding agent or harness works best on their codebase; wants to compare or benchmark agents on their own repository instead of trusting leaderboards such as SWE-bench; wants to trial one agent against another before switching; or asks what each agent costs per fixed bug. Spends money: the harn

Review — unreviewed skill role

## regression-finder

res-4602c1ca3dd1cd090f09 · 9 files · review · source metadata

skills/regression-finder/SKILL.md

Regression check for coding agents: shows how the agent behaved before and after each harness update, model switch, or week in the user's own Claude Code or Codex history, and finds the point where it changed. Use when the user says the agent's quality dropped or it got worse, dumber, lazier, or degraded since an update or since they upgraded; asks whether a new Claude Code or Codex version or model made it worse than the old one; wants to know which release, version, or week it regressed in; or wants numbers to report a regression, such as reads before edits, interruptions, and corrections pe

Review — unreviewed skill role

## rules-to-guards

res-38b5ed1a33de190ff746 · 9 files · review · source metadata

skills/rules-to-guards/SKILL.md

Rule enforcer that finds which written rules in AGENTS.md, CLAUDE.md, and GEMINI.md a coding agent keeps breaking, counts every violation in recent Claude Code, Codex, Gemini CLI, and OpenCode sessions, and turns each broken rule into a hook that blocks it, tested by replaying the past violations. Use when the user says the agent keeps breaking or disobeying a rule (such as "use pnpm, never npm"); asks how often agents violate their rules; wants a rule enforced by a hook instead of repeated in text; or wants to convert rules into hooks or permission rules. Runs locally: reads AGENTS.md-style r

Review — unreviewed skill role

## runaway-guard

res-de992ac3df1a38925c0e · 11 files · review · source metadata

skills/runaway-guard/SKILL.md

Runaway guard: a hook that stops a live Claude Code or Codex session when the agent loops on the same tool call, keeps failing, or exceeds a dollar cap. Use when the user wants a spending cap, budget limit, or cost ceiling for interactive agent sessions (the built-in --max-budget-usd works only in print mode); wants to halt an agent that repeats the same command, is stuck in a loop, or runs up a bill unattended overnight; wants a circuit breaker for several failed tool calls in a row; or asks how much the current session has spent against its cap, why a call was blocked, or how to raise or res

Review — unreviewed skill role

## sandbox-check

res-e9ef141267eb09ae1fc7 · 8 files · review · source metadata

skills/sandbox-check/SKILL.md

Sandbox audit that probes, from inside a live coding-agent session, what the agent can really reach: secret files it can open, secret-like environment variables, files that git, the shell, the editor, or the harness later run (git hooks, shell startup files, harness settings), writes outside the project, the Docker socket, the SSH agent, and passwordless sudo. Use when the user asks what the agent can access or write on this machine, whether the sandbox actually works, how big the blast radius is if the agent gets prompt-injected, whether SSH keys, cloud credentials, or .env files are exposed,

Review — unreviewed skill role

## session-waste-report

res-3fe887f793c571582fb8 · 9 files · review · source metadata

skills/session-waste-report/SKILL.md

Waste report for coding-agent sessions in Claude Code, Codex, Gemini CLI, and OpenCode: finds where tokens, money, and time were wasted, and the fix for each kind of waste. Use when the user asks where tokens or money went or why the bill is so high; about habits that burn tokens, such as re-reading a file that has not changed, huge tool outputs, polling, or cache misses from pauses; about the subagent share of cost; or for failure patterns across sessions: tool errors, permission denials, interrupts, corrections, and repeated calls. Runs locally and reads transcripts only; nothing goes over t

Review — unreviewed skill role

## tool-design-checker

res-f989867363a9990b64d8 · 10 files · review · source metadata

skills/tool-design-checker/SKILL.md

Grades MCP tool definitions the way a model reads them: a clear purpose, described parameters, safe annotations such as readOnlyHint, and the token size of every tool. Use when an author wants to lint, grade, or review an MCP server's tools, tool descriptions, or input schemas before release; when a user asks which MCP servers are installed, or how many tools and tokens they add to the context window in Claude Code, Codex, Cursor, Gemini CLI, or OpenCode; when tools overlap or collide across servers and the model picks the wrong one; or when checking an OpenAI or Anthropic function list. Runs

Review — unreviewed skill role

