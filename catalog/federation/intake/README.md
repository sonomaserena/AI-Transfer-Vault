# AI execution research — 25-repository intake preflight

Status: staged for review. No source snapshots acquired or compiled. Source: owner-supplied AI_Execution_Research_Repositories(1).csv, rows 0–24. Hub base: 7659993e57f38b7ec977f2aa1ee3c08ea5c6d185.

## Evidence

- [E01-E05](execution-research-E01-E05.json)
- [E06-E10](execution-research-E06-E10.json)
- [E11-E15](execution-research-E11-E15.json)
- [E16-E20](execution-research-E16-E20.json)
- [E21-E25](execution-research-E21-E25.json)

All 25 upstream repository metadata records, pins, root license headers and recursive tracked-tree listings were retrieved. Each listing reports non-truncated; these measurements are observed Git blob path counts and raw byte sums, not packed or deduplicated storage. The API response sha for a commit-addressed tree request echoes the commit identifier in these records: do not treat it as a verified root tree object hash. Root tree identity must be checked independently when acquiring each snapshot. No full hub tree duplicate check was conducted; exact repository-name matching against the existing agent-engineering register and federation holdings returned 0 matches. E12 resolves to scip-code/scip; keep the requested sourcegraph/scip alias. The root-license header and asset-path pattern checks are screening only, not full rights clearance.

Observed aggregate: 68,987 tracked blob paths, 2.007 GB raw. 17 records trigger preliminary review by raw size, count or largest file; the manifest's packed-size threshold is distinct and unmeasured. E13 contains a submodule; its external contents are not counted.

## Proposed placements (all pending source and rights verification)

