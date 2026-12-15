# Guide

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## @openai/codex-responses-api-proxy

res-eff3105885afd9e19a18 · 1 file · extracted · source excerpt

codex-rs/responses-api-proxy/npm/README.md

This package distributes the prebuilt \[Codex Responses API proxy binary\](https://github.com/openai/codex/tree/main/codex-rs/responses-api-proxy) for macOS, Linux, and Windows.

## \`codex-config\` loader

res-aecc1f0a7e1825f8c615 · 1 file · extracted · source excerpt

codex-rs/config/src/loader/README.md

This module is the canonical place to \*\*load and describe Codex configuration layers\*\* (user config, CLI/session overrides, cloud-managed config, managed config, and MDM-managed preferences) and to produce:

## \`rusty\_v8\` Consumer Artifacts

res-2141578d7e3ae50ab8fa · 36 files · review · source excerpt

third\_party/v8/README.md

This directory wires the \`v8\` crate to exact-version Bazel inputs. Bazel consumers build V8 archives from source and generate matching Rust bindings on Darwin, GNU/musl Linux, and Windows MSVC/GNU. \`MODULE.bazel\` wires \`RUSTY\_V8\_ARCHIVE\` and \`RUSTY\_V8\_SRC\_BINDING\_PATH\` to the \`@v8\_targets\` copy of these…

Review — unclassified file format

## App Server Test Client

res-03361d82cdc4cdcef3e6 · 1 file · extracted · source excerpt

codex-rs/app-server-test-client/README.md

Quickstart for running and hitting \`codex app-server\`.

## argument-comment-lint

res-ac83f58af716032ae3a0 · 1 file · extracted · source excerpt

tools/argument-comment-lint/README.md

Isolated \[Dylint\](https://github.com/trailofbits/dylint) library for enforcing Rust argument comments in the exact \`/\*param\*/\` shape.

## ChatGPT

res-12a169deaf942bdd99f9 · 1 file · extracted · source excerpt

codex-rs/chatgpt/README.md

This crate pertains to first party ChatGPT APIs and products such as Codex agent.

## Codex CLI

res-9f4bccdb542bc7624fac · 1 file · review · structure only

codex-rs/README.md

Description pending.

Review — needs description

## Codex CLI Runtime for Python SDK

res-c9527c4f25b197ed2287 · 1 file · extracted · source excerpt

sdk/python-runtime/README.md

Platform-specific runtime package consumed by the published \`openai-codex\`.

## Codex cloud client

res-ec26a1b2c1a6970a515e · 1 file · extracted · source excerpt

codex-rs/cloud-client/README.md

Reusable Rust client for native ThreadService gRPC over HTTP/2, with no TUI, conventional app-server or private monorepo dependency. This slice supports \`Resume\` and live \`Attach\`. It does not use the HTTP \`/grpc\` JSON gateway.

## Codex MCP runtime

res-3b2b93bc8807790c25b0 · 1 file · extracted · source excerpt

codex-rs/codex-mcp/README.md

This crate manages Codex's MCP connections, tool calls, and their captured authority.

## Codex package builder

res-b4920c85edc2f41f8b39 · 19 files · review · source excerpt

scripts/codex\_package/README.md

This package contains the implementation behind \`scripts/build\_codex\_package.py\`. The top-level script is the stable executable entry point; these modules keep the package-building logic split by responsibility.

Review — unclassified file format

## Codex SDK

res-9be9f99d130daf9a9aea · 1 file · described · enrichment

sdk/typescript/README.md

TypeScript SDK that embeds the Codex agent in other programs by spawning the codex CLI and exchanging JSONL events over standard input and output.

## codex-api

res-e80ef67a095170a00787 · 1 file · extracted · source excerpt

codex-rs/codex-api/README.md

Typed clients for Codex/OpenAI APIs built on top of the generic transport in \`codex-client\`.

## codex-app-server-client

res-866508d12b607a3f8fe0 · 1 file · extracted · source excerpt

codex-rs/app-server-client/README.md

Shared in-process app-server client used by conversational CLI surfaces:

## codex-app-server-daemon

res-ba85bf31de3e81112a19 · 1 file · extracted · source excerpt

codex-rs/app-server-daemon/README.md

The daemon supports Linux, macOS, and Windows using platform-specific process and file-locking primitives. Windows startup requires a non-elevated terminal whose host permits detached child processes.

## codex-client

res-5ad4d8f21eb31f1aed3a · 1 file · extracted · source excerpt

codex-rs/codex-client/README.md

Higher-level request policy layered on \`codex-http-client\` without any Codex/OpenAI API awareness.

## codex-core

res-695536600575daebc54e · 1 file · extracted · source excerpt

codex-rs/core/README.md

This crate implements the business logic for Codex. It is designed to be used by the various Codex UIs written in Rust.

## codex-exec-server

res-65622a2500beb5e85797 · 1 file · extracted · source excerpt

codex-rs/exec-server/README.md

This crate owns the transport, protocol, and filesystem/process handlers. The \`codex-exec-server-cli\` crate shares startup between the two executables. Both use \`codex-arg0\` for hidden filesystem, process, and platform sandbox dispatch. The standalone executable accepts the same executor arguments and \`-c\` config…

## codex-execpolicy

res-aa63d35072404892b315 · 1 file · extracted · source excerpt

codex-rs/execpolicy/README.md

Note: \`execpolicy\` commands are still in preview. The API may have breaking changes in the future.

## codex-git-utils

res-a67df4ba92246ef8b00e · 1 file · extracted · source excerpt

codex-rs/git-utils/README.md

Helpers for interacting with git, including patch application. The crate also exposes a lightweight baseline API for internal directories that use git only as a resettable diff mechanism: \`ensure\_git\_baseline\_repository\` preserves a usable \`root/.git\` baseline or creates one when it is missing or unusable,…

## codex-http-client

res-116dfda4483901cb3f0e · 1 file · extracted · source excerpt

codex-rs/http-client/README.md

Centralizing client construction keeps outbound requests on the same policies and avoids creating short-lived clients that fragment reqwest's connection pool. In particular, this crate owns:

## codex-linux-sandbox

res-95f660c65a790735c963 · 1 file · extracted · source excerpt

codex-rs/linux-sandbox/README.md

This crate is responsible for producing:

## codex-mermaid

res-fad1350b4906ed2d9a30 · 1 file · extracted · source excerpt

codex-rs/mermaid/README.md

Standalone, bounded Mermaid text renderer. It uses the existing \`unicode-width\` dependency; no Mermaid runtime or new external production dependency is needed.

## codex-network-proxy

res-d555b4c58ce372eb02ab · 1 file · extracted · source excerpt

codex-rs/network-proxy/README.md

On Windows, managed HTTP listeners prefer ports \`3128-3159\`, and SOCKS5 listeners prefer ports \`8081-8112\`. An explicitly configured port is attempted first. If every preferred port is occupied, the proxy preserves its existing ephemeral loopback fallback.

## codex-otel

res-e293fdc0cfa6904bdb47 · 1 file · extracted · source excerpt

codex-rs/otel/README.md

With a managed \`\[gateway\]\` enrollment and OAuth header delivery, select the gateway independently for each signal in the OTEL configuration.

## codex-process-hardening

res-fcac0b8459b3ede535be · 1 file · extracted · source excerpt

codex-rs/process-hardening/README.md

This crate provides \`pre\_main\_hardening()\`, which is designed to be called pre-\`main()\` (using \`#\[ctor::ctor\]\`) to perform various process hardening steps, such as

## codex-protocol

res-5d83e31fa89a2fbe4299 · 1 file · extracted · source excerpt

codex-rs/protocol/README.md

This crate defines the "types" for the protocol used by Codex CLI, which includes both "internal types" for communication between \`codex-core\` and \`codex-tui\`, as well as "external types" used with \`codex app-server\`.

## codex-responses-api-proxy

res-8d1d7f914bdcdec16c64 · 1 file · extracted · source excerpt

codex-rs/responses-api-proxy/README.md

A strict HTTP proxy that forwards \`POST /v1/responses\` to the OpenAI API (\`https://api.openai.com\`). It authenticates with an API key by default, or with short-lived OpenAI credentials obtained through GitHub Actions OIDC. Other requests are rejected with \`403 Forbidden\`, except for the optional shutdown endpoint…

## codex-tools

res-595d9b4cfba7cf60eb29 · 1 file · extracted · source excerpt

codex-rs/tools/README.md

Today this crate owns the host-facing tool models and helpers that no longer need to live in \`core/src/tools/spec.rs\` or \`core/src/client\_common.rs\`:

## codex-utils-cargo-bin runfiles strategy

res-f1ac5ec7c7d6411462fd · 1 file · extracted · source excerpt

codex-rs/utils/cargo-bin/README.md

We disable the directory-based runfiles strategy and rely on the manifest strategy across all platforms. This avoids Windows path length issues and keeps behavior consistent in local and remote builds on all platforms. Bazel sets \`RUNFILES\_MANIFEST\_FILE\`, and the \`codex-utils-cargo-bin\` helpers use the \`runfiles\`…

## codex-utils-pty

res-253eeae4808cc19ecd8a · 1 file · extracted · source excerpt

codex-rs/utils/pty/README.md

Lightweight helpers for spawning interactive processes either under a PTY (pseudo terminal) or regular pipes. The public API is minimal and mirrors both backends so callers can switch based on their needs (e.g., enabling or disabling TTY).

## codex-utils-stream-parser

res-86f9be128aafb321e8b3 · 1 file · extracted · source excerpt

codex-rs/utils/stream-parser/README.md

Small, dependency-free utilities for parsing streamed text incrementally.

## codex-utils-template

res-df896d5ef062299591b2 · 1 file · extracted · source excerpt

codex-rs/utils/template/README.md

Small, strict string templating for prompt and text assets.

## codex\_file\_search

res-0b8e1e83d598220b6f6e · 1 file · extracted · source excerpt

codex-rs/file-search/README.md

Fast fuzzy file search tool for Codex.

## Install using npm

res-b335630551682c19a781 · 1 file · described · enrichment

README.md

OpenAI's open-source Codex coding agent: installation and quickstart for the Codex CLI through npm, Homebrew or standalone installers, with the Rust implementation in codex-rs and language SDKs in sdk.

## Load a local board template

res-0f30803b9fd3ad083eef · 1 file · extracted · source excerpt

codex-rs/ext/agent-message-board/README.md

Create an empty chat, then load its initial channels before starting the agents:

## Managed human command checkpoints

res-f9f912202d7006031e77 · 1 file · extracted · source excerpt

codex-rs/app-server/README.md

Managed \`requirements.toml\` prefix rules with \`decision = "prompt-user"\` are stable in the interactive Codex CLI. A matching command requires a fresh human decision before it can run, including when automatic review is enabled. Session and persistent approvals cannot satisfy the checkpoint. Rules follow the usual…

## MCP client conformance

res-aae4c472cb3608fc8c68 · 12 files · extracted · source excerpt

scripts/mcp\_conformance/README.md

This directory tests the actual Codex executable against the official Model Context Protocol client conformance suite. It exercises the shipping legacy, intermediate \`2025-11-25\`, and modern \`2026-07-28\` protocols, localhost HTTP, stdio, OAuth, and additional transport and security regression fixtures.

## Memories

res-7e498e4c4dfc560ff7dd · 1 file · extracted · source excerpt

codex-rs/memories/README.md

This directory owns reusable memory crates and the memory pipeline documentation.

## Message-board MCP adapter

res-7301c1e49fe462e3fc39 · 1 file · extracted · source excerpt

codex-rs/message-board-mcp/README.md

A host supplies an authorized board connection, caller ID and caller path, then serves one adapter instance per MCP session using its chosen \`rmcp\` transport:

## Native hardware test

res-6c820afd7730892f4a6e · 1 file · extracted · source excerpt

codex-rs/user-verification/README.md

Run on a physical Touch ID Mac with fingerprints enrolled and the lid open. Use an existing \*\*isolated development app\*\* with a valid provisioning profile and Keychain Sharing entitlements, plus its Apple Development signing identity. The test does not use a Wallet account or submit a purchase. Run only one copy at…

## Native voice source inputs

res-8a7bc72de068ca8e23ec · 49 files · review · source excerpt

third\_party/voice/README.md

This stage pins and prepares sources for a privately bundled, GStreamer-based audio runtime, including its native dependencies and build tools. It does not compile native libraries, link them into Codex or enable voice.

Review — unclassified file format

## Native Windows MXC sandbox

res-0230b11c019eff38e22e · 1 file · extracted · source excerpt

codex-rs/mxc-sandbox/README.md

This crate routes a command through the current Codex executable and directly into Microsoft's public MXC V1 SDK with inherited stdio. It requires a working Windows process security environment (PSEC). It never invokes MXC's AppContainer dispatcher, edits host ACLs, creates sandbox users, runs setup, or requests…

## npm releases

res-e9f0f24a55185d645acf · 1 file · extracted · source excerpt

codex-cli/scripts/README.md

Use the staging helper in the repo root to generate npm tarballs for a release. For example, to stage the CLI, responses proxy, and SDK packages for version \`0.6.0\`:

## oai-codex-ansi-escape

res-db51f33b1b9c31502e00 · 1 file · extracted · source excerpt

codex-rs/ansi-escape/README.md

Small helper functions that wrap functionality from &lt;https://crates.io/crates/ansi-to-tui&gt;:

## OpenAI Codex Python SDK

res-73be8f6fa2dd9e669bfd · 1 file · extracted · source excerpt

sdk/python/README.md

Build Python applications that start Codex threads, run turns, stream progress, and control workspace access.

## Private voice helper foundation

res-606e365586e64d3f175b · 1 file · extracted · source excerpt

codex-rs/voice-host/README.md

Frames are a big-endian u32 length followed by at most 128 KiB of JSON. SDP is limited to 64 KiB and redacted in diagnostics. The parent sends \`hello\` with protocol \`1\` and the helper's exact \`buildCommit\` before receiving \`ready\`. It then sends \`close\` and receives \`closed\` before process exit. After \`ready\`, the…

## Provisioned CLI signing identity

res-74296f6af7d71e20b6d2 · 21 files · review · source excerpt

.github/scripts/macos-signing/README.md

The provisioned CLI has two deliberately separate identifiers:

Review — unclassified file format

## README

res-25221f6c1be6cefa9f2e · 5 files · extracted · source excerpt

codex-rs/tui/tools/ui\_tree/vendor/unifont/README

OVERVIEW -------- GNU Unifont is an official GNU package. It is a dual-width bitmap font, 16 pixels tall by 8 or 16 pixels wide. Experimental use of 24 and 32 pixel wide glyphs is also supported by some utility programs; consult the man pages and texinfo documentation. Unifont is designed to provide coverage for…

## README.md

res-7abc99d770e8b5f7db19 · 40 files · review · source excerpt

codex-rs/vendor/bubblewrap/README.md

Many container runtime tools like \`systemd-nspawn\`, \`docker\`, etc. focus on providing infrastructure for system administrators and orchestration tools (e.g. Kubernetes) to run containers.

Review — unclassified file format

## Rollout Trace

res-5c1a638d13ce54ab9547 · 1 file · extracted · source excerpt

codex-rs/rollout-trace/README.md

Rollout tracing is an opt-in diagnostic path for understanding what happened during a Codex session. It records raw runtime evidence into a local bundle on disk, then replays that bundle into a semantic graph that a debugger or UI can inspect.

## SSH portal transport

res-5da69aac30ddd8f6ba38 · 1 file · extracted · source excerpt

codex-rs/tcp-tunnel/README.md

Use \`codex tcp-tunnel --environment-id ENV\` as an OpenSSH \`ProxyCommand\`. The helper prefers QUIC/HTTP/3, starts TLS/HTTP/2 after 250 ms, and selects the first authenticated CONNECT accepted by the verified gateway. A single ten-second setup deadline covers transport, credential retrieval, and admission. SSH bytes…

## Thread Store

res-ee8bb24a24cf1c209535 · 1 file · extracted · source excerpt

codex-rs/thread-store/README.md

New metadata observation semantics should live above \`ThreadStore\`. Stores persist explicit metadata fields, but raw history appends remain history-only.

## ThreadManager Sample

res-3350ae05330262efa2ea · 1 file · extracted · source excerpt

codex-rs/thread-manager-sample/README.md

Small one-shot binary that starts a Codex thread with \`ThreadManager\` from \`codex-core-api\`, submits a single user turn, and prints the final assistant message.

## UI Tree renderer review

res-fa8d673912362c3602ba · 2 files · extracted · source excerpt

codex-rs/tui/src/ui\_tree/README.md

Each \[fixture\]\[fixtures\] is a Markdown file discovered by the Rust test runner. The filename identifies the fixture. Start with a fenced JSON \`# Input\`, then add one or more \`# Render(width,height) @ &lt;blake3&gt;\` sections. The fenced text under each Render heading is the expected terminal output, including blank…

## Windows exec-server fixture

res-c8b85ca58cd0b681a679 · 5 files · extracted · source excerpt

codex-rs/exec-server/testing/README.md

This directory contains the small Windows exec-server binary used by foreign-OS tests. It links only \`codex-exec-server\` because the full Codex Windows graph does not yet cross-build with Bazel.

## Workflow Strategy

res-636942e0afa55e1aea02 · 1 file · extracted · source excerpt

.github/workflows/README.md

The workflows in this directory are split so that pull requests get fast, review-friendly signal while \`main\` still gets the full cross-platform verification pass.

## Workload identity assertions

res-3465f78635abfbafc73a · 1 file · extracted · source excerpt

codex-rs/workload-identity/README.md

This crate exchanges an assertion for a short-lived OpenAI access token. The exchange caches the access token in memory and reacquires an assertion when it needs to refresh. The login crate selects and pins the source from the process environment.

