# Guide

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## /v1/messages

res-385bba09078396569014 · 3 files · extracted · source excerpt

litellm/llms/bedrock/messages/readme.md

This folder contains transformation logic for calling bedrock models in the Anthropic /v1/messages API spec.

## A2A Protocol Guardrail Translation Handler

res-cb5fdca47cc0ce755837 · 3 files · extracted · source excerpt

litellm/llms/a2a/chat/guardrail\_translation/README.md

Handler for processing A2A (Agent-to-Agent) Protocol messages with guardrails.

## A2A to LiteLLM Completion Bridge

res-8f29ab3ffde5af9ebd17 · 4 files · extracted · source excerpt

litellm/a2a\_protocol/litellm\_completion\_bridge/README.md

Routes A2A protocol requests through \`litellm.acompletion\`, enabling any LiteLLM-supported provider to be invoked via A2A.

## Adaptive Router (v0)

res-ce0e4f72103ed6ad2066 · 9 files · extracted · source excerpt

litellm/router\_strategy/adaptive\_router/README.md

A request-type-aware routing strategy. For each incoming request, classify the prompt into one of seven \`RequestType\` buckets (code generation, writing, analytical reasoning, …), then Thompson-sample a Beta(α, β) bandit posterior per \`(request\_type, model)\` cell to pick the best model. Quality estimates are…

## Adaptive Router — Live Demo

res-a1498929f7e1e4197e30 · 5 files · extracted · source excerpt

litellm/scripts/adaptive\_router\_demo/README.md

A 5-minute demo of LiteLLM's adaptive router learning, in real time, that the smart model wins for code while the fast model is fine for facts.

## Anthropic Skills API Integration

res-9185b9e5d53e63216fd3 · 3 files · extracted · source excerpt

litellm/llms/anthropic/skills/readme.md

This module provides comprehensive support for the Anthropic Skills API through LiteLLM.

## Arize Phoenix Prompt Management Integration

res-b2db7a6c7916bebf2c53 · 7 files · extracted · source excerpt

litellm/integrations/arize/README.md

This integration enables using prompt versions from Arize Phoenix with LiteLLM's completion function.

## Caching on LiteLLM

res-9d5c4ed682355141374a · 22 files · extracted · source excerpt

litellm/caching/Readme.md

LiteLLM supports multiple caching mechanisms. This allows users to choose the most suitable caching solution for their use case.

## Cohere Rerank Guardrail Translation Handler

res-f89013a3423dfbf39f3d · 3 files · extracted · source excerpt

litellm/llms/cohere/rerank/guardrail\_translation/README.md

Handler for processing the rerank endpoint (\`/v1/rerank\`) with guardrails.

## Complexity Router

res-d84978a1960eb3723201 · 17 files · extracted · source excerpt

litellm/router\_strategy/complexity\_router/README.md

A routing strategy that classifies requests by complexity and routes them to appropriate models. The default rule-based classifier scores requests locally. Optional classifiers and cache-aware routing can make provider calls

## Compose deployments

res-54b77d2d4bcb6b6e2aad · 4 files · extracted · source excerpt

litellm/deploy/compose/README.md

The LiteAdmin overlay requires an explicit project name. Moving the Compose files changes the default project name and therefore the state volume name. Reuse the existing name so the agent keeps its saved state.

## Container Files API

res-90a40dcd98597dad64bc · 6 files · extracted · source excerpt

litellm/containers/README.md

This module provides a unified interface for container file operations across multiple LLM providers (OpenAI, Azure OpenAI, etc.).

## Contains LiteLLM maintained grafana dashboard

res-03e0d6fee519b9f1e11c · 2 files · extracted · source excerpt

litellm/integrations/prometheus\_helpers/grafana\_dashboards/readme.md

This folder contains the \`json\` for creating Grafana Dashboards

## Contributing to the LiteLLM UI

res-08b32036f7507fb5ea7c · 1 file · extracted · source excerpt

litellm/ui/litellm-dashboard/src/app/(dashboard)/README.md

The LiteLLM UI is currently being refactored/rewritten to reduce development friction. Please read this document to understand what's expected for new contributions.

## Custom Semgrep rules for LiteLLM

res-8c4bb9371a26e19f9997 · 4 files · extracted · source excerpt

.github/semgrep/rules/README.md

Add custom rule YAML files here. Semgrep loads all \`.yml\`/\`.yaml\` files under this directory.

## CustomLoggerV2

res-cade2d22856a989df1ce · 21 files · extracted · source excerpt

litellm/integrations/custom\_logger\_v2/README.md

The V2 callback API. A callback declares which hooks it subscribes to, which fields it reads and writes, and whether it may abort. Registration turns that into a frozen manifest, and the dispatcher plans and runs every callback in \`litellm.callbacks\` in list order from those declarations.

## Docker Development Guide

res-59c2d7076944795aaf99 · 11 files · extracted · source excerpt

litellm/deploy/docker/README.md

This guide provides instructions for building and running the LiteLLM application using Docker and Docker Compose.

## Dynamic Rate Limiter v3 - Saturation-Aware Priority-Based Rate Limiting

res-f5f4046bb19fe5fb2303 · 35 files · extracted · source excerpt

litellm/proxy/hooks/README.dynamic\_rate\_limiter\_v3.md

The v3 dynamic rate limiter implements saturation-aware rate limiting with priority-based allocation. It balances resource efficiency (allowing unused capacity to be borrowed) with fairness guarantees (enforcing priorities during high load).

## Gateway catalog pagination

res-06aedd6ab01a56b97088 · 96 files · extracted · source excerpt

litellm/proxy/mcp\_server/README.md

Tools, prompts, resources, and resource templates retain upstream page boundaries. Follow the gateway's opaque \`nextCursor\` until it is absent. Each request checks the caller's current access and tool permissions. A cursor can be replayed and can be sent to another replica serving the same configuration

## GCS (Google Cloud Storage) Bucket Logging on LiteLLM Gateway

res-a687da49eec7be888b20 · 4 files · extracted · source excerpt

litellm/integrations/gcs\_bucket/Readme.md

This folder contains the GCS Bucket Logging integration for LiteLLM Gateway.

## Guardrail Configuration Components

res-55b6376835d0868657d1 · 2 files · extracted · source excerpt

litellm/ui/litellm-dashboard/src/app/(dashboard)/guardrails/\_components/README.md

This directory contains reusable React components for configuring various guardrail types in the LiteLLM dashboard.

## Homebrew formula for the \`lite\` CLI

res-8c4b42e8bac5239a2149 · 2 files · extracted · source excerpt

litellm/packaging/homebrew/README.md

Once published, end users install with

## IBM Guardrails Detector Integration

res-849fffd02ff9a8d5b519 · 4 files · extracted · source excerpt

litellm/proxy/guardrails/guardrail\_hooks/ibm\_guardrails/README.md

This integration provides support for IBM's FMS Guardrails detectors in LiteLLM. It supports both direct detector server calls and calls via the FMS Guardrails Orchestrator.

## Implementation of \`litellm.batch\_completion\`, \`litellm.batch\_completion\_models\`, \`litellm.batch\_completion\_models\_all\_responses\`

res-dff9337dbaf460f74800 · 2 files · extracted · source excerpt

litellm/batch\_completion/Readme.md

Doc: https://docs.litellm.ai/docs/completion/batching

## Integrations

res-0b36c654c1b73a6a5970 · 199 files · extracted · source excerpt

litellm/integrations/Readme.md

This folder contains logging integrations for litellm

## Interactions API Types

res-81121d0d88512c288199 · 3 files · extracted · source excerpt

litellm/types/interactions/README.md

This directory contains type definitions for the Google Interactions API.

## invoke

res-b012e46b5c7a8eccd20a · 10 files · extracted · source excerpt

litellm/router\_rust/invoke/README.md

The host side of \`Host::invoke\`: running one attempt against the one deployment router-core picked. Nothing here selects, retries, falls back or records cooldowns.

## JSON-Based OpenAI-Compatible Provider Configuration

res-704b63314e0cb31db685 · 14 files · extracted · source excerpt

litellm/llms/openai\_like/README.md

This directory contains the new JSON-based configuration system for OpenAI-compatible providers.

## Levo AI Integration

res-5e043dcd503db22aa40d · 3 files · extracted · source excerpt

litellm/integrations/levo/README.md

This integration enables sending LLM observability data to Levo AI using OpenTelemetry (OTLP) protocol.

## LiteLLM All Prometheus Metrics dashboard

res-e602a01444427646c168 · 2 files · extracted · source excerpt

litellm/integrations/prometheus\_helpers/grafana\_dashboards/dashboard\_all\_metrics/readme.md

Every \`litellm\_\*\` metric family the proxy can expose on \`/metrics\` (143 families across 98 panels), grouped into rows: proxy traffic, latency, spend and tokens, cache, LLM API deployments, key and team rate limits, budgets, guardrails, MCP, managed files and batches, users and teams, the Redis circuit breaker, the…

## LiteLLM BitBucket Prompt Management

res-4cd792817222cc0ad4c3 · 4 files · extracted · source excerpt

litellm/integrations/bitbucket/README.md

A powerful prompt management system for LiteLLM that fetches \`.prompt\` files from BitBucket repositories. This enables team-based prompt management with BitBucket's built-in access control and version control capabilities.

## LiteLLM Dotprompt Manager

res-0dcb311ed13e8ec1fa5d · 4 files · extracted · source excerpt

litellm/integrations/dotprompt/README.md

A powerful prompt management system for LiteLLM that supports \[Google's Dotprompt specification\](https://google.github.io/dotprompt/getting-started/). This allows you to manage your AI prompts in organized \`.prompt\` files with YAML frontmatter, Handlebars templating, and full integration with LiteLLM's completion API.

## LiteLLM for VS Code

res-b352b42f7e7d90268485 · 1 file · extracted · source excerpt

litellm/vscode-extension/README.md

Chat in VS Code with every model your \[LiteLLM AI Gateway\](https://docs.litellm.ai) exposes. The extension registers LiteLLM as a language model provider, so the gateway's models show up in the chat model picker next to the built-in ones, with the price and reasoning effort controls the gateway reports for each of them

## LiteLLM GenAI dashboard (OpenTelemetry metrics)

res-632409c8d269b6697548 · 2 files · extracted · source excerpt

litellm/integrations/prometheus\_helpers/grafana\_dashboards/dashboard\_genai\_otel/readme.md

Dashboard for the \`gen\_ai.\*\` metrics the OpenTelemetry v2 integration emits, as opposed to the \`litellm\_\*\` Prometheus metrics the other dashboards in this folder chart.

## LiteLLM gitlab Prompt Management

res-1e801311463dee3b20d1 · 4 files · extracted · source excerpt

litellm/integrations/gitlab/README.md

A powerful prompt management system for LiteLLM that fetches \`.prompt\` files from gitlab repositories. This enables team-based prompt management with gitlab's built-in access control and version control capabilities.

## LiteLLM Google GenAI Interface

res-75f4c95119ce9fb12bf6 · 7 files · extracted · source excerpt

litellm/google\_genai/Readme.md

Interface to interact with Google GenAI Functions in the native Google interface format.

## litellm Helm chart

res-004871d1387a3185b48c · 78 files · review · source excerpt

litellm/deploy/helm/litellm/README.md

Deploys \[LiteLLM\](https://github.com/BerriAI/litellm) from one image, \`ghcr.io/berriai/litellm\` (mirrored at \`docker.litellm.ai/berriai/litellm\`), in one of two layouts:

Review — unclassified file format

## LiteLLM MCP Client

res-a20d4bd16b016dbb2aaf · 4 files · extracted · source excerpt

litellm/mcp\_client/Readme.md

LiteLLM MCP Client allows you to use MCP tools with LiteLLM

## LiteLLM on AWS (ECS Fargate)

res-fcce4dd7231a510f13a5 · 31 files · review · source excerpt

litellm/deploy/terraform/litellm/aws/README.md

Deploys the componentized LiteLLM proxy on AWS:

Review — unclassified file format

## LiteLLM on GCP (Cloud Run)

res-a72f6d65b2c3d1953b36 · 31 files · review · source excerpt

litellm/deploy/terraform/litellm/gcp/README.md

The button above opens the \[DeployStack\](https://github.com/GoogleCloudPlatform/deploystack) installer in Cloud Shell, walks you through \`TUTORIAL.md\`, and runs \`terraform apply\` once you've answered the prompts. The rest of this README is the manual / advanced path.

Review — unclassified file format

## LiteLLM Proxy CLI

res-2db6bbcc0adbfbf7c116 · 39 files · extracted · source excerpt

litellm/proxy/client/cli/README.md

The LiteLLM Proxy CLI is a command-line tool for managing your LiteLLM proxy server. It provides commands for managing models, viewing server status, and interacting with the proxy server.

## LiteLLM Proxy Client

res-181c6949377f18f87418 · 13 files · extracted · source excerpt

litellm/proxy/client/README.md

A Python client library for interacting with the LiteLLM proxy server. This client provides a clean, typed interface for managing models, keys, credentials, and making chat completions.

## LiteLLM Skills - Database-Backed Skills Storage

res-d6e1cf2d3105022e82bf · 9 files · extracted · source excerpt

litellm/llms/litellm\_proxy/skills/README.md

This module provides database-backed skills storage as an alternative to Anthropic's cloud-based Skills API. It enables using skills with \*\*any LLM provider\*\* (Bedrock, OpenAI, Azure, etc.) by storing skills locally and converting them to tools + system prompt injection.

## LiteLLM Terraform Provider

res-1c418cfec36c779d21e3 · 1 file · extracted · source excerpt

litellm/deploy/terraform/provider/README.md

This Terraform provider allows you to manage LiteLLM resources through Infrastructure as Code. It provides support for managing models, teams, team members, API keys, users, customers, organizations, budgets, tags, projects, guardrails, prompts, agents, search tools, access groups, fallbacks, MCP servers,…

## LiteLLM Terraform stacks

res-4cf6f0dcb3af793d3014 · 1 file · extracted · source excerpt

litellm/deploy/terraform/litellm/README.md

Two self-contained, reusable Terraform \*\*modules\*\* that deploy the \*\*componentized\*\* LiteLLM proxy — the gateway, backend, and UI as three independent containers (see \`litellm/deploy/helm/litellm/\` for the canonical chart with the same split).

## litellm-cost

res-8b069effce5e41f7e3b6 · 1 file · extracted · source excerpt

litellm/rust/crates/cost/README.md

This crate holds the price data model that \`litellm-model-catalog\` lowers each catalog entry into, and the pricing over it. \`Prices::quote\` settles the service tier, prompt size and off-peak window of a call, and \`Quote::rate\` is the one rule for what a meter costs, including which meter a missing price borrows…

## litellm-proxy

res-6729fe8ffba74b291f57 · 1030 files · review · source excerpt

litellm/proxy/README.md

A local, fast, and lightweight \*\*OpenAI-compatible server\*\* to call 100+ LLM APIs.

Review — unclassified file format

## litellm/cost

res-039dbe20c046074308fe · 122 files · extracted · source excerpt

litellm/cost/README.md

This folder turns a finished LLM call into a USD cost. \`completion\_cost\` in \`entry.py\` is the way in, and \`cost\_per\_token\` in \`dispatch.py\` is the token pricing function it ends on for most calls. \`litellm.completion\_cost\`, \`litellm.response\_cost\_calculator\`, and \`litellm.cost\_per\_token\` resolve here through…

## Live provider route tests

res-f3f5aa056c4a941816ae · 1 file · extracted · source excerpt

litellm/rust/crates/inference-testing/README.md

Each route crate owns \`tests/live.rs\`. Use named \`rstest\` provider cases for the behaviors that route supports. Shared setup lives in \`litellm\_inference\_testing::live\`, with production HTTP settings, authentication services, environment secrets and a deadline

## Manual skill security scans

res-b82b47a3984c1f269259 · 2 files · extracted · source excerpt

litellm/proxy/discovery\_endpoints/skill\_scanner\_adapter/README.md

This standalone adapter runs NVIDIA SkillSpector on a separate machine. It is not installed in the LiteLLM proxy and does not require a shared Helm or Compose deployment

## Messages Interceptors

res-55446c60f8c3baee0d83 · 4 files · extracted · source excerpt

litellm/llms/anthropic/messages/native/interceptors/README.md

Interceptors are short-circuit handlers for the \`/v1/messages\` path. They run \*\*before\*\* the normal backend call and can fully replace it with their own response.

## Native diagnostic tracing

res-d026239b3ceff1429a9b · 1 file · extracted · source excerpt

litellm/rust/crates/tracing/README.md

Use upstream \`tracing\` macros and \`#\[tracing::instrument(skip\_all, fields(...))\]\` in native code. A host creates a \`Logger\` with its sink, uses \`scope\` for synchronous operations, and wraps futures with \`instrument\`. Propagate both spans and dispatch into spawned work and returned streams. \`Logger::current()\`…

## OpenAI

res-b335630551682c19a781 · 1 file · described · enrichment

README.md

LiteLLM: an open-source AI gateway giving one OpenAI-format interface to more than 100 model providers, usable as a Python SDK or a self-hosted proxy with routing, cost tracking and logging. This snapshot omits litellm/enterprise.

## OpenAI Audio Transcription Guardrail Translation Handler

res-9d2034cefff87d54413a · 3 files · extracted · source excerpt

litellm/llms/openai/transcriptions/guardrail\_translation/README.md

Handler for processing OpenAI's audio transcription endpoint (\`/v1/audio/transcriptions\`) with guardrails.

## OpenAI Image Generation Guardrail Translation Handler

res-5e7b1c33871689627ddc · 3 files · extracted · source excerpt

litellm/llms/openai/image\_generation/guardrail\_translation/README.md

Handler for processing OpenAI's image generation endpoint with guardrails.

## OpenAI Responses API Guardrail Translation Handler

res-415e076658e3fe959af5 · 4 files · extracted · source excerpt

litellm/llms/openai/responses/guardrail\_translation/README.md

This module provides guardrail translation support for the OpenAI Responses API format.

## OpenAI Text Completion Guardrail Translation Handler

res-8d4a938a99c867c80f1f · 3 files · extracted · source excerpt

litellm/llms/openai/completion/guardrail\_translation/README.md

Handler for processing OpenAI's text completion endpoint (\`/v1/completions\`) with guardrails.

## OpenAI Text-to-Speech Guardrail Translation Handler

res-89e27dad61214cc429ea · 3 files · extracted · source excerpt

litellm/llms/openai/speech/guardrail\_translation/README.md

Handler for processing OpenAI's text-to-speech endpoint (\`/v1/audio/speech\`) with guardrails.

## OpenTelemetry instrumentation

res-f83bcc4d51a9f4a7f06e · 55 files · extracted · source excerpt

litellm/integrations/otel/README.md

This package produces OpenTelemetry traces for LiteLLM. It is enabled by the \`LITELLM\_OTEL\_V2\` environment variable (\`is\_otel\_v2\_enabled()\` in \[\`config.py\`\](./model/config.py)); when unset, nothing in this package runs.

## or

res-4ca51e7ce9bf2c2a8c8a · 1 file · extracted · source excerpt

litellm/ui/litellm-dashboard/README.md

This is a \[Next.js\](https://nextjs.org/) project bootstrapped with \[\`create-next-app\`\](https://github.com/vercel/next.js/tree/canary/packages/create-next-app).

## Pass-Through Endpoint Guardrail Translation

res-9ed39af939438126b3f8 · 3 files · extracted · source excerpt

litellm/llms/pass\_through/guardrail\_translation/README.md

This module is located under \`litellm/llms/\` (instead of with the main passthrough code) because:

## point anthropic sdk to litellm proxy

res-4988659005f309b77659 · 6 files · extracted · source excerpt

litellm/anthropic\_interface/readme.md

Note: This is called \`anthropic\_interface\` because \`anthropic\` is a known python package and was failing mypy type checking.

## Prompts Component

res-0adf7d67cdf98d47fbb9 · 1 file · extracted · source excerpt

litellm/ui/litellm-dashboard/src/app/(dashboard)/prompts/\_components/README.md

This component provides a view-only interface for viewing prompts in the LiteLLM dashboard, similar to the guardrails component.

## README.md

res-0ce92fd43736a72595bb · 149 files · review · source excerpt

litellm/litellm\_core\_utils/README.md

This folder contains general-purpose utilities that are used in multiple places in the codebase.

Review — unclassified file format

## README.md

res-3e509ce793ea09775883 · 125 files · extracted · source excerpt

litellm/types/proxy/README.md

These are file-specific types for the proxy.

## README.md

res-7f96778cb2701d18e99c · 1094 files · extracted · source excerpt

litellm/llms/README.md

To make it easy to see how calls are transformed for each model/provider:

## README.md

res-88edd71dc997cfef21e4 · 1 file · extracted · source excerpt

litellm/proxy-extras/README.md

Additional files for the proxy. Reduces the size of the main litellm package.

## README.md

res-89b9d3b70a0638fc3ca1 · 1 file · review · structure only

litellm/llms/gemini/context\_caching/README.md

Description pending.

Review — needs description

## README.md

res-9e6669e9b16c727fd3b6 · 2 files · extracted · source excerpt

litellm/proxy/types\_utils/README.md

Utility functions for proxy types.py

## README.md

res-b627f2ba2fb62480256c · 2 files · extracted · source excerpt

litellm/llms/hosted\_vllm/embedding/README.md

No transformation is required for hosted\_vllm embedding.

## README.md

res-b963eebcb07d851a4c5e · 6 files · extracted · source excerpt

litellm/completion\_extras/README.md

Logic specific for \`litellm.completion\`.

## README.md

res-bb1ea1324f65165aef36 · 2 files · extracted · source excerpt

litellm/realtime\_api/README.md

Abstraction / Routing logic for OpenAI's \`/v1/realtime\` endpoints.

## README.md

res-dfed532c804a47d86ff9 · 3 files · extracted · source excerpt

litellm/llms/openai/chat/guardrail\_translation/README.md

Translation of OpenAI \`/chat/completions\` input and output to a custom guardrail.

## README.md

res-e5f96a8f35d4d7a3b1b5 · 11 files · extracted · source excerpt

litellm/proxy/discovery\_endpoints/README.md

Return the proxy base url and server root path, so UI can construct the correct url to access the proxy.

## README.md

res-f2a663d5a8af954d7fd3 · 8 files · review · source excerpt

litellm/scripts/trace\_codegen/README.md

Run \`uv run litellm/scripts/generate\_trace\_types.py\` from the repository root to regenerate Python HTTP contracts. Run it with \`--check\` to verify the frozen Lens schemas and compare generated Python with committed files

Review — unclassified file format

## README.md

res-f52faa1279bb4dd36a0c · 37 files · review · structure only

litellm/llms/azure\_ai/README.md

Description pending.

Review — needs description

## Readme.md

res-f584488be985e73c4109 · 14 files · extracted · source excerpt

litellm/secret\_managers/Readme.md

Example read OPENAI\_API\_KEY, AZURE\_API\_KEY from a secret manager

## Repositories

res-08e92b46ee35a03948be · 1 file · extracted · source excerpt

litellm/rust/crates/repositories/README.md

One folder per repository, named after the object it reads or writes:

## ROI Calculator (retired)

res-8416ad073d54fc6fc29c · 18 files · extracted · source excerpt

litellm/proxy/roi\_calculator/README.md

The integrated ROI Calculator is retired. Its dashboard page, API endpoints, OAuth callbacks, and scheduled refresh are no longer available

## RUNNING on http://localhost:4000

res-15326a1bf5d481d891ad · 5 files · extracted · source excerpt

litellm/passthrough/README.md

This makes it easier to pass through requests to the LLM APIs.

## Rust gateway

res-fb1d47b8126a7afbe8c4 · 1 file · extracted · source excerpt

litellm/rust/crates/gateway/README.md

The binary reads YAML from \`LITELLM\_CONFIG\` and mounts configured MCP servers alongside inference routes. MCP startup requires a resolvable \`general\_settings.master\_key\`. Every MCP and REST request uses the gateway's shared authentication middleware

## Secret resolution

res-bf049bd036cbd2d611e0 · 1 file · extracted · source excerpt

litellm/rust/crates/secrets/README.md

Construct \`SecretManagerState::new(backend, settings)\` for a configured manager or use \`SecretManagerState::default()\` for environment lookups. The configured backend determines its provider identity. Write-only settings and names excluded by \`hosted\_keys\` use the environment directly.…

## Slack Alerting on LiteLLM Gateway

res-dc3272a43d2939764933 · 11 files · extracted · source excerpt

litellm/integrations/SlackAlerting/Readme.md

This folder contains the Slack Alerting integration for LiteLLM Gateway.

## steps

res-1691ee9b83476603b8e2 · 8 files · extracted · source excerpt

litellm/router\_rust/steps/README.md

Answers to router-core's host steps that need live Python objects. router-core makes the routing decision; these modules supply the Python-only facts or run the Python-only objects it asks about.

## surface

res-e2567e0add75e60a969b · 15 files · extracted · source excerpt

litellm/router\_rust/surface/README.md

The Python \`Router\` API, kept over router-core's state so Python callers see today's behavior. router-core holds the state and the rules; these modules are views and adapters.

## Token counting

res-a4e41629e5de7f9dc75a · 1 file · extracted · source excerpt

litellm/rust/crates/token-counter/README.md

Counts follow the codec: tiktoken treats special-token spellings as ordinary text, while Hugging Face applies its added tokens, post-processing, padding, and truncation. \`fast=True\` preserves those semantics and requests acceleration where available. Unsupported configurations use the normal codec, including…

## Vertex AI Batch Prediction Jobs

res-78392b64fdf069e542a0 · 3 files · extracted · source excerpt

litellm/llms/vertex\_ai/batches/Readme.md

Implementation to call VertexAI Batch endpoints in OpenAI Batch API spec

## Workflow Run Tracking

res-e573bc4704644831ef31 · 1 file · extracted · source excerpt

litellm/proxy/workflows/README.md

Generic durable state tracking for agents and automated workflows built on the LiteLLM proxy.

