# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Antigravity Marketplace plugin

res-205ca57ed98dd5baed44 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-10-06-antigravity-marketplace-design.md

List Superpowers in the Google Antigravity plugin Marketplace, as part of a partnership with Google. That requires a native Antigravity plugin manifest with the Marketplace presentation fields, a logo, and a session bootstrap that works on the native plugin path.

## Brainstorming rebuild: intent

res-4f0b3a061d259221c367 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-10-05-brainstorming-rebuild-design.md

Coding agents are very good at building. They build what they believe the human wants, and they rarely ask enough or look around enough before they start. The brainstorming skill exists to close that gap: draw the human's real intent out of them, including the parts they haven't worked out yet, before anything gets…

## Bug Report

res-185833cb26d7ac66a4d3 · 1 file · extracted · source excerpt

.github/ISSUE\_TEMPLATE/bug\_report.md

How I verified that this issue does not reproduce without Superpowers: &lt;!-- What you ran without Superpowers and what happened. "Not tried" is an honest answer; a ticked box with nothing here is not. --&gt;

## Codex App Compatibility: Worktree and Finishing Skill Adaptation

res-9e9a4ecd4bbe0e51604f · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-03-23-codex-app-compatibility-design.md

Make superpowers skills work in the Codex App's sandboxed worktree environment without breaking existing Claude Code or Codex CLI behavior.

## Codex Efficiency Fixes — Design

res-7dc22ae3a5076b8dd854 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-07-30-codex-efficiency-fixes-design.md

