# A Common Place — The Resource Book

## Volume II · Foundation edition v1.0

Prepared for Serena Sonoma · December 15, 2026

Pinned revision: `29571584b54366346cf1ad39a97b8e6c46bdc676`

Volume II documents the 34 independently useful non-skill resources in the accepted Master Resource Inventory. Together with the 258 main skill entries in Volume I, it covers the 292 independent records at the pinned revision. The Skills Book itself is one of these 34 records and is cross-referenced rather than reproduced. Supporting files, archives, external references and collection membership remain in the inventory and machine registry.

Evidence: pinned source entrypoints, package manifests, README excerpts, and existing Phase I records were consulted. Descriptions are descriptive, examples and relationships are editorial proposals, and no software or data pipeline was installed or executed. Version and license fields refer to the inspected snapshot, not current upstream releases. Requirements are indicative, not exhaustive. No licensing clearance, compatibility or operational approval is implied.

## Contents

- Research, knowledge management and discovery (2)

- Databases, synchronization and storage (8)

- Games, 3D graphics and asset processing (9)

- Skill creation, learning and evaluation (1)

- Video, audio and media services (3)

- Phonetics, sound symbolism and naming (7)

- Code review, testing and debugging (1)

- AI agents, orchestration and evaluation (2)

- Reverse engineering and requirements recovery (1)

## Research, knowledge management and discovery

### A Common Place discovery catalog

`res-7fe05de0d5ab026fff30` · Reference index

**Purpose:** Start with the compact navigation guide, then follow a relevant intent, collection or relationship shard to the original resource.

**Capabilities:** resource discovery; intent routing; relationship lookup.

**Example:** Find existing naming tools before designing a literary onomastics plugin.

**Requirements:** Read access to A Common Place and its catalog files.

**Boundary:** Coverage and freshness depend on the catalog revision; source text is research data, and catalog entries do not prove installation or fitness.

**Related:** Open Knowledge Format (ACP-041); RAG Design (ACP-042); Reuse First (ACP-171); The Skills Book.

**Source:** [catalog/START.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/catalog/START.md)

### The Skills Book

`res-edf9cd126f62d15d7d0e` · Reference book

**Purpose:** Consult the thematic index and individual entries to select a reusable method, then open the corresponding SKILL.md.

**Capabilities:** skill discovery; method selection; thematic navigation.

**Example:** Find appropriate planning, editing and verification methods for a new charter-writing workflow.

**Requirements:** Access to the preserved Markdown or Word edition and the linked sources.

**Boundary:** 258 main entries and 36 appendix records; descriptions are not empirical evaluations. This is a cross-reference to Volume I, not a reproduction.

**Related:** Technical Documentation (ACP-056); Reuse First (ACP-171); A Common Place discovery catalog.

**Source:** [catalog/skills-book/README.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/catalog/skills-book/README.md)

## Databases, synchronization and storage

### Dexie.js

`res-116bab15cd26b8e05120` · JavaScript library

**Purpose:** Wrap IndexedDB in a higher-level JavaScript interface for storing application records locally.

**Capabilities:** browser database; local persistence; IndexedDB.

**Example:** Store drafts, asset ratings or offline catalog entries in a browser-based studio.

**Requirements:** Browser with IndexedDB; compatible JavaScript build environment. Snapshot manifest: 4.4.7.

**Boundary:** Browser storage can be cleared or quota-limited; a local database alone provides no remote backup or synchronization.

**Related:** Frontend Engineering (ACP-108); Data Architect (ACP-112); Dexie Export/Import.

**Source:** [extracted/Dexie.js/package.json](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/Dexie.js/package.json)

### Dexie.Observable

`res-025b5584dfb7623a0508` · Dexie extension

**Purpose:** Observe changes made through other database instances or browser windows.

**Capabilities:** database observation; cross-window changes.

**Example:** Keep a review panel informed when a second tab edits an asset record.

**Requirements:** Dexie and a compatible browser. Snapshot manifest: 4.0.1-beta.13.

**Boundary:** Beta snapshot; verify behavior and compatibility. Observation does not itself transfer changes to a server.

