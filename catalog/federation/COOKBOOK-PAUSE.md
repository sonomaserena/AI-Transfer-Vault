# Owner-directed Cookbook pause and ChatGPT connector validation

Decision: 2026-12-15 (Pacific). Owner requested that the Cookbook be handled as an independent research project and reconnected later.

## Operating state

- `a-common-place`: active public hub.
- `acp-agent-engineering`: active public satellite.
- `acp-openai-cookbook`: private frozen satellite; operational false.
- `a-place-of-inquiry`: planned private affiliate; not operational.

Later, on 2026-12-16, the owner activated A Place of Inquiry as a public research affiliate. See [its activation record](A-PLACE-OF-INQUIRY-ACTIVATION.md). The Cookbook pause is unchanged.

Preserve all pinned commits, source paths, IDs, fingerprints, public upstream references, historical evidence and private source material. Do not search, refresh, import into or retrieve from the frozen member as part of routine active-library work, including via legacy topic and addition records. Explicit owner-directed research may use historical references with appropriate access. Reactivation is a separate decision. This is a routing policy, not an access-control mechanism or a purge of existing catalog records.

## Independent connector smoke test

Performed by regular ChatGPT using its connected GitHub file retrieval tools. The session had prior conversational knowledge of the federation; this is not the blind fresh-session acceptance test. No shell checkout, additional model API, paid infrastructure, or execution of upstream instructions was used.

Hub read at `2158077e77cf08ad4d2e0c4f26b72b58820c16c4`; Agent Engineering read at `9925f632ee144082699c78abb30a19e57f6cd65b`.

| Test | Discovery path | Retrieved source | Blob SHA | Result |
|---|---|---|---|---|
| T1 | AGENTS → manifest → intents INT-11 → agent member index | [Deep Agents START](https://github.com/sonomaserena/acp-agent-engineering/blob/9925f632ee144082699c78abb30a19e57f6cd65b/library/compiled/agent-engineering/langchain-ai/deepagents/START.md) | 75119ed9061b42ea910e2f03b82f860c2746d99a | Retrieved |
| T1 | same | [Best of Agent Harnesses START](https://github.com/sonomaserena/acp-agent-engineering/blob/9925f632ee144082699c78abb30a19e57f6cd65b/library/compiled/agent-engineering/RyanAlberts/best-of-Agent-Harnesses/START.md) | 0f378efc23919c9dd78f1b50067a493f0d75e3bd | Retrieved |
| T2 | INT-12 → R16 skill shard | [Skill Creator](https://github.com/sonomaserena/acp-agent-engineering/blob/9925f632ee144082699c78abb30a19e57f6cd65b/extracted/agent-engineering/anthropics/skills/skills/skill-creator/SKILL.md) | 65b3a402dbd09b8e83f9d637c6b553875189085c | Retrieved |
| T2 | INT-12 → R16 skill shard | [MCP Builder](https://github.com/sonomaserena/acp-agent-engineering/blob/9925f632ee144082699c78abb30a19e57f6cd65b/extracted/agent-engineering/anthropics/skills/skills/mcp-builder/SKILL.md) | d61a9056202a0f8b2d064c896e62f415c45b1bf1 | Retrieved |
| T2 | INT-12 → R15 skill shard | [Plugin Creator](https://github.com/sonomaserena/acp-agent-engineering/blob/9925f632ee144082699c78abb30a19e57f6cd65b/extracted/agent-engineering/openai/skills/skills/.system/plugin-creator/SKILL.md) | 5108f549a7d6f93eb4b80dc9990bbd966157330a | Retrieved |
| T5 | hub engineering topic | [Superpowers TDD](https://github.com/sonomaserena/a-common-place/blob/2158077e77cf08ad4d2e0c4f26b72b58820c16c4/extracted/superpowers--13500a9df3ae/contents/superpowers/skills/test-driven-development/SKILL.md) | 46838cc9e893c06259e3bdad0fc2425b36242f15 | Retrieved |

Read first 20 lines of each target. T1 verifies guide retrieval, not execution of the underlying harness. T2 and T5 verify source retrieval, not skill behavior. Cookbook tests T3/T4/T6 and signed-out access are deferred; no attempt to access private source files was made. T7 absence, T8 exhaustive no-route and a blind fresh-session test remain unverified independently. Historical Phase 2 test results remain intact.

## Phase 3 gate

Original public acquisition branch `claude/exciting-wozniak-tkedk7` at `c68a2388d691a2d9112378908494d81c6e55ab6c` remains intact. Its unresolved rights exposure persists; private satellite visibility alone does not eliminate it. Before retirement: repoint satellite README references with owner authority, produce a recoverable private backup of all seven commits, verify restoration and tree integrity, and obtain explicit deletion authority. Do not publish a recovery bundle on a public release. Deletion does not guarantee GitHub purges all previously reachable objects. No rights clearance is inferred.

## Phase 4 and acquisitions

The manifest already defines assessment triggers and the zero-additional-cost rule. Establish a standing intake procedure before the queued 25-repository import. Evaluate upstream revision, licensing (including third-party assets), storage, utility, duplicate holdings, placement and retrieval evidence. Uncertain redistribution rights default to a pinned external reference. No additional repositories, paid infrastructure, schedules, changes to Repository Compiler, or A Place of Inquiry activation in this continuation. No acquisitions have been started.
