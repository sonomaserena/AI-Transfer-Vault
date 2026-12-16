# Editorial backlog

Future editorial work, recorded at project closeout on 2026-12-16. None of it blocks discovery or retrieval. It's what turns structurally verified records into reviewed ones. Nothing here is scheduled or authorized; take items up as editorial time allows.

## Semantic review of the execution research libraries

The 24 libraries in acp-agent-engineering passed the compiler's structural checks, and each was reproduced by an independent recompile. Nobody has yet read their records and confirmed what the excerpts say. Each library's `REVIEW.md` lists the records the compiler flagged, 390 in all. Most need a one-line description of what a file is for. A reviewed description goes in the library's `enrichment.json`, after which the library is recompiled and its folder replaced whole, as the [collection page](../AGENT-ENGINEERING.md#compiled-libraries) describes.

| ID | Repository | Flagged records | Semantic review | Review list |
|---|---|---:|---|---|
| EX-01 | cloudflare/agents | 2 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/cloudflare/agents/REVIEW.md) |
| EX-02 | cloudflare/mcp | 23 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/cloudflare/mcp/REVIEW.md) |
| EX-03 | cloudflare/sandbox-sdk | 29 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/cloudflare/sandbox-sdk/REVIEW.md) |
| EX-04 | github/gh-aw | 2 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/github/gh-aw/REVIEW.md) |
| EX-05 | openai/codex-action | 8 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/openai/codex-action/REVIEW.md) |
| EX-06 | anthropics/claude-code-action | 25 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/anthropics/claude-code-action/REVIEW.md) |
| EX-07 | oraios/serena | 8 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/oraios/serena/REVIEW.md) |
| EX-08 | SWE-agent/SWE-agent | 4 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/SWE-agent/SWE-agent/REVIEW.md) |
| EX-09 | SWE-agent/mini-swe-agent | 8 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/SWE-agent/mini-swe-agent/REVIEW.md) |
| EX-10 | Aider-AI/aider | 2 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/Aider-AI/aider/REVIEW.md) |
| EX-11 | tree-sitter/tree-sitter | 3 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/tree-sitter/tree-sitter/REVIEW.md) |
| EX-12 | scip-code/scip | 14 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/scip-code/scip/REVIEW.md) |
| EX-13 | temporalio/temporal | 4 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/temporalio/temporal/REVIEW.md) |
| EX-14 | modelcontextprotocol/ext-tasks | 50 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/modelcontextprotocol/ext-tasks/REVIEW.md) |
| EX-15 | agentclientprotocol/agent-client-protocol | 4 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/agentclientprotocol/agent-client-protocol/REVIEW.md) |
| EX-16 | agentclientprotocol/codex-acp | 22 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/agentclientprotocol/codex-acp/REVIEW.md) |
| EX-17 | agentclientprotocol/claude-agent-acp | 71 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/agentclientprotocol/claude-agent-acp/REVIEW.md) |
| EX-18 | e2b-dev/E2B | 2 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/e2b-dev/E2B/REVIEW.md) |
| EX-19 | e2b-dev/runtime | 2 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/e2b-dev/runtime/REVIEW.md) |
| EX-20 | harbor-framework/terminal-bench | 0 | no flagged records | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/harbor-framework/terminal-bench/REVIEW.md) |
| EX-22 | promptfoo/promptfoo | 3 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/promptfoo/promptfoo/REVIEW.md) |
| EX-23 | langfuse/langfuse | 101 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/langfuse/langfuse/REVIEW.md) |
| EX-24 | modelcontextprotocol/inspector | 2 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/modelcontextprotocol/inspector/REVIEW.md) |
| EX-25 | open-policy-agent/opa | 1 | open | [REVIEW.md](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/library/compiled/agent-engineering/open-policy-agent/opa/REVIEW.md) |

Start with the small ones, which can be cleared in a sitting. EX-23 Langfuse (101) and EX-17 Claude Agent ACP (71) are mostly external links and source files without descriptions.

## Rights review

- **EX-21 TUA-Bench** is CC-BY-NC-4.0 and held as a link only. Any use beyond citation needs a use-specific review first.
- The batch's [rights record](https://github.com/sonomaserena/acp-agent-engineering/blob/45b47b84ee62c60c5a409a396c3c35c4363e9331/catalog/execution-research/RIGHTS.md) is a scope review, not a legal opinion. Its per-entry review triggers, such as nested licenses, notices and fixtures, were handled by excluding material, not by clearing it.

## Hub summaries to refresh

[library/views/changes.json](../../library/views/changes.json) queues AGENTS.md, CLAUDE.md, README.md and `catalog/` as changed. Their stored summaries predate the Cookbook-freeze edits and the re-pin. Update the notes in `library/updates.json` and refresh the views.

## Known small discrepancies

- acp-agent-engineering's `satellite.json` still gives the compiler `engine_tree` as `70255d34…`, which is the tree of the engine's `compiler/` folder. The hub manifest now gives the commit's root tree, `dea6007f…` (see [the reconciliation note](COMPILER-PROVENANCE-RECONCILIATION.md)). Correct the satellite's copy at its next authorized change.
- The manifest's top-level `status` sentence still describes the Phase 2 integration branch.