**Related:** Dexie.js; Dexie.Syncable; Frontend Engineering (ACP-108).

**Source:** [extracted/Dexie.js/addons/Dexie.Observable/package.json](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/Dexie.js/addons/Dexie.Observable/package.json)

### Dexie.Syncable

`res-a2dbc552613f05cfa529` · Dexie extension

**Purpose:** Provides a synchronization extension for connecting an IndexedDB database to a remote database.

**Capabilities:** remote synchronization; local-first persistence.

**Example:** Prototype offline edits to a resource list that synchronize after reconnecting.

**Requirements:** Dexie, compatible sync implementation and remote backend. Snapshot manifest: 4.0.1-beta.13.

**Boundary:** Beta snapshot; conflict resolution, security and backend integration require separate verification.

**Related:** Dexie.js; Dexie.Observable; Dexie Cloud add-on.

**Source:** [extracted/Dexie.js/addons/Dexie.Syncable/package.json](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/Dexie.js/addons/Dexie.Syncable/package.json)

### Dexie Cloud add-on

`res-cce3015516f2422ebc78` · Dexie extension

**Purpose:** Connects a Dexie database to the Dexie Cloud service.

**Capabilities:** cloud synchronization; remote persistence.

**Example:** Evaluate synchronized studio ratings across phone and computer.

**Requirements:** Dexie, a Dexie Cloud configuration and authorized service access. Snapshot manifest: 4.4.16; Node >=14 declared.

**Boundary:** Service terms, costs, access control and offline behavior need independent review; no service account is included.

**Related:** Dexie.js; Dexie.Syncable; Privacy Engineering (ACP-122).

**Source:** [extracted/Dexie.js/addons/dexie-cloud/package.json](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/Dexie.js/addons/dexie-cloud/package.json)

### Dexie Export/Import

`res-d12abff449f5a589de48` · Dexie extension

**Purpose:** Adds export and import functions to Dexie databases.

**Capabilities:** database export; import; portability.

**Example:** Create a portable backup of a studio's local ratings before a device migration.

**Requirements:** Dexie and an appropriate browser/runtime. Snapshot manifest: 4.4.2.

**Boundary:** Test restoration and schema compatibility; exported records may contain private information.

**Related:** Dexie.js; Restic (ACP-144); Migration Engineering (ACP-123).

**Source:** [extracted/Dexie.js/addons/dexie-export-import/package.json](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/Dexie.js/addons/dexie-export-import/package.json)

### y-dexie

`res-c07a28b01d2f6b54cf18` · Dexie extension

**Purpose:** Integrates Yjs collaborative data with Dexie persistence.

**Capabilities:** collaborative data; Yjs integration.

**Example:** Prototype shared annotations that can be retained locally while users collaborate.

**Requirements:** Dexie, Yjs-compatible integration, JavaScript environment; snapshot manifest 4.4.0, Node >=18 declared.

**Boundary:** Integration alone does not establish a network transport, authorization or reliable conflict handling for every data type.

**Related:** Dexie.js; Frontend Engineering (ACP-108); API Design & Evolution (ACP-104).

**Source:** [extracted/Dexie.js/addons/y-dexie/package.json](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/Dexie.js/addons/y-dexie/package.json)

### Dexie React Hooks

`res-0bbfabb8079672845f1b` · JavaScript library

**Purpose:** Provides React hooks for reactive queries over Dexie records.

**Capabilities:** reactive queries; React integration.

**Example:** Refresh an asset queue when approval records change without manually reloading the page.

**Requirements:** React >=16 and compatible Dexie per manifest; snapshot 4.4.0.

**Boundary:** React-specific; validate query behavior and rendering performance in the application.

**Related:** Dexie.js; Frontend Engineering (ACP-108); Product Design & UX (ACP-070).

**Source:** [extracted/Dexie.js/libs/dexie-react-hooks/package.json](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/Dexie.js/libs/dexie-react-hooks/package.json)

### Dexie Svelte Query

`res-a61f8bc705f749ad6388` · JavaScript library

**Purpose:** Provides a Svelte-oriented reactive state query interface for Dexie.

