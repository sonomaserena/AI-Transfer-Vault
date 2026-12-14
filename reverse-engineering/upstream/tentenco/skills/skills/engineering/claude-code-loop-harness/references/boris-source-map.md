# Boris Cherny source map

Research cutoff: 2026-08-23. Product details change quickly; verify current Claude Code documentation before execution.

## First-party and primary sources

### @Scale fireside chat, 2026-06-19

- Video: https://www.youtube.com/watch?v=Z47vatpsGPI
- Event page: https://atscaleconference.com/videos/fireside-chat-with-boris-cherny-head-of-claude-code/
- Around 09:31–10:12, Boris describes an abstraction ladder: source code is analogous to statements, an agent run to a function, and loops to higher-order functions. Agents increasingly prompt agents that write code.
- Around 10:38–11:00, he contrasts manually doing code review, asking one agent to review, and running an agent in a loop to review continuously. He gives feedback-to-PR loops as another example.
- This is conceptual evidence for loop engineering, not a complete private harness specification.

### Y Combinator interview, 2026-07-27

- Video: https://www.youtube.com/watch?v=qyPCVqFUyDo
- Around 20:40–24:21, Boris says verification is the most important commonly missed ingredient: give the model a hard task, a way to verify along the way, observe empirically where it struggles, and add prompt/skill/tool/context only for demonstrated failures. He warns against over-specifying the method.
- Around 25:07–30:01, he distinguishes Dynamic Workflows from loops and Routines. Dynamic Workflows use staged fan-out, verification, summarization, and further fan-out. He describes the design as an “algebra for agents” with sequential and parallel composition and frames it as orchestration of test-time compute.
- He characterizes `/loop` as local cron-like repetition and Routines as the cloud analogue. Dynamic Workflows split one large finite task; loops/Routines repeat a task over time, usually without shared conversational context but potentially with shared memory.
- He estimates that one multi-week task may have spawned thousands or tens of thousands of agents, explicitly as a guess rather than a measured count.

### Sequoia AI Ascent / Training Data, 2026-05-05

- Video: https://www.youtube.com/watch?v=SlGRN8jh2RI
- Around 07:59–08:54, this gives the clearest primary account of Boris's personal loop inventory: he calls `/loop` local cron-like repeated scheduling and lists dozens of loops, including PR babysitting, CI health, and 30-minute feedback clustering, plus the distinction that Routines keep running in the cloud when the laptop closes.
- It also shows a mobile workflow with several top-level sessions, each potentially orchestrating more agents. A screen or spoken aggregate is not sufficient to infer the exact number of concurrent unique processes.

### Anthropic Dynamic Workflows announcement and documentation, 2026-05-28 onward

- Announcement: https://claude.com/blog/introducing-dynamic-workflows-in-claude-code
- Docs: https://code.claude.com/docs/en/workflows
- Anthropic says Claude dynamically writes JavaScript orchestration that runs tens to hundreds of subagents, independently cross-checks results, and keeps intermediate results in script variables rather than the main conversation.
- Current documented limits at the cutoff include up to 16 concurrent agents depending on CPUs and 1,000 agents total per run. Workflows can be inspected, paused, resumed within the same session, and saved for reuse.
- The Bun Zig-to-Rust example used hundreds of agents, two reviewers per file, and a build/test fix loop; Anthropic reports 750,000 lines, 99.8% of the existing suite passing, and eleven days from first commit to merge, while also noting it was not yet in production.

### Official scheduling documentation

- https://code.claude.com/docs/en/scheduled-tasks
- `/loop 5m <prompt>` uses a fixed cadence. `/loop <prompt>` allows a dynamic interval. Bare `/loop` runs a maintenance prompt or `.claude/loop.md`.
- `/loop` is session-scoped. Routines, Desktop scheduled tasks, or CI are the durable alternatives.

### Official agent taxonomy and goal documentation

- https://code.claude.com/docs/en/agents
- https://code.claude.com/docs/en/goal
- The documentation distinguishes subagents, agent view, agent teams, Dynamic Workflows, worktrees, `/batch`, `/goal`, `/loop`, and hooks. Treat them as composable but non-equivalent primitives.

### Boris's public X threads

- Personal multi-session workflow, 2026-01: https://x.com/bcherny/status/2007179832300581177
- Hidden/under-utilized Claude Code features, 2026-03-30: https://x.com/bcherny/status/2038454336355999749
- The latter publicly includes examples reported as `/loop 5m /babysit` and `/loop 30m /slack-feedback`. Because X thread retrieval can be incomplete, corroborate command behavior with the official scheduling docs.

## High-quality secondary reporting

- Fortune on reported personal fleet size: https://fortune.com/2026/06/08/anthropics-boris-cherny-creator-of-claude-code-says-there-are-days-he-manages-tens-of-thousands-of-ai-agents-at-once/
- TechCrunch on loops and the @Scale talk: https://techcrunch.com/2026/06/22/the-ai-world-is-getting-loopy/
- Traditional Chinese summary of the March X thread: https://www.inside.com.tw/article/40974-claude-code-boris-cherny-hidden-features-voice-scheduling-workflow-2026

Secondary summaries are useful for locating sources, but current official docs override their command syntax, limits, and taxonomy. For example, claims that `/batch` itself opens thousands of worktree agents conflict with current official documentation describing `/batch` as a packaged 5–30-agent pattern.

## Community discussion to preserve

- Hacker News Dynamic Workflows thread: https://news.ycombinator.com/item?id=48311705
- Reddit launch discussion: https://www.reddit.com/r/ClaudeCode/comments/1tq9pge/introducing_dynamic_workflows_in_claude_code/
- Reddit 120-agent discussion: https://www.reddit.com/r/ClaudeCode/comments/1tu2ah3/wow_120_agents/

Recurring positive reports:

- independent clean contexts help large audits and migrations
- script-held orchestration is more repeatable than asking a lead agent to remember every item
- adversarial verification filters false positives
- the progress view and durable receipts improve observability

Recurring criticisms:

- token and quota consumption can be extreme
- default fan-out may exceed the useful level
- large generated changes move the bottleneck to review and integration
- many agents can amplify correlated mistakes rather than create independence
- users confuse `/loop`, `/goal`, subagents, teams, workflows, and worktrees

Treat individual cost numbers and success stories as anecdotes, not benchmarks. Use them to derive pilot, telemetry, budget, isolation, and human-review requirements.

## Confidence boundaries

Confirmed publicly:

- Boris's abstraction-ladder and empirical-verification mindset
- his recurring loop examples
- the distinction between Dynamic Workflows and loops/Routines
- functional composition of sequential and parallel agents
- staged fan-out and independent verification
- public product behavior and documented limits

Inferred design pattern:

- frozen contracts, structured worker records, explicit budget ledgers, parent-only spawn authority, and human approval gates are conservative engineering additions derived from distributed-systems and safety concerns. Do not attribute these exact implementation details to Boris unless a source states them.

Unknown:

- the exact content of Boris's private loop prompts, all internal workflow scripts, production permission policies, budget thresholds, routing heuristics, and the measured unique-agent count behind every public estimate.
