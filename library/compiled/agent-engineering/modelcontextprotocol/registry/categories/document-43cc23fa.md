# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Adding a new package registry

res-5e2b71c3cbc3ed9f341c · 1 file · extracted · source excerpt

docs/contributing/add-package-registry.md

The MCP Registry project is a \*\*metaregistry\*\*, meaning that it hosts metadata for MCP servers but does not host the code for the servers directly.

## Admin Operations

res-a3a3d878b6ebfa4b0615 · 1 file · extracted · source excerpt

docs/administration/admin-operations.md

This is a brief guide for admins and moderators managing content on the registry. All actions should be taken in line with the \[moderation policy\](../modelcontextprotocol-io/moderation-policy.mdx).

## Canary monitoring contract

res-c4e6bfa6a978312cac4e · 1 file · extracted · source excerpt

deploy/gateway-canary/monitoring.md

The existing VictoriaMetrics/vmagent/Grafana stack remains the monitoring backend. These changes use the existing single-threaded Vector DaemonSet, with unchanged CPU/memory requests and limits. Canary node autoscaling is capped at the existing two nodes. Managed GKE upgrades retain their existing temporary surge…

## CLAUDE.md

res-6ebdb617a8104a7756d0 · 1 file · extracted · source excerpt

CLAUDE.md

