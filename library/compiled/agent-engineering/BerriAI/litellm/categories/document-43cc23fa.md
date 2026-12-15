# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## ADR 000: Record architecture decisions

res-04c6fd492c38d0202f16 · 1 file · extracted · source excerpt

litellm/rust/docs/adrs/AGENTS.md

Decisions about the Rust core get made in various places, and in synchronous conversations or on whiteboards. Knowing the context of when and how the decision was made helps greatly to contextualize code for a reader, as well as informing agents about how things should be done. Especially with the rust core, there…

## ADR 001: Only type requests inside Rust

res-a650242f065cbf33411c · 1 file · extracted · source excerpt

litellm/rust/docs/adrs/adr\_001\_only\_type\_inference\_inside\_rust.md

The python SDK had typed interfaces for requests living in the bridge in Python. However, there were multiple ways for requests to get there, and so the typing is very shallow and ultimately is just a shim placed on top of untyped args and kwargs.

## AGENTS.md

res-063d2fec97f4bea3f615 · 1 file · review · structure only

litellm/rust/crates/redis-store/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-09dbd54ef8cbe23874c4 · 1 file · review · structure only

litellm/rust/crates/router-core/src/precall/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-0d6c2a4523cdc157cd4b · 1 file · extracted · source excerpt

litellm/rust/crates/auth-gcp/AGENTS.md

A change to how a Google or Vertex AI login path behaves updates \[PARITY.md\](PARITY.md) in the same commit. A path that works only through code we added is Legacy, a path that worked in Python and fails here is Unsupported, and a path that works or fails as it did in Python is left out

## AGENTS.md

res-1a377b609d87bed080b3 · 1 file · extracted · source excerpt

litellm/rust/crates/cost/AGENTS.md

