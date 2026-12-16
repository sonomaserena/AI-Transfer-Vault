# Collection directory

[Start here](../README.md) · [Opportunity playbook](OPPORTUNITIES.md) · [Skill index](SKILLS.md)

Snapshot: a46fcd5484507b1a3846c466e6ab3e733f3e465a. Primary documentation was inspected for the acquired collections; descriptions are summaries, applications are proposed uses. No upstream code was executed. Collection tags include capabilities and broad project associations only. This is a public repository; keep confidential project context elsewhere.

## [Agent engineering](AGENT-ENGINEERING.md)

Twenty-two register entries on agent harnesses, skill and plugin formats, MCP servers and bridges, orchestration SDKs, a model gateway and API examples: 19 pinned snapshots (three limited to their licensed parts), one existing copy and two external references, each with a compiled library. The files are held in two satellite repositories, acp-agent-engineering (public) and acp-openai-cookbook (private); records and routes stay here. [Machine-readable records](index/collections/agent-engineering.json) · [Satellite skill records](index/members/acp-agent-engineering.json) · [Federation guide](FEDERATION.md) · [Provenance](../extracted/AGENT-ENGINEERING.PROVENANCE.tsv)

## [Phonesthetic intelligence](PHONESTHETIC.md)

Nine pinned source trees and five external references for naming, phonetics and sound symbolism. [Machine-readable records](index/collections/phonesthetic.json)

## Anthropic Skill Creator

**Tags:** skill-authoring, human-review, evaluations, trigger-optimization, Skill House

**What it provides:** Build and improve skills through real tasks, baseline comparison, user review and trigger tuning.

**Why it matters:** Turn an accepted writing or production workflow into test prompts and a small review set; reuse the review interface to compare versions.

**First action:** Read the SKILL.md; choose a small representative task and use the lightest useful evaluation.

**Availability / rights:** Archive; LICENSE.txt retained.

[Primary source](../extracted/Anthropic%20Skill%20Creator--e49fbc02df75/contents/Anthropic%20Skill%20Creator/SKILL.md) · [Browse collection](../extracted/Anthropic%20Skill%20Creator--e49fbc02df75/contents/Anthropic%20Skill%20Creator)

## OpenAI Skill Creator

**Tags:** skill-authoring, autonomy-calibration, progressive-disclosure, Skill House

**What it provides:** Design modular, concise skills with the correct degrees of freedom and resources loaded only when needed.

**Why it matters:** Audit verbose instructions for token cost; separate deterministic operations from judgment and use generated interface metadata for cross-platform delivery.

**First action:** Compare its anatomy and resource decisions to an existing skill.

**Availability / rights:** Archive; LICENSE.txt retained.

[Primary source](../extracted/OpenAI%20Skill%20Creator--09762c38e93c/contents/skill-creator/SKILL.md) · [Browse collection](../extracted/OpenAI%20Skill%20Creator--09762c38e93c/contents/skill-creator)

## Skill Seekers

**Tags:** knowledge-ingestion, source-normalization, cross-platform, research, Skill House

**What it provides:** Upstream describes ingestion of 18 source types and packaging for 22 targets; includes project scanning, MCP and retrieval integrations.

**Why it matters:** Convert scattered manuals, book notes, documentation or approved source repositories into reusable reference packs; produce a structured knowledge layer for writing, research and development.

**First action:** Pilot one authorized source with a small package; inspect fidelity and output before scaling.

**Availability / rights:** Archive; MIT according to README; dependencies and input rights still apply.

[Primary source](../extracted/Skill_Seekers--e21ed126025f/contents/Skill_Seekers/README.md) · [Browse collection](../extracted/Skill_Seekers--e21ed126025f/contents/Skill_Seekers)

## Yao Meta Skill / Skill OS 2.0

**Tags:** skill-ir, cross-platform, release-governance, review-ui, Skill House

**What it provides:** Platform-neutral skill representation, target compilers, eval evidence, Review Studio, release gates and adoption-drift proposals.

**Why it matters:** Model an instruction system once and compile platform-specific surfaces; adapt its evidence dashboard and release ledger to document and plugin upgrades.

**First action:** Inspect skill-ir/, reports/, schemas/ and examples/; adopt only gates proportionate to risk.

**Availability / rights:** Archive; MIT; upstream identifies beta/external-test evidence limitations.