Publishing an MCP server does NOT happen through a pull request to this repository. Do NOT create a PR that adds a \`server.json\` or a server directory anywhere in this repository to publish or list a server, including under a namespace such as \`io.example/my-server/server.json\`. Even merging such a PR would not…

## Community Projects

res-6ee99fa005ee58b46703 · 1 file · extracted · source excerpt

docs/community-projects.md

The following is a list of notable community-driven projects in the ecosystem related to the MCP Registry.

## Connection lifetime and app CPU validation — 2026-10-28

res-0a7a7a048c233538daa1 · 1 file · extracted · source excerpt

tools/ingressbench/CONNECTION\_CPU\_VALIDATION.md

The CPU comparison changed only the app CPU request from 250m to 1 CPU, using the same connection-release image. Both runs retained two app replicas, pools of max 60/min 10 per replica, a 1-GiB app memory limit, and no app CPU limit. PostgreSQL retained its 2-CPU request, 3-CPU limit, 4-GiB memory limit, 512-MB…

## Constrained search/crawl benchmark — 2026-10-27

res-64ac516071dfd90b38fa · 1 file · extracted · source excerpt

tools/readbench/CONSTRAINED\_RESULTS.md

The local test reproduced CPU throttling, multi-second search latency, pool contention and slower publishing. A namespace suffix index plus an equivalent search predicate removed that overload in the tested workload. Forcing custom plans alone did not. Production and staging were not modified or load-tested.

## Contributing to server.json Schema

res-6951798440acfde34e4a · 1 file · extracted · source excerpt

docs/reference/server-json/CONTRIBUTING.md

This document describes the process for making and releasing changes to the \`server.json\` schema.

## Contributing to the MCP Registry

res-eca12c0a30e25b4b4652 · 1 file · extracted · source excerpt

CONTRIBUTING.md

Thank you for your interest in contributing!

## Coordinated CPU capacity candidate — 2026-10-28

res-c7cbae66df61f2af15be · 1 file · extracted · source excerpt

tools/ingressbench/COORDINATED\_CAPACITY.md

Follow-up: the \[production workload qualification\](WORKLOAD\_PROFILE.md) found material API/page-size, cache-locality and duration differences in this stress scenario. Its failed gate remains a failed gate, but it is not a validated acceptance test for the actual production cycle. Qualify the workload baseline…

## Copilot Instructions for MCP Registry

res-227c2c26cb2ee0ce0f46 · 1 file · extracted · source excerpt

.github/copilot-instructions.md

The \`data/seed.json\` file is seed data for local development only. Do NOT create pull requests that add or modify server entries in \`data/seed.json\` to publish a server.

## Cyclic crawl benchmark — 2026-10-27

res-da24f18cc82814ade557 · 1 file · extracted · source excerpt

tools/readbench/CYCLIC\_RESULTS.md

The three-character search minimum rejects short searches before service/database work. It \*\*did not demonstrate a bulk-crawl capacity improvement\*\*. Both versions completed the same crawl workload, including the local 10× scenario. These runs did not reproduce the sustained production queueing incident.

## dev-summit-2025-05-registry-goals-presentation.pdf

res-ce5f63bd56142fb670c8 · 1 file · review · structure only

docs/design/dev-summit-2025-05-registry-goals-presentation.pdf

Description pending.

Review — needs description

## dev-summit-2025-10-registry-status-presentation.pdf

res-1a60664aca54efa358ac · 1 file · review · structure only

docs/design/dev-summit-2025-10-registry-status-presentation.pdf

Description pending.

Review — needs description

## Diagnosing production overload

res-2a04c501dd3a8196fcec · 1 file · extracted · source excerpt

docs/administration/performance-observability.md

Use a shared time window to compare arrivals, completions, in-flight requests, pool acquisition, query execution, cache outcomes, and node CPU pressure. Record the deployed application version and ingress configuration alongside the window. Do not infer incoming demand from the existing request-rate graph: its…

## Ecosystem Vision

res-7eda86965c055954991b · 1 file · extracted · source excerpt

docs/design/ecosystem-vision.md

How the MCP Registry fits into the broader ecosystem and our vision for the future.

## Enhanced Server Validation Design

res-b1e0f6036bb22e2c4217 · 1 file · extracted · source excerpt

docs/design/proposed-enhanced-validation.md

NOTE: This document describes a proposed direction for improving validation of server.json data in the Official Registry. This work is in progress (including open PRs and discussions) in a collaborative process and may change significantly or be abandoned.

## Fixed-budget app replica comparison — 2026-10-28

res-673ec0155c7be5b9a39e · 1 file · extracted · source excerpt

tools/ingressbench/REPLICA\_CAPACITY\_VALIDATION.md

Follow-up \[generator calibration and DB isolation\](DELIVERY\_VALIDATION.md) establish local generator limitations and continued app CPU contention with a larger generator. The older results below remain bounded observations.

## Frequently Asked Questions

res-feda882bf0065dca776b · 1 file · extracted · source excerpt

docs/modelcontextprotocol-io/faq.mdx

Yes, you can change your server's status to \`deleted\` using the \`mcp-publisher status\` command:

## Generator calibration and DB isolation — 2026-10-28

res-972a17a4145979035be5 · 1 file · extracted · source excerpt

tools/ingressbench/DELIVERY\_VALIDATION.md

The instrumented driver now records scheduler, worker-queue, connection, TLS, first-byte and response-transfer timings by request kind and bounded cache outcome. Scheduled-to-completion latency remains available, so client delays are not silently excluded. CPU profiles are optional and remain local.

## Generic Registry API Specification

res-37bfcb6c2e64ad668f92 · 1 file · extracted · source excerpt

docs/reference/api/generic-registry-api.md

A standardized RESTful HTTP API for MCP registries to provide consistent endpoints for discovering and retrieving MCP servers.

## How to Authenticate When Publishing to the Official MCP Registry

res-e50f0931e615cfb5923a · 1 file · extracted · source excerpt

docs/modelcontextprotocol-io/authentication.mdx

You must authenticate before publishing to the official MCP Registry. The MCP Registry supports different authentication methods. Which authentication method you choose determines the namespace of your server's name.

## How to Automate Publishing with GitHub Actions

res-f1bab4ebf3ed53618c27 · 1 file · extracted · source excerpt

docs/modelcontextprotocol-io/github-actions.mdx

In your server project directory, create a \`.github/workflows/publish-mcp.yml\` file. Here is an example for npm-based local server, but the MCP Registry publishing steps are the same for all package types:

## Isolated database placement — 2026-10-29

res-13c54b5ecd6c6e92d2ee · 1 file · extracted · source excerpt

tools/ingressbench/ISOLATED\_PLACEMENT.md

The placement candidate is running in staging. This verifies rollout and placement only; it has \*\*not passed the representative burst/publish/recovery acceptance test\*\*. Production and public networking were not changed.

## Listing CPU diagnosis — 2026-10-28

res-070c46ca537bbec8ac5e · 1 file · extracted · source excerpt

tools/ingressbench/PROFILE\_VALIDATION.md

The subsequent \[fixed-budget two-versus-four app comparison\](REPLICA\_CAPACITY\_VALIDATION.md) tests the replica/placement hypothesis below. It improves origin latency but does not pass the complete offered-load gate.

## Local read-path results — 26 October 2026

res-5674e752f256842e462f · 1 file · extracted · source excerpt

tools/readbench/RESULTS.md

See \[the harness documentation\](README.md) for prerequisites and safeguards. \[Machine-readable evidence\](results/2026-10-26.json) contains every final trial, build/fixture hashes, database settings, statement deltas and plan summaries. The final run completed from a fresh database through cleanup without invalid…

## MCP Registry Aggregators

res-75b3b91866698052e201 · 1 file · extracted · source excerpt

docs/modelcontextprotocol-io/registry-aggregators.mdx

Aggregators are downstream consumers of the MCP Registry that provide additional value. For example, a server marketplace that provides user ratings and security scanning.

## MCP Registry Design Principles

res-590e8f686a8d6f9acacf · 1 file · extracted · source excerpt

docs/design/design-principles.md

These are the core constraints that guide the design of the MCP Registry. They are not exhaustive, but they are the most important principles that we will use to evaluate design decisions.

## MCP Registry Roadmap

res-6a17656d764b8e193035 · 1 file · extracted · source excerpt

docs/design/roadmap.md

This is a high-level roadmap for the MCP Registry. It is subject to change and not exhaustive, but it outlines the general thinking of the sequencing and scope of our work in this repository.

## MCP Registry Supported Package Types

res-fc4459d649720dcef930 · 1 file · extracted · source excerpt

docs/modelcontextprotocol-io/package-types.mdx

The MCP Registry supports several different package types, and each package type has its own verification method.

## MCP Registry Technical Architecture

res-140eef3ba41bdcf401d5 · 1 file · extracted · source excerpt

docs/design/tech-architecture.md

This document describes the technical architecture of the MCP Registry, including system components, deployment strategies, and data flows.

## Monitoring follow-up: 2026-11-08

res-965aca8c2876cc7048ce · 1 file · extracted · source excerpt

deploy/gateway-canary/monitoring-validation.md

The existing staging canary now reconstructs GKE CRI fragments and records retry/group timing totals while preserving the single-attempt histograms. The existing VictoriaMetrics and Grafana stack remains in use. No production apply was run and no nodes were added. Machine-readable evidence is in…

## Normal release flow restoration

res-f33b541daa91cdaa0192 · 1 file · extracted · source excerpt

deploy/release-flow-validation.md

Validated against both live stacks on 2026-11-06 with Pulumi \*\*3.188.0\*\*, matching GitHub Actions. These were refreshed, read-only previews. No deployment, merge, release publication or Kubernetes mutation was performed. The restoration takes effect after the workflow/code change is merged to \`main\`.

## Official MCP Registry API

res-f3ebd7df96556f79edb2 · 1 file · extracted · source excerpt

docs/reference/api/official-registry-api.md

This document describes the API for the official MCP Registry hosted at \`registry.modelcontextprotocol.io\`.

## Official MCP Registry Terms of Service

res-d9c1c2a6b02b9c690a3f · 1 file · extracted · source excerpt

docs/modelcontextprotocol-io/terms-of-service.mdx

These terms (“Terms”) govern your access to and use of the official MCP Registry (the service hosted at \[https://registry.modelcontextprotocol.io/\](https://registry.modelcontextprotocol.io/) or a successor location) (“Registry”), including submissions or publications of MCP servers, references to MCP servers or to…

## Official Registry Server.json Requirements

res-ac4aae83bf4d301f0ff4 · 1 file · extracted · source excerpt

docs/reference/server-json/official-registry-requirements.md

This document describes the additional requirements and validation rules that apply when publishing to the official MCP Registry at \`registry.modelcontextprotocol.io\`.

## Production behavior parity

res-ab293a7a5c7d6247ef8c · 1 file · extracted · source excerpt

deploy/gateway-canary/production-parity.md

Production's deployed ingress is the baseline. Staging is the validation environment, not the source of production sizing or behavior. This review uses production and staging \`nginx -T\`, production's installed Lua balancer, the committed Pulumi inputs, and bounded staging fixtures. Production is not modified.

## Production Gateway migration

res-72f680e7e1d38bc2d725 · 1 file · extracted · source excerpt

deploy/gateway-canary/production-migration.md

The \[production parity review\](production-parity.md) is the behavioral baseline, including corrections and explicit differences. Staging validates those settings; its reduced capacity is not a production sizing recommendation.

## Production Gateway migration completion — 2026-11-09

res-8ca37be1b8cf34a00d84 · 1 file · extracted · source excerpt

deploy/gateway-canary/production-completion.md

Production now uses OSS NGINX Gateway Fabric, Gateway API, Vector, cert-manager, VictoriaMetrics and Grafana. The final configuration was merged in \[PR #1829\](https://github.com/modelcontextprotocol/registry/pull/1829), after endpoint adoption in \[#1827\](https://github.com/modelcontextprotocol/registry/pull/1827)…

## Production read-trace comparison — 2026-10-29

res-5a998843959ce9c90d2e · 1 file · extracted · source excerpt

tools/ingressbench/WORKLOAD\_COMPARISON.md

The prepared-listing app reduced measured CPU use and startup delivery losses. The coordinated infrastructure candidate scaled from two to four nodes, but neither candidate passed the short delivery gate. Production was not changed. This is a four-minute broad-crawl comparison, not a completed production-cycle or…

## Production workload qualification — 2026-10-28

res-c3232e638614fd76e6ca · 1 file · extracted · source excerpt

tools/ingressbench/WORKLOAD\_PROFILE.md

Follow-up: \[the ordered read-trace comparison\](WORKLOAD\_COMPARISON.md) qualifies a final-minute broad-crawl read mix and compares the app and infrastructure candidates. Its cold-start limitations prevent treating it as a full-cycle pass.

## Publisher CLI Commands Reference

res-b4a47b17da73881683f5 · 1 file · extracted · source excerpt

docs/reference/cli/commands.md

Complete command reference for the \`mcp-publisher\` CLI tool.

## Publishing Remote Servers

res-7934d6d39cf19d22035c · 1 file · extracted · source excerpt

docs/modelcontextprotocol-io/remote-servers.mdx

The MCP Registry supports remote MCP servers via the \`remotes\` property in \`server.json\`:

## Pulumi staging canary qualification — 2026-11-06

res-aea92bbed536d39c5be9 · 1 file · extracted · source excerpt

deploy/gateway-canary/validation.md

The parallel OSS canary is serving the existing staging and Grafana hostnames at its own IP. Public DNS and ingress-nginx remain unchanged. The production preview contains no gateway changes, and no production apply was performed. The normal release workflows and staging image selection are unchanged; local…

## Quickstart: Publish an MCP Server to the MCP Registry

res-4d81876d7c7346d8438c · 1 file · extracted · source excerpt

docs/modelcontextprotocol-io/quickstart.mdx

This tutorial will show you how to publish an MCP server written in TypeScript to the MCP Registry using the official \`mcp-publisher\` CLI tool.

## Ready capacity versus autoscaling — 2026-10-28

res-ae4c47028f420a038bfd · 1 file · extracted · source excerpt

tools/ingressbench/WARM\_CAPACITY\_VALIDATION.md

Both arms used two connection-release application replicas with a 250m CPU request, no CPU limit, and max60/min10 connections per replica. The application pod UIDs and placement on the original two nodes were identical. PostgreSQL retained its 2-CPU request, 3-CPU quota, 4-GiB memory budget, 512-MB shared buffers…

## Registry API Changelog

res-4899b237cb5f01c0e65d · 1 file · extracted · source excerpt

docs/reference/api/CHANGELOG.md

Changes to the REST API endpoints and responses.

## Registry Authorization

res-2097f519243766c5bd12 · 1 file · extracted · source excerpt

docs/reference/api/registry-authorization.md

MCP registries wishing to implement authentication SHOULD follow the \[MCP Authorization Specification\](https://modelcontextprotocol.io/specification/draft/basic/authorization).

## Registry Extensions Specification

res-7fb544c88e00917cb2d4 · 1 file · extracted · source excerpt

docs/reference/api/extensions.md

A standardized way for registries to provide experimental or community-driven features without committing them to the core API specification.

## Registry Maintainer Onboarding

res-272d5d6ef6b205c9537e · 1 file · extracted · source excerpt

docs/administration/maintainer-onboarding.md

This guide covers onboarding new maintainers to the MCP Registry project.

## Release Guide

res-c5175610592ce29ea849 · 1 file · extracted · source excerpt

docs/contributing/releasing.md

1. \*\*Go to GitHub\*\*: Navigate to https://github.com/modelcontextprotocol/registry/releases 2. \*\*Click "Draft a new release"\*\* 3. \*\*Choose a tag\*\*: Click "Choose a tag" and type a new semantic version that follows the last one available (e.g., \`v1.0.0\`) 4. \*\*Generate notes\*\*: Click "Generate release notes" to…

## Security Policy

res-f6ed156e4bf5c7916806 · 1 file · extracted · source excerpt

SECURITY.md

Thank you for helping keep the Model Context Protocol and its ecosystem secure.

## Server JSON Schema Changelog

res-c309630bbdf6cc06f83c · 1 file · extracted · source excerpt

docs/reference/server-json/CHANGELOG.md

Changes to the server.json schema and format.

## server.json Format Specification

res-85ed17b4d1631e793d39 · 1 file · extracted · source excerpt

docs/reference/server-json/generic-server-json.md

A \`server.json\` file is a standardized way to describe MCP servers for registry publishing, client discovery, and package management.

## Staging autoscaling experiment — 2026-10-27

res-f5cbfb86bf60bc4b3441 · 1 file · extracted · source excerpt

tools/ingressbench/VALIDATION.md

Follow-up: \[connection lifetime and app CPU comparison\](CONNECTION\_CPU\_VALIDATION.md) records the next two burst/recovery tests, including their remaining capacity and idle-node limitations.

## Staging broad-search validation — 2026-10-27

res-e86b1eab2fc4282d1232 · 1 file · extracted · source excerpt

tools/readbench/STAGING\_SEARCH\_RESULTS.md

The tested combination passes this workload: select page keys using covering indexes before fetching records, plan searches for their actual parameter values, and give PostgreSQL a \*\*3-CPU quota on the existing nodes\*\*. The query change alone at 1.5 CPUs did not pass. Increasing the connection pool is not part of…

## Staging Gateway handoff validation — 2026-11-08

res-61e5cddf80492a23b744 · 1 file · extracted · source excerpt

deploy/gateway-canary/handoff-validation.md

Staging public traffic now uses the OSS Gateway Fabric data plane. The original Service UID, public IP \`35.222.36.75\`, node ports and health-check port were retained. The previously ephemeral IP is now a protected Pulumi-managed reservation. Both Gateway replicas and the existing Vector collectors run on the same…

## Staging public-IP handoff

res-1c9348092eb81e3498c2 · 1 file · extracted · source excerpt

deploy/gateway-canary/handoff.md

The staging handoff is opt-in and restricted to \`mcp-registry-staging\`. Production and the image/release workflows are unchanged. \`gatewayStagingHandoff: legacy\` prepares the new data plane but leaves public traffic on ingress-nginx. The validated staging configuration now uses \`gateway\` for public traffic.

## Standalone staging Gateway qualification

res-2b4a3a24b99747dac502 · 1 file · extracted · source excerpt

deploy/gateway-canary/standalone.md

This is the staging completion gate before any production migration. Production keeps its existing ingress and release flow. Staging uses OSS Gateway Fabric, Vector, cert-manager, VictoriaMetrics and Grafana on the existing nodes.

## Standalone staging qualification — 2026-11-08

res-89d118b0fed55157d265 · 1 file · extracted · source excerpt

deploy/gateway-canary/standalone-validation.md

This is a historical four-node qualification record. Everyday staging now uses the \[two-node compact profile\](compact-staging.md); the capacity measurements below do not describe that smaller layout.

## The MCP Registry

res-48c1be0054f67036d995 · 1 file · extracted · source excerpt

docs/modelcontextprotocol-io/about.mdx

The MCP Registry is the official centralized metadata repository for publicly accessible MCP servers, backed by major trusted contributors to the MCP ecosystem such as Anthropic, GitHub, PulseMCP, and Microsoft.

## The MCP Registry Moderation Policy

res-3c62e765161b81f5c130 · 1 file · extracted · source excerpt

docs/modelcontextprotocol-io/moderation-policy.mdx

This policy applies to the official MCP Registry at \`registry.modelcontextprotocol.io\`.

## Two-node staging and production qualification

res-80b553d1a82ea6672d96 · 1 file · extracted · source excerpt

deploy/gateway-canary/compact-staging.md

The worker pool has minimum=maximum=1; the database pool contains one node. Both use zero-surge node upgrades, so planned upgrades can interrupt staging rather than provision an extra VM. Application and Gateway HPAs are fixed at one replica. The Gateway PDB allows singleton eviction. A worker failure interrupts…

## Versioning Published MCP Servers

res-2d5bf6e400dff3a44f25 · 1 file · extracted · source excerpt

docs/modelcontextprotocol-io/versioning.mdx

MCP servers \*\*MUST\*\* define a version string in \`server.json\`. For example:

