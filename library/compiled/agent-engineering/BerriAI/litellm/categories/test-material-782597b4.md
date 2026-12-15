# Test-material

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## App Router migration smoke

res-781f2ffd8aef2a52f4bd · 3 files · extracted · source excerpt

tests/e2e/ui/tests/migration/README.md

A growing E2E smoke for pages migrated from the legacy \`?page=\` switch to App Router path routes. For each page it clicks the sidebar link by its accessible name, verifies the destination's content, reloads it, then visits Virtual Keys and returns. It runs at the default mount and a non-root \`SERVER\_ROOT\_PATH\` mount

## Cross-model response contracts

res-a6e0bb6533707bb47ed2 · 13 files · extracted · source excerpt

tests/integration/translation/chat\_completions/cross\_model/README.md

Every row sends \`CODING\_AGENT\_REQUEST\` to \`/v1/chat/completions\`, changing only \`model\`. Initial and follow-up responses must satisfy the independently defined public contract and match the standard response structure of the OpenAI reference in their tier. OpenAI rows compare with Anthropic instead, so no row…

## e2e coverage registry

res-71f3a4ef9ba8244fc40e · 16 files · extracted · source excerpt

tests/e2e/coverage\_registry/README.md

This directory is the \*\*denominator\*\* for e2e test coverage: the set of behaviors we want covered, one row per behavior, checked into the repo so coverage is a number we can track instead of a guess. It implements the plan in the "E2E Coverage Tracking" note; the naming grammar lives in \`tests/e2e/AGENTS.md\`.

## Implementation parity testing through the SDK interface

res-4a5d96b8f92b962f0658 · 28 files · extracted · source excerpt

tests/rust-python-harness/shared/parity/README.md

The invocation callback passed to \`run\_in\_process\` must consume the stream before returning its \`StreamOutcome\`. Use \`consume\_sync\_stream\` inside that callback, or await \`consume\_async\_stream\` inside the callback passed to \`run\_in\_process\_async\`. Provider requests are collected only after the callback completes.…

## Integration contracts

res-a3fdc939eba6bf3f6c81 · 1481 files · extracted · source excerpt

tests/integration/README.md

These tests exercise a running gateway, PostgreSQL and Redis with an owned local upstream. \`.github/workflows/test-integration.yml\` runs the groups through \`.github/scripts/ci/run\_integration.sh\` for \`run-ci\` pull requests and scheduled main runs. Tests are grouped by behavior, with no automatic test retries or…

## litellm-codex-e2e

res-8630217841103557a61e · 28 files · review · structure only

tests/e2e/codex/package.json

Description pending.

Review — needs description

## litellm-ui-e2e

res-cf1295a6f8df4faff81c · 128 files · review · structure only

tests/e2e/ui/package.json

Description pending.

Review — needs description

## OpenAI Realtime Handler Tests

res-501c970727b51e202521 · 5 files · extracted · source excerpt

tests/unit/llms/openai/realtime/README.md

There was confusion about the correct parameter name for passing headers to \`websockets.connect()\`. This README documents the resolution for future maintainers.

## README.MD

res-dacf179cab1e9a0bfa63 · 4922 files · review · source excerpt

tests/README.MD

To make it easier to contribute and map what behavior is tested,

Review — unclassified file format

## Render cron job for the Claude Code compatibility-matrix populator

res-264f54e893e2ea0ecc04 · 6 files · extracted · source excerpt

tests/e2e/claude\_code/cron\_vm/README.md

The populator runs daily as the Render cron job \`litellm-compat-matrix\` (Docker runtime; the image recipe is in \[Image\](#image) below) rather than as a GitHub Action or on a dedicated VM. Trade-offs:

## slack-gif-creator

res-93d30204893ee2f5864e · 8 files · review · source metadata

tests/unit/skills/test\_skills\_data/slack-gif-creator/SKILL.md

Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and animation concepts. Use when users request animated GIFs for Slack like "make me a GIF of X doing Y for Slack."

Review — unreviewed skill role

## test-delete-skill

res-cde1b78e7b7b0cfad74f · 2 files · review · source metadata

tests/unit/skills/test\_skills\_data/test-delete-skill/SKILL.md

A test skill created specifically for deletion testing

Review — unreviewed skill role

## test-skill-litellm

res-d68697fb0a5a67aa9dc4 · 2 files · review · source metadata

tests/unit/skills/test\_skills\_data/test-skill-litellm/SKILL.md

A test skill created by LiteLLM automated tests

Review — unreviewed skill role

## Translation tests

res-3263045ccfdbdf8cd00c · 157 files · extracted · source excerpt

tests/integration/translation/README.md

These tests check one request through the proxy as literals on a \`TranslationTestCase\`: the \`litellm\_endpoint\` and \`litellm\_request\` the test sends, the \`expected\_provider\_endpoint\`, \`expected\_provider\_headers\` and \`expected\_provider\_request\` the fake provider must receive, the \`mock\_provider\_response\` it answers…

