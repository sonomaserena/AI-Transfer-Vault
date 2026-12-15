# Guide

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Agent skeletons

res-80ec9f41ff856af706ce · 1 file · described · enrichment

agents/README.md

Index of copyable skeleton agents that run inside an existing agent tool, such as harness-scout, which recommends a harness with two alternatives and checks a list of abandoned projects.

## agent-harnesses MCP server

res-bbc432cf1e07824fdbc9 · 1 file · extracted · source excerpt

mcp/README.md

The \[best-of-Agent-Harnesses\](https://github.com/RyanAlberts/best-of-Agent-Harnesses) list as an MCP server, so agents can recommend harnesses instead of you reading 100+ table rows.

## How the skills are tested

res-911fbeb6cd20298854ed · 41 files · extracted · source excerpt

skills/evals/README.md

Every skill in this folder passes four automated checks, and CI runs them on every push. A fifth set, the behavior cases, is written for a fresh agent to run. The test files live here, next to the skills rather than inside them, so when you install a skill you get only the files it needs to run.

## README.md

res-b335630551682c19a781 · 4 files · described · enrichment

README.md

Ranked, curated list of agent harnesses, orchestration frameworks and harness techniques, with landscape charts, picks by use case, comparison pages and an MCP server that recommends a harness for a given model and task.

## Skills for agent harnesses

res-4d647326e823e7202ff1 · 3 files · extracted · source excerpt

skills/README.md

A skill is a folder your coding agent loads when a task calls for it: a \`SKILL.md\` file that tells the agent what to do, plus the scripts it runs. The ten skills here check your own agent setup and hand back a result with a number in it that you can verify: what your agent can reach, which of its "tests pass"…