**Capabilities:** reactive queries; Svelte integration.

**Example:** Build a local-first Svelte browsing interface for a sound catalog.

**Requirements:** Compatible Svelte and Dexie environment; snapshot manifest 1.0.0.

**Boundary:** Exact peer requirements and license need inspection before adoption; choose this only for a Svelte interface.

**Related:** Dexie.js; Dexie React Hooks; Frontend Engineering (ACP-108).

**Source:** [extracted/Dexie.js/libs/dexie-svelte-query/package.json](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/Dexie.js/libs/dexie-svelte-query/package.json)

## Games, 3D graphics and asset processing

### KTX-Software CTS

`res-d03fbe26c6b5cd8f0b95` · Conformance suite

**Purpose:** Uses a Python runner and JSON cases with input fixtures and expected outputs to test KTX command-line behavior.

**Capabilities:** texture CLI testing; regression testing; golden outputs.

**Example:** Validate a texture conversion pipeline against a known suite before using it on game assets.

**Requirements:** Built KTX CLI tools and Python runner or CTest; relevant fixtures.

**Boundary:** A test suite is not a texture authoring tool; passing its cases does not guarantee performance or artistic quality. Fixture and LFS availability need review.

**Related:** KTX-Software; QA Methodology (ACP-118); Verification Methodology (ACP-030).

**Source:** [extracted/KTX-Software-CTS/README.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/KTX-Software-CTS/README.md)

### KTX-Software

`res-8072f10a1427ef7862c6` · Texture toolkit

**Purpose:** Provides Khronos KTX library and tools for texture containers, including compressed formats and mipmaps.

**Capabilities:** texture containers; texture conversion; GPU asset preparation.

**Example:** Prepare appropriately compressed textures for a browser 3D game and compare load time and visual fidelity.

**Requirements:** Compatible KTX tools or build environment; renderer support for the selected texture format.

**Boundary:** Device support, transcoding cost and quality depend on format and pipeline; verify on target hardware.

**Related:** KTX-Software CTS; gltfpack; Three.js (ACP-071).

**Source:** [extracted/KTX-Software/README.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/KTX-Software/README.md)

### Awesome PlayCanvas

`res-2b5c3875ee8aa43ecaec` · Reference index

**Purpose:** Curates products, tutorials, utilities, demos and projects in the PlayCanvas ecosystem.

**Capabilities:** 3D web resource discovery; tutorials; example projects.

**Example:** Research browser-based 3D editor patterns and compare them with an existing Three.js studio.

**Requirements:** Read access to the index; internet access for linked sources.

**Boundary:** The index does not contain or license all linked projects; PlayCanvas-specific tools may not transfer directly to Three.js.

**Related:** PlayCanvas Editor MCP Server; Three.js (ACP-071); Reuse First (ACP-171).

**Source:** [extracted/awesome-playcanvas/README.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/awesome-playcanvas/README.md)

### PlayCanvas Editor MCP Server

`res-382254fa0f94d7d84659` · MCP server

**Purpose:** Packages a command-line MCP server for the PlayCanvas Editor, enabling exploration of editor operations through an AI client.

**Capabilities:** AI-assisted editor integration; 3D scene tooling.

**Example:** Evaluate a sandboxed editor-assistance workflow for a prototype scene.

**Requirements:** Compatible PlayCanvas Editor and MCP client; Node >=22.18.0 per manifest, version 0.7.1.

**Boundary:** Tool coverage, editor permissions and connection procedure need source-specific verification; it is not a generic Three.js editor bridge.

**Related:** Awesome PlayCanvas; MCP Python SDK; Harness Engineering (ACP-026).

**Source:** [extracted/editor-mcp-server/package.json](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/editor-mcp-server/package.json)

### glTF Validator

`res-65beb4922a074b6a45f3` · Validation tool

**Purpose:** Loads and validates glTF 2.0 assets against format requirements.

**Capabilities:** glTF validation; asset quality gates.

**Example:** Check a GLB character export before importing it into a game or asset library.

