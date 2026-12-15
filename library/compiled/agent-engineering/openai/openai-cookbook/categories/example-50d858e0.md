# Example

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## agentic-commerce-openai-agentcore-payments

res-cbe245dfe0313cdcf54d · 33 files · extracted · source metadata

examples/partners/AWS/controlled\_agentic\_commerce\_with\_agentcore\_payments/pyproject.toml

Synthetic agentic-commerce Cookbook using the OpenAI Agents SDK and AgentCore Payments

## Agents API examples

res-00846ad88fddf2d9d33a · 4 files · extracted · source excerpt

examples/agents\_api/README.md

Complete applications and sandbox integrations for the Agents API. Each application README walks through the implementation and explains how to run it.

## Agents SDK Deployment Manager

res-cc8ec068d075ef989457 · 1 file · extracted · source excerpt

examples/agents\_sdk/deployment\_manager/README.md

Local control-plane app for running and observing Agents SDK demo projects.

## agents-api-cloudflare

res-5d733ef2ad2302bb967b · 7 files · review · structure only

examples/agents\_api/sandboxes/cloudflare/package.json

Description pending.

Review — needs description

## agents-api-webhook-vercel

res-76523c17353a43ca95dc · 7 files · review · structure only

examples/agents\_api/sandboxes/vercel/webhook\_managed/package.json

Description pending.

Review — needs description

## agents-sdk-deployment-manager

res-71aa700f6c9d444c3613 · 1 file · extracted · source metadata

examples/agents\_sdk/deployment\_manager/pyproject.toml

Local deployment manager for Agents SDK demos

## agents-sdk-deployment-manager-ui

res-300a0e6fefa50479d10a · 24 files · review · structure only

examples/agents\_sdk/deployment\_manager/package.json

Description pending.

Review — needs description

## Application-managed AWS Lambda MicroVM

res-0fb998944a7cf2238db1 · 6 files · extracted · source excerpt

examples/agents\_api/sandboxes/aws/application\_managed/README.md

