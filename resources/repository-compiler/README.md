---
name: Repository Compiler
description: Compile a committed Git snapshot into verified inventories, categorized human-readable catalogs and machine-readable knowledge records.
version: v0.1.0
homepage: https://github.com/sonomaserena/Repository-Compiler
---

# Repository Compiler

**Type:** First-party linked software utility (CLI). The implementation remains in its own repository; this entry is a local discovery and provenance record, not a bundled copy.

**Category:** Research, knowledge management and discovery.

**Source:** [Repository Compiler](https://github.com/sonomaserena/Repository-Compiler) · [Reviewed README at pinned revision](https://github.com/sonomaserena/Repository-Compiler/blob/80c9ac6bb2c29acea4520a40b78c0da47023b678/README.md) · [Pilot report](https://github.com/sonomaserena/Repository-Compiler/blob/80c9ac6bb2c29acea4520a40b78c0da47023b678/PILOT.md).

## Capabilities

- Enumerate committed Git paths, group resources, identify identical blobs and extract bounded metadata.
- Generate Markdown inventories and catalogs, JSON/YAML registries, navigation indexes and review queues.
- Verify output integrity and reconcile incremental updates while preserving fingerprint-bound editorial enrichment.
- Use a repository-specific semantic review where structural classification is insufficient.

## When to use

Repository audits, documentation, machine-readiness, knowledge-library generation, resource discovery, and keeping human and machine representations synchronized. For a new project, compile an authorized target to a directory outside its source tree, then review and integrate only appropriate outputs.

## Requirements and operating boundaries

Git, complete repository history, Python 3.11+, PyYAML and jsonschema; remote input requires authorized Git access. Consult the pinned README before using the commands `scan`, `compile`, `update` and `check`. Core operation uses no AI service; editorial enrichment is separate. No code execution from the audited source, uncommitted-file inspection, archive expansion, submodule expansion or LFS payload retrieval. Structural coverage does not establish full semantic understanding. Keep outputs at the source access level; do not publish private content. Check rights and authorization before copying or executing the tool.

## Evidence

The source README was inspected. A Common Place's published [integration audit](../../library/AUDIT.md) records the compiler-assisted pilot and validation. This cataloging operation does not rerun those tests or establish compatibility with every repository.

**Related resources:** ACP-041 (Open Knowledge Format), ACP-113 (Data Engineering), ACP-114 (Data Cleaning), ACP-171 (Reuse First). These are suggested complementary methods, not tested integrations.
