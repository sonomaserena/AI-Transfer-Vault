# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Changelog

res-06572a96a58dc510037d · 1 file · extracted · source excerpt

CHANGELOG.md

All notable changes to this project are documented here. The format follows \[Keep a Changelog\](https://keepachangelog.com/en/1.1.0/), and versions follow \[Semantic Versioning\](https://semver.org/spec/v2.0.0.html).

## Connecting ChatGPT Web

res-84c4ccb106e3aa84fe16 · 1 file · extracted · source excerpt

docs/CHATGPT.md

ChatGPT reaches the bridge over HTTPS and authenticates with \*\*OAuth\*\*. The repository stays on your machine (or your VPS); only MCP tool calls cross the network.

## Deployment

res-ea9864292e6e392d0c8e · 1 file · extracted · source excerpt

docs/DEPLOYMENT.md

Three shapes, in increasing order of independence from your desktop.

## Extending the bridge

res-f6bf133635e5b0d7191c · 1 file · extracted · source excerpt

docs/EXTENDING.md

Dependencies point downward: \`tools/\` uses everything, \`security/\` and \`exec/\` depend on nothing but \`config\` and \`errors\`. Keep it that way — the security layer must stay trivially auditable.

## Security model

res-2605206b7e64be69186f · 1 file · extracted · source excerpt

docs/SECURITY.md

The bridge gives a language model the ability to read files, write files, and execute programs. It is designed on the assumption that the model will occasionally be wrong, and that content inside a repository may be actively hostile.

## Security Policy

res-f6ed156e4bf5c7916806 · 1 file · extracted · source excerpt

SECURITY.md

repo-bridge reads and writes files, executes commands, and drives git on a real machine. Its boundaries are the product. A way around one of them is a real vulnerability, not a feature request.

## Tool reference

res-e134ca8852cd63964f22 · 1 file · extracted · source excerpt

docs/TOOLS.md

30 tools at \`full\` permission. The \*\*Needs\*\* column is the permission level required; tools above the configured level are not advertised to the model at all.

## Troubleshooting

res-96160ca341eafe20466f · 1 file · extracted · source excerpt

docs/TROUBLESHOOTING.md

Start here: \`bridge\_status\` reports the permission level, the active workspace, allowed executables, timeouts, and whether forge tokens are configured. Most confusion resolves in one call.