**Requirements:** Compatible validator binary or Dart toolchain; manifest 2.0.0-dev.3.11 declares Dart >=2.11.99 and <3.0.0.

**Boundary:** Development snapshot; conformance does not establish good rigging, appearance or runtime speed.

**Related:** gltfpack; meshoptimizer; Verification Methodology (ACP-030).

**Source:** [extracted/glTF-Validator/pubspec.yaml](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/glTF-Validator/pubspec.yaml)

### Material Maker

`res-14bc833c5294c01dc24c` · Application

**Purpose:** An extensible procedural material authoring application with a Godot project configuration.

**Capabilities:** procedural material authoring; texture creation; 3D painting.

**Example:** Develop repeatable felt, wood or parchment materials, then export candidates for art review.

**Requirements:** Compatible Godot build or packaged application; project declares Godot 4.7 features and release 1.8.

**Boundary:** Outputs require visual review and renderer compatibility checks; source snapshot does not certify individual presets' rights.

**Related:** KTX-Software; Color Management (ACP-067); Three.js (ACP-071).

**Source:** [extracted/material-maker/project.godot](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/material-maker/project.godot)

### meshoptimizer

`res-ec39bab00e8e5d82737a` · Graphics library

**Purpose:** Provides algorithms to optimize triangle geometry for GPU processing and reduce complexity and storage overhead.

**Capabilities:** mesh optimization; geometry simplification; storage optimization.

**Example:** Compare an original game mesh with an optimized derivative to reduce mobile rendering cost.

**Requirements:** C/C++ interface or supported binding; JavaScript offers a subset of algorithms.

**Boundary:** Simplification can change silhouettes, UVs or detail; preserve originals and benchmark target devices.

**Related:** gltfpack; glTF Validator; Performance Optimization (ACP-120).

**Source:** [extracted/meshoptimizer/README.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/meshoptimizer/README.md)

### gltfpack

`res-f2d91d627238c98b677b` · Command-line tool

**Purpose:** A companion meshoptimizer tool for optimizing glTF files for delivery and rendering.

**Capabilities:** glTF optimization; delivery size; rendering efficiency.

**Example:** Produce smaller GLB derivatives of approved character assets and validate each result.

**Requirements:** Compatible CLI or JavaScript package; manifest 1.3.0 declares Node >=18.

**Boundary:** Optimization may transform geometry or other asset features; verify animation, materials and visual equivalence.

**Related:** meshoptimizer; glTF Validator; Three.js (ACP-071).

**Source:** [extracted/meshoptimizer/gltf/package.json](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/meshoptimizer/gltf/package.json)

### Yuka

`res-b7797dcfeb83ca7fb23c` · JavaScript game AI library

**Purpose:** Provides JavaScript components for game AI, separate from a language-model service.

**Capabilities:** game AI; simulated behavior; interactive characters.

**Example:** Prototype autonomous movement or behavior rules for a cottage resident and integrate with the game's scene.

**Requirements:** JavaScript game runtime; manifest 0.7.8.

**Boundary:** Specific components and integration must be checked in examples; not an LLM dialogue system or a full engine.

**Related:** Three.js (ACP-071); Programming Principles (ACP-106); QA Methodology (ACP-118).

**Source:** [extracted/yuka/package.json](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/yuka/package.json)

## Skill creation, learning and evaluation

### Skill Seekers

`res-9eb9885efb0c5c8de7c4` · Toolkit

**Purpose:** Converts supported documents and source repositories into AI skill packages; complements the separately documented skills that guide its use.

**Capabilities:** knowledge ingestion; skill packaging; documentation processing.

**Example:** Turn an authorized game API reference into a compact reusable knowledge package.

**Requirements:** Python >=3.10, declared dependencies and access to the input source; snapshot 3.11.0.

**Boundary:** Beta-classified snapshot; extraction fidelity, exclusions, licensing and target format need validation. It is not an exhaustive Git inventory engine.

**Related:** Skill Builder (ACP-006); Skill Seekers (ACP-007); Open Knowledge Format (ACP-041); Reuse First (ACP-171).

