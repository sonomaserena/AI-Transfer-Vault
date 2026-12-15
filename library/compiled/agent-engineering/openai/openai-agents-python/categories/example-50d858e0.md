# Example

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## agents-example-docker-provider

res-e253ff77ad371cd61eb3 · 3 files · extracted · source metadata

examples/sandbox/external\_provider/pyproject.toml

An educational external sandbox client for the OpenAI Agents SDK

## Call an A2A agent

res-3bd0bdc1218cf28a960b · 17 files · extracted · source excerpt

examples/a2a/client/README.md

These examples use an A2A 1.0 JSON-RPC warehouse on loopback. The direct client examples need no model. The tool examples use the OpenAI API. The warehouse uses the official SDK's server routes and implements only the three operations used here. It keeps simulated tasks in memory for one user. A recount stays…

## Cloud Sandbox Extension Examples

res-667a9cd5043bedf24719 · 9 files · extracted · source excerpt

examples/sandbox/extensions/README.md

These examples are for manual verification of the cloud sandbox backends that live under \`agents.extensions.sandbox\`.

## Common agentic patterns

res-d5e264553b8b082b4543 · 20 files · extracted · source excerpt

examples/agent\_patterns/README.md

This folder contains examples of different common patterns for agents.

## Credit Note Example Repo

res-fafc5ed31bc5d9897402 · 4 files · extracted · source excerpt

examples/sandbox/docs/repo/README.md

This tiny repo exists to support \`examples/sandbox/docs/coding\_task.py\`.

## credit-note-fixer

res-063bd3561921b2bba3d0 · 1 file · review · source metadata

examples/sandbox/docs/skills/credit-note-fixer/SKILL.md

Fix the tiny credit-note formatting bug and rerun the exact targeted test command.

Review — unreviewed skill role

## csv-workbench

res-65dec67c526d1d7c23ef · 2 files · review · source metadata

examples/tools/skills/csv-workbench/SKILL.md

Analyze CSV files in /mnt/data and return concise numeric summaries.

Review — unreviewed skill role

## Custom HTTP Client Factory Example

res-092f5c65ede2ae8310e5 · 3 files · extracted · source excerpt

examples/mcp/streamablehttp\_custom\_client\_example/README.md

This repository example targets MCP Python SDK v2 and \`httpx2\`. The command below uses an isolated environment because the repository locks MCP v1 for Blaxel. The Agents SDK client itself supports MCP v1 with \`httpx\` and MCP v2 with \`httpx2\`.

## Dataroom metric extract

res-53948fc562b16084bc84 · 5 files · extracted · source excerpt

examples/sandbox/tutorials/dataroom\_metric\_extract/README.md

Extract financial metrics from a synthetic 10-K packet, write the resulting table as CSV or JSONL, then validate the generated artifact with a deterministic eval script.

## Dataroom Q&amp;A

res-f9a9bab9369a87bb7003 · 3 files · extracted · source excerpt

examples/sandbox/tutorials/dataroom\_qa/README.md

Answer grounded financial questions over a synthetic 10-K packet.

## Decisions API recipes

res-2992c9c4b2069db9bef0 · 4 files · extracted · source excerpt

examples/decisions/README.md

These examples compose the native \`AsyncOpenAI.decisions.create()\` client with existing Agents SDK APIs. They do not add a Decisions model adapter or a generic risk policy.

## External sandbox provider package

res-cfd455f3eeac7bf6713c · 1 file · extracted · source excerpt

examples/sandbox/external\_provider/README.md

This directory is a separately installable Python distribution. It demonstrates importing a client from outside \`agents\`, registering package-specific options through subclass creation, and passing the client to \`SandboxRunConfig\`. It has no entry-point registration and does not patch the SDK's import namespace.

## Financial Research Agent Example

res-8ad847cf96ebc00fd288 · 12 files · extracted · source excerpt

examples/financial\_research\_agent/README.md

This example shows how you might compose a richer financial research agent using the Agents SDK. The pattern is similar to the \`research\_bot\` example, but with more specialized sub‑agents and a verification step.

## GPT-Live with an Agents SDK specialist

res-b4e8fbc30ff5cf013f85 · 10 files · extracted · source excerpt

examples/live/app/README.md

This local browser example uses GPT-Live-1.1, an Agents SDK order specialist, and hosted web search to demonstrate speech-triggered standby, multilingual conversation, and Responses delegation.

## Healthcare support

res-fe8c92afbf444a9245e3 · 30 files · extracted · source excerpt

examples/sandbox/healthcare\_support/README.md

This example shows how to build a healthcare support workflow with Agents SDK using both standard agents and a sandbox agent. The scenario is intentionally synthetic and generic: a patient asks a billing or coverage question, the workflow checks local records, inspects policy documents in an isolated sandbox…

## MCP Filesystem Example

res-d1d086efb3c32225406d · 5 files · extracted · source excerpt

examples/mcp/filesystem\_example/README.md

This example uses the \[filesystem MCP server\](https://github.com/modelcontextprotocol/servers/tree/main/src/filesystem), running locally via \`npx\`.

## MCP get\_all\_mcp\_tools Example

res-b4c63f4b8b1c4ad4b8dd · 4 files · extracted · source excerpt

examples/mcp/get\_all\_mcp\_tools\_example/README.md

Python port of the JS \`examples/mcp/get-all-mcp-tools-example.ts\`. It demonstrates:

## MCP Git Example

res-1335a417df9dbee5215b · 2 files · extracted · source excerpt

examples/mcp/git\_example/README.md

This example uses the \[git MCP server\](https://github.com/modelcontextprotocol/servers/tree/main/src/git), running locally via \`uvx\`.

## MCP Manager Example (FastAPI)

res-5fc754011e439ecd1f0c · 4 files · extracted · source excerpt

examples/mcp/manager\_example/README.md

This repository example targets MCP Python SDK v2. The command below uses an isolated environment because the repository locks MCP v1 for Blaxel. The Agents SDK client itself supports both MCP v1 and v2.

## MCP Prompt Server Example

res-6fc9cc6c7c6c00755147 · 3 files · extracted · source excerpt

examples/mcp/prompt\_server/README.md

This repository example targets MCP Python SDK v2 and is intended to run with the repository's locked development environment. The Agents SDK client itself supports both MCP v1 and v2.

## MCP SSE Example

res-48576522895db240209e · 3 files · extracted · source excerpt

examples/mcp/sse\_example/README.md

This repository example targets MCP Python SDK v2. The command below uses an isolated environment because the repository locks MCP v1 for Blaxel. The Agents SDK client itself supports both MCP v1 and v2.

## MCP SSE Remote Example

res-caa8c2afc24b90e66a81 · 2 files · extracted · source excerpt

examples/mcp/sse\_remote\_example/README.md

Python port of the JS \`examples/mcp/sse-example.ts\`. By default it starts the bundled local SSE MCP server and lets the agent use those tools. Set \`MCP\_SSE\_REMOTE\_URL\` to try a compatible remote SSE server instead.

## MCP Streamable HTTP Example

res-b572f29691664d5f0cf9 · 3 files · extracted · source excerpt

examples/mcp/streamablehttp\_example/README.md

This repository example targets MCP Python SDK v2. The command below uses an isolated environment because the repository locks MCP v1 for Blaxel. The Agents SDK client itself supports both MCP v1 and v2.

## MCP Streamable HTTP Remote Example

res-5d4399f65425ba76a4f5 · 2 files · extracted · source excerpt

examples/mcp/streamable\_http\_remote\_example/README.md

Python port of the JS \`examples/mcp/streamable-http-example.ts\`. It connects to DeepWiki over the Streamable HTTP transport (\`https://mcp.deepwiki.com/mcp\`) and lets the agent use those tools.

## MCP Tool Filter Example

res-94049ed8ec9400d8fe67 · 4 files · extracted · source excerpt

examples/mcp/tool\_filter\_example/README.md

Python port of the JS \`examples/mcp/tool-filter-example.ts\`. It shows how to:

## Model provider examples

res-11bfa1ecb9e35d9c945d · 8 files · extracted · source excerpt

examples/model\_providers/README.md

The examples in this directory show how to route models through adapter layers such as LiteLLM and any-llm. The default examples all use OpenRouter so you only need one API key:

## NASA Spending Text-to-SQL Agent

res-7d6354ef33c4a99d5670 · 8 files · extracted · source excerpt

examples/sandbox/extensions/daytona/usaspending\_text2sql/README.md

Multi-turn conversational agent that translates natural-language questions about NASA federal spending into SQL queries, executes them against a local SQLite database, and returns structured tabular results.

## playwright

res-2694bbf720ce567906fb · 1 file · review · source metadata

examples/sandbox/tutorials/vision\_website\_clone/skills/playwright/SKILL.md

Use when the task requires capturing or automating a real browser from the terminal.

Review — unreviewed skill role

## prior-auth-packet-builder

res-c40625f1fb1dfcafd93a · 1 file · review · source metadata

examples/sandbox/healthcare\_support/skills/prior-auth-packet-builder/SKILL.md

Build a concise prior authorization packet from local case files and payer policy docs.

Review — unreviewed skill role

## Realtime Demo App

res-9e2a9ddaa6f0accab114 · 9 files · extracted · source excerpt

examples/realtime/app/README.md

A web-based realtime voice assistant demo with a FastAPI backend and HTML/JS frontend.

## Realtime Twilio Integration

res-d429eee5c89623b59ab4 · 5 files · extracted · source excerpt

examples/realtime/twilio/README.md

This example demonstrates how to connect the OpenAI Realtime API to a phone call using Twilio's Media Streams. The server handles incoming phone calls and streams audio between Twilio and the OpenAI Realtime API, enabling real-time voice conversations with an AI agent over the phone.

## Repo code review

res-2369bd1cc09a9a6f5aa6 · 4 files · extracted · source excerpt

examples/sandbox/tutorials/repo\_code\_review/README.md

Review a small public git repository, run its tests, leave line-level review comments in the structured output, and write a patch-oriented review artifact.

## Research bot

res-7f99b7b0bf045c4de615 · 13 files · extracted · source excerpt

examples/research\_bot/README.md

This is a simple example of a multi-agent research bot. To run it:

## Running the example suite

res-49aaa2819e35a856818e · 79 files · described · enrichment

examples/README.md

Explains how the examples are run: a repository runner and Make targets execute them, with filters passed through EXAMPLES\_ARGS.

## Sandbox examples

res-d6a1175bd14981b71e7f · 35 files · review · source excerpt

examples/sandbox/README.md

These examples show how to run agents with a managed workspace. Start with the small API examples when you want the smallest surface area, or use the tutorial scaffold when you want the shared layout for guided sandbox tutorials.

Review — unclassified file format

## Sandbox resume

res-b1b93276a2e858468c15 · 3 files · extracted · source excerpt

examples/sandbox/tutorials/sandbox\_resume/README.md

This example shows a small sandbox resume flow with \`AGENTS.md\` mounted in the sandbox and loaded into the agent instructions. It runs in two steps: first it builds the app and smoke tests it, then it serializes the sandbox session state, resumes the sandbox, and adds pytest coverage.

## setup.py

res-7d45fd1afa6332352796 · 1 file · review · structure only

examples/sandbox/tutorials/data/dataroom/setup.py

Description pending.

Review — needs description

## Static voice demo

res-c221c4d5d6bf96ca13ab · 4 files · extracted · source excerpt

examples/voice/static/README.md

This demo operates by capturing a recording, then running a voice pipeline on it.

## Streamed voice demo

res-392ff3c26d42c7749518 · 4 files · extracted · source excerpt

examples/voice/streamed/README.md

This is an interactive demo, where you can talk to an Agent conversationally. It uses the voice pipeline's built in turn detection feature, so if you stop speaking the Agent responds.

## Temporal Sandbox Agent

res-ab63dda2181e8f56e7ae · 7 files · review · source excerpt

examples/sandbox/extensions/temporal/README.md

A conversational coding agent that runs as a durable Temporal workflow with support for multiple sandbox backends (Daytona, Docker, E2B, local unix).

Review — unclassified file format

## Twilio SIP Realtime Example

res-c1df8abe6eb82a66339c · 5 files · extracted · source excerpt

examples/realtime/twilio\_sip/README.md

This example shows how to handle OpenAI Realtime SIP calls with the Agents SDK. Incoming calls are accepted through the Realtime Calls API, a triage agent answers with a fixed greeting, and handoffs route the caller to specialist agents (FAQ lookup and record updates) similar to the realtime UI demo.

## Vision UI reproduction

res-7128516c283446e0daca · 4 files · extracted · source excerpt

examples/sandbox/tutorials/vision\_website\_clone/README.md

Use the sandbox \`view\_image\` tool to inspect a reference app screenshot, then reproduce the visible screen as a static HTML/CSS artifact. This is a narrow UI repro target for vision and screenshot-debugging; it is not a web-app scaffold.