The price vocabulary (meter, band, channel, \`When\`, \`Billing\`) is explained in \[../model-catalog/AGENTS.md\](../model-catalog/AGENTS.md#concepts), the only crate that maps it to JSON keys

## AGENTS.md

res-1afe6b1f2ccfc5ba6f49 · 1 file · review · structure only

litellm/rust/crates/gateway/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-2667a249f7953a68833d · 1 file · review · structure only

litellm/rust/crates/inference-chat/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-2a73eb7a4c10fc54d01c · 1 file · review · structure only

litellm/rust/crates/secrets-google/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-2d694fb560702d574643 · 1 file · extracted · source excerpt

litellm/rust/crates/python-bridge/AGENTS.md

Keep domain composition here and execution mechanics in \`litellm-host-python\`. A helper does not belong in the runtime adapter merely because it uses PyO3. LiteLLM argument rules, provider defaults, public responses, public exception policy and cache or secret-manager compatibility remain product responsibilities

## AGENTS.md

res-365853c5292946a06b64 · 1 file · review · structure only

litellm/rust/crates/inference-transcription/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-405a4005b0361d798b0a · 1 file · review · structure only

litellm/rust/crates/inference-responses/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-4a4ef2df651356fdc984 · 1 file · review · structure only

litellm/rust/crates/redis-client/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-4a96872fb14b8cc1026e · 1 file · review · structure only

litellm/rust/crates/redis-types/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-4cb503f713bcd116f3c3 · 1 file · extracted · source excerpt

litellm/rust/crates/host/AGENTS.md

Core route constructors prepare their dependencies and return a closure accepting the typed request. Python starts that closure only after argument preparation, preflight and decoding succeed. These steps remain inside the driver's terminal and error handling. Decoding may retain objects for subsequent host service…

## AGENTS.md

res-512f19a9a4039db1a770 · 1 file · extracted · source excerpt

litellm/rust/crates/host-rust/AGENTS.md

The consumer decides demand, so the driver never spawns a producer task and never buffers chunks ahead of demand. \`litellm-host-http\` polls it from the response body. \`in\_process::run\_hosted\` polls it on behalf of a \`StreamConsumer\`. Both observe lifecycle terminals themselves, the driver reports none

## AGENTS.md

res-534f9f0d25e72169f355 · 1 file · review · structure only

litellm/rust/crates/inference-ocr/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-53b27e9d45e8ec385a07 · 1 file · review · structure only

litellm/rust/crates/secrets-aws/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-559553493443004860b7 · 1 file · review · structure only

litellm/rust/crates/callbacks-legacy-python/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-5d233136a0ff9bb976f7 · 1 file · review · structure only

litellm/rust/crates/router-core/src/pre\_call\_checks/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-5dcc3ce0e1d175407c3a · 1 file · extracted · source excerpt

litellm/proxy-extras/AGENTS.md

A migration that drops or tightens something the previous release still uses must not go in \`litellm\_proxy\_extras/migrations/\`, because that folder runs at startup while old pods are live. Write it as a file under \`litellm\_proxy\_extras/destructive\_migrations/\`. See "Destructive Migrations" in \`migration\_runbook.md\`

## AGENTS.md

res-724a347dd5d38f4689df · 1 file · review · structure only

litellm/rust/crates/redis-testing/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-734cb3c61f0e82c12a39 · 1 file · review · structure only

litellm/rust/crates/inference-messages/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-746c5d36f0b0dc740c54 · 1 file · review · structure only

litellm/rust/crates/circuit-breaker/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-7bcdeb212935a6841b91 · 1 file · review · structure only

litellm/litellm\_core\_utils/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-87d189405a9b1d652034 · 1 file · review · structure only

litellm/rust/crates/secrets-hashicorp/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-95a306d934afc82ebf1e · 1 file · review · structure only

litellm/rust/crates/redis-connect/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-961d13625009dc6ed132 · 1 file · extracted · source excerpt

litellm/rust/crates/model-catalog/AGENTS.md

Every price in a row lowers to one \`Price { meter, channel, when }\` and its \`UnitPrice\`. These keys come from the \`FlatKey::parse\` tests

## AGENTS.md

res-965bd04705e66c59a362 · 1 file · review · structure only

litellm/rust/crates/gateway-inference/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-a1bbd4d47d5e9832fe79 · 1 file · review · structure only

litellm/rust/crates/redis-resolve/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-a54ff182c7e8acf56acf · 1 file · described · enrichment

AGENTS.md

Coding conventions for agents contributing to LiteLLM, beginning with when code comments are allowed.

## AGENTS.md

res-a5676824de5ac9e7b42a · 1 file · extracted · source excerpt

litellm/rust/crates/auth-gcp/src/google/AGENTS.md

Code here is what Python's google-auth does and has to stay usable by any Google service, not only Vertex AI. It must not import from \`crate::vertex\`

## AGENTS.md

res-a7f2811d48599e4a78bc · 1 file · review · structure only

litellm/rust/crates/secrets-azure/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-b4fc3ed0baee70133415 · 1 file · extracted · source excerpt

litellm/rust/crates/s3/AGENTS.md

Operation policy such as retries, timeouts and checksum settings stays with the caller, which adjusts the returned config builder

## AGENTS.md

res-b6eafd736155bb3e4cd1 · 1 file · extracted · source excerpt

litellm/rust/crates/host-python/AGENTS.md

This crate owns CPython execution mechanics for generic \`litellm-host\` machines and hooks. Consumers supply domain bindings, host operations, public result construction and callback policy. Neither Rust dependencies nor Python imports may require LiteLLM route modules or legacy \`Logging\`

## AGENTS.md

res-b9bd66e28223b1b814ac · 1 file · review · structure only

litellm/rust/crates/python-compat/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-ba4a0feef726e36fe3a2 · 1 file · extracted · source excerpt

litellm/rust/crates/host-http/AGENTS.md

Own the HTTP driver for hosted calls, including response-body demand, cancellation, and lifecycle observation

## AGENTS.md

res-bcfbeaee8d90a239b866 · 1 file · review · structure only

litellm/rust/crates/inference/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-bdf7724db9b0f6574f2c · 1 file · extracted · source excerpt

litellm/ui/litellm-dashboard/AGENTS.md

For URL query state (tabs, filters, pagination, deep links), follow \[.agents/skills/url-state/SKILL.md\](.agents/skills/url-state/SKILL.md)

## AGENTS.md

res-c94c71491422e1048035 · 1 file · review · structure only

litellm/rust/crates/http/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-d8e3d411d1ae0b730896 · 1 file · review · structure only

litellm/rust/crates/config/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-e6a738b38943b3082f2c · 1 file · review · structure only

litellm/rust/crates/gateway/src/middleware/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-f0c9c2da019a44a212b2 · 1 file · review · structure only

litellm/rust/crates/secrets-cyberark/AGENTS.md

Description pending.

Review — needs description

## AGENTS.md

res-fb5274866b0102c9764d · 1 file · extracted · source excerpt

litellm/rust/crates/auth-gcp/src/vertex/AGENTS.md

Code here is litellm's Python \`VertexBase.load\_auth\`, shared by every Vertex AI route: resolving \`vertex\_credentials\`, \`vertex\_project\` and \`vertex\_location\`, litellm's explicit \`aws\_\*\` login, project resolution and the key-file fallback. It logs in through \`crate::google\` and adds nothing google-auth itself would do

## Anthropic Messages Pass-Through Architecture

res-fb6dc183ac60a60e7f2c · 1 file · review · structure only

litellm/llms/anthropic/messages/architecture.md

Description pending.

Review — needs description

## api-proof.md

res-6a2f77318c27570bbec3 · 1 file · extracted · source excerpt

.github/pr-assets/customer-hierarchy-settings/api-proof.md

These are actual curl requests to a local proxy and a controlled HTTP provider, using synthetic records and keys. Addresses, header files and IDs below are placeholders. Response excerpts omit unrelated fields and credentials.

## at-rest

res-4743412b6865199243ec · 1 file · extracted · source excerpt

litellm/rust/crates/at-rest/AGENTS.md

Salt-key encryption of the values the Python proxy stores in the DB (model params, credentials, config rows), byte-compatible with \`litellm/proxy/common\_utils/encrypt\_decrypt\_utils.py\`. A crate that reads or writes one of those values depends on this crate and never re-implements a format

## Auth host steps

res-9f9052a755df53a0befd · 1 file · extracted · source excerpt

litellm/proxy/auth/host/steps/AGENTS.md

Python-only work \`PythonAuthHost\` runs behind one \`AuthHost\` method, the way \`litellm/router\_rust/steps/\` holds the router core's Python-only steps. \`litellm/rust/crates/gateway-auth-core/AGENTS.md\` holds the invariants, and they apply here unchanged

## Auth store

res-b700de0384517d236e10 · 1 file · extracted · source excerpt

litellm/rust/crates/auth-store/AGENTS.md

Database reads and writes for \`gateway-auth-core\`'s store ports. Each \`\*Database\` reads or writes one auth object through its \`repositories\` repository and shapes the row into the record the auth cache holds for it, so no host shapes a row on its own

## Authz

res-844bf4729bb9a9d38dcf · 1 file · extracted · source excerpt

litellm/rust/crates/gateway-auth-core/src/authz/AGENTS.md

Whether an authenticated caller may do what its request asks: call the route, call the model. Design, order and the layers still to come live in the Notion page "Auth High-level Picture", workstream 2

## Build &amp; Publish \`litellm-proxy-extras\`

res-4e5fd8d69875e6eff43d · 1 file · extracted · source excerpt

litellm/proxy-extras/build\_and\_publish.md

This runbook covers building and publishing a new version of the \`litellm-proxy-extras\` PyPI package. For use by litellm engineers only.

## Cache boundary

res-cedc7ece82f86b65df27 · 1 file · extracted · source excerpt

litellm/rust/crates/python-bridge/src/cache/AGENTS.md

This folder owns how Rust inference reaches the selected Python cache. Cache algorithms, storage protocols and response-cache semantics belong to their cache crates

## callbacks-spend-log

res-e0cb43e562124323c4fe · 1 file · extracted · source excerpt

litellm/rust/crates/callbacks-spend-log/AGENTS.md

This crate is the spend log callback: on a finished call it gathers what the hooks and the host know, asks \`spend-log-row\` for the row and its ledger columns, and queues the result in \`spend-log-writer\`

## Changelog

res-fc151bd987e728ce7614 · 1 file · extracted · source excerpt

litellm/deploy/terraform/provider/CHANGELOG.md

All notable changes to this project will be documented in this file.

## Chat UI Design Reference

res-e71f389a888774614c70 · 1 file · extracted · source excerpt

litellm/ui/litellm-dashboard/src/components/chat/design.md

Tactical guide for building chat UI features. Copy patterns exactly — don't improvise spacing, colors, or components.

## Chat UI — Agent Instructions

res-e017a8642573e6d3e358 · 1 file · extracted · source excerpt

litellm/ui/litellm-dashboard/src/components/chat/AGENTS.md

Read \`design.md\` first. That file is the \_what\_ (tokens, components, patterns). This file is the \_when and how\_: decision trees for ambiguous cases, and the checklist to run before you're done.

## CI

res-f0cbd6aa0372f04d8e3a · 1 file · extracted · source excerpt

.github/AGENTS.md

Integration groups and replica runs remain in \`workflows/test-integration.yml\`. Do not duplicate them in another workflow.

## claude

res-1b66897a919412f81ff3 · 1 file · extracted · source excerpt

litellm/rust/crates/claude/AGENTS.md

What LiteLLM has to agree on with Claude Code, such as the ids \`/v1/models\` lists for its \`/model\` picker and how a listed id reads back as a route. The proxy reaches it through \`litellm.rust\_bridge.\_rust\` (re-exported from \`litellm/proxy/common\_utils/model\_listing\_utils.py\`) and the gateway depends on the crate,…

## ClickHouse storage

res-7778c98ea7b4a8140184 · 1 file · extracted · source excerpt

litellm/rust/crates/storage-clickhouse/AGENTS.md

The crate has no product tables, OTLP types, or named trace queries. \`litellm-spend-clickhouse\` supplies the gateway spend schema and row encoding

## Config load

res-a61f77514872ffb98f57 · 1 file · review · structure only

litellm/rust/crates/config-load/AGENTS.md

Description pending.

Review — needs description

## Content Filter Benchmarks

res-f5d274dab71f3d71a627 · 1 file · extracted · source excerpt

litellm/proxy/guardrails/guardrail\_hooks/litellm\_content\_filter/guardrail\_benchmarks/results/BENCHMARKS.md

Eval set: \`evals/block\_investment.jsonl\` — Emirates airline chatbot, "Block investment questions" policy. 85 BLOCK cases (investment advice), 122 ALLOW cases (airline queries, greetings, ambiguous terms).

## Contributing to LiteLLM

res-98e64bc1cd2db9333c6e · 1 file · extracted · source excerpt

.github/CONTRIBUTING.md

Thank you for your interest in contributing to LiteLLM! We welcome contributions of all kinds - from bug fixes and documentation improvements to new features and integrations.

## Cost path rules

res-51a150d148b0a32ea003 · 1 file · extracted · source excerpt

litellm/cost/AGENTS.md

Read \[README.md\](README.md) first. It traces a call from \`completion\_cost\` to the function that prices it.

## CustomLoggerV2 user guide

res-0ce661e62f0d27bdb5ac · 1 file · extracted · source excerpt

litellm/integrations/custom\_logger\_v2/user-guide.md

CustomLoggerV2 is the callback API where each handler declares the hook it runs on, the fields it reads, the fields it writes and whether it may stop the request. LiteLLM uses those declarations to order callbacks, to build only the data someone asked for, and to keep read-only callbacks off the request path.

## Data Privacy and Security

res-ac3050733d58345444c2 · 1 file · extracted · source excerpt

.github/SECURITY.md

LiteLLM maintains a security announcements mailing list that is open to anyone. Subscribers receive advance notice, typically one to two days, before we release a fix for a particularly severe vulnerability or for any vulnerability exploitable by an unauthenticated attacker. This notice is provided on a best-effort…

## Database crate

res-027aad7315e00c5a0950 · 1 file · extracted · source excerpt

litellm/rust/crates/db/AGENTS.md

The connection side of the Rust database layer: \`ConnectOptions\`, \`Pools\`, error classification, \`observe\`, \`within\`, \`Statements\` and \`health\_check\`. It holds no queries. Every static query, its row type and its tests live in \`crates/repositories\`, one folder per repository, and run only through that repository.…

## Database Migration Runbook

res-9546ddc3aaefefdaf50a · 1 file · extracted · source excerpt

litellm/proxy-extras/migration\_runbook.md

This is a runbook for creating and running database migrations for the LiteLLM proxy. For use for litellm engineers only.

## Database settings to a pool endpoint

res-fb4b5880550daaff84b3 · 1 file · extracted · source excerpt

litellm/rust/crates/db-resolve/AGENTS.md

The crate has two layers, like \`redis-resolve\`

## Errors

res-cd0d424e862697d5033a · 1 file · review · structure only

litellm/rust/crates/gateway-auth-core/src/error/AGENTS.md

Description pending.

Review — needs description

## Experimental MCP Server Change Guidelines

res-6cbd73cc831e631104d3 · 1 file · extracted · source excerpt

litellm/proxy/mcp\_server/AGENTS.md

Read @../../../../AGENTS.md before changing this package.

## fnmatch

res-22cf3e154f6aab286f12 · 1 file · extracted · source excerpt

litellm/rust/crates/fnmatch/AGENTS.md

The glob dialect of Python's \`fnmatch.fnmatchcase\`, for config patterns Python LiteLLM already matches with it, such as JWT role maps, JWT routing selectors and cost discount model patterns. A crate that reads one of those patterns depends on this crate and never on another glob crate, whose dialect would change…

## Forwarding gateway

res-977d411da09e8d54eb37 · 1 file · extracted · source excerpt

litellm/rust/crates/gateway-forward/AGENTS.md

Only the Python supervisor in \`litellm/proxy/rust\_forward/\` starts forwarding mode, from \`litellm\` and from \`python -m gateway.launch\`. \`supervisor/children.py\` is the only writer of these variables, so adding, renaming or removing one changes \`settings.rs\` and \`children.rust\_spec\` in the same change. Every…

## Forwarding supervisor

res-293bf30e78b2661a1b11 · 1 file · extracted · source excerpt

litellm/proxy/rust\_forward/supervisor/AGENTS.md

A new behavior is a new fact, event or action in \`lifecycle\` with a property test in \`test\_lifecycle.py\`, never a condition in \`runtime\`

## framer

res-43635fe47ecb758f3fd0 · 1 file · extracted · source excerpt

litellm/rust/crates/framer/AGENTS.md

Splits a provider's byte stream into the units of its wire format. It knows SSE and the AWS event stream, and nothing about what a unit's payload means

## Gateway auth core

res-c788bbfa29e04c6bcd2a · 1 file · extracted · source excerpt

litellm/rust/crates/gateway-auth-core/AGENTS.md

Every proxy auth decision for the planner, the master key, virtual keys and JWTs, behind one \`AuthHost\` trait. The Python proxy runs it through \`python-bridge/src/auth/\`, and the gateway's Rust host through \`gateway/src/host/auth\`. \`common\_checks\`, the authorization stage that runs after either path, is still…

## Gateway authentication

res-3fd05da3f2bd7a2863a2 · 1 file · extracted · source excerpt

litellm/rust/crates/gateway-auth/AGENTS.md

Axum wiring for \`gateway-auth-core\`, and nothing else: it reads a credential off a request, hands it to an authenticator, puts the caller that comes back on the request and turns a failure into a response

## Gateway image entry point

res-0a678a5244f8de739436 · 1 file · review · structure only

litellm/runtime/gateway/AGENTS.md

Description pending.

Review — needs description

## general.md

res-0686301e0811499cf925 · 1 file · review · structure only

.github/PULL\_REQUEST\_TEMPLATE/general.md

Description pending.

Review — needs description

## How you work

res-f9343e4ded79601fd3bd · 1 file · extracted · source excerpt

litellm/proxy/common\_utils/codex\_base\_instructions.md

You are a coding agent running in the Codex CLI, a terminal-based coding assistant. Codex CLI is an open source project led by OpenAI. You are expected to be precise, safe, and helpful.

## Ledger accounting

res-dd69d95ae6513adb67ff · 1 file · review · structure only

litellm/rust/crates/spend-log-writer/src/ledger/AGENTS.md

Description pending.

Review — needs description

## Lens gateway boundary

res-99df9dae909dda51243e · 1 file · review · structure only

litellm/integrations/lens/AGENTS.md

Description pending.

Review — needs description

## LiteLLM Health Check Client

res-bebd521f933f204980a4 · 1 file · extracted · source excerpt

litellm/scripts/health\_check/health\_check\_client\_README.md

A health check tool for testing all configured models on a LiteLLM proxy. Tests each model with completion/embedding requests and reports health status, errors, and response times.

## LiteLLM Provider

res-28da13b8f96709e79c21 · 1 file · extracted · source excerpt

litellm/deploy/terraform/provider/docs/index.md

The LiteLLM provider allows Terraform to manage LiteLLM resources. LiteLLM is a proxy service that standardizes the input/output across different LLM APIs, providing a unified interface for various language model providers.

## MCP Semantic Tool Filter Architecture

res-e63e383bd76317ff9417 · 1 file · extracted · source excerpt

litellm/proxy/hooks/mcp\_semantic\_filter/ARCHITECTURE.md

When multiple MCP servers are connected, the proxy may expose hundreds of tools. Sending all tools in every request wastes context window tokens and increases cost. The semantic filter keeps only the top-K most relevant tools based on embedding similarity.

## Model catalog refresh

res-c60637c063cdee31024e · 1 file · review · structure only

litellm/rust/crates/model-catalog-refresh/AGENTS.md

Description pending.

Review — needs description

## Model cost bridge

res-d3fb1d55f89b37eb5362 · 1 file · review · structure only

litellm/rust/crates/python-bridge/src/model\_cost/AGENTS.md

Description pending.

Review — needs description

## Ownership

res-17bd827683f57a2e1ae7 · 1 file · review · structure only

litellm/rust\_bridge/AGENTS.md

Description pending.

Review — needs description

## Pass-Through Endpoints Architecture

res-a22dace1bbf70fb47f03 · 1 file · extracted · source excerpt

litellm/proxy/pass\_through\_endpoints/architecture.md

Even "pass-through" endpoints must perform essential transformations. The request \*\*body\*\* passes through unchanged, but:

## passthrough-api-proof.md

res-076c95005352201d199e · 1 file · extracted · source excerpt

.github/pr-assets/customer-hierarchy-settings/passthrough-api-proof.md

The OpenAI passthrough route now resolves customer organization, team and effective member model restrictions before forwarding the request. It uses the existing customer resolver and model matcher, then checks the model again after hooks. Gateway key permissions still apply.

## Platforms

res-5b45fda4f0c1036df66e · 1 file · extracted · source excerpt

litellm/proxy/rust\_forward/platform/AGENTS.md

Every OS-specific operation sits behind \`Platform\`, which \`supervise\` picks once with \`current\_platform()\`. The supervisor, \`mode.py\` and the entry points never check the OS themselves, so a new OS difference becomes a \`Platform\` member and never an \`os.name\` check somewhere else

## Policy Engine Architecture

res-64130e74c6c69574d34e · 1 file · extracted · source excerpt

litellm/proxy/policy\_engine/architecture.md

The Policy Engine allows administrators to define policies that combine guardrails with scoping rules. Policies can target specific teams, API keys, and models using wildcard patterns, and support inheritance from base policies.

## Proxy

res-65efb501da97b41dda64 · 1 file · review · structure only

litellm/proxy/AGENTS.md

Description pending.

Review — needs description

## Python cache delegation

res-a1206908612349dc9a41 · 1 file · extracted · source excerpt

litellm/rust/crates/python-bridge/src/cache/python/AGENTS.md

This directory lets Rust inference use a selected Python cache. \`service.rs\` implements the injected Rust response-cache service and yields typed cache operations. \`host.rs\` delivers each operation's result back to Rust. Asynchronous lookups and stream stores go through \`litellm.rust\_bridge.host.cache\`, which reads…

## Python forwarding compatibility

res-d78ef9d6d6387a950a85 · 1 file · extracted · source excerpt

litellm/rust/crates/gateway-forward/FORWARDING.md

The opt-in forwarding gateway serves HTTP/1.1 and WebSockets in front of Python. Python still owns every route and policy. Its protocol contract and environment settings are in \[AGENTS.md\](AGENTS.md)

## Python secret-manager test parity

res-c243139feb1eea2f7b80 · 1 file · extracted · source excerpt

litellm/rust/crates/secrets/PARITY.md

The inventory covers 132 tests in the secret-manager suites and the legacy secret-manager utility suites. It maps 108 tests to Rust coverage and identifies 24 tests owned by other layers or live environments. Rust tests exercise requests, returned values, caching, routing and failure behavior. Multiple Python tests…

## Release Process

res-b4879fee2ff344993799 · 1 file · extracted · source excerpt

litellm/deploy/terraform/provider/RELEASING.md

This document describes the release process for the LiteLLM Terraform Provider.

## Repositories crate

res-a3985ae4795dd49de3e1 · 1 file · extracted · source excerpt

litellm/rust/crates/repositories/AGENTS.md

Read \[README.md\](README.md) before adding or changing a repository or a query. It sets the layout (one folder per repository, with \`repository.rs\`, \`queries.rs\` and \`queries/\*.sql\`), the rule that queries stay private to their folder and run only through \`Database::run\`, and how to test and refresh \`.sqlx\`

## Requirements

res-685ca2a0b4a9c53a8081 · 1 file · extracted · source excerpt

litellm/rust/crates/coroutine/AGENTS.md

Core must pause mid-call to ask the host for things it cannot do itself (Python callbacks, secret and token reads, \`before\_send\` rewrites, stream demand), then continue where it stopped. Any change to this crate must keep every requirement below. The alternatives section says which one each rejected design breaks

## Response caching

res-15d0a4859e2e68d739e4 · 1 file · extracted · source excerpt

litellm/rust/crates/cache-response/AGENTS.md

Design this crate for shared Rust execution used by the Python SDK and the Rust gateway. The Python SDK will remain, with more core execution moving to Rust and Python callbacks staying in Python. The Rust gateway is still evolving and is intended to replace the Python proxy. Keep response-cache policy independent…

## Resumable execution

res-f593ea4db220b703c649 · 1 file · extracted · source excerpt

litellm/rust/crates/host/src/machine/AGENTS.md

Keep the contract independent of the coroutine implementation. Drivers and wrappers can implement \`Machine\` without constructing a coroutine. Keep existing public imports through \`litellm\_host::machine\` stable when reorganizing private modules

## Route boundary

res-f3f52b68f6d08b692364 · 1 file · extracted · source excerpt

litellm/rust/crates/python-bridge/src/routes/AGENTS.md

These invariants apply to lifecycle-bearing public calls. Value-oriented APIs that return an already running Future retain their explicit contract

## Routes

res-73d090002090601c0dc9 · 1 file · extracted · source excerpt

litellm/rust/crates/gateway-auth-core/src/routes/AGENTS.md

Whether a route may be called. Its failures follow the same convention as \`error/\`

## rules

res-00d8a01c04aab161526b · 1 file · review · structure only

litellm/rust/crates/llms/src/aws\_textract/ocr/AGENTS.md

Description pending.

Review — needs description

## rules

res-030e29fb00581fb2bf55 · 1 file · review · structure only

litellm/rust/crates/llms-types/src/providers/bedrock/AGENTS.md

Description pending.

Review — needs description

## rules

res-131d0a09704a0db509eb · 1 file · review · structure only

litellm/rust/crates/llms/src/bedrock\_mantle/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-198d15d46677dd1dfb9c · 1 file · review · structure only

litellm/rust/crates/llms/src/anthropic/chat/AGENTS.md

Description pending.

Review — needs description

## rules

res-1df5801b90019e09b2b1 · 1 file · review · structure only

litellm/rust/crates/llms/src/openrouter/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-1fa1a77ae7a9623837c4 · 1 file · review · structure only

litellm/rust/crates/llms/src/edenai/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-352e2d454033e526ae32 · 1 file · review · structure only

litellm/rust/crates/llms-types/src/formats/batches/AGENTS.md

Description pending.

Review — needs description

## rules

res-385a6fa50d2bb12eef45 · 1 file · review · structure only

litellm/rust/crates/llms/src/bedrock/audio\_transcription/AGENTS.md

Description pending.

Review — needs description

## rules

res-3d016fcee94665a238b6 · 1 file · review · structure only

litellm/rust/crates/llms-types/src/providers/minimax/AGENTS.md

Description pending.

Review — needs description

## rules

res-3d3d918f58218591c34a · 1 file · review · structure only

litellm/rust/crates/llms/src/bedrock/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-41b704ac4e9e248aaa63 · 1 file · review · structure only

litellm/rust/crates/llms/src/openai\_like/chat/AGENTS.md

Description pending.

Review — needs description

## rules

res-4ab1eb14efdeaa8d5109 · 1 file · review · structure only

litellm/rust/crates/llms/src/tencent/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-52e6aaf85fa05d22126a · 1 file · review · structure only

litellm/rust/crates/llms/src/reducto/ocr/AGENTS.md

Description pending.

Review — needs description

## rules

res-56b05147579ec7333b66 · 1 file · review · structure only

litellm/rust/crates/llms/src/bedrock/messages/claude\_platform/AGENTS.md

Description pending.

Review — needs description

## rules

res-5b15697b648e31469ae5 · 1 file · review · structure only

litellm/rust/crates/llms/src/openai/responses/AGENTS.md

Description pending.

Review — needs description

## rules

res-6b340437e76656cda18b · 1 file · review · structure only

litellm/rust/crates/llms/src/bedrock/AGENTS.md

Description pending.

Review — needs description

## rules

res-73e6293ad5a8b1264f29 · 1 file · review · structure only

litellm/rust/crates/llms-types/src/formats/chat\_completions/AGENTS.md

Description pending.

Review — needs description

## rules

res-73fb0603f537df7b931f · 1 file · review · structure only

litellm/rust/crates/llms/src/cohere/ocr/AGENTS.md

Description pending.

Review — needs description

## rules

res-76cda8d4a3825d554b76 · 1 file · review · structure only

litellm/rust/crates/llms-types/src/providers/vertex\_ai/AGENTS.md

Description pending.

Review — needs description

## rules

res-794b6b2828e43d1a5042 · 1 file · review · structure only

litellm/rust/crates/llms-types/src/formats/responses/AGENTS.md

Description pending.

Review — needs description

## rules

res-7984870e1413a20cb6a2 · 1 file · review · structure only

litellm/rust/crates/llms/src/azure\_ai/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-7fe73a2fbcba9f2b11fd · 1 file · review · structure only

litellm/rust/crates/llms/src/minimax/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-820d2c8d6c4852746be7 · 1 file · review · structure only

litellm/rust/crates/llms/src/anthropic/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-84df1bbd7b166527d9c3 · 1 file · review · structure only

litellm/rust/crates/llms-types/src/formats/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-88a99ae51c9bed955217 · 1 file · review · structure only

litellm/rust/crates/llms/src/vertex\_ai/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-8ac65c22232ca926cef5 · 1 file · review · structure only

litellm/rust/crates/llms/src/prompt\_cache/AGENTS.md

Description pending.

Review — needs description

## rules

res-8c21fadd96965a90e11c · 1 file · review · structure only

litellm/rust/crates/llms/src/anthropic/count\_tokens/AGENTS.md

Description pending.

Review — needs description

## rules

res-91d2a972a493a43fd5f1 · 1 file · review · structure only

litellm/rust/crates/llms-types/src/formats/audio\_transcription/AGENTS.md

Description pending.

Review — needs description

## rules

res-9548f6734ad190f93162 · 1 file · review · structure only

litellm/rust/crates/llms/src/mistral/ocr/AGENTS.md

Description pending.

Review — needs description

## rules

res-96e9d2cd92e9339ba127 · 1 file · review · structure only

litellm/rust/crates/llms/src/azure\_ai/ocr/AGENTS.md

Description pending.

Review — needs description

## rules

res-99de63aec265e30c378a · 1 file · review · structure only

litellm/rust/crates/llms/AGENTS.md

Description pending.

Review — needs description

## rules

res-9ffba01398694220df9e · 1 file · review · structure only

litellm/rust/crates/llms/src/openrouter/responses/AGENTS.md

Description pending.

Review — needs description

## rules

res-a3e89c8a94c3cf97345c · 1 file · review · structure only

litellm/rust/crates/llms-types/src/providers/anthropic/AGENTS.md

Description pending.

Review — needs description

## rules

res-a6475f0a585a75bde658 · 1 file · review · structure only

litellm/rust/crates/llms/src/nace/ocr/AGENTS.md

Description pending.

Review — needs description

## rules

res-a9b759e700eb8578fd39 · 1 file · review · structure only

litellm/rust/crates/llms/src/bedrock/messages/invoke/AGENTS.md

Description pending.

Review — needs description

## rules

res-c6552187cbdd94233c0b · 1 file · review · structure only

litellm/rust/crates/llms-types/src/formats/ocr/AGENTS.md

Description pending.

Review — needs description

## rules

res-c8c3acb59785f36ad9c4 · 1 file · review · structure only

litellm/rust/crates/llms/src/openai\_like/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-c8d4f6cc68502dcb6d2e · 1 file · review · structure only

litellm/rust/crates/llms/src/anthropic/AGENTS.md

Description pending.

Review — needs description

## rules

res-cdc93c4b115acded967c · 1 file · review · structure only

litellm/rust/crates/llms/src/vertex\_ai/ocr/AGENTS.md

Description pending.

Review — needs description

## rules

res-d2bdb712aa654dfdf082 · 1 file · review · structure only

litellm/rust/crates/llms/src/anthropic/batches/AGENTS.md

Description pending.

Review — needs description

## rules

res-db29cc5c4b2b92632a58 · 1 file · review · structure only

litellm/rust/crates/llms-types/AGENTS.md

Description pending.

Review — needs description

## rules

res-e37ebbf5a2f0442d8b1e · 1 file · review · structure only

litellm/rust/crates/llms/src/deepseek/messages/AGENTS.md

Description pending.

Review — needs description

## rules

res-f45e7861a50315dfbd99 · 1 file · review · structure only

litellm/rust/crates/llms/src/bedrock/chat/AGENTS.md

Description pending.

Review — needs description

## rules

res-f7d7ffd9feca6046ad8d · 1 file · review · structure only

litellm/rust/crates/llms/src/base\_llm/messages/AGENTS.md

Description pending.

Review — needs description

## Rust forwarding, Python half

res-a4a32c81291463a84ca6 · 1 file · extracted · source excerpt

litellm/proxy/rust\_forward/AGENTS.md

With \`LITELLM\_RUST\_FIRST\` on, a supervisor runs the Rust gateway on the public port and Python on a private loopback listener. Rust answers the requests it admits itself, which today is \`POST /v1/messages\` from a caller with the master key or a virtual key that carries no limits beyond \`rpm\_limit\`, \`tpm\_limit\`,…

## Rust host modules

res-9fa692086f587ced1f9b · 1 file · extracted · source excerpt

litellm/rust\_bridge/host/AGENTS.md

Python behavior Rust needs but does not own, behind one module per question. Rust imports a module here by path and calls a function by name

## Rust workspace rules

res-eea1e74cda08375b0b58 · 1 file · extracted · source excerpt

litellm/rust/AGENTS.md

For keeping secrets out of Debug output, follow \[.agents/skills/rust-redaction/SKILL.md\](.agents/skills/rust-redaction/SKILL.md)

## rust.md

res-b75408f5fec453a5fff2 · 1 file · review · structure only

.github/PULL\_REQUEST\_TEMPLATE/rust.md

Description pending.

Review — needs description

## SCIM v2 Integration for LiteLLM Proxy

res-e83bdb68bdf0f37a734e · 1 file · extracted · source excerpt

litellm/proxy/management\_endpoints/scim/README\_SCIM.md

This module provides SCIM v2 (System for Cross-domain Identity Management) endpoints for LiteLLM Proxy, allowing identity providers to manage users and teams (groups) within the LiteLLM ecosystem.

## Security Scans

res-ba75d05ff3004f2be414 · 1 file · review · structure only

litellm/scripts/ci\_cd/security\_scans\_readme.md

Description pending.

Review — needs description

## spend-log-row

res-6e8a2424537991c6cc4c · 1 file · extracted · source excerpt

litellm/rust/crates/spend-log-row/AGENTS.md

This crate owns the formats one billed request is stored in. It decides every column and key, and nothing else does

## spend-log-writer

res-2f693be0724776470d66 · 1 file · extracted · source excerpt

litellm/rust/crates/spend-log-writer/AGENTS.md

This crate carries queued requests and writes them to the ledger. It decides no column, key, or count

## starlette

res-cbd92ebb0683067f8383 · 1 file · extracted · source excerpt

litellm/rust/crates/starlette/AGENTS.md

Starlette's route template syntax, for route templates Python LiteLLM registers with FastAPI and matches with starlette, such as \`LiteLLMRoutes\` groups and pass-through \`path\`s. A crate that reads one of those templates depends on this crate and never parses \`{name:convertor}\` itself

## Store

res-ee86aebaafc955284ed9 · 1 file · extracted · source excerpt

litellm/rust/crates/model-catalog/src/store/AGENTS.md

A source that writes its own rows does it inside \`Store::write\` and says what the write did to the keys. A key appended after every other key is added to a current index in place, so registering many rows scans the rows once, a write that only changed values keeps the index, and any other write or a failed one drops it

## Test Key Patterns Standard

res-9614ed1748fc2efbfc7f · 1 file · extracted · source excerpt

litellm/scripts/ci\_cd/TEST\_KEY\_PATTERNS.md

Standard patterns for test/mock keys and credentials in the LiteLLM codebase to avoid triggering secret detection.

## Vertex AI Messages login parity

res-ba23b80176e2d51150e4 · 1 file · extracted · source excerpt

litellm/rust/crates/auth-gcp/PARITY.md

Vertex AI logins go through \`src/vertex/\`, built on the Google login in \`src/google/\` and Google's Rust SDK (\`google\_cloud\_auth\` 1.16). Claude on Vertex AI \`/v1/messages\` is the route that uses it today. This file lists the login paths Python's google-auth handled that the SDK alone does not. A path is Legacy when…

## WebSearch Interception Architecture

res-ad3fd7fd427d37b80940 · 1 file · extracted · source excerpt

litellm/integrations/websearch\_interception/ARCHITECTURE.md

Server-side WebSearch tool execution for models that don't natively support it (e.g., Bedrock/Claude).

## YAML

res-db6fc06e0f2508ccbefc · 1 file · review · structure only

litellm/rust/crates/yaml/AGENTS.md

Description pending.

Review — needs description