You need Python 3.11+, \`uv\`, AWS credentials with Lambda MicroVMs access, and an \`OPENAI\_API\_KEY\` with Agents API access. Run these commands from the repository root:

## Application-managed Blaxel sandbox

res-74de9e3aa679450c8c09 · 2 files · extracted · source excerpt

examples/agents\_api/sandboxes/blaxel/application\_managed/README.md

The application creates an Agents API session and a Blaxel sandbox, starts \`codex exec-server\`, and asks the agent to turn \`brief.txt\` into \`plan.md\`. It prints the plan, deletes the sandbox, and deletes the session.

## Application-managed client delegation

res-ea7f733d64e528e1872f · 19 files · extracted · source excerpt

examples/audio/duplex\_voice\_agent\_evaluation/assistants/client/README.md

Configures GPT Live with \`session.delegation.type: "client"\`. This assistant owns transcript handoffs, backend conversation memory, application-tool execution, and \`session.commentary.append\` result injection.

## Application-managed Cloudflare sandbox

res-3d247ca99f0771cdcfe2 · 4 files · review · source excerpt

examples/agents\_api/sandboxes/cloudflare/application\_managed/README.md

The Python application creates an Agents API session and calls your Cloudflare Worker to start a sandbox. The Worker runs \`codex exec-server\` and returns the agent's generated \`plan.md\`. The application then destroys the sandbox and deletes the session. Provisioning is driven by the application, not webhooks.

Review — unclassified file format

## Application-managed Databricks Sandbox

res-49385871ffa8f681daf9 · 3 files · extracted · source excerpt

examples/agents\_api/sandboxes/databricks/application\_managed/README.md

Your application creates an Agents API session and a Databricks sandbox, starts \`codex exec-server\` in the sandbox, and runs one turn in which the agent writes a greeting file. The example reads the file back to verify, then stops the executor, deletes the session, and deletes the sandbox. The application drives…

## Application-managed Daytona sandbox

res-5f96e81b65c980bd4920 · 2 files · extracted · source excerpt

examples/agents\_api/sandboxes/daytona/application\_managed/README.md

The application creates an Agents API session and a Daytona sandbox, starts \`codex exec-server\`, and asks the agent to turn \`brief.txt\` into \`plan.md\`. It downloads the plan, deletes the sandbox, and deletes the session.

## Application-managed DigitalOcean sandbox

res-449989c7ede2b8610068 · 2 files · extracted · source excerpt

examples/agents\_api/sandboxes/digitalocean/application\_managed/README.md

The application creates an Agents API session and starts a DigitalOcean sandbox using the \`codex-agentapi\` template. The template runs \`codex exec-server\`; OpenAI runs the agent. The application downloads the generated \`plan.md\`, destroys the sandbox, and deletes the session.

## Application-managed Docker sandbox

res-e9152d2b3b7d1a7d3122 · 5 files · extracted · source excerpt

examples/agents\_api/sandboxes/docker/application\_managed/README.md

The application builds a local image, starts the executor, runs the agent against \`sample\_report.txt\`, and cleans up the container and API session.

## Application-managed E2B sandbox

res-fb36216716d5b03b762c · 2 files · extracted · source excerpt

examples/agents\_api/sandboxes/e2b/application\_managed/README.md

The application creates an Agents API session and an E2B sandbox, starts \`codex exec-server\`, and asks the agent to turn \`brief.txt\` into \`plan.md\`. It prints the plan, kills the sandbox, and deletes the session.

## Application-managed Modal sandbox

res-19bf62c1e09da3735278 · 4 files · extracted · source excerpt

examples/agents\_api/sandboxes/modal/application\_managed/README.md

The application builds an image remotely, starts a Modal sandbox, connects the executor, runs the agent against \`sample\_report.txt\`, and cleans up both resources.

## Application-managed OCI GenAI Sandbox

res-a3e28a659564f15a8b57 · 3 files · extracted · source excerpt

examples/agents\_api/sandboxes/oci/application\_managed/README.md

Your application creates an Agents API session and an OCI GenAI Sandbox, starts \`codex exec-server\`, and asks the agent to turn \`brief.txt\` into \`plan.md\`. It prints the plan, stops and deletes the sandbox, and deletes the session.

## Application-managed Vercel sandbox

res-cf62ee506a2ba84b302a · 2 files · extracted · source excerpt

examples/agents\_api/sandboxes/vercel/application\_managed/README.md

The application creates an Agents API session and a Vercel sandbox, starts \`codex exec-server\`, and asks the agent to turn \`brief.txt\` into \`plan.md\`. It prints the plan, destroys the sandbox, and deletes the session.

## Audio understanding diarization sample

res-e78f4de28bfcc94c0d7d · 22 files · extracted · source excerpt

examples/audio/diarization/sample/README.md

Send a recording to an audio understanding model, save its first transcript, and let it review uncertain passages with audio tools. The output contains words, anonymous speaker labels, and timestamps. Longer recordings run in consecutive windows, carrying voice examples forward to help preserve speaker labels.

## AWS Lambda MicroVMs

res-390860cd732ac71c01dd · 3 files · extracted · source excerpt

examples/agents\_api/sandboxes/aws/README.md

Use \[AWS Lambda MicroVMs\](https://docs.aws.amazon.com/lambda/latest/dg/microvms-getting-started.html) to run your agent's tools in your AWS account. OpenAI runs the agent harness; each MicroVM runs \`codex exec-server\` and holds the session's workspace files.

## Blaxel sandboxes

res-03306f85c5830ff1598b · 2 files · extracted · source excerpt

examples/agents\_api/sandboxes/blaxel/README.md

Run Agents API tasks with \`codex exec-server\` in Blaxel sandboxes:

## Blaxel webhook-managed sandbox

res-73bf5c39218d79f216cf · 4 files · extracted · source excerpt

examples/agents\_api/sandboxes/blaxel/webhook\_managed/README.md

A controller sandbox exposes a signature-verified FastAPI endpoint. It saves work to SQLite before returning \`200\`; one background worker starts session sandboxes. The queue survives controller process restarts, but not deletion of the controller.

## BLS

res-425af1f87653df792880 · 1 file · extracted · source metadata

examples/partners/harness\_aware\_plugin\_evals/.codex-home/marketplaces/cookbook-plugins/plugins/bls/.codex-plugin/plugin.json

BLS - Bureau of Labor Statistics plugin.

## BLS Plugin

res-3268ea37ffe861c4443d · 2 files · extracted · source excerpt

examples/partners/harness\_aware\_plugin\_evals/.codex-home/marketplaces/cookbook-plugins/plugins/bls/README.md

Connects Codex to the cookbook's BLS evaluation MCP server in \`.mcp.json\`.

## bootstrap-realtime-eval

res-ed96d3ed39a61a6093fd · 4 files · review · source metadata

examples/evals/realtime\_evals/skills/bootstrap-realtime-eval/SKILL.md

Bootstrap a new realtime eval folder inside this cookbook repo by choosing the right harness from examples/evals/realtime\_evals, scaffolding prompt/tools/data files, generating a useful README, and validating it with smoke, full eval, and test runs. Use when a user wants to start a new crawl, walk, or run realtime eval in this repository.

Review — unreviewed skill role

## Browser Realtime Translation Demo

res-2bebb7cc497437f26a5d · 1 file · extracted · source excerpt

examples/voice\_solutions/realtime\_translation\_guide/browser-translation-demo/README.md

This is a small browser demo for one-way live translation from tab audio. The server creates a short-lived OpenAI Realtime Translation client secret, and the browser uses WebRTC to send captured tab audio and play translated speech with captions.

## browser-realtime-translation-demo

res-262bbac36e7d999a4353 · 22 files · review · structure only

examples/voice\_solutions/realtime\_translation\_guide/browser-translation-demo/package.json

Description pending.

Review — needs description

## Build a ChatGPT plugin with the OpenAI Agents SDK and Amazon Bedrock AgentCore

res-04bce99d0e8c7973fd2f · 12 files · extracted · source excerpt

examples/partners/AWS/chatgpt\_agents\_sdk\_aws\_agentcore\_cookbook/README.md

In this cookbook, you'll build a private flight assistant for a fictional airline and learn how to connect ChatGPT to an OpenAI Agents SDK workflow backed by Amazon Bedrock. The sample \*\*Eliza Airlines\*\* flights use \`ELZ\` identifiers and sample data; the tools can search and report status, but cannot book, change,…

## Build a data analyst with the Agents API

res-6f9e826bc5e9fcb6c0d9 · 10 files · extracted · source excerpt

examples/agents\_api/apps/data\_analyst/README.md

Ask questions about your own business data. The agent finds relevant warehouse tables, checks metric definitions and past analyses, runs read-only SQL, and remembers useful corrections for future investigations.

## Build a Slack bot with the Agents API

res-03887d846a712e5c56e2 · 9 files · extracted · source excerpt

examples/agents\_api/apps/slack\_bot/README.md

Tag your bot in Slack to search conversations, investigate projects, analyze data, or prepare a GitHub pull request. Each Slack thread gets its own Agents API session and isolated workspace.

## Build an AI agent that can pay for APIs using AgentCore Payments

res-a493ea9b2f818a1c301f · 1 file · extracted · source excerpt

examples/partners/AWS/controlled\_agentic\_commerce\_with\_agentcore\_payments/README.md

An agent researching a supplier may need a paid risk report, a sanctions check, or current search results. The application must decide which services the agent can use, how much it can spend, and when a person must approve a purchase.

## Build an SRE agent for incident response

res-74414a0c9ffd3e581f2c · 17 files · extracted · source excerpt

examples/agents\_api/apps/sev\_bot/README.md

An incident alert opens a Slack thread in \`#oncall\`. The agent investigates production telemetry, GitHub pull requests and commits, AWS infrastructure, and similar past incidents. It posts its findings and asks a responder to approve any rollback.

## Bulk invoice and contract review

res-e98f9afdcb6a57d4ecde · 9 files · extracted · source excerpt

examples/agents\_api/apps/document\_review/README.md

Mount a folder of invoices and contracts alongside a reusable accounts-payable policy skill. A \`gpt-5.6-luna\` agent delegates each document to a specialist subagent, applies the discovered skill, writes individual reports plus a consolidated summary, and leaves every approval to a person.

## Bundled AMI recordings

res-cee9eabca042eb253f6d · 14 files · extracted · source excerpt

examples/audio/diarization/sample/samples/ami/README.md

These are the four eight-minute excerpts used by the cookbook, plus its 16-second worked-example clip. All files are mono, 16 kHz, 16-bit PCM WAV. Every WAV has a \`.reference.json\` file with the same stem.

## Case summary service

res-05e26e3d053dd893cf94 · 8 files · extracted · source excerpt

examples/agents\_sdk/sandboxed-code-migration/repo\_fixtures/case\_summary\_service/README.md

Small offline fixture for the sandboxed migration cookbook.

## chatgpt-agents-sdk-aws-agentcore-mcp-adapter

res-7fd8dc7c37603eeccc2e · 27 files · extracted · source metadata

examples/partners/AWS/chatgpt\_agents\_sdk\_aws\_agentcore\_cookbook/mcp-adapter/package.json

Typed MCP server backed by a local Agents SDK workflow with AWS-default tracing

## chatgpt-agents-sdk-aws-agentcore-runtime

res-57e822acfa3afcde9c1f · 45 files · extracted · source metadata

examples/partners/AWS/chatgpt\_agents\_sdk\_aws\_agentcore\_cookbook/runtime-agent/package.json

Local Agents SDK sample with AWS-default tracing and optional AgentCore evaluation

## chatgpt-agents-sdk-aws-agentcore-runtime

res-a46e2192df37d405d82a · 1 file · extracted · source metadata

examples/partners/AWS/chatgpt\_agents\_sdk\_aws\_agentcore\_cookbook/runtime-agent/pyproject.toml

OpenAI Agents SDK sample using Amazon Bedrock with AWS-default tracing

## chatgpt-interval-usage-limits

res-5d3d1ee158cfdfb99943 · 49 files · review · structure only

examples/chatgpt/daily\_usage\_limits/package.json

Description pending.

Review — needs description

## Cloudflare sandboxes

res-c4ee3dcfece77a923a35 · 1 file · extracted · source excerpt

examples/agents\_api/sandboxes/cloudflare/README.md

Choose who starts and reconnects the executor:

## Cloudflare webhook-managed sandbox

res-65b98de544d1a4ce002b · 4 files · review · source excerpt

examples/agents\_api/sandboxes/cloudflare/webhook\_managed/README.md

The Worker verifies the signature and persists a wakeup in a per-session Durable Object. Its alarm starts the Sandbox executor. Durable storage handles retries; the session ID identifies the sandbox, and an OS lock prevents duplicate executors.

Review — unclassified file format

## cookbook-daily-usage-limits-aws

res-467c1bf119731db0ef23 · 14 files · review · structure only

examples/chatgpt/daily\_usage\_limits/aws/package.json

Description pending.

Review — needs description

## Crawl harness

res-4aeb71b6fae2134baa55 · 23 files · extracted · source excerpt

examples/audio/duplex\_voice\_agent\_evaluation/crawl\_harness/README.md

CRAWL is a repeatable single-turn evaluation harness for GPT Live voice agents. It turns scenario text into reusable caller audio, sends one spoken request to the assistant, and grades the spoken response, delegation and tool behavior, and final application state.

## Crawl Harness

res-bcdd17ed502ec2118792 · 3 files · extracted · source excerpt

examples/evals/realtime\_evals/crawl\_harness/README.md

Deterministic single-turn replay for Realtime evals. This harness feeds fixed audio inputs to a Realtime session so you can compare runs with minimal variance. It is best for quick iteration and controlled comparisons.

## Customer Support Reply Bot

res-c29c28fcd0de7f1fe455 · 8 files · extracted · source excerpt

examples/agents\_sdk/sandboxed-code-migration/repo\_fixtures/support\_reply\_service/README.md

This tiny package drafts a support-agent reply with the OpenAI Python client.

## Databricks MCP Assistant (with React UI)

res-6698b0d915fc864910a4 · 7 files · extracted · source excerpt

examples/mcp/building-a-supply-chain-copilot-with-agent-sdk-and-databricks-mcp/README.md

A full-stack, Databricks-themed conversational assistant for supply chain queries, powered by OpenAI Agents and Databricks MCP servers. Includes a React chat UI and a FastAPI backend that streams agent responses.

## Daytona sandboxes

res-b0f9e26515f94c9367c5 · 2 files · extracted · source excerpt

examples/agents\_api/sandboxes/daytona/README.md

Run Agents API tasks with \`codex exec-server\` in Daytona sandboxes:

## Daytona webhook-managed sandbox

res-5e7344e3eefd18205a3f · 4 files · extracted · source excerpt

examples/agents\_api/sandboxes/daytona/webhook\_managed/README.md

A controller in a dedicated Daytona sandbox receives OpenAI webhooks and queues work in SQLite. It starts or reconnects a separate worker sandbox for each API session. Agent commands run only in the worker sandbox.

## Decisions API examples

res-2992c9c4b2069db9bef0 · 8 files · extracted · source excerpt

examples/decisions/README.md

The \[Decisions API\](https://developers.openai.com/api/docs/guides/decisions) answers focused questions about text, images, and JSON. These examples show how to use its answers in application workflows.

## DigitalOcean sandboxes

res-b077cff10992f63e7660 · 2 files · extracted · source excerpt

examples/agents\_api/sandboxes/digitalocean/README.md

Both modes use \[environment.yaml\](environment.yaml). The \`codex-agentapi\` template starts the executor, and only the restricted executor key is supplied to the sandbox. The webhook controller is separate from sandbox compute and can run locally or on App Platform.

## DigitalOcean webhook-managed sandbox

res-0dcf71b4bc1a54c50bb7 · 5 files · extracted · source excerpt

examples/agents\_api/sandboxes/digitalocean/webhook\_managed/README.md

The endpoint verifies the signature and provisions a DigitalOcean Managed Agents Runtime Service (MARS) sandbox for the session that needs one. MARS boots a Firecracker microVM from a published image that already contains the Codex CLI and starts the executor itself, so this handler never runs \`codex exec-server\`…

## Docker sandbox

res-f57a1597410166b837a0 · 1 file · extracted · source excerpt

examples/agents\_api/sandboxes/docker/README.md

This example requires Docker. It does not include a webhook controller.

## E2B sandboxes

res-05aaab5ca1744f7f4bcc · 2 files · extracted · source excerpt

examples/agents\_api/sandboxes/e2b/README.md

Run Agents API tasks with \`codex exec-server\` in E2B sandboxes:

## E2B webhook-managed sandbox

res-e960d136d29b50e410d8 · 4 files · extracted · source excerpt

examples/agents\_api/sandboxes/e2b/webhook\_managed/README.md

A controller in a dedicated E2B sandbox receives OpenAI webhooks and queues work in SQLite. It starts or reconnects a separate worker sandbox for each API session. Agent commands run only in the worker sandbox.

## Editing Harness

res-c87d00cf3a402f719235 · 2 files · extracted · source excerpt

examples/evals/imagegen\_evals/editing\_harness/README.md

This harness runs two example cases:

## Elasticsearch

res-d191a8cb8c1115a44098 · 3 files · extracted · source excerpt

examples/vector\_databases/elasticsearch/README.md

Elasticsearch is a popular search/analytics engine and \[vector database\](https://www.elastic.co/elasticsearch/vector-database). Elasticsearch offers an efficient way to create, store, and search vector embeddings at scale.

## Evaluated assistant

res-e0bdd002350ab9c2dbfd · 16 files · extracted · source excerpt

examples/audio/duplex\_voice\_agent\_evaluation/assistants/README.md

One GPT Live voice frontend supports two backend-delegation architectures. Both use the same evaluation scenarios, application state, and grading. Commands below assume the harness directory; see \[setup\](../README.md#3-set-up-and-run) for setup and installed-wheel usage. Live commands require model access and incur…

## Evaluating &amp; Tuning GPT-Live Conversations with Audio Understanding

res-94feeab0b10c4b76e85d · 48 files · extracted · source excerpt

examples/audio/audio\_understanding\_voice\_tuning/README.md

Use audio understanding to evaluate recorded conversations, improve GPT-Live system instructions and prompt-to-voice descriptions, and compare each candidate with a baseline.

## Evaluating full-duplex voice agents

res-3f46e70934c28f27b255 · 1 file · extracted · source excerpt

examples/audio/duplex\_voice\_agent\_evaluation/README.md

This repository contains three independently usable evaluation harnesses for the same GPT Live voice assistant: 1. CRAWL: synthetic single-turn requests. 2. WALK: recorded single-turn requests. 3. RUN: simulated multi-turn conversations.

## expense-review-policy

res-25d8f15b4e22b25dff5c · 1 file · review · source metadata

examples/agents\_api/apps/document\_review/skills/expense-review-policy/SKILL.md

Review invoices and contracts against accounts-payable policy before human approval.

Review — unreviewed skill role

## Generation Harness

res-50a4aaeeeb5977cff827 · 2 files · extracted · source excerpt

examples/evals/imagegen\_evals/generation\_harness/README.md

This harness runs two example cases:

## gpt-live-evals

res-ab0633e8676c2cc587e7 · 17 files · extracted · source metadata

examples/audio/duplex\_voice\_agent\_evaluation/pyproject.toml

Modular single-turn and full-duplex voice-agent evaluation toolkit

## Harness-aware eval example

res-d931c2f7d3022233c325 · 1 file · extracted · source excerpt

examples/partners/harness\_aware\_plugin\_evals/README.md

Companion to the \[Harness-aware evaluation of plugins\](harness\_aware\_plugin\_evals.ipynb) cookbook. Refer to the cookbook for the purpose and tradeoffs of each evaluation approach. This README walks through the steps required to run the example.

## Hotel invoice sample data

res-800b6c2d3e83b522a6bc · 95 files · extracted · source excerpt

examples/data/hotel\_invoices/README.md

Sample data for \[\`Data\_extraction\_transformation.ipynb\`\](../../Data\_extraction\_transformation.ipynb):

## Image Generation + Editing Evals

res-2eefc8ea75ff89c0eca0 · 12 files · extracted · source excerpt

examples/evals/imagegen\_evals/README.md

This folder contains a lightweight vision eval harness plus example runners for image generation and image editing. The code mirrors the structure of \`examples/evals/realtime\_evals/\` so you can adapt it quickly.

## Kusto as a Vector database

res-6ed1050efeec96eeec3f · 5 files · extracted · source excerpt

examples/vector\_databases/kusto/README.md

Kusto supports a special data type called dynamic, which can store unstructured data such as arrays and properties bag. \[Dynamic data type\](https://learn.microsoft.com/en-us/azure/data-explorer/kusto/query/scalar-data-types/dynamic) is perfect for storing vector values. You can further augment the vector value by…

## LiveKit Realtime Translation Demo

res-c91cdd9d3e958495b5bb · 1 file · extracted · source excerpt

examples/voice\_solutions/realtime\_translation\_guide/livekit-translation-demo/README.md

Local Next.js 16 demo for a LiveKit video room with per-listener OpenAI Realtime Translation. LiveKit carries browser-to-browser camera and microphone media. Each browser translates subscribed remote microphone tracks through an OpenAI WebRTC connection and keeps captions/transcripts in local React state.

## livekit-translation-demo

res-cf84a2dffa4e0cad8497 · 47 files · review · structure only

examples/voice\_solutions/realtime\_translation\_guide/livekit-translation-demo/package.json

Description pending.

Review — needs description, unclassified file format

## Macro Evals for Agentic Systems

res-66a827191d3486a0066f · 9 files · extracted · source excerpt

examples/partners/macro\_evals\_for\_agentic\_systems/README.md

This example is a self-contained OpenAI Cookbook notebook for macro-level evaluation of a traced multi-agent system. It starts from synthetic exported trace bundles plus saved lower-level eval labels, turns each run into compact analysis documents, discovers recurring behavior patterns, and drills into one pattern…

## MCP for Deep Research

res-ea1031a360b0d27b638d · 3 files · extracted · source excerpt

examples/deep\_research\_api/how\_to\_build\_a\_deep\_research\_mcp\_server/README.md

This is a minimal example of a Deep Research style MCP server for searching and fetching files from the OpenAI file storage service.

## Migrate from the Claude Agent SDK to the OpenAI Agents SDK

res-3b18e456c8424022cbc0 · 3 files · extracted · source excerpt

examples/agents\_sdk/migrate-from-claude-agent-sdk/README.md

The updated \[OpenAI Agents SDK\](https://developers.openai.com/api/docs/guides/agents) gives teams a model-native harness for building agents that can coordinate across tools, files, memory, approvals, and sandbox compute. It's open source, so teams can inspect and customize runtime behavior. Instead of rebuilding…

## Modal sandboxes

res-d257949fbadc8331c22e · 2 files · extracted · source excerpt

examples/agents\_api/sandboxes/modal/README.md

Choose who provisions and cleans up the sandbox:

## Modal webhook-managed sandbox

res-755d5c21a31e50752f85 · 3 files · extracted · source excerpt

examples/agents\_api/sandboxes/modal/webhook\_managed/README.md

The endpoint verifies OpenAI signatures and queues work for a Modal function. One provisioning worker processes requests in order and reuses named sandboxes.

## MongoDB Atlas Vector Search

res-975c352dfe459d1bd5d6 · 2 files · extracted · source excerpt

examples/vector\_databases/mongodb\_atlas/README.md

Documentation - \[link\](https://www.mongodb.com/docs/atlas/atlas-vector-search/vector-search-overview/)

## OCI sandbox

res-01b1a5c6e80e1025d15f · 1 file · extracted · source excerpt

examples/agents\_api/sandboxes/oci/README.md

This example does not include a webhook controller.

## OpenAI and Oracle AI Database examples

res-1719c55beae7508da017 · 3 files · extracted · source excerpt

examples/vector\_databases/oracle\_db/README.md

This folder contains OpenAI examples that use Oracle AI Database for vector search and durable agent memory.

## OpenAI-managed Responses delegation

res-87a0317915ecddecea9f · 10 files · extracted · source excerpt

examples/audio/duplex\_voice\_agent\_evaluation/assistants/responses/README.md

Configures GPT Live with \`session.delegation.type: "responses"\`. GPT Live owns backend conversation continuity and result injection; application tool calls execute inside the assistant against isolated application-owned state. Evaluators only observe tool events and final state.

## openai-realtime-console

res-9f02ee741aa2322ab06f · 48 files · review · structure only

examples/voice\_solutions/one\_way\_translation\_using\_realtime\_api/package.json

Description pending.

Review — needs description, unclassified file format

## Pinecone Vector Database

res-46b1135788ecdfb6baee · 7 files · extracted · source excerpt

examples/vector\_databases/pinecone/README.md

This folder contains examples of using Pinecone and OpenAI together. More will be added over time so check back for updates!

## policy-to-review-agent

res-60f4c2646e47cd327bad · 6 files · extracted · source metadata

examples/partners/AWS/prior\_authorization\_agentcore/runtime\_source/pyproject.toml

Prior authorization review with managed hybrid retrieval

## Prior authorization AgentCore support code

res-8d71cd16c9d0d3c93ca8 · 4 files · extracted · source excerpt

examples/partners/AWS/prior\_authorization\_agentcore/README.md

The adjacent Cookbook notebook imports this package to keep the walkthrough concise. The \`knowledge\_base.py\` module defines the Bedrock Managed Knowledge Base, S3 connector, and service-managed embedding configuration. The \`runtime\_source\` directory contains the complete Python application and package manifest that…

## RAG with Astra DB and Cassandra

res-3d6662d0ea46bf7132d1 · 5 files · extracted · source excerpt

examples/vector\_databases/cassandra\_astradb/README.md

The demos in this directory show how to use the Vector Search capabilities available today in \*\*DataStax Astra DB\*\*, a serverless Database-as-a-Service built on Apache Cassandra®.

## React + Vite

res-1993a3b452fdb3b8b967 · 1 file · extracted · source excerpt

examples/mcp/building-a-supply-chain-copilot-with-agent-sdk-and-databricks-mcp/ui/README.md

This template provides a minimal setup to get React working in Vite with HMR and some ESLint rules.

## README.md

res-2f238fc3655b50e786a2 · 2 files · extracted · source excerpt

examples/vector\_databases/SingleStoreDB/README.md

SingleStoreDB supports vectors and vector similarity search using dot\_product (for cosine similarity) and euclidean\_distance functions. These functions are used by our customers for applications including face recognition, visual product photo search and text-based semantic search. With the explosion of generative…

## Realtime Evals

res-35301e754d3535a827aa · 1 file · extracted · source excerpt

examples/evals/realtime\_evals/README.md

This folder contains three evaluation harnesses for the Realtime API that increase in complexity: \*\*crawl → walk → run\*\*.

## realtime-evals

res-bd2074f44bc4226d402a · 30 files · extracted · source metadata

examples/evals/realtime\_evals/pyproject.toml

Real-time evaluation examples using the OpenAI Realtime API

## Redis

res-00c44c05adcde23967d2 · 24 files · extracted · source excerpt

examples/vector\_databases/redis/README.md

Most developers from a web services background are probably familiar with Redis. At it's core, Redis is an open-source key-value store that can be used as a cache, message broker, and database. Developers choice Redis because it is fast, has a large ecosystem of client libraries, and has been deployed by major…

## Release ChatGPT usage budgets hourly, daily, or weekly

res-bf3bd0d8b2516bfcf34c · 1 file · extracted · source excerpt

examples/chatgpt/daily\_usage\_limits/README.md

This runnable example automates ChatGPT Enterprise and Edu usage-limit updates with the \[ChatGPT Admin API\](https://chatgpt.com/public/admin/api-reference). It includes a Node.js program you can try locally, then configure for your workspace.

## Results Viewer

res-39d06d99f5538ea64953 · 7 files · extracted · source excerpt

examples/evals/realtime\_evals/results\_viewer/README.md

This directory contains a \[Streamlit\](https://streamlit.io/) app for exploring saved realtime eval runs from the crawl, walk, and run harnesses, plus bootstrap-generated eval folders created under \`examples/evals/realtime\_evals/\`.

## Review product listings and campaigns with the Decisions API

res-96efff03c487701691e1 · 27 files · extracted · source excerpt

examples/decisions/product\_content\_review/README.md

The \[Decisions API\](https://developers.openai.com/api/docs/guides/decisions) answers focused questions about text, images, and JSON. You provide evidence and checks; the API returns typed answers. This notebook uses choice questions with three outcomes: \`match\`, \`mismatch\`, and \`insufficient\_evidence\`.

## Run Harness

res-71810435c28932f874a6 · 6 files · extracted · source excerpt

examples/evals/realtime\_evals/run\_harness/README.md

Model-simulated multi-turn eval harness for the Realtime API. This harness uses one realtime model as the user simulator (audio-only) and another realtime model as the assistant under test. It replays fixed chunking (VAD off), mocks tools from the simulation JSON, and records full traces.

## Run harness

res-d9d23464f76c9137cd57 · 42 files · extracted · source excerpt

examples/audio/duplex\_voice\_agent\_evaluation/run\_harness/README.md

RUN evaluates a GPT Live voice agent through a complete, continuously paced conversation. A simulated caller follows a private goal and agenda while the assistant answers, delegates, uses tools, and changes application state. The bundled restaurant scenarios are examples, not a product constraint; customers can…

## Running OpenAI agents using a Databricks Sandbox

res-0c7eb41eca52fe56bdda · 3 files · extracted · source excerpt

examples/agents\_api/sandboxes/databricks/README.md

With this integration, OpenAI handles agent orchestration while Databricks Sandbox provides on-demand compute for executing code and interacting with tools and enterprise resources. Developers can control network connectivity and file access, bringing agent execution into an environment designed for enterprise…

## Self-hosted sandbox examples

res-5b833a2d5824035b34cd · 4 files · extracted · source excerpt

examples/agents\_api/sandboxes/README.md

Choose how your application starts sandbox compute. Both modes run the agent in OpenAI's cloud and connect the sandbox through \`codex exec-server\`.

## Shared evaluation infrastructure

res-6df01a205a3eea02d682 · 43 files · extracted · source excerpt

examples/audio/duplex\_voice\_agent\_evaluation/shared/README.md

Each evaluation session receives an isolated tool executor and application state. The phase-specific runner and graders decide how to create the caller, execute the scenario, and interpret the result. RUN keeps its two GPT Live participant sessions, caller agenda, audio relay, completion observer, and post-hoc…

## Shared GPT Live frontend

res-e7275cda1018d25cdeb3 · 9 files · extracted · source excerpt

examples/audio/duplex\_voice\_agent\_evaluation/assistants/frontend/README.md

Edit \`prompts/voice.txt\` to change the assistant's spoken behavior. Configure the GPT Live model, voice, endpoint, and credentials in the selected \`.env\` file or shell. See \[environment-file selection\](../../README.md#environment-file-selection) and \[security and artifact…

## standalone-bls-mcp-eval

res-5720e36eabad852ebdb3 · 26 files · review · structure only

examples/partners/harness\_aware\_plugin\_evals/package.json

Description pending.

Review — needs description

## standalone-bls-mcp-eval

res-b4813d67d3ef9e273e06 · 1 file · review · structure only

examples/partners/harness\_aware\_plugin\_evals/pyproject.toml

Description pending.

Review — needs description

## Supabase Vector Database

res-a7a2d0adba685787614e · 2 files · extracted · source excerpt

examples/vector\_databases/supabase/README.md

Supabase adds an ecosystem of services and tools on top of Postgres that makes app development as quick as possible, including:

## Translation Demo

res-9b8a471fda913f8259f8 · 1 file · extracted · source excerpt

examples/voice\_solutions/one\_way\_translation\_using\_realtime\_api/README.md

This project demonstrates how to use the \[OpenAI Realtime API\](https://platform.openai.com/docs/guides/realtime) to build a one-way translation application with WebSockets. It is implemented using the \[Realtime + Websockets integration\](https://platform.openai.com/docs/guides/realtime-websocket). A real-world use…

## Turn a new GitHub issue into an investigation

res-1a3217686ebb25978538 · 10 files · extracted · source excerpt

examples/agents\_api/apps/github\_issues/README.md

Someone opens an issue. Your agent checks out the repository, reproduces the problem in an isolated sandbox, and posts a useful investigation back to GitHub.

## Twilio Realtime Translation Demo

res-f366739456c65e6fb04d · 1 file · extracted · source excerpt

examples/voice\_solutions/realtime\_translation\_guide/twilio-translation-demo/README.md

This is a server-side demo for two-person phone translation with Twilio Media Streams and \`gpt-realtime-translate\`.

## twilio-realtime-translation-demo

res-73e5071f78c56231abb9 · 17 files · review · structure only

examples/voice\_solutions/realtime\_translation\_guide/twilio-translation-demo/package.json

Description pending.

Review — needs description

## Typesense

res-1f051dc774ffae850f53 · 4 files · extracted · source excerpt

examples/vector\_databases/typesense/README.md

Typesense is an open source, in-memory search engine, that you can either \[self-host\](https://typesense.org/docs/guide/install-typesense.html#option-2-local-machine-self-hosting) or run on \[Typesense Cloud\](https://cloud.typesense.org/).

## ui

res-d7d7b5c5789e89e4babf · 14 files · review · structure only

examples/mcp/building-a-supply-chain-copilot-with-agent-sdk-and-databricks-mcp/ui/package.json

Description pending.

Review — needs description

## Vector Databases

res-a0d8388b2d46e7974d2d · 22 files · extracted · source excerpt

examples/vector\_databases/README.md

This section of the OpenAI Cookbook showcases many of the vector databases available to support your semantic search use cases.

## Vercel sandboxes

res-b492288376db9c56202c · 1 file · extracted · source excerpt

examples/agents\_api/sandboxes/vercel/README.md

Choose who starts and reconnects the executor:

## Vercel webhook-managed sandbox

res-bd2d84988a3eb2f822f7 · 1 file · extracted · source excerpt

examples/agents\_api/sandboxes/vercel/webhook\_managed/README.md

The endpoint verifies the signature and sends the session ID to Vercel Queues. The consumer retrieves current session state and starts a named sandbox. OS locks prevent concurrent jobs from installing twice or starting duplicate executors.

## Voice agents that follow an SOP

res-7e9fd95f79fefaf2869b · 63 files · extracted · source excerpt

examples/audio/sop\_voice\_workflows/README.md

Use one of these apps to try the pattern from the \[Cookbook article\](../../../articles/sop\_to\_voice\_agent\_builder.md). Blossom Store follows an order-support procedure. The availability interviewer gets its questions from a local applicant tracking system (ATS). Both apps let GPT-Live speak and keep the order or…

## Walk harness

res-d3f77f5d54a93a5e4daa · 35 files · extracted · source excerpt

examples/audio/duplex\_voice\_agent\_evaluation/walk\_harness/README.md

WALK evaluates a GPT Live voice agent using reusable caller recordings. Approved human recordings are strongly preferred because they capture real voices, pronunciation, microphones, and environments. When human audio is unavailable, separately generated synthetic WAVs can provide a controlled fallback. Evaluation…

## Walk Harness

res-f23011b2b6b220cb328c · 15 files · extracted · source excerpt

examples/evals/realtime\_evals/walk\_harness/README.md

The walk harness replays saved audio to make realtime eval runs comparable. It streams G.711 mu-law WAV files in fixed-size chunks, commits the user turn manually (VAD off), and records responses, tool calls, and latency metrics.

## Weaviate &lt;&gt; OpenAI

res-2cdb5ed4a455c32c1715 · 7 files · extracted · source excerpt

examples/vector\_databases/weaviate/README.md

You can run Weaviate (including the OpenAI modules if desired) in three ways:

## Webhook-managed AWS Lambda MicroVM

res-da1ab5503730bf80279b · 5 files · extracted · source excerpt

examples/agents\_api/sandboxes/aws/webhook\_managed/README.md

An OpenAI webhook starts a MicroVM through API Gateway and Lambda. \[main.py\](main.py) asks the agent to write \`hello.txt\`, then downloads and checks it. It terminates the VM and deletes the session. See the \[AWS guide\](../README.md) for the architecture.

## What is Neon?

res-c61ea73306e639a1f67d · 2 files · extracted · source excerpt

examples/vector\_databases/neon/README.md

Neon supports vector search using the \[pgvector\](https://neon.tech/docs/extensions/pgvector) open-source PostgreSQL extension, which enables Postgres as a vector database for storing and querying embeddings.

