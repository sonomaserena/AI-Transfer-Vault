# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## @modelcontextprotocol/server-everything

res-26938eb8eb1ff1c5259e · 1 file · review · structure only

src/everything/CHANGELOG.md

Description pending.

Review — needs description

## @modelcontextprotocol/server-filesystem

res-aed3ce87d8c0c76b868c · 1 file · review · structure only

src/filesystem/CHANGELOG.md

Description pending.

Review — needs description

## @modelcontextprotocol/server-memory

res-f99b73a3cbfa35000926 · 1 file · review · structure only

src/memory/CHANGELOG.md

Description pending.

Review — needs description

## @modelcontextprotocol/server-sequential-thinking

res-e98e2cd3dcac098a306b · 1 file · review · structure only

src/sequentialthinking/CHANGELOG.md

Description pending.

Review — needs description

## Additional links

res-bec5ccf260538c9d1646 · 1 file · extracted · source excerpt

ADDITIONAL.md

This is a curated collection of community-built frameworks and resources that simplify building MCP servers and clients, along with other useful tools, libraries, and references for working with MCP.

## Agentic software factory: inception

res-afe7cebe540dc925e328 · 1 file · extracted · source excerpt

docs/agent-guidance-inception.md

Inventory of the MCP Inspector's agentic software factory, a verdict on how each part carries over to this repo, and the ordered sub-issues that build our own. Tracker: \[#4858\](https://github.com/modelcontextprotocol/servers/issues/4858). This doc: \[#4859\](https://github.com/modelcontextprotocol/servers/issues/4859).

## Contributing to MCP Servers

res-eca12c0a30e25b4b4652 · 1 file · extracted · source excerpt

CONTRIBUTING.md

Thank you for your interest in improving the MCP reference servers. Contributors are genuinely valued, and this document explains how to get your input into a form the maintainers can act on quickly and consistently.

## Contribution model: issues, not pull requests

res-a8aba6ab7ec6a6e072f7 · 1 file · extracted · source excerpt

docs/contribution-model.md

This document records the repository's contribution model and the plan for the open backlog of outside pull requests it leaves behind. The policy itself is stated for contributors in \[\`CONTRIBUTING.md\`\](../CONTRIBUTING.md) and for agents in \[\`AGENTS.md\`\](../AGENTS.md) (Contributing); this document does not restate…

## Contributor Covenant Code of Conduct

res-ffdbe3a1e7ee93cacfc0 · 1 file · extracted · source excerpt

CODE\_OF\_CONDUCT.md

We as members, contributors, and leaders pledge to make participation in our community a harassment-free experience for everyone, regardless of age, body size, visible or invisible disability, ethnicity, sex characteristics, gender identity and expression, level of experience, education, socio-economic status,…

## Everything Server - Extension Points

res-212adb979c3509bc7748 · 1 file · review · structure only

src/everything/docs/extension.md

Description pending.

Review — needs description

## Everything Server - Features

res-56295a5367231619cc5a · 1 file · extracted · source excerpt

src/everything/docs/features.md

The server serves two protocol eras from one process, over stdio and over Streamable HTTP. A client's first message picks its era:

## Everything Server - How It Works

res-a038fad4c4f17494a688 · 1 file · review · structure only

src/everything/docs/how-it-works.md

Description pending.

Review — needs description

## Everything Server - Project Structure

res-98db2ba09c6d53836b08 · 1 file · review · structure only

src/everything/docs/structure.md

Description pending.

Review — needs description

## Everything Server - Startup Process

res-824410e0ddf61762964e · 1 file · extracted · source excerpt

src/everything/docs/startup.md

Every piece of per-connection state lives on the server instance that serves the connection: there are no maps keyed by session id. On stdio and on a 2025-era session one instance serves the whole connection; on the 2026-07-28 HTTP path each request gets its own instance, so what must outlive a request (a task, a…

## Everything Server – Architecture

res-79c8f174234c6ad2455c · 1 file · extracted · source excerpt

src/everything/docs/architecture.md

This documentation summarizes the current layout and runtime architecture of the \`src/everything\` package. It explains how the server starts, how transports are wired, where tools, prompts, and resources are registered, and how to extend the system.

## Everything Server – Server Instructions

res-e50c8330c7d7da20a450 · 1 file · extracted · source excerpt

src/everything/docs/instructions.md

Audience: These instructions are written for an LLM or autonomous agent integrating with the Everything MCP Server. Follow them to use, extend, and troubleshoot the server safely and effectively.

## MCP "Everything" Server - Development Guidelines

res-760917151a6370b5d44c · 1 file · extracted · source excerpt

src/everything/AGENTS.md

The repo-wide TypeScript, naming and MCP rules are in the root \[\`AGENTS.md\`\](../../AGENTS.md), which is loaded in every session. This file holds only what is specific to this server, and is loaded when a file in this directory is read. Beyond the root rules:

## MCP reference servers

res-a54ff182c7e8acf56acf · 1 file · extracted · source excerpt

AGENTS.md

This repository holds the official Model Context Protocol reference servers: seven standalone packages under \`src/\`, four in TypeScript (published to npm) and three in Python (published to PyPI). They are reference implementations, meant to show how each part of the protocol is used, not general-purpose products.

## MCP reference servers: the AI software factory

res-811502e6b87dc37ba039 · 1 file · extracted · source excerpt

docs/ai-software-factory.md

This document is the overview of how work gets done in this repository: the rules, the procedures, the gates and the scheduled automation that let a coding agent, driven by a maintainer, take an approved issue to a merged PR. It is written for someone who was not part of building it. It explains rather than rules:…

## pull\_request\_template.md

res-b2496e80299b8c3150b1 · 1 file · review · structure only

.github/pull\_request\_template.md

Description pending.

Review — needs description

## Releasing

res-87d6a57a759f2386bf9c · 1 file · extracted · source excerpt

RELEASING.md

How the packages in this repository are versioned and published, and what to do when a publish fails.

## Security Policy

res-f6ed156e4bf5c7916806 · 1 file · extracted · source excerpt

SECURITY.md

Thank you for helping keep the Model Context Protocol and its ecosystem secure. This page says how to report a vulnerability in one of the servers in this repository, and where to send a report that belongs somewhere else.

## The quality gate

res-f0a0699819cd4ad704fd · 1 file · extracted · source excerpt

docs/quality-gate.md

This is the reference for what is checked before code reaches \`v2/main\`: the stages of the pre-push gate, what GitHub CI runs and where, and how the two relate. The rule itself (run the gate before every push) is in \[\`AGENTS.md\`\](../AGENTS.md#before-pushing). Diagnosing a failing stage is the \`pre-push-gate\` skill.…

## Writing a skill and its eval cases

res-3484dfd1df81e3e65fe3 · 1 file · extracted · source excerpt

docs/skill-authoring.md

The \*\*rules\*\* for skill maintenance — the four numbered requirements, the invocation-mode policy, the listing budget — are in \[\`AGENTS.md\`\](../AGENTS.md#maintaining-the-skills). This page is the \_how\_: what makes a description fire, what makes an eval case measure the right thing, and the loop for tuning both. It…

