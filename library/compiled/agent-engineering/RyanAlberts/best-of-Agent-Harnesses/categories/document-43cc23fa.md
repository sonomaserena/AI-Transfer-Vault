# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Agent evals: SWE-bench vs inspect\_ai vs Terminal-Bench

res-2edbbdcf49238e84594d · 1 file · extracted · source excerpt

comparisons/agent-eval-harnesses.md

You changed your agent: new model, new prompt, new tools. Did it get better or worse? An eval is how you answer that with a number instead of a feeling. The word covers two different products, and knowing which one you need is most of the decision. A \*\*benchmark\*\* is a fixed public exam with a leaderboard: it tells…

## Agent memory layers: Mem0 vs Zep vs Letta vs claude-mem

res-b913038d2155b81baa54 · 1 file · extracted · source excerpt

comparisons/memory-layers.md

Agents forget. A model keeps nothing between sessions, so anything your agent should still know tomorrow (who the user is, what was decided, what failed last time) has to live in a memory system outside the model. "Add memory to my agent" then hides genuinely different products, and picking by star count instead of…

## Agent sandboxing: what it is and how to pick

res-504559eec1ea6d9f7e6b · 1 file · extracted · source excerpt

comparisons/sandboxed-code-execution.md

An AI agent does not just suggest code. It runs code, opens web pages, and edits files on a real computer. Agent sandboxing means making that computer a disposable one, so that when the agent makes a mistake, or a malicious web page talks it into one, the damage lands in a box you can throw away instead of on your…

## Best of Agent Harnesses

res-f43a9e2f7da89777ca23 · 1 file · extracted · source excerpt

llms.txt

Maintained at https://github.com/RyanAlberts/best-of-Agent-Harnesses (CC-BY-SA-4.0). Structured data: https://raw.githubusercontent.com/RyanAlberts/best-of-Agent-Harnesses/main/harnesses.json Tiers, least to most adoption surface: super simple → mostly simple → slightly complex → complex.

## Browser agents: browser-use vs Stagehand vs Playwright MCP vs chrome-devtools-mcp

res-ce621610834b2ea020e1 · 1 file · extracted · source excerpt

comparisons/browser-agents.md

Why it matters: browser automation fails in production for unglamorous reasons: a login wall, a bot check, a page that changed shape. Picking the wrong lane means rewriting the whole integration the first time that happens.

## Browser infrastructure for agents: Browser Use vs Browserbase vs Steel vs Hyperbrowser

res-03c4ee6e3413afc114f1 · 1 file · extracted · source excerpt

comparisons/browser-infrastructure.md

Agent libraries like browser-use and Stagehand decide what to click; something still has to run the browsers they click in. At small scale that's Chrome on your own machine. At production scale it becomes its own operations problem: hundreds of concurrent sessions, sites that block automation, CAPTCHAs, logins that…

## Build your own agent harness

res-b1ae59c9e5ef06ea381f · 1 file · extracted · source excerpt

playbooks/build-your-own-agent-harness.md

Build a working coding agent in about an hour: a loop, three tools, permissions, a context file, a budget, and crash recovery, in one Python file you fully understand. You finish with the minimal harness template running on your own repo.

## Claude Code skill packs: superpowers vs GStack vs get-shit-done vs Anthropic Skills

res-d97bccb501b6a9748e26 · 1 file · extracted · source excerpt

comparisons/claude-code-skill-packs.md

A skill is a folder of instructions (a SKILL.md file, plus any scripts it needs) that a coding agent loads only when the task matches, instead of carrying every instruction all the time. A skill pack is a curated bundle of them: someone else's working habits for your agent, installed as files. Nothing to run,…

## Context files for agents: AGENTS.md vs CLAUDE.md vs skills vs MCP tool search

res-b77aff71309a94685d3c · 1 file · extracted · source excerpt

comparisons/progressive-disclosure.md

A model has a context window: a fixed amount of text it can consider at once. Everything competes for that space: your instructions, the definitions of every tool the agent could call, and the output of every tool it already called. Context bloat is what happens when the "might need it" pile crowds out the actual…

## Contribution Guidelines

res-eca12c0a30e25b4b4652 · 1 file · extracted · source excerpt

CONTRIBUTING.md

Thanks for helping curate the list. One thing to know before anything else:

## Contributor Covenant Code of Conduct

res-b2396aff8b9801c5504d · 1 file · extracted · source excerpt

.github/CODE\_OF\_CONDUCT.md

In the interest of fostering an open and welcoming environment, we as contributors and maintainers pledge to making participation in our project and our community a harassment-free experience for everyone, regardless of age, body size, disability, ethnicity, sex characteristics, gender identity and expression,…

## Deep-dive attribute rubric

res-7d78cee5aee9a9aa4e07 · 1 file · extracted · source excerpt

attributes/RUBRIC.md

One JSON file per researched project (\`attributes/&lt;slug&gt;.json\`, slug = the project's \`slug\` in \`harnesses.json\`; JSON so \`generate.py\` stays stdlib-only in the weekly-rescore workflow). \`scripts/generate.py\` validates every file against this rubric and merges it into each project's \`deep\_dive\` object in…

## Eval and observability platforms: Langfuse vs LangSmith vs Braintrust vs Phoenix

res-baf64d4ad54e6186f8f2 · 1 file · extracted · source excerpt

comparisons/eval-platforms.md

Benchmarks tell you how a model ranks; your production agent still fails in ways no public exam covers. An eval and observability platform is where teams watch what their agent actually did (tracing: recording every step, tool call, and token of a run) and score it continuously (evals: checks that run on those…

## footer.md

res-14afc4537d2403ebe618 · 1 file · extracted · source excerpt

config/footer.md

Contributions are welcome. Open an \[issue\](https://github.com/RyanAlberts/best-of-Agent-Harnesses/issues) or submit a \[pull request\](https://github.com/RyanAlberts/best-of-Agent-Harnesses/pulls) editing \[projects.yaml\](https://github.com/RyanAlberts/best-of-Agent-Harnesses/blob/main/projects.yaml). See…

## Harness engineering: what it is, and the tools for each practice

res-4e923afb3f4aa75a0163 · 1 file · extracted · source excerpt

comparisons/harness-engineering.md

Harness engineering means building everything around an AI model that turns it into a dependable agent: what it sees, which tools it gets, what it may do without asking, and how it checks its work. The model stays the same; you change its surroundings until a mistake it made once stops happening.

## harness-radar

res-71fd859e587f8b6f1c74 · 1 file · extracted · source metadata

agents/harness-radar.md

Weekly movement briefing on the AI agent harness space — what climbed, what entered the radar, what died — from the best-of-Agent-Harnesses dataset, which rescores itself every week. Use on a schedule (cron, /loop, a routine) or whenever the user asks "what changed in agent land".

## harness-scout

res-7caad5b0d24a8669ec07 · 1 file · extracted · source metadata

agents/harness-scout.md

Picks the right AI agent harness for a described task or project. Use when the user asks "what harness/framework/agent tool should I use", compares agent frameworks, or starts an agent project without a stack decision. Grounded in the live best-of-Agent-Harnesses dataset, never in training-data memory.

## header.md

res-49a580e3b63a75ad56f7 · 1 file · extracted · source excerpt

config/header.md

A model answers; an agent acts. An agent harness is the runtime that turns one into the other: the model thinks, the harness decides what that thinking is allowed to touch.

## How to pick a harness

res-1411ae9c324b1e89b886 · 1 file · described · enrichment

comparisons/how-to-pick-a-harness.md

Decision guide for choosing a harness by the job to be done rather than by framework, citing measurements where swapping the harness moved benchmark pass rates as much as a model upgrade.

## How to test-drive a harness

res-f9eff8e10082dc8a2924 · 1 file · extracted · source excerpt

comparisons/how-to-test-drive-a-harness.md

Spec sheets cannot answer "which harness should I use," because an agent's performance is a property of the \*pairing\* between harness and model, not of either alone: the same model passes \[46% of tasks in one harness and 80% in…

## Managed vs self-hosted always-on agents

res-dc9a621fbf9718aeca45 · 1 file · extracted · source excerpt

comparisons/managed-vs-self-hosted-always-on-agents.md

An always-on agent keeps working between your messages, and in 2026 you can rent one (Grok Bot, Claude Managed Agents), run one for your whole team (QM), run one for yourself (OpenClaw, Hermes), or keep one on your own laptop (OpenJarvis). This guide says who owns the computer in each case, who pays for idle time,…

## Multi-agent orchestration: OpenAI Agents SDK vs CrewAI vs AutoGen vs Agent Framework vs LangGraph

res-e21fc870188126d55ad4 · 1 file · extracted · source excerpt

comparisons/multi-agent-orchestration.md

Orchestration is the layer that coordinates several AI agents working on one job: who acts next, what they share, and what happens when a step fails. The five frameworks here answer that with genuinely different architectures, and the pick is expensive to get wrong because the coordination model shapes your whole…

## OpenClaw vs Hermes: the always-on personal-agent debate

res-1344eddcc374c6a1c54f · 1 file · extracted · source excerpt

comparisons/openclaw-vs-hermes.md

An always-on personal agent is a program that runs all day on your own machine, talks to you through the chat apps you already use (WhatsApp, Telegram, Slack, Discord), and keeps acting between your messages: watching inboxes, running scheduled jobs, remembering what you told it last month. OpenClaw and Hermes are…

## PULL\_REQUEST\_TEMPLATE.md

res-18813c86948efc57e661 · 1 file · extracted · source excerpt

.github/PULL\_REQUEST\_TEMPLATE.md

Below the bar today? Say so directly — promising projects get pinned to 🔭 On the radar instead of declined, and graduate as they grow.

## Repo notes for AI coding agents

res-6ebdb617a8104a7756d0 · 1 file · extracted · source excerpt

CLAUDE.md

All commits in this repo must be authored as:

## stack-auditor

res-598f37c4dc77a6339977 · 1 file · extracted · source metadata

agents/stack-auditor.md

Audits a codebase's AI agent stack against the live best-of-Agent-Harnesses dataset — finds which harnesses the repo uses, flags dead or graveyarded ones, and names live replacements. Use when the user asks "is my agent stack current", "audit my agent dependencies", or inherits an agent project of unknown vintage.

## Tags — cross-reference

res-07d23fc161f41038cbaf · 1 file · extracted · source excerpt

TAGS.md

\_Auto-generated from \`scripts/generate.py\`. 186 projects across 22 canonical tags. Edit projects in \`generate.py\` (not here) and rerun the script.\_

## Terminal coding agents: opencode vs Codex vs Gemini CLI vs crush vs goose

res-28112e2674c968624a8e · 1 file · extracted · source excerpt

comparisons/terminal-coding-agents.md

The most-asked pick in this list: \*"I want a turnkey coding agent in my terminal today."\* A terminal coding agent is a program you run in your shell that takes a plain-language request, then works in a loop: the model proposes an action (edit this file, run this command, search the repo), the tool executes it and…

## The agent harness landscape, in two charts

res-803f07e1fc1f4cc69791 · 1 file · extracted · source excerpt

landscape.md

Both charts plot every project in \[best-of-Agent-Harnesses\](README.md), a curated list of 186 agent harnesses: the runtimes that turn an AI model into a working agent. They regenerate from the list data on every weekly refresh, so what you see is current.

## The best AI agent harnesses in 2026, ranked by category

res-3be770da73bcb81dbb06 · 1 file · extracted · source excerpt

comparisons/best-ai-agent-harnesses-2026.md

These are the top three agent harnesses in each of the 12 categories of best-of-Agent-Harnesses, a hand-curated list of 186 harnesses re-ranked from live GitHub data every week; the stars below were captured 2026-12-13, and the page regenerates with every refresh.

## What changed in agent harnesses: 2026-12-13

res-df8b63e739c62db1c519 · 1 file · extracted · source excerpt

latest-changes.md

Changes to the best-of-Agent-Harnesses list since the 2026-12-06 refresh. The list now ranks 186 agent harnesses, and the star counts below come from GitHub on 2026-12-13.

## Why the harness matters more than the model

res-7af7e0ea4536f73fbd4e · 1 file · extracted · source excerpt

comparisons/why-the-harness-matters.md

The same model weights score about 30% on ARC-AGI-3 as a bare model and 95.5% inside a good harness, and that gap is the number agent builders keep quoting. This page collects who says the harness matters more than the model, what each of them measured, and what the claim does not mean.

## Write one AGENTS.md for every coding agent

res-af050dc544f1d253bce6 · 1 file · extracted · source excerpt

playbooks/one-agents-md-for-every-coding-agent.md

Write one briefing file that Codex, Claude Code, Cursor, OpenCode, Copilot, Gemini CLI, and Aider all read, test that each tool actually loaded it, and keep it short enough to help instead of hurt. You finish with the AGENTS.md template filled in for your repo.

## ⚙️ Change configuration

res-09c4fbea912050af0eea · 1 file · review · structure only

.github/ISSUE\_TEMPLATE/04\_change-configuration.md

Description pending.

Review — needs description

## ✏️ Update a project

res-c16ce46f91a9e444b88d · 1 file · review · structure only

.github/ISSUE\_TEMPLATE/02\_update-project.md

Description pending.

Review — needs description

## 🏷 Add or update a category

res-483856db523c47c6c9aa · 1 file · review · structure only

.github/ISSUE\_TEMPLATE/03\_update-category.md

Description pending.

Review — needs description

## 💬 Anything else?

res-703d7eea4d99dcbcf21f · 1 file · review · structure only

.github/ISSUE\_TEMPLATE/05\_anything-else.md

Description pending.

Review — needs description