[Primary source](../extracted/meta-skill-y--83bb653d4bcf/contents/meta-skill-y/README.md) · [Browse collection](../extracted/meta-skill-y--83bb653d4bcf/contents/meta-skill-y)

## Skill Creator Pro

**Tags:** lint, versioning, changelog, skill-testing, Skill House

**What it provides:** Baseline-driven creation, lint, semantic versions, changelogs, trigger tuning and router/workflow shapes.

**Why it matters:** Use lightweight versus full tracks to reduce testing burden; standardize release notes and router design for a family of tools.

**First action:** Inspect scripts/ and references/; test lint/version utilities in a disposable copy.

**Availability / rights:** Archive; MIT declared; no tests run here.

[Primary source](../extracted/skill-creator-pro--1e8a0f3b9915/contents/skill-creator-pro/SKILL.md) · [Browse collection](../extracted/skill-creator-pro--1e8a0f3b9915/contents/skill-creator-pro)

## Superpowers

**Tags:** planning, debugging, skill-writing, verification, development, Skill House

**What it provides:** Composable development methodology covering discovery, plan, implementation, review and verification; writing-skills treats instructions as behavior to test.

**Why it matters:** Transfer its plan and review patterns into project handoffs and its writing-skills methodology into skill design; use systematic debugging to reduce repeated guesswork.

**First action:** Start with skills/writing-skills, brainstorming and writing-plans; adapt rigid steps to the task.

**Availability / rights:** Archive; LICENSE retained.

[Primary source](../extracted/superpowers--13500a9df3ae/contents/superpowers/README.md) · [Browse collection](../extracted/superpowers--13500a9df3ae/contents/superpowers)

## Foleykit

**Tags:** procedural-audio, reproducibility, sound-metadata, interface-feedback, Where Stars Hatch

**What it provides:** 335 parameterized sound recipes in UI, nature, mechanical and trailer packs; onset, peak, end, loudness and seeds.

**Why it matters:** Build a reproducible sound asset pipeline: parameter recipes, perceptual tags, variation sets, UI cues, timed audiovisual events, and measurable audition records.

**First action:** Read src/foleykit/catalog.py, core.py and packs/; prototype a small original UI/ambient set in isolation.

**Availability / rights:** Source MIT and rendered sounds CC0 per LICENSE-SOUNDS.md; no WAV bank bundled.

[Primary source](../extracted/foleykit/README.md) · [Browse collection](../extracted/foleykit)

## BirdScape

**Tags:** ecological-worldbuilding, geo-data, bioacoustics, ambience, Where Stars Hatch

**What it provides:** Streamlit location interface plus eBird observations and NatureLM-audio-based soundscape design as described by upstream.

**Why it matters:** Build geographically and seasonally plausible soundscape briefs or ecological references for fictional regions; use species/location relationships as design constraints.

**First action:** Inspect app.py and ebird_hotspots.py under birdscape/; verify model access, actual generation support, API terms and audio rights before use.

**Availability / rights:** MIT source; provenance notes no external datasets or dependencies downloaded.

[Primary source](../extracted/sound-conservatory/BirdScape/README.md) · [Browse collection](../extracted/sound-conservatory/BirdScape)

## Universal Reverse Engineering

**Tags:** evidence, hypotheses, behavior-discovery, reverse-engineering

**What it provides:** Separates observed, inferred, verified and unknown; quick and full investigation modes with evidence logs.

**Why it matters:** Recover behavior from authorized examples or existing tools before writing a new specification; use a hypothesis ledger to prevent assumptions becoming requirements.

**First action:** Read reverse-engineering/SKILL.md; apply to an owned, harmless black box.

**Availability / rights:** MIT snapshot; see acquisition ledger.

[Primary source](../reverse-engineering/upstream/emiluzelac/universal-reverse-engineering/README.md) · [Browse collection](../reverse-engineering/upstream/emiluzelac/universal-reverse-engineering)

## Gary Blankenship / Skill Learning

**Tags:** adaptive-learning, novelty-filtering, skill-evolution, Skill House

**What it provides:** Command/agent/skill separation, source extraction, existing-skill matching, novelty and leverage filters, approval-based updates.

**Why it matters:** Maintain a curated knowledge-upgrade queue instead of appending all research to every instruction set; propose small evidence-linked patches.