| ID | Resolved upstream | Blob paths | Raw MB | Proposed treatment |
|---|---|---:|---:|---|
| E01 | [cloudflare/agents](https://github.com/cloudflare/agents/tree/c0b41c0c2c0b839eb3232860bf87afc0134960d6) | 3492 | 36.33 | targeted scope review before copy |
| E02 | [cloudflare/mcp](https://github.com/cloudflare/mcp/tree/4fcda295372bafd01d275789751e1036dc55a3f8) | 2549 | 57.65 | targeted scope review before copy |
| E03 | [cloudflare/sandbox-sdk](https://github.com/cloudflare/sandbox-sdk/tree/61cac81b53334b314e4a4daf04486b9cee9b65c2) | 298 | 2.19 | small pilot candidate — full rights review required |
| E04 | [github/gh-aw](https://github.com/github/gh-aw/tree/852765c4acf8f1341fe5d410d0a4dde65f345c6a) | 13855 | 506.37 | pinned reference initially; consider selective licensed source acquisition after review |
| E05 | [openai/codex-action](https://github.com/openai/codex-action/tree/7c536bb5d85a1862fb9196883f1e73ac7f857114) | 33 | 3.96 | small pilot candidate — full rights review required |
| E06 | [anthropics/claude-code-action](https://github.com/anthropics/claude-code-action/tree/ea94c5a800710a9cf760c5eb9ba06f3a3d36851b) | 270 | 2.07 | small pilot candidate — full rights review required |
| E07 | [oraios/serena](https://github.com/oraios/serena/tree/15c49a362957deeb31adacabe482ec1e32b1667c) | 1224 | 9.73 | targeted scope review before copy |
| E08 | [SWE-agent/SWE-agent](https://github.com/SWE-agent/SWE-agent/tree/3ea751c087f32b16e039a2233dd6eefecef325d5) | 409 | 36.07 | targeted scope review before copy |
| E09 | [SWE-agent/mini-swe-agent](https://github.com/SWE-agent/mini-swe-agent/tree/04d809ceab9df28f9adaed044884180159172930) | 221 | 1.53 | small pilot candidate — full rights review required |
| E10 | [Aider-AI/aider](https://github.com/Aider-AI/aider/tree/5dc9490bb35f9729ef2c95d00a19ccd30c26339c) | 691 | 77.74 | targeted scope review before copy |
| E11 | [tree-sitter/tree-sitter](https://github.com/tree-sitter/tree-sitter/tree/4f55ce652eca7bffe6239e3eb0cfc48940748796) | 705 | 4.74 | targeted scope review before copy |
| E12 | [scip-code/scip](https://github.com/scip-code/scip/tree/c3a4ab4db743a9bbd5a056edb79b5a0aa2394246) | 226 | 2.81 | small pilot candidate — full rights review required |
| E13 | [temporalio/temporal](https://github.com/temporalio/temporal/tree/d79f955886cd59b4dd5591698141fff3e60eaff6) | 4561 | 49.05 | targeted scope review before copy |
| E14 | [modelcontextprotocol/ext-tasks](https://github.com/modelcontextprotocol/ext-tasks/tree/09781e83a0ff0367b7df591ceb21ad9562d0e229) | 93 | 2.25 | small pilot candidate — full rights review required |
| E15 | [agentclientprotocol/agent-client-protocol](https://github.com/agentclientprotocol/agent-client-protocol/tree/2624ef67b53d50f4802a8a41b303b93501d45ed5) | 326 | 46.17 | targeted scope review before copy |
| E16 | [agentclientprotocol/codex-acp](https://github.com/agentclientprotocol/codex-acp/tree/1e3de7b654dba706d141ffb364b58dc25fa311ed) | 2020 | 6.98 | targeted scope review before copy |
| E17 | [agentclientprotocol/claude-agent-acp](https://github.com/agentclientprotocol/claude-agent-acp/tree/4443eb471401a3669f69da85730a3e5da8800524) | 467 | 8.71 | targeted scope review before copy |
| E18 | [e2b-dev/E2B](https://github.com/e2b-dev/E2B/tree/9012acf1c7816512a677ce4deb9b99c4f4acdf7f) | 1311 | 9.18 | targeted scope review before copy |
| E19 | [e2b-dev/runtime](https://github.com/e2b-dev/runtime/tree/d99bd4ed307e002c960d935778957426ac90f25f) | 3619 | 30.17 | targeted scope review before copy |
| E20 | [harbor-framework/terminal-bench](https://github.com/harbor-framework/terminal-bench/tree/8d13a232511b6eb7ce4e2b68ec0decd53df72cc5) | 4759 | 604.10 | pinned reference initially; consider selective licensed source acquisition after review |
| E21 | [facebookresearch/TUA-Bench](https://github.com/facebookresearch/TUA-Bench/tree/ab71bf8c88f09e98323b47b3980189bf88bc2eba) | 1981 | 97.78 | pinned reference initially; consider selective licensed source acquisition after review |
| E22 | [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo/tree/fe106340735f72245690793f6125a087002f72d2) | 5890 | 232.70 | pinned reference initially; consider selective licensed source acquisition after review |
| E23 | [langfuse/langfuse](https://github.com/langfuse/langfuse/tree/b113ad6592ede65ae8b206669edac98e7907db3f) | 9758 | 74.80 | pinned reference initially; consider selective licensed source acquisition after review |
| E24 | [modelcontextprotocol/inspector](https://github.com/modelcontextprotocol/inspector/tree/e2a07b2019bc885bc5a36b4a13eb3b37a0d87b0a) | 2074 | 25.85 | targeted scope review before copy |
| E25 | [open-policy-agent/opa](https://github.com/open-policy-agent/opa/tree/5774d2ab488d48f11f66dc1fa680ee19f1df4861) | 8155 | 77.56 | pinned reference initially; consider selective licensed source acquisition after review |

## Special review

- E04 GitHub Agentic Workflows and E20 Terminal-Bench contain individual files larger than 50 MB. E20 has many separately licensed benchmark tasks and a nearly 100 MB blob. Assess carefully; no bulk import yet.
- E21 TUA-Bench root license states CC BY-NC 4.0. Prefer pinned reference until intended use and dataset rights are resolved.
- E23 Langfuse root license lists enterprise directory carve-outs; no full public mirror. Inspect exact enterprise and other third-party scopes first.
- E07 Serena is per-component MIT and GPL-3.0-or-later; preserve applicable terms and review component boundaries.
- E24 MCP Inspector root license describes a MIT-to-Apache-2.0 transition; do not flatten its license to a single SPDX label without reading full terms.
- E01 has explicit third-party notices; E10 has numerous potential assets. E22 has vendor license files and many potential assets. E13 contains a Git submodule. All candidates require scope review.

## Next execution gate

The current shell cannot resolve github.com (git ls-remote failed). The connector can retrieve individual Git objects and recursive trees but a full byte-preserving import of this volume would require many tool calls, and no full checkout is available for Repository Compiler. A small pilot can establish exact tree-copy and compiler feasibility, or a separately approved one-off deterministic GitHub Actions job on an existing repository could supply a normal Git/Python runtime with no metered model inference. Confirm actual free-runner eligibility and scope before executing. Do not install or execute upstream code, use paid services, change visibility, touch the frozen Cookbook or retire the acquisition branch.

Proposed first pilot: E14 MCP ext-tasks (93 tracked blobs, ~2.25 MB raw) after asset and schema provenance review. E05 Codex Action is another low-file-count candidate but includes a large generated file. Neither is yet approved as an exact source snapshot.