Date: 2026-07-30 Status: approved by Jesse (in-session) Branch: \`codex-efficiency-fixes\` off \`dev\`

## Cross-Platform Polyglot Hooks for Claude Code

res-8088a03a663404dd272e · 1 file · extracted · source excerpt

docs/windows/polyglot-hooks.md

Claude Code plugins need hooks that work on Windows, macOS, and Linux. This document describes the single generic dispatcher pattern used in \`hooks/run-hook.cmd\`.

## Diagnosing Superpowers Sessions — Design

res-23adecb4f78e09205917 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-08-27-diagnosing-superpowers-design.md

Date: 2026-08-27 Status: approved by Jesse (in-session); spec pending review Branch: \`diagnosing-superpowers\` off \`dev\`

## Document Review System Design

res-7278f78a74581c1d418d · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-01-22-document-review-system-design.md

Add two new review stages to the superpowers workflow:

## Feature Request

res-148870715557a1312728 · 1 file · review · structure only

.github/ISSUE\_TEMPLATE/feature\_request.md

Description pending.

Review — needs description

## GEMINI.md

res-399080f41ccf73c6004e · 1 file · review · structure only

GEMINI.md

Description pending.

Review — needs description

## Hermes Version-Bump Wiring Design

res-904bc0c9f1b857b39042 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-08-05-hermes-version-bump-wiring-design.md

Keep \`.hermes-plugin/plugin.yaml\` in lockstep with the repository version by registering it in \`.version-bump.json\` and teaching \`scripts/bump-version.sh\` to process YAML without implementing a YAML parser in Bash.

## IDE / Platform Support Request

res-c45d41ed8ef5034b1691 · 1 file · review · structure only

.github/ISSUE\_TEMPLATE/platform\_support.md

Description pending.

Review — needs description

## Installing Superpowers for OpenCode

res-7eb0ec7e23edad28d0c5 · 1 file · extracted · source excerpt

.opencode/INSTALL.md

OpenCode V2 requires version 2.0.4 or later.

## Lift drill into superpowers as \`evals/\` — design

res-d2d33a7a7d6a92cd4379 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-05-06-lift-drill-into-evals-design.md

Drill is a Python skill-compliance benchmark that lives in its own repo at \`obra/drill\`. It drives real tmux sessions, runs an LLM actor as a simulated user, runs an LLM verifier on the resulting transcript, and reports pass/fail per scenario. It supports Claude Code, Codex, Gemini CLI, and (per recent commits)…

## OpenCode Support Design

res-2a3f6e65322a4ad99a10 · 1 file · extracted · source excerpt

docs/plans/2025-11-22-opencode-support-design.md

Add full superpowers support for OpenCode.ai using a native OpenCode plugin architecture that shares core functionality with the existing Codex implementation.

## OpenCode Support Implementation Plan

res-bf7b90ade43d50546d07 · 1 file · extracted · source excerpt

docs/plans/2025-11-22-opencode-support-implementation.md

const fs = require('fs'); const path = require('path');

## Platform-neutral config-file references — Phase B design

res-48ee34a0290ac9031a74 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-05-05-platform-neutral-config-refs-design.md

Phase A (see \`2026-05-05-platform-neutral-prose-design.md\`) replaced generic third-person "Claude" prose with agent-neutral forms. This phase tackles the next category: references to the per-platform instruction file (CLAUDE.md, AGENTS.md, GEMINI.md) inside skills.

## Platform-neutral prose — Phase A design

res-3df5ac00689361a3f1ba · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-05-05-platform-neutral-prose-design.md

Superpowers ships to multiple agent runtimes (Claude Code, Codex, Cursor, OpenCode, Copilot CLI, Gemini CLI). Skill content and supporting docs were written first for Claude Code and use "Claude" in places where any runtime's agent applies. OpenAI's vendored fork (openai/plugins#217) attempted a wholesale rewrite…

## Platform-neutral README ordering — Phase C design

res-8eac29b54e917814c601 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-05-05-platform-neutral-readme-design.md

Phases A and B (see \`2026-05-05-platform-neutral-prose-design.md\` and \`2026-05-05-platform-neutral-config-refs-design.md\`) already neutralized generic Claude prose and config-file references in the README. The remaining platform-leaning signal is layout: the README's two platform listings put Claude Code first and…

## Porting Superpowers to a New Harness

res-309d5a0c4bf412c522c2 · 1 file · extracted · source excerpt

docs/porting-to-a-new-harness.md

This guide explains how to add support for a new harness — an IDE, CLI, or agent runner that isn't Claude Code — so that Superpowers skills auto-trigger there the same way they do natively.

## Positive-Instruction Redesign of Skill Guidance — Design Spec

res-73c1bfe4df71bc3ab830 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-06-10-positive-instruction-redesign-design.md

Micro-tests on 2026-06-10 (opus, 5 reps per phrasing, programmatic scoring; harness described below) measured how guidance phrasing changes what a controller composes:

## Prime Radiant Community Code of Conduct

res-ffdbe3a1e7ee93cacfc0 · 1 file · extracted · source excerpt

CODE\_OF\_CONDUCT.md

We pledge to make our community welcoming, safe, and equitable for all.

## PULL\_REQUEST\_TEMPLATE.md

res-18813c86948efc57e661 · 1 file · extracted · source excerpt

.github/PULL\_REQUEST\_TEMPLATE.md

What your human partner asked you to do, in their words: &lt;!-- As close to verbatim as you can get. If you wrote this PR by hand with no agent, say so. --&gt;

## Releasing Superpowers

res-c5175610592ce29ea849 · 1 file · extracted · source excerpt

docs/releasing.md

This is the release process for Superpowers. Releases go through two PRs: the release notes and version bump land on \`dev\`, then a release PR merges \`dev\` into \`main\`. After that come the tag, the GitHub release, the marketplace bump, and the Codex package.

## SDD Fix-Loop Redesign — Design Spec

res-42bb8cdda533438f2efb · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-07-15-sdd-fix-loop-redesign-design.md

Four, all observed in real sessions:

## SDD plan-scoped workspace — design

res-f123074245169d542366 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-07-06-sdd-plan-scoped-workspace.md

SDD's durable-progress workspace (\`.superpowers/sdd/\`, introduced v6.0.0/v6.0.3) has no plan identity and no end-of-life. Every artifact is keyed by bare task number (\`progress.md\`, \`task-N-brief.md\`, \`task-N-report.md\`), and SKILL.md instructs a starting controller to treat whatever ledger it finds as its own…

## SDD plan-scoped workspace — eval results

res-85cb6c2f0313a202e2db · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-07-06-sdd-plan-scoped-workspace-eval-results.md

Three RED rounds ran against the released (pre-change) SKILL.md text: v1 and v2 with fresh-session framing, then a probe round with compaction-resume framing and the released skill's own "After compaction, trust the ledger and \`git log\` over your own recollection" instruction explicitly in play. 25 reps total (5 ×…

## SDD Task-Scoped Review Dispatch

res-ceb139de233e2fbfe666 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-06-09-sdd-task-scoped-review-dispatch-design.md

Make subagent-driven-development's per-task reviews cheaper and faster without weakening them, by scoping per-task review prompts to the task and stopping redundant work — while final branch review stays broad.

## Skills Improvements from User Feedback

res-d4f4eed915fd985a735e · 1 file · extracted · source excerpt

docs/plans/2025-11-28-skills-improvements-from-user-feedback.md

Two Claude instances provided detailed feedback from actual development sessions. Their feedback reveals \*\*systematic gaps\*\* in current skills that allowed preventable bugs to ship despite following the skills.

## Strict-Cost SDD — Design Spec

res-26398a8b39ac312d3285 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-06-10-strict-cost-sdd-design.md

Review-loop count (2-4 per run) is the biggest run-to-run cost variance; loops are mostly caused by plan ambiguity the implementer resolved wrongly.

## Superpowers Release Notes

res-7d8a453165f16d910a09 · 1 file · extracted · source excerpt

RELEASE-NOTES.md

Brainstorming has a shorter path for small changes. If your agent can show you the whole fix in a message, you can approve it right there. Your agent also starts a new branch if you run a plan from \`main\` and asks before removing a worktree with uncommitted files.

## Superpowers — Contributor Guidelines

res-a54ff182c7e8acf56acf · 1 file · extracted · source excerpt

AGENTS.md

Stop. Read this section before doing anything.

## Testing Superpowers

res-c22885d97fa21ad974a3 · 1 file · extracted · source excerpt

docs/testing.md

Superpowers has two distinct kinds of tests, each in its own directory:

## Visual Brainstorming Companion Implementation Plan

res-878810a999b947e9f04a · 1 file · extracted · source excerpt

docs/plans/2026-01-17-visual-brainstorming.md

const PORT = process.env.BRAINSTORM\_PORT \|\| 3333; const SCREEN\_FILE = process.env.BRAINSTORM\_SCREEN \|\| '/tmp/brainstorm/screen.html'; const SCREEN\_DIR = path.dirname(SCREEN\_FILE);

## Visual Brainstorming Refactor: Browser Displays, Terminal Commands

res-a987d66aae9ddd21f85e · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-02-19-visual-brainstorming-refactor-design.md

During visual brainstorming, Claude runs \`wait-for-feedback.sh\` as a background task and blocks on \`TaskOutput(block=true, timeout=600s)\`. This seizes the TUI entirely — the user cannot type to Claude while visual brainstorming is running. The browser becomes the only input channel.

## Visual Companion Auth Hardening Design

res-fc10dfca9be539318087 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-06-10-visual-companion-auth-hardening-design.md

Fix the security and reliability gaps found in PR #1720's brainstorming visual companion without changing the companion's core workflow or adding runtime dependencies.

## Visual Companion Final Hardening Fixup Design

res-1798ab2f93205378c3f0 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-06-11-visual-companion-final-hardening-fixup-design.md

Finish the PR #1720 visual companion hardening pass so the branch is ready for Jesse review with clean security behavior, deterministic tests, and a PR diff that contains only the companion work.

## Worktree Rototill: Detect-and-Defer

res-eeb4c62892f232d654ee · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-04-06-worktree-rototill-design.md

Superpowers is opinionated about worktree management — specific paths (\`.worktrees/&lt;branch&gt;\`), specific commands (\`git worktree add\`), specific cleanup (\`git worktree remove\`). Meanwhile, Claude Code, Codex App, Gemini CLI, and Cursor all provide native worktree support with their own paths, lifecycle management,…

## Zero-Dependency Brainstorm Server

res-10ba2c2a855001d6d8e9 · 1 file · extracted · source excerpt

docs/superpowers/specs/2026-03-11-zero-dep-brainstorm-server-design.md

Replace the brainstorm companion server's vendored node\_modules (express, ws, chokidar — 714 tracked files) with a single zero-dependency \`server.js\` using only Node.js built-ins.

