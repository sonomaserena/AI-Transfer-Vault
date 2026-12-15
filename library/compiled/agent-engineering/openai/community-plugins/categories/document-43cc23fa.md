# Document

[Catalog](../CATALOG.md) · [Review queue](../REVIEW.md)

## Artifact fidelity and provenance

res-0b188b9dac26ef59a5e1 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/artifact-fidelity.md

New desktop artifact receipts use \`manifest\_version: 2\`. A successful receipt means that the broker observed a successful producer response, checked the output files against the bounded checks below, and bound the result to its producing plan. It does \*\*not\*\* establish source-shape equivalence, correct rendered…

## Assembly inspection plan

res-fc05011695e4045b6872 · 1 file · extracted · source excerpt

docs/media/pcba-engineering/handoff/inspection-plan.md

Board: Drone BMS assembly review · Libre Solar 8S50; revision v0\\.2; variant standard; quantity 10.

## Assembly rebuild evidence

res-c447ac9b8795cfeab53a · 1 file · extracted · source excerpt

docs/physical-engineering-assembly-rebuilds.md

These receipts describe two example designs at the time of the recorded runs. For a new project, follow the \[assembly guide\](../plugins/physical-engineering/references/assembly-designs.md). To repeat a design decision from the sensor model, try the \[board clearance…

## Author a connection in KiCad

res-d1e2a016eec79c1ed71c · 1 file · extracted · source excerpt

plugins/physical-engineering/references/circuit-authoring.md

Start with the electrical requirement. For a sensor interrupt, specify the exact sensor output, input pin, voltage domain, polarity, pull resistor if needed and firmware assignment. Check both package drawings and the relevant data sheet tables. Record the source and page beside the pin choice. Carry one reference…

## Autodesk Fusion 360 for Codex: implementation plan

res-bb6c07daf91944fed798 · 1 file · extracted · source excerpt

docs/autodesk-fusion-360-plugin-implementation-plan.md

This document was originally the complete deliverable for the research-only request. The user subsequently authorized implementation, testing and a pull request. The design below remains the broader roadmap and acceptance contract; a milestone is not complete merely because code or a fixture exists. No Autodesk…

## Autodesk Fusion 360 for Codex: implementation plan

res-e7b303700fa1a85976b7 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/autodesk-fusion-360-plugin-implementation-plan.md

This document was originally the complete deliverable for the research-only request. The user subsequently authorized implementation, testing and a pull request. The design below remains the broader roadmap and acceptance contract; a milestone is not complete merely because code or a fixture exists. No Autodesk…

## Autodesk Fusion implementation and validation status

res-38236aaef87bc6a1bd77 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/autodesk-fusion-implementation-status.md

Date: August 31, 2026. Package: \`autodesk-fusion\` 0.1.0. Branch: \`codex/autodesk-fusion-interop\`.

## Autodesk Fusion implementation and validation status

res-6f5dc9e50bf9996f6f55 · 1 file · extracted · source excerpt

docs/autodesk-fusion-implementation-status.md

Date: August 31, 2026. Package: \`autodesk-fusion\` 0.1.0. Branch: \`codex/autodesk-fusion-interop\`.

## Battery tray and electronics bridge

res-4dfeb77cabe74c82133d · 1 file · extracted · source excerpt

docs/physical-engineering-battery-tray-runbook.md

This optional exercise follows the \[two-minute animation\](media/physical-engineering/README.md#battery-tray-animation). For a current demonstration across exported models, start with the \[enclosure walkthrough\](physical-engineering-enclosure-runbook.md). The \[plugin guide\](../plugins/physical-engineering/README.md)…

## Before Pip flies

res-94fbd5e5c7ea84453f90 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/pip/bench.md

Pip is a line-of-sight quad. You need a compatible 2.4 GHz ExpressLRS transmitter, a 1S LiHV charger, a current-limited supply, a meter, an SWD probe and a 3.3 V USB-to-serial adapter. A scope helps catch short supply dips and check the motor signals. Keep the props off the aircraft through step 4. Disconnect power…

## Bench accelerometer

res-b98a63fe5d17c7030ca6 · 1 file · extracted · source excerpt

docs/media/physical-engineering/guard-bench/designs/housing/handoff.md

Secure the printed base to the unpowered guard-test fixture, seat the custom PCB on its four posts and install the board screws. Orient J1 toward the rounded cable window at the front. Fit the removable lid, then pass the four-conductor cable through the opening. Check the actual host wiring against the released…

## Bench accelerometer interface

res-4370bdf97b96fa0b3a9f · 1 file · extracted · source excerpt

docs/media/physical-engineering/guard-bench/designs/housing/boards.md

The custom sensor board mounts on four posts in a PETG housing. The underside of the board sits 5.00 mm above the bench datum. The four Ø2.30 mm mounting holes are centered at X = ±14.00 mm and Y = ±8.00 mm. Four M2 × 4 mm screws retain the board. The board assembly installed in this model comes from the…

## Bounded cloud batches

res-24239ac1f32dc1d94b55 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/batches.md

The W10 batch coordinator prepares and resumes explicit parameter variants of one installed, reviewed Fusion Automation recipe. Each variant maps to one durable single-variant job. It uses the same scoped authorization, source/activity checks, submission ledger, rate limiter and admission budget as an individual…

## Build a four-millimeter slot gauge in an empty workspace

res-f4a496f2bb53923c3110 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/new-assembly.md

The brief is to position two removable jaws with a 4.0 ± 0.1 mm opening. Each jaw is a separate print. This example checks the gap in the installed model. A physical gauge block would still have to pass between the mounted prints.

## Build and verify a multi-part assembly

res-09e5ce6af124b1a70e5a · 1 file · extracted · source excerpt

plugins/physical-engineering/references/assembly-designs.md

Use this workflow for an enclosure, fixture, or other assembly with multiple fitted parts and a bill of materials. Start with the user's brief and a directory in their workspace. The builder runs the CAD source you write, checks its exports against your declared limits and packages the result.

## Can we raise the sensor board by half a millimeter?

res-8c322ffc393ea820dafc · 1 file · extracted · source excerpt

docs/physical-engineering-enclosure-runbook.md

Suppose a supplier proposes a taller mounting stack for a plant monitor. The board still clears the lid in the viewer. The recipe requires \*\*at least 6.10 mm\*\* above the electronics. Can we accept the change?

## Can you plug in the board with the cover on?

res-58390b364c80ca7e0115 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/indicator-enclosure.md

The \[KiCad indicator\](new-board/README.md) has a two-pin power header, J1. The electrical checks pass. Now design a clear cover that lets a technician connect power from above without removing it. Keep \*\*0.50 mm\*\* between the cover and both the populated board and the space needed to insert the plug.

## Check a MuJoCo experiment

res-11a2cded869e16ed3097 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/simulation/mujoco.md

Use MuJoCo for questions about motion, contact and control. For a fixed part gap, start with \[CAD measurements\](../fit.md). For supplied experiments, preserve the original environment and native model before making changes.

## Check a replacement display in a handheld device

res-2d32ec3fc9162ad54b68 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/imported-assembly.md

A supplier offers a thicker display. Can the team keep the existing window? Start with the part record and the supplier's STEP. Check the model against the specified thickness, then measure the gap in the installed position. Keep at least \*\*0.5 mm\*\* between the display and window.

## Check and export a KiCad project

res-3f00ebeb4dfb8c41eccd · 1 file · extracted · source excerpt

plugins/physical-engineering/references/board-design.md

Use the \[circuit tools\](circuit-authoring.md) or KiCad's editors to create the schematic and layout. Before export, update the board from the schematic, review the selected footprints, refill copper zones and save both files. Check the stack, edge cuts, slots and drill rules against the chosen shop. Keep a revision…

## Check Isaac Sim on an RTX workstation

res-8ffab06d3573c9596931 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/simulation/isaac-sim.md

Use an existing installation on an authorized workstation or cloud instance. Check the \[GPU, driver, operating system and compatibility checker\](https://docs.isaacsim.omniverse.nvidia.com/6.2.0/installation/requirements.html) for that release. RTX rendering needs a supported GPU with ray tracing hardware. On a Mac,…

## CLA.md

res-4b209274264a92e4c381 · 1 file · extracted · source excerpt

CLA.md

You accept and agree to the following terms and conditions for Your present and future Contributions submitted to OpenAI, Inc. ("OpenAI"). Except for the license granted herein to OpenAI and recipients of software distributed by OpenAI, You reserve all right, title, and interest in and to Your Contributions.

## Code of Conduct

res-ffdbe3a1e7ee93cacfc0 · 1 file · extracted · source excerpt

CODE\_OF\_CONDUCT.md

This project welcomes respectful, technically rigorous collaboration.

## Compatibility and qualification

res-4a62d474949a902c7c80 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/compatibility.md

Physical Engineering \`0.5.0-preview.3\` ships three Codex skills and local command-line tools. Choose dependencies by task. The \[exchange guide\](tool-exchange.md) lists the files to bring from each editor.

## Contributing

res-eca12c0a30e25b4b4652 · 1 file · extracted · source excerpt

CONTRIBUTING.md

Thanks for helping make these plugins useful, inspectable, and safe to share. This is a public Codex marketplace, so a plugin is ready only when a new user can understand and verify it from a cold start.

## Custom mechanical parts

res-8736c7e129965988e7fb · 1 file · extracted · source excerpt

plugins/physical-engineering/references/custom-part.md

Use \`mechanical-part\` to design one solid and check its exported STEP and STL against saved requirements. You can check bounds, position, vertical through bores, box keepouts, volume and estimated mass.

## Data contract and local commands

res-b601540185c351f87bc1 · 1 file · extracted · source excerpt

plugins/pcba-engineering/references/workflow.md

This plugin is self-contained: Node 22.19+ and local engineering files are the only core dependencies. It has no OpenPnP dependency, machine connection, cloud service, credentials or installation-time package download.

## Demo provenance and reuse

res-c91ee1eaa81525af4179 · 1 file · extracted · source excerpt

docs/media/pcba-engineering/ATTRIBUTION.md

The board is \[Libre Solar BMS 8S50\](https://github.com/LibreSolar/bms-8s50-ic), a general 3–8-cell reference design used here for a drone battery assembly review. Upstream sources are pinned at:

## Demo the Whoop 65

res-796a08c864e4420658c4 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/whoop-65.md

This command rebuilds the supplied aircraft. To design a new assembly from an empty workspace, follow the \[assembly guide\](assembly-designs.md). The reference uses a 65 mm diagonal guarded frame, a snap dock and canopy, a single-cell battery, a purchased 5-in-1 control board and analog camera. These two board…

## Drone BMS assembly review

res-49f64c521ce201e7c211 · 1 file · extracted · source excerpt

docs/pcba-engineering-bms-demo.md

The November 10 demo uses the standalone PCBA Engineering 0.1.2 plugin and public Libre Solar BMS source. It reconciles two actual board revisions: the current bill of materials requires D11 and D12, which were introduced after the older placement export. All 145 common placements are unchanged. The correction adds…

## Drone example session

res-532216cda76dc6dd317c · 1 file · extracted · source excerpt

plugins/physical-engineering/references/session-guide.md

This optional demo teaches preserving interfaces while a component changes: brief → measured baseline → failed fit → revision → reproduced handoff. For another single-solid part, use the \[custom-part workflow\](custom-part.md) with its own requirements. This assembly example has a specialized checker.

## Drone-module CAD design rationale

res-97a2126e6f02383a2513 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/design-rationale.md

This is a digital design candidate for a synthetic civilian drone module. The engineering exercise is to preserve fixed interfaces while changing the battery fit and frame pitch, then verify the exported assembly and reproduce its handoff. It is a bounded parameterized design, not a general CAD synthesis engine or…

## Engineering brief

res-3e1bb4ea27fb97b04336 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/brief-template.md

Start with the decision the next engineer needs to make. Fill in the fields that affect it. Keep unknowns visible.

## Engineering brief: drone module

res-0391a3328dea0dca946e · 1 file · extracted · source excerpt

plugins/physical-engineering/references/drone-brief.md

Copy this into a new study. Keep a requirement revision for every accepted change. These are synthetic workshop inputs, not a customer or airworthiness specification.

## Engineering evidence drafts

res-5b19f25ba9cc2b7d3fa3 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/handoffs.md

The evidence is limited to what the configured provider and stored receipts actually report. Synthetic fixture observations remain labeled synthetic. Provider observations, structural artifact checks and successful tool execution do not establish kernel, manufacturing or deployment qualification.

## Enterprise configuration and integration

res-eac10fb1db28869f3099 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/enterprise.md

Cloud services require a \`managed\` or \`assisted\` profile. A \`fixture\` profile returns the synthetic runtime without constructing cloud services, even if it contains cloud settings. Cloud-only profiles can omit \`desktop\` configuration; a running Fusion desktop is not required for those cloud routes.

## Four tenths of a millimeter

res-ed8e8ac56ce1e60608d2 · 1 file · extracted · source excerpt

docs/media/physical-engineering/guard-bench/presenting/Presenter-runbook.md

Physical Engineering in Codex · Presenter runbook · 6:24

## Fusion Manage review drafts

res-47ffbf91ba46a3e0a0e7 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/manage-drafts.md

These tools require a \`managed\` or \`assisted\` cloud profile and separately qualified user-delegated Autodesk authorization. The synthetic fixture has no cloud authority. Native Data MCP credentials are not reused. The existing adapter requires \`data:read\`, an authorization-code grant, the exact configured Manage…

## Generated desktop support matrix

res-77884f6a043eb705bd75 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/support-matrix.md

Generated from the shipped typed operation registry. “Implemented” means an actual reviewed handler exists. It does not establish installed entitlement, kernel correctness or live qualification. Exact argument schemas are in \`operation-catalog.json\` and the MCP discovery tool.

## Grafana source and reproducible builds

res-917643c5f16db805479d · 1 file · extracted · source excerpt

docs/grafana-observability-source.md

The installable plugin is generated output. Its reviewed, portable source is stored in \[\`vendor/grafana-observability-source\`\](../vendor/grafana-observability-source), not in a developer's external checkout. Do not edit the \`.source.part-\*\` files.

## Hand work to another engineer or session

res-20450090f58165956e87 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/handoffs.md

A handoff can be a request for one measurement. Use the project's existing notes or \`handoff.md\`. Link to the exact files and keep the original request alongside the answer. Include only what the recipient needs and may receive. Compare the received files and record names against an independently retained…

## Handoff and verification

res-4b97015945b92ab2df9d · 1 file · extracted · source excerpt

plugins/siemens-nx/references/handoff.md

The NX owner keeps the editable part. The reviewer needs one folder containing two \*\*already placed millimeter solids or solid assemblies\*\* and a versioned request. Give the reviewer the original request SHA-256 separately through a trusted channel. Check model ownership and sharing rights first.

## How Pip catches a roll

res-d444cca15f4394298dae · 1 file · extracted · source excerpt

docs/physical-engineering-demo-runbook.md

Use the \[Pip walkthrough\](../plugins/physical-engineering/references/pip/README.md) for setup and commands. Start in an empty folder with the CAD runtime and KiCad 9.0.2 ready. Keep a completed build open for the slower CAD checks. The prompts rebuild the editable example. The firmware build is optional and separate.

## How the controller gets into Pip

res-39d314f5a691fb86ffb4 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/pip/assembly.md

The four mounting holes line up to within 0.001 mm. Try lowering the controller into the bare frame and its corners catch on all four propeller guards.

## Lantern 65 Studio

res-495e3735b818bf7a168a · 1 file · extracted · source excerpt

plugins/physical-engineering/references/simulation.md

Four rings, one roll and a pad landing. Both views show the same flight.

## Lantern 65 · Front-left guard

res-ab0edf63e6e81f11b8af · 1 file · extracted · source excerpt

plugins/physical-engineering/references/lantern-65-studio/revision/brief.md

In a new Codex chat, ask \`$engineer-subsystem\` to run the Lantern 65 guard challenge.

## Lantern 65 · Presenter read-along

res-76029230e3cf2953dae2 · 1 file · extracted · source excerpt

docs/media/physical-engineering/lantern-65/Read-along.md

Start the stage film at 0:00. Read the spoken copy at each time mark. The italic lines describe the picture.

## Library attribution

res-f8607a940844aa53d554 · 1 file · extracted · source excerpt

docs/media/physical-engineering/guard-bench/ecad/ATTRIBUTION.md

The project uses KiCad 9.0.2. The KiCad Community publishes its symbol, footprint and 3D model libraries under Creative Commons Attribution-ShareAlike 4.0 with the KiCad library exception. Redistributed library items and their modifications retain these terms. The original notices accompany the project in…

## Local performance and stability evidence

res-41efeb87e6eab12be8f4 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/performance.md

This is a workstation benchmark, not live Fusion qualification. No result qualifies CAD recompute, engineering correctness, network transfer, cloud queues, real transport reconnects, Autodesk event handlers, or manufacturing safety.

## Local retention planning

res-ad8987a9ec0e962ea22d · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/retention.md

The retention tools inventory local ledger metadata and return a review plan for copying selected records into an archive. They do not copy, move, delete, restore or release anything. No retention executor, automatic TTL cleanup, cloud cleanup or hold-release API is provided. Every inventory and plan reports…

## Maintainer guide

res-e39c4c8db943121edbf7 · 1 file · extracted · source excerpt

docs/maintainer-guide.md

CDE maintainers steward this public plugin collection, review contributions, and triage issues and security reports. Support is best effort. Admission to OpenAI's official Plugins Directory requires a separate review.

## Measure two STEP files in their installed positions

res-9ac8bfc8d6b23ce1f19e · 1 file · extracted · source excerpt

plugins/physical-engineering/references/fit.md

Start here if you already have two solid models. Export STEP from the tools that own the parts, such as a housing from FreeCAD or Onshape and a populated board from your PCB editor. You can measure these files directly with the \[CAD runtime\](assembly-designs.md#prepare-the-runtime-once). No assembly recipe is required.

## Native credential builds and maintenance

res-22521c11f76f58d8e619 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/native-builds.md

The plugin loads an admitted native credential module; startup never compiles Rust, downloads a replacement binding, or installs dependencies. Native source builds are an explicit maintainer operation. Normal JavaScript package builds verify the admitted bytes and their receipts before assembling the bundle. A…

## NXOpen batch provider

res-70aed2542ab0edd3f32e · 1 file · extracted · source excerpt

plugins/siemens-nx/references/nxopen.md

The target is Siemens NX 2512 on Windows with the installed NXOpen Python bindings, modeling license and STEP translator. Portable journal tests use doubles. The optional live harness runs the actual NXOpen provider and an Open CASCADE reader. A licensed run on the target build is still required. An installed…

## Operations, recovery and retention

res-f30ac814f46edcc90366 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/operations.md

Keep a private state root per administered profile and approved private artifact roots. Store profiles outside untrusted project content. Files are bounded JSON with opaque IDs; journals and manifests contain engineering metadata, so enterprise retention/DLP policy still applies even when tokens are redacted.

## Parametric CAD feature contracts

res-95523471d424d7358930 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/cad-features.md

These operations extend the CAD06 feature family in the \[implementation plan\](autodesk-fusion-360-plugin-implementation-plan.md). They use released Fusion Python APIs through the same reviewed desktop handler, scoped plans and durable execution receipts as the existing features. They do not establish licensed…

## PCBA assembly handoff

res-0fcd3df61d10e8a420cd · 1 file · extracted · source excerpt

docs/media/pcba-engineering/handoff/handoff.md

Open assembly-guide.html locally. The packet is self-contained and requires no web server.

## PCBA Engineering release candidate

res-afc832e8de2eb1586e07 · 1 file · extracted · source excerpt

docs/pcba-engineering-release.md

PCBA Engineering 0.1.3 is a standalone Codex plugin for reviewing, revising and verifying supplied assembly data. Its three skills use a bundled local Node CLI; the installable directory contains no demonstration board, OpenPnP, machine controller, npm dependencies or media tooling.

## Playback review

res-9a62fda9dfd52932abe8 · 1 file · extracted · source excerpt

docs/media/pcba-engineering/REVIEW.md

The current public artifact is \[pcba-engineering-drone-bms-2m27s.mp4\](pcba-engineering-drone-bms-2m27s.mp4). Its technical results are in \[media-qa.json\](media-qa.json); its exact edit and privacy masks are in \[provenance.json\](provenance.json).

## Plugin organization and test suites

res-a54ff182c7e8acf56acf · 1 file · extracted · source excerpt

AGENTS.md

These conventions apply throughout this repository and reflect the maintainer's preferred organization. Follow the existing Grafana, ReviewOps and React Native to SwiftUI plugins when adding or changing a plugin.

## Present Lantern 65 in Codex Desktop

res-88512e14261345bd70b5 · 1 file · extracted · source excerpt

docs/media/physical-engineering/lantern-65/Prompt-runbook.md

1. \*\*Aircraft.\*\* Choose \*\*Exploded\*\*, then \*\*Controller\*\*. Ask whether four aligned holes are enough to release this board. 2. \*\*Board.\*\* Follow the clock out of U1, the gyro data back from U2 and a motor command out to the speed controller. Open the included schematic or the editable KiCad project. 3. \*\*Fit.\*\*…

## Presenter-runbook.pdf

res-1a95858a29e2747bc3bb · 1 file · review · structure only

docs/media/physical-engineering/guard-bench/presenting/Presenter-runbook.pdf

Description pending.

Review — needs description

## PULL\_REQUEST\_TEMPLATE.md

res-18813c86948efc57e661 · 1 file · review · structure only

.github/PULL\_REQUEST\_TEMPLATE.md

Description pending.

Review — needs description

## Qualification and evidence

res-488a54fcd1b2acc514f9 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/qualification.md

The package separates implementation tests from Autodesk execution and engineering approval. A provider connection, schema enrollment, build hash, mock, screenshot or successful job submission cannot stand in for a licensed kernel, tenant or manufacturing check.

## Read-along.pdf

res-1024b0b220cd7aa88d0f · 1 file · review · structure only

docs/media/physical-engineering/lantern-65/Read-along.pdf

Description pending.

Review — needs description

## Read-along.pdf

res-4bc071819dd65f935b4b · 1 file · review · structure only

docs/media/physical-engineering/whoop-flight-controller/Read-along.pdf

Description pending.

Review — needs description

## Reference datasets and evidence boundaries

res-4b4760c2600e2180f78a · 1 file · extracted · source excerpt

plugins/pcba-engineering/references/dataset-sources.md

The repository's test fixtures are data, not applications. No upstream scripts, firmware, CI workflows, or machine-control code are executed to prepare them.

## Repeat the STEP exchange checks

res-5d6d4dc31d8585ca8565 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/step-examples.md

These examples use exports from independent projects. They test what happens after a file leaves its editor. The placements below deliberately exercise the clearance checker. They have no design significance for the source projects.

## Review and publish

res-69ecd0cf3a3d08ede8d2 · 1 file · extracted · source excerpt

docs/review-and-publish.md

This repository distributes public Codex plugins. A release is ready only when the marketplace entry, installable package, cold-start instructions, licenses, and evidence all agree.

## Reviewing a Physical Engineering release

res-22d9aa1b780a0bdaef71 · 1 file · extracted · source excerpt

docs/physical-engineering-release.md

The installable \[plugin\](../plugins/physical-engineering/README.md) lives in \`plugins/physical-engineering/\`. A sparse installation should be enough to design a part, check exports from two tools, trace a purchased component and rebuild an assembly. Tests, recordings and presentation dependencies live outside the…

## ReviewOps Auditor + Benchmark implementation plan

res-b016a1577e43f62df087 · 1 file · extracted · source excerpt

docs/reviewops-auditor-benchmark-implementation-plan.md

The first implementation followed an earlier three-skill MVP: static workflow audit, imported-run benchmarking, and routing advice. The later planning consensus sharpened the product around the evaluation owner's actual decision:

## Run the guard-bench demo in ChatGPT Desktop

res-51ed2ea08f02f1d3f9d7 · 1 file · extracted · source excerpt

docs/media/physical-engineering/guard-bench/presenting/Prompt-runbook.md

The audience question is which of two guard walls you would choose for an indoor quad. The aircraft sets the dimensions. The tabletop fixture makes the comparison possible. The original accelerometer PCB gives the test a way to observe the plate response. Both designs are digital prototypes.

## Security

res-f6ed156e4bf5c7916806 · 1 file · extracted · source excerpt

SECURITY.md

Please do not open a public issue for a suspected vulnerability, leaked secret, or unsafe plugin behavior. Use this repository's \[private security advisory form\](https://github.com/tonyloehr/community-plugins/security/advisories/new). If that form is unavailable, open a public issue containing only “Security…

## Security boundaries

res-f0042d611918caa5e25d · 1 file · extracted · source excerpt

plugins/autodesk-fusion/SECURITY.md

Report a potential vulnerability privately to the repository owner before publishing customer data, credentials or weaponized CAD files. Never attach real customer models to a public issue. This implementation is undergoing qualification; it makes no compliance certification or physical safety claim.

## Take a hardware design through review

res-6fc15e110c1e4ceaf07d · 1 file · extracted · source excerpt

plugins/physical-engineering/references/product-workflow.md

Use as much of this workflow as the decision needs. A supplier substitution might need a drawing comparison and one measurement. A new instrument might need mechanical design, a board, firmware timing, thermal analysis, a build plan and bench data. Keep the decision traceable to the same revision across those tools.

## Third-party notices

res-160222b58952bc29579f · 1 file · extracted · source excerpt

plugins/physical-engineering/THIRD\_PARTY\_NOTICES.md

Unless marked otherwise, the original Physical Engineering scripts, fixtures, skills, icon and documentation use the Apache-2.0 license in LICENSE.

## Trace an installed part into a supplier request

res-04d40ddd6f1f6b73d8b8 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/procurement.md

Keep the populated board or purchased subassembly on one installed line in \`catalog/parts.csv\`. Its children belong in a separate breakdown. This keeps the quantity in one product distinct from the quantity to order for a build.

## What crosses a tool boundary

res-c756aadf47a52b4d3fe2 · 1 file · extracted · source excerpt

plugins/physical-engineering/references/tool-exchange.md

Keep the editable design in its native tool. Give Codex the revision, the exported files and the decision they need to support. A solid STEP is enough to ask whether a connector hits a wall. To move the connector, go back to the PCB layout. To order it, match its reference and package to an orderable part number.

## Whoop 65 board integration

res-26ac0af4a69b7f7b95af · 1 file · extracted · source excerpt

docs/media/physical-engineering/guard-bench/designs/aircraft/boards.md

The snap-canopy design uses two purchased board assemblies. The STEP models share the installed coordinates of \[the aircraft\](assembly.step). Their shapes describe mounting, connectors and service space. The component outlines, pad locations and wire paths are approximations. Use the complete vendor assemblies for…

## Whoop 65 with revised guards

res-a0fe0a5c6a5b8d18a963 · 1 file · extracted · source excerpt

docs/media/physical-engineering/guard-bench/designs/aircraft/handoff.md

Open \*\*viewer.html\*\* for the assembled aircraft, exploded stack, isolated flight board and underside. Drag to orbit and scroll to zoom. Keep the delivery together so the viewer can open the parts workbook and STEP file.

## Whoop flight controller

res-19b957c1b67f6bf9017c · 1 file · extracted · source excerpt

docs/media/physical-engineering/whoop-flight-controller/Read-along.md

Start the silent film at 0:00. Read each paragraph aloud when its timestamp arrives. The italic notes cue your eye.

## Workflow evaluation corpus and local runner

res-5c03b4dbebb0d6f498d5 · 1 file · extracted · source excerpt

plugins/autodesk-fusion/docs/workflow-evaluation.md

This guide implements the evaluation preparation required by sections 6.5 and 18.4 of the \[implementation plan\](autodesk-fusion-360-plugin-implementation-plan.md). The \[corpus\](../evaluation/workflow-corpus.json) contains original synthetic tasks and explicit oracles. It is not an execution report, a vendor CAD…