**Source:** [extracted/Skill_Seekers--e21ed126025f/contents/Skill_Seekers/pyproject.toml](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/Skill_Seekers--e21ed126025f/contents/Skill_Seekers/pyproject.toml)

## Video, audio and media services

### Foleykit

`res-0730d821bfe76815bcae` · Audio toolkit

**Purpose:** Creates sound effects programmatically from noise and oscillators rather than recorded samples.

**Capabilities:** procedural audio; synthetic sound effects; reproducible generation.

**Example:** Generate placeholder UI chimes or stylized interaction cues for a listening test.

**Requirements:** Python >=3.10; NumPy, SciPy and SoundFile; manifest 0.2.0.

**Boundary:** Synthetic sound is unsuitable as evidence of authentic field recordings. Inspect the separate sound license before distributing outputs.

**Related:** Sound Conservatory source directory; Reuse First (ACP-171).

**Source:** [extracted/foleykit/pyproject.toml](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/foleykit/pyproject.toml)

### Sound Conservatory source directory

`res-f001c808c53a7423050b` · Reference index

**Purpose:** Indexes 60 primary sources and transfer status, including local BirdScape and Foleykit holdings.

**Capabilities:** sound source discovery; acquisition tracking; provenance.

**Example:** Find candidates for authentic birdsong, ambience or game SFX and verify each asset's rights before acquisition.

**Requirements:** Access to the index and external sources when required.

**Boundary:** Most linked material is not demonstrated to be locally downloaded or license-cleared; no blanket commercial-use authorization.

**Related:** BirdScape; Foleykit; Research Methodology (ACP-017).

**Source:** [extracted/sound-conservatory/README.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/sound-conservatory/README.md)

### BirdScape

`res-96752b0b2648744f6b8a` · Application

**Purpose:** A Streamlit application for creating bird soundscapes based on geographic locations; locally preserved source snapshot.

**Capabilities:** geographic bird soundscapes; environmental audio discovery.

**Example:** Investigate location-based bird audio for a fictional forest's environmental sound research.

**Requirements:** Python >=3.8; Streamlit and dependencies listed in requirements.txt; external service access may be required.

**Boundary:** Service availability, API terms and individual recording rights need verification. The package manifest contains placeholder author and URL values; use acquisition provenance instead.

**Related:** Sound Conservatory source directory; Research Methodology (ACP-017).

**Source:** [extracted/sound-conservatory/BirdScape/setup.py](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/sound-conservatory/BirdScape/setup.py)

## Phonetics, sound symbolism and naming

### CV Root Generator

`res-7659d7487338431cf930` · Linguistic toolkit

**Purpose:** Analyzes cross-linguistic transcriptions and uses statistical correspondences and assignment algorithms to propose consonant-vowel roots.

**Capabilities:** sound symbolism; conlang roots; statistical feature analysis.

**Example:** Explore candidate roots for a fictional language with a specified phonemic inventory and reserved concepts.

**Requirements:** Python >=3.8; pandas, NumPy, SciPy, PanPhon, Epitran and IDS CLDF input files.

**Boundary:** Designed for the kawaba conlang; statistical patterns are probabilistic and may reflect dataset bias. Do not treat them as universal meanings.

**Related:** Epitran; PanPhon; Johansson et al. sound symbolism dataset.

**Source:** [extracted/phonesthetic/avrymapl/cv-root-generator/README.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/phonesthetic/avrymapl/cv-root-generator/README.md)

### Phonemizer

`res-73fe26e0133633b263b0` · Python library

**Purpose:** Converts text to phone sequences using language-dependent speech backends.

**Capabilities:** grapheme-to-phoneme conversion; pronunciation processing.

**Example:** Compare plausible pronunciations of proposed place names before selecting a sound profile.

**Requirements:** Python >=3.10 plus configured backend (e.g. eSpeak or Festival); exact version dynamically specified.

**Boundary:** Backend coverage and invented-word pronunciation vary; GPLv3-or-later terms require review for distribution.

**Related:** Epitran; PanPhon; Naming (ACP-076).

**Source:** [extracted/phonesthetic/bootphon/phonemizer/pyproject.toml](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/phonesthetic/bootphon/phonemizer/pyproject.toml)

### Epitran

`res-907ec71552d11f525905` · Python library

**Purpose:** Provides written-language transcription into IPA for supported languages.

**Capabilities:** IPA transcription; transliteration; linguistic preprocessing.

**Example:** Normalize a multilingual word list into IPA before comparing sound patterns.

**Requirements:** Python >=3.10; PanPhon >=0.20, regex and other declared dependencies.

**Boundary:** Language and script support are finite; transliteration is not a definitive account of spoken pronunciation.

**Related:** Phonemizer; PanPhon; Naming (ACP-076).

**Source:** [extracted/phonesthetic/dmort27/epitran/pyproject.toml](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/phonesthetic/dmort27/epitran/pyproject.toml)

### PanPhon

`res-bb5b404959e13a37d60f` · Python library

**Purpose:** Maps IPA segments into phonological features and includes utilities for checking IPA and aligning wordlists.

**Capabilities:** IPA feature encoding; phonological comparison; linguistic data.

**Example:** Compare candidate fictional names by articulatory properties rather than spelling alone.

**Requirements:** Python >=3.10; NumPy, pandas, regex and other declared dependencies; version 0.22.3.

**Boundary:** Feature distance is not a direct measure of beauty, atmosphere or cultural meaning; validate segmentation.

**Related:** Epitran; CV Root Generator; PHOIBLE.

**Source:** [extracted/phonesthetic/dmort27/panphon/pyproject.toml](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/phonesthetic/dmort27/panphon/pyproject.toml)

### Johansson et al. sound symbolism dataset

`res-4ea12e202a453744e39c` · Dataset

**Purpose:** Provides a CLDF dataset derived from a 2020 study of relationships between semantic and phonetic features.

**Capabilities:** cross-linguistic sound symbolism; comparative lexical data; CLDF.

**Example:** Ground a naming experiment in published comparative observations rather than assumed universal sound meanings.

**Requirements:** CLDF-capable data processing; cite the original article (doi:10.1515/lingty-2020-2034) and the particular data release.

**Boundary:** Associations are statistical and sample-dependent; CC BY 4.0 attribution required per README.

**Related:** PanPhon; CV Root Generator; PHOIBLE.

**Source:** [extracted/phonesthetic/lexibank/johanssonsoundsymbolic/README.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/phonesthetic/lexibank/johanssonsoundsymbolic/README.md)

### Onomaverse Names Datasets

`res-83eab305ef4070fd37ff` · Sample dataset collection

**Purpose:** Contains documentation and sample rows for seven datasets on names, including relative frequency and multilingual representation.

**Capabilities:** name frequency; transliteration; name relationships.

**Example:** Inspect sample columns to design a naming research plugin's query and provenance model.

**Requirements:** Local samples; full releases must be obtained separately; CC BY 4.0 attribution per README.

**Boundary:** The stated 38,067-name coverage refers to the upstream collection, not locally complete data. Frequencies are estimates, not census counts; do not infer an individual's gender from a name.

**Related:** Phonemizer; Naming (ACP-076); Ontology Engineering (ACP-016).

**Source:** [extracted/phonesthetic/onomaverse/datasets/README.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/phonesthetic/onomaverse/datasets/README.md)

### PHOIBLE

`res-6759c751308f65fb41e6` · Phonological dataset

**Purpose:** Collects phonological inventories and features, with data aggregation scripts and source references.

**Capabilities:** phoneme inventories; distinctive features; language comparison.

**Example:** Select plausible phoneme inventories for a fictional language and check cross-language patterns.

**Requirements:** Access to the data files and documentation; use a pinned release for reproducible analysis.

**Boundary:** Development snapshot may differ from a published release; inventories vary by source and variety, and are not definitive rules for fictional names.

**Related:** PanPhon; CV Root Generator; Johansson et al. sound symbolism dataset.

**Source:** [extracted/phonesthetic/phoible/dev/README.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/phonesthetic/phoible/dev/README.md)

## Code review, testing and debugging

### MCP Python SDK pull request review

`res-4e5aecccfb99c6054390` · Review command

**Purpose:** Guides an assistant through resolving a PR, collecting its diff, discussion and linked issues via the GitHub CLI.

**Capabilities:** pull request review; diff analysis; review context.

**Example:** Adapt its review sequence to evaluate a change in a plugin repository.

**Requirements:** GitHub CLI, authorized repository access and a compatible instruction runner.

**Boundary:** Repository-specific command; review findings remain judgments. Inspect before reuse; no automatic merge or write authority.

**Related:** Code Review (ACP-117); Verification Before Completion (ACP-024); MCP Python SDK.

**Source:** [extracted/phonesthetic/modelcontextprotocol/python-sdk/.claude/commands/review-pr.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/phonesthetic/modelcontextprotocol/python-sdk/.claude/commands/review-pr.md)

## AI agents, orchestration and evaluation

### MCP Python SDK

`res-481dbdb88d62e6282d06` · Python SDK

**Purpose:** Provides Python interfaces for building Model Context Protocol applications and integrations.

**Capabilities:** MCP clients; MCP servers; tool integration.

**Example:** Prototype a read-only resource search server that exposes approved catalog records to an AI client.

**Requirements:** Python >=3.11; SDK dependencies, compatible host and any required credentials. Version dynamically specified.

**Boundary:** Protocol implementation does not provide application authorization, tool safety or hosting by itself; pin compatible versions.

**Related:** MCP Types; API Design & Evolution (ACP-104); Harness Engineering (ACP-026).

**Source:** [extracted/phonesthetic/modelcontextprotocol/python-sdk/pyproject.toml](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/phonesthetic/modelcontextprotocol/python-sdk/pyproject.toml)

### MCP Types

`res-9703716265ae4e2b2c4a` · Python library

**Purpose:** Separately packages MCP wire types with typed validation dependencies.

**Capabilities:** protocol message types; schema validation; interoperability.

**Example:** Validate a tool-message fixture when testing a plugin's protocol boundary.

**Requirements:** Python >=3.11; Pydantic and typing-extensions per manifest; version dynamically specified.

**Boundary:** Type validity alone does not establish semantic correctness, authorization or successful transport.

**Related:** MCP Python SDK; API Design & Evolution (ACP-104); QA Methodology (ACP-118).

**Source:** [extracted/phonesthetic/modelcontextprotocol/python-sdk/src/mcp-types/pyproject.toml](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/extracted/phonesthetic/modelcontextprotocol/python-sdk/src/mcp-types/pyproject.toml)

## Reverse engineering and requirements recovery

### Reverse Engineering source directory

`res-5baee59445c2e1ede131` · Reference index

**Purpose:** Indexes seven priority repositories and the terms or status of their acquisitions, with references to local snapshots.

**Capabilities:** reverse engineering discovery; source acquisition; methodology selection.

**Example:** Select relevant architecture recovery and requirements methods before reviewing an existing application.

**Requirements:** Read access to directory and acquisition manifest; upstream access for index-only resources.

**Boundary:** One source was index-only because a repository-wide license was not identified; snapshot code and instructions are not installed or approved.

**Related:** Universal Reverse Engineering (ACP-019); Reverse Requirements Engineering (ACP-020); Reverse Spec (ACP-039); Software Architecture Analysis (ACP-080).

**Source:** [reverse-engineering/README.md](https://github.com/sonomaserena/a-common-place/blob/29571584b54366346cf1ad39a97b8e6c46bdc676/reverse-engineering/README.md)

## Coverage and maintenance

The 95 Phase I flagged records remain open (including unknown formats, archive interiors, external references and LFS payloads). The 60 sound-directory sources are indexed rather than individually acquired or cleared. The machine bundle retains their original transfer statuses. The full catalog is preserved; no source repository changes were made.

**Integration:** The included enrichment patch uses existing resource IDs and fingerprints and retains the compiler-supported summary/category/evidence fields. Extended book metadata is nested under `resource_book`. The full registry is a derived candidate, not a compiler-generated rebuild. Apply the patch to the pinned source and run the compiler verification before publishing.