**First action:** Study examples/learn/skills/skill-learning/SKILL.md and the approval loop.

**Availability / rights:** MIT snapshot; see acquisition ledger.

[Primary source](../reverse-engineering/upstream/garyblankenship/SKILL.md/README.md) · [Browse collection](../reverse-engineering/upstream/garyblankenship/SKILL.md)

## Magnus919 Agent Skills

**Tags:** editorial, governance, research, architecture, design, productivity, Skill House

**What it provides:** Broad reusable library of 203 SKILL.md files including nested skills; upstream README offers workflows and descriptions.

**Why it matters:** Find specialist capabilities across publishing, design, knowledge modeling, cost governance and delivery, then select only what a specific task needs.

**First action:** Open the skill directory and opportunity playbook; inspect target SKILL.md and references individually.

**Availability / rights:** MIT root license; review per-component terms.

[Primary source](../reverse-engineering/upstream/magnus919/agent-skills/README.md) · [Browse collection](../reverse-engineering/upstream/magnus919/agent-skills)

## Sinedied Agent Skills

**Tags:** reverse-spec, documentation, titles, agent-friendly-ui, Skill House

**What it provides:** Eight skills including reverse-spec, impactful-titles, README design and agent-friendly terminal UX.

**Why it matters:** Recover a functional specification from existing code; improve project documentation, article titling and developer-facing usability.

**First action:** Read .agents/skills/reverse-spec/SKILL.md or impactful-titles for writing tasks.

**Availability / rights:** MIT snapshot; see acquisition ledger.

[Primary source](../reverse-engineering/upstream/sinedied/agent-skills/README.md) · [Browse collection](../reverse-engineering/upstream/sinedied/agent-skills)

## Tenten Skills

**Tags:** voice-to-spec, content-to-skill, editorial-analysis, orchestration, Skill House

**What it provides:** 20 skill files spanning engineering, content, marketing, business and video; source includes guides and some helper tooling.

**Why it matters:** Capture dictated ideas, convert notes into bounded skills, extract measurable editorial style traits from authorized writing, and explore cost-aware delegation.

**First action:** Start with voice-ramble-spec-agent, content-to-skill and token-saving-prompt-enhancer; adapt language and platform assumptions.

**Availability / rights:** MIT snapshot; check component dependencies and content rights.

[Primary source](../reverse-engineering/upstream/tentenco/skills/README.md) · [Browse collection](../reverse-engineering/upstream/tentenco/skills)

## Reverse Requirements Engineering

**Tags:** requirements-recovery, traceability, acceptance-criteria, architecture

**What it provides:** Four phases and 16 artifacts connecting code evidence to domain maps, business rules, workflows and acceptance criteria.

**Why it matters:** Recover missing documentation for an existing tool or validate whether a build matches its original intent; use only necessary artifacts for small changes.

**First action:** Read reverse-requirements-engineering/SKILL.md; pilot a single feature.

**Availability / rights:** MIT snapshot; upstream compatibility claims not independently tested.

[Primary source](../reverse-engineering/upstream/karthicktvmurugan/reverse-requirements-engineering/README.md) · [Browse collection](../reverse-engineering/upstream/karthicktvmurugan/reverse-requirements-engineering)

## wpank/ai

**Tags:** pattern-extraction, reverse-engineering, reference-only

**What it provides:** Index-only candidate for pattern extraction; no repository-wide license established in acquisition.

**Why it matters:** Review permitted upstream documentation to identify ideas for independently designed tools.

**First action:** Follow the upstream link in the existing reverse-engineering index; do not copy without rights.

**Availability / rights:** INDEX ONLY; no snapshot.

[Primary source](../reverse-engineering/README.md) · [Browse collection](../reverse-engineering)

## Specialized reverse-engineering index

**Tags:** design-extraction, behavioral-specs, architecture, reference-only

**What it provides:** Six external references: suite routing, replica evaluation, design-system extraction, behavioral specs, codebase discovery and compiled-software analysis.

**Why it matters:** Identify an appropriate evidence method for authorized design references or owned implementations; independently design improvements.

**First action:** Use the existing index; check availability, license and scope before acquisition.

**Availability / rights:** INDEX ONLY; no new acquisition or verification.

[Primary source](../reverse-engineering/README.md) · [Browse collection](../reverse-engineering)
