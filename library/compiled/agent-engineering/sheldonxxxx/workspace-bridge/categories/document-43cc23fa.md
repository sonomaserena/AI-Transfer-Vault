# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Agent setup runbook

res-08ed73dd6a1db0a253f6 · 1 file · extracted · source excerpt

docs/AGENT\_SETUP.md

Use this runbook when a user asks an AI/coding agent to install or configure Hashi. \[Setup\](SETUP.md) is the canonical human guide; \[Contributing\](../CONTRIBUTING.md) covers repository development.

## AGENTS.md

res-a54ff182c7e8acf56acf · 1 file · extracted · source excerpt

AGENTS.md

Instructions for AI/coding agents contributing to this repository. For installing or configuring Hashi on behalf of a user, follow \[docs/AGENT\_SETUP.md\](docs/AGENT\_SETUP.md). For human contributor detail, see \[CONTRIBUTING.md\](CONTRIBUTING.md).

## Architecture

res-ff21b6b9a3a33e9d9056 · 1 file · extracted · source excerpt

docs/ARCHITECTURE.md

Source-accurate reference for Hashi: Bridge control plane plus local Manager, authoritative Nodes, Node-supervised agent plugins (Claude Code, Codex, OpenCode, Pi), exact workspace routes, Agent Protocol v2, optional secure MCP tunnel, native services on macOS and Linux, manual package updates, and bounded logs.

## Changelog

res-06572a96a58dc510037d · 1 file · review · structure only

CHANGELOG.md

Description pending.

Review — needs description

## Contributing

res-eca12c0a30e25b4b4652 · 1 file · extracted · source excerpt

CONTRIBUTING.md

Human contributor guide for Hashi. Agents contributing to this repository follow \[AGENTS.md\](AGENTS.md) plus the relevant sections below. End-user installation is covered by \[docs/SETUP.md\](docs/SETUP.md), not here.

## General file tools and write policy

res-48035b931d949a1f1aa2 · 1 file · extracted · source excerpt

docs/FILE\_ACCESS.md

All paths are relative to the selected workspace, for example \`path="src/main.py"\`. Handoffs are kept in Bridge state, not in the workspace; read them with \`list\_handoffs\`. Image uploads are kept in Node state, not in the workspace.

## Handoff protocol

res-94a83988f059300af779 · 1 file · extracted · source excerpt

docs/HANDOFF\_PROTOCOL.md

ChatGPT owns understanding, technical decisions, scoped instructions, acceptance criteria and code review. The local agent implements and runs checks. After publishing or dispatching a handoff, ChatGPT reports the handoff id and next step directly to the user; it does not need to watch implementation. For manual…

## Image support

res-59ec411268af0fdaa1c7 · 1 file · extracted · source excerpt

docs/IMAGE\_SUPPORT.md

No separate image reader or tunnel. \`representation\` defaults to \`auto\`: supported raster bytes yield an image; other files keep the existing UTF-8 text behavior. Use \`text\` to explicitly select text or \`image\` to require a supported raster. Omit \`offset\` and \`limit\` for images; non-default text pagination is…

## MCP run events for ChatGPT

res-fd3a4b4ff41f41a8f780 · 1 file · extracted · source excerpt

docs/EVENTS.md

Hashi implements the webhook contract documented in \[OpenAI MCP Events\](https://developers.openai.com/plugins/build/mcp-events). ChatGPT can monitor run completion and pending interactions in Work chats on ChatGPT web, Work chats with Cloud selected in the desktop app, and dots. Workspace plugin and event-task…

## MCP tool reference

res-5d13ebe4a737c4999162 · 1 file · extracted · source excerpt

docs/MCP\_TOOLS.md

One endpoint: \`/mcp\`, served by the official MCP Python SDK in stateless JSON mode. It answers the 2025 protocol versions and 2026-07-28; the \`MCP-Protocol-Version\` header selects the era. Header: \`X-Bridge-Token\`. This header belongs in the local tunnel configuration/environment, not tool arguments. A request…

## Operations

res-3b441db82a6aa05a4005 · 1 file · extracted · source excerpt

docs/OPERATIONS.md

Public operator guide for Hashi: state, services, manual upgrades, release identity, logging, notifications, recovery, and troubleshooting. For installation see \[Setup\](SETUP.md); for architecture see \[Architecture\](ARCHITECTURE.md).

## Package a skill with an existing ChatGPT MCP app

res-5be709ec12fa74ec7d5b · 1 file · extracted · source excerpt

docs/PLUGIN\_SKILL\_PACKAGING.md

Use this workflow for a private, local, or workspace plugin that combines one self-contained skill with an already registered MCP app. Normal builds resolve the app's technical ID from dedicated configuration, environment, or CLI, without a downloaded plugin ZIP. The builder does not call OpenAI APIs, upload…

## Primary references

res-8d461432b25b3fd68dad · 1 file · extracted · source excerpt

docs/REFERENCES.md

References establish external interfaces, not proof of a real deployment.

## Runtime protocol

res-756c457c330ac2330823 · 1 file · extracted · source excerpt

docs/RUNTIME\_PROTOCOL.md

Hashi owns workspace authorization, handoffs, model policy, run records, and audit. An authoritative Node owns the workspace filesystem/Git/ handoff data plane and supervises its agent plugins. An agent plugin owns its native process or SDK, session files, model syntax, and security enforcement. Pi, Codex, Claude…

## Runtimes

res-38724995128c296843f8 · 1 file · extracted · source excerpt

docs/RUNTIMES.md

Consolidated Pi, Codex, Claude Code, and OpenCode runtime notes for Hashi \`1.1.0\`. For the wire contract see \[Runtime Protocol\](RUNTIME\_PROTOCOL.md); for service commands see \[Setup\](SETUP.md) and \[Operations\](OPERATIONS.md).

## Security model

res-2605206b7e64be69186f · 1 file · extracted · source excerpt

docs/SECURITY.md

Restrict a remote ChatGPT tool connection to explicitly enabled project mappings, with no arbitrary command execution and read-only access by default. Only local administrators may explicitly enable bounded source-text writes, name the checks ChatGPT may run, and, separately, opt in to Runtime Protocol agent…

## Security policy

res-ac3050733d58345444c2 · 1 file · extracted · source excerpt

.github/SECURITY.md

Hashi connects a remote model to files and agents on your machine, so we treat security reports as the highest priority.

## Setup

res-22495e73839073b1b84e · 1 file · extracted · source excerpt

docs/SETUP.md

Single canonical human installation and configuration guide for Hashi. Follow it top to bottom. For daily operation see \[Operations\](OPERATIONS.md); for Pi/Codex/Claude Code specifics see \[Runtimes\](RUNTIMES.md).

