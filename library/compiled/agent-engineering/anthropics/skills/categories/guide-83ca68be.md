# Guide

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Claude API - C#

res-17995a38855110280683 · 7 files · extracted · source excerpt

skills/claude-api/csharp/claude-api/README.md

Types are organized by namespace. If a type you need isn't shown in an example below, locate it via this table first - don't block on fetching SDK source over the network.

## Claude API - Go

res-5aa33c21c1f40dfa68d6 · 6 files · extracted · source excerpt

skills/claude-api/go/claude-api/README.md

Other task pages: \`batches.md\` has message batches. \`tool-use.md\` has code execution results and generated files, Agent Skills, container reuse, programmatic tool calling, input examples and the MCP connector.

## Claude API - Java

res-54b50c0bd8aa7d1c2655 · 6 files · extracted · source excerpt

skills/claude-api/java/claude-api/README.md

Types are organized by package. If a class you need isn't shown in an example below, locate it via this table first - don't block on fetching SDK source over the network.

## Claude API - PHP

res-e529b1d163a5e217a2ff · 7 files · extracted · source excerpt

skills/claude-api/php/claude-api/README.md

Timeouts, retries, raw responses and headers, list paging: \`php/claude-api/client-options.md\`.

## Claude API - Python

res-c9ec1e3955041361045d · 7 files · extracted · source excerpt

skills/claude-api/python/claude-api/README.md

client = anthropic.Anthropic(default\_headers={"anthropic-workspace-id": "wrkspc\_..."}) # key not scoped to one workspace

## Claude API - Ruby

res-7b7f8da2b4890ed0dfe9 · 4 files · extracted · source excerpt

skills/claude-api/ruby/claude-api/README.md

A key that isn't scoped to one workspace must name one: pass \`workspace\_id: "wrkspc\_..."\` on each \`create\`.

## Claude API - TypeScript

res-90caec50480f6b338342 · 6 files · extracted · source excerpt

skills/claude-api/typescript/claude-api/README.md

const client = new Anthropic({ defaultHeaders: { "anthropic-workspace-id": "wrkspc\_..." } }); // key not scoped to one workspace \`\`\`

## Managed Agents - Go

res-86f09e89d30f561589cc · 1 file · extracted · source excerpt

skills/claude-api/go/managed-agents/README.md

The examples on this page turn both web tools off. Set \`enabled\` to true on \`web\_fetch\` / \`web\_search\` only when the job as described needs the web (a general-purpose or open-ended job stays off; tell the user how to switch it on) - see \`shared/managed-agents-tools.md\` § Agent Toolset. They also set the \`auto\`…

## Managed Agents - Java

res-f6794f27789a688f671b · 1 file · extracted · source excerpt

skills/claude-api/java/managed-agents/README.md

var environment = client.beta().environments().create(EnvironmentCreateParams.builder() .name("my-dev-env") .config(BetaCloudConfigParams.builder() .networking(BetaLimitedNetworkParams.builder() .allowPackageManagers(true) .allowMcpServers(true) .build()) .build()) .build()); System.out.println("Environment ID: " +…

## Managed Agents - PHP

res-baa1607acdc10d93cb75 · 1 file · extracted · source excerpt

skills/claude-api/php/managed-agents/README.md

The examples on this page need PHP SDK 1.0.0+; earlier versions require a \`type:\` argument on most \`::with()\` calls.

## Managed Agents - Python

res-a5bc35038d05c23a9f77 · 1 file · extracted · source excerpt

skills/claude-api/python/managed-agents/README.md

The examples on this page turn both web tools off. Set \`enabled\` to true on \`web\_fetch\` / \`web\_search\` only when the job as described needs the web (a general-purpose or open-ended job stays off; tell the user how to switch it on) - see \`shared/managed-agents-tools.md\` § Agent Toolset. They also set the \`auto\`…

## Managed Agents - Ruby

res-b711884caa8536c61be3 · 1 file · extracted · source excerpt

skills/claude-api/ruby/managed-agents/README.md

The examples on this page turn both web tools off. Set \`enabled\` to true on \`web\_fetch\` / \`web\_search\` only when the job as described needs the web (a general-purpose or open-ended job stays off; tell the user how to switch it on) - see \`shared/managed-agents-tools.md\` § Agent Toolset. They also set the \`auto\`…

## Managed Agents - TypeScript

res-f5bc32de8397b4a9c931 · 1 file · extracted · source excerpt

skills/claude-api/typescript/managed-agents/README.md

The examples on this page turn both web tools off. Set \`enabled\` to true on \`web\_fetch\` / \`web\_search\` only when the job as described needs the web (a general-purpose or open-ended job stays off; tell the user how to switch it on) - see \`shared/managed-agents-tools.md\` § Agent Toolset. They also set the \`auto\`…

