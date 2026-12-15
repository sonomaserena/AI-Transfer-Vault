# Guide

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Changesets

res-a34534bc93c6a37355ab · 2 files · extracted · source excerpt

.changeset/README.md

The four TypeScript servers (\`everything\`, \`filesystem\`, \`memory\`, \`sequentialthinking\`) are versioned with \[changesets\](https://github.com/changesets/changesets). This directory holds the pending ones: one small Markdown file per change, each naming the packages it bumps, the bump type, and the line that becomes…

## Everything MCP Server

res-7e93812c60d75987a2f0 · 1 file · described · enrichment

src/everything/README.md

Test server that exercises every MCP feature, with prompts, resources and tools, documented by architecture, structure and startup notes.

## Fetch MCP Server

res-e0b258c696d0d11fe5c0 · 1 file · described · enrichment

src/fetch/README.md

Reference MCP server that fetches web pages and converts HTML to Markdown for a model to read.

## Filesystem MCP Server

res-62110ab5b73d21cd73b8 · 1 file · extracted · source excerpt

src/filesystem/README.md

Node.js server implementing Model Context Protocol (MCP) for filesystem operations.

## Knowledge Graph Memory Server

res-19d796b24145a78c0158 · 1 file · described · enrichment

src/memory/README.md

Reference MCP server that gives persistent memory as a local knowledge graph of entities, relations and observations.

## mcp-server-git: A git MCP server

res-5d147d50ead3ef1486f3 · 1 file · described · enrichment

src/git/README.md

Reference MCP server with tools to read, search and manipulate Git repositories.

## Model Context Protocol servers

res-b335630551682c19a781 · 1 file · described · enrichment

README.md

The Model Context Protocol's reference servers (Everything, Fetch, Filesystem, Git, Memory, Sequential Thinking, Time), offered as educational examples of MCP features and the official SDKs rather than production services.

## Sequential Thinking MCP Server

res-7bd7bc5e701a2ed3150e · 1 file · described · enrichment

src/sequentialthinking/README.md

Reference MCP server with a tool for step-by-step, revisable problem solving.

## Time MCP Server

res-c1a80897fc4408321394 · 1 file · extracted · source excerpt

src/time/README.md

A Model Context Protocol server that provides time and timezone conversion capabilities. This server enables LLMs to get current time information and perform timezone conversions using IANA timezone names, with automatic system timezone detection.

