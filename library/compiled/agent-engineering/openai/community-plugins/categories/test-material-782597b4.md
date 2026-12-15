# Test-material

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Autodesk Fusion marketplace tests

res-87ae4e4bae763b64dfd0 · 6 files · extracted · source excerpt

tests/autodesk-fusion/README.md

Run the cold package suite from the repository root with Node.js 22.19 or newer:

## BMS 8S50 IC

res-9a0ad1e662d79d400f48 · 5 files · review · source excerpt

tests/pcba-engineering/fixtures/libresolar-bms/source/current/README.md

Schematic: \[PDF file\](https://github.com/LibreSolar/bms-8s50-ic/raw/master/build/bms-8s50-ic\_schematic.pdf)

Review — unclassified file format

## CAD construction and engineering-change showcase

res-e23cb43676db584c5e71 · 1 file · extracted · source excerpt

tests/physical-engineering/support/showcase/README.md

This two-minute repository companion follows brief → build → check → adapt → deliver. Start with the battery, board and mounting requirements, build the tray and bridge through actual source operations, then check the assembled fit. A wider battery exposes a failed fit; the revised tray preserves the mounting…

## Disposable authenticated Grafana tests

res-96d8d6459a46e7a14831 · 5 files · extracted · source excerpt

tests/grafana-observability/support/authenticated-stack/README.md

Run \`npm run test:grafana:auth\` (or \`GRAFANA\_E2E\_AUTH=1 node --test tests/grafana-observability/authenticated.test.mjs\`) from the repository root. Ordinary \`npm test\` skips this Docker-only suite.

## Grafana plugin tests

res-84eed28188a45d78a263 · 20 files · extracted · source excerpt

tests/grafana-observability/README.md

Run from the repository root with Node.js 22.19+ and Git. Default tests need no \`npm install\`. Integration tests use disposable local services and credentials, never a production Grafana instance.

## Libre Solar BMS revision reconciliation

res-439c2822a4475c031206 · 11 files · review · source excerpt

tests/pcba-engineering/fixtures/libresolar-bms/README.md

This example uses unmodified public source files from \[LibreSolar/bms-8s50-ic\](https://github.com/LibreSolar/bms-8s50-ic), pinned in \`source-manifest.json\`. Keep the upstream CC BY-SA 4.0 license and attribution with these source and derived files.

Review — unclassified file format

## Local Review Workbench verification

res-0d61795f5185c1152f85 · 3 files · extracted · source excerpt

tests/local-review-workbench/README.md

Run the complete automated package suite from the repository root:

## Marketplace runner contracts

res-7a2998952239f3917d70 · 2 files · extracted · source excerpt

tests/marketplace/README.md

Run the repository dispatcher through npm:

## Optional local neural narration

res-e3f0de6f232d77e4dfa1 · 5 files · extracted · source excerpt

tests/physical-engineering/support/showcase/narration/README.md

This path was executed on macOS arm64 with Python 3.12.13, kokoro-onnx 0.6.1, and CPU ONNX Runtime 1.31.1. Other hosts have not been qualified by that run. The 16 package versions and distribution hashes are fixed in \`requirements.lock\`. There is no Torch dependency. Keep this optional runtime outside the installed…

## PCBA qualification

res-1b65807d92f873692a85 · 17 files · extracted · source excerpt

tests/pcba-engineering/README.md

From a checkout, use Node 22.19 or newer and Python 3.12 or newer. No npm dependencies need to be installed for this plugin's suite:

## Physical Engineering tests

res-c157f1c5f91fcb215351 · 47 files · extracted · source excerpt

tests/physical-engineering/README.md

Run the single master suite from the repository root:

## physical-engineering-showcase

res-4a21ef8a1ff18bd749cd · 14 files · extracted · source metadata

tests/physical-engineering/support/showcase/package.json

Presentation renderer for verified Physical Engineering CAD artifacts

## Public PCBA reference fixtures

res-fd440dcc1ddc6d254168 · 11 files · review · source excerpt

tests/pcba-engineering/fixtures/README.md

These are data-only snapshots for assembly-record tests. Each dataset's \`source-manifest.json\` lists the retained upstream files, exact revisions, SHA-256 hashes, source URLs and licensing. Retained upstream bytes are unchanged. Canonical JSON and CSV files are derived test data and preserve source attribution. No…

Review — unclassified file format

## React Native to SwiftUI tests

res-e15f80b3121297040f6c · 6 files · extracted · source excerpt

tests/react-native-to-swiftui/README.md

The React Native to SwiftUI suite is synthetic, offline, and deterministic. It validates a bounded contract-first workflow without copying any application source, requiring credentials, or installing Apple tooling.

## readme.test.mjs

res-51581f90374fa12b6fbe · 2 files · extracted · source excerpt

tests/react-native-to-swiftui/unit/readme.test.mjs

import assert from "node:assert/strict"; import fs from "node:fs"; import path from "node:path"; import test from "node:test"; import { fileURLToPath } from "node:url";

## Real Grafana packaged-plugin E2E

res-1d3bee2baa5ebdaf6502 · 12 files · extracted · source excerpt

tests/grafana-observability/support/live-stack/README.md

This opt-in test runs the \*\*actual copied Grafana Observability plugin\*\*, its MCP stdio server, signed provider worker, and all five capability packs against real, disposable Grafana, Prometheus, Loki, Tempo, and PostgreSQL containers. The telemetry is synthetic and every evidence artifact remains \`SIMULATED\`. It…

## Rebuild the Port Shift reference

res-9e37cefc7e942bf0f13d · 3 files · extracted · source excerpt

tests/siemens-nx/geometry/README.md

From the repository root, set \`PE\_RUNTIME\` to that prepared environment and run the master suite.

## Record a real Codex CLI workflow

res-b9a68e315da4936c043d · 16 files · extracted · source excerpt

tests/physical-engineering/support/README.md

These operator tools record actual \`codex exec --json\` processes and render an explicitly labeled event replay with the CAD files observed during that take. They do not capture or imitate a native Codex desktop screen. The full replay keeps elapsed time and waits. The teaching cut trims idle setup and shortens long…

## Reproduce the Pip illustrations

res-59a0cc96fbe0aab4027f · 5 files · extracted · source excerpt

tests/physical-engineering/support/pip/README.md

First \[build Pip\](../../../../plugins/physical-engineering/references/pip/README.md) with KiCad and the CAD runtime. Set \`PIP\` to the resulting directory containing \`board/\` and \`model/\`. Run these optional commands from this directory. The plugin builds its own interactive viewer. These extra tools are only for…

## ReviewOps Auditor + Benchmark tests

res-5b72e96a788d596ecceb · 12 files · extracted · source excerpt

tests/reviewops-auditor-benchmark/README.md

The ReviewOps suite is synthetic, offline, and deterministic. The revised v0.1.0 contract covers four explicit skills and five CLI commands: \`validate-config\`, \`normalize\`, \`audit-eval\`, \`benchmark\`, and \`recommend-architecture\`.

## Siemens NX verification

res-015f489f813e2eb2b062 · 18 files · extracted · source excerpt

tests/siemens-nx/README.md

Run the master command from the repository root with Node.js 22.19 or newer and Python 3.11–3.14 on PATH.

## SparkFun CO2 Sensor - STCC4/SHT41 (Qwiic)

res-23024c836fd6ed444cfd · 4 files · review · source excerpt

tests/pcba-engineering/fixtures/sparkfun-stcc4/source/README.md

The SparkFun CO2 Sensor - STCC4/SHT40 (Qwiic) is a compact, plug-and-play air quality breakout built around the STCC4 CO₂ sensor paired with a Sensirion SHT41 temperature and humidity sensor for on-board environmental compensation. Connect via the Qwiic connector or the PTH header (GND, 3V3, SDA, SCL) and start…

Review — unclassified file format

## Synthetic fixture

res-2e6520e6ecf53d2561ce · 17 files · extracted · source excerpt

plugins/reviewops-auditor-benchmark/fixtures/synthetic/README.md

This fixture is original synthetic data authored for ReviewOps v0.1.0 tests. It contains no customer code, prompts, diffs, comments, logs, URLs, accounts, credentials, provider responses, or real prices. It is licensed under Apache-2.0 with the rest of this plugin.

## Synthetic fixture set

res-b8b1bc38d8bdf067bca2 · 9 files · extracted · source excerpt

plugins/react-native-to-swiftui/fixtures/synthetic/README.md

These small examples are owned, neutral test material for the plugin's deterministic checks. They model a counter feature and an intentionally ambiguous export without depending on any external application, repository, asset, service, or package installation.

