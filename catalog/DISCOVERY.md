# Discovery desk

Start with the desired outcome rather than a product name. The [machine-readable intent index](index/intents.json) includes synonyms, resource IDs and relationship IDs. These are starting points, not an exhaustive classification.

| I want to… | Starting points | Explore |
|---|---|---|
| audit a repository or generate human and machine knowledge libraries | [Repository Compiler](../resources/repository-compiler/README.md) | Git snapshot enumeration, resource cataloging, structured registries, enrichment and incremental verification |
| compare how agent harnesses plan, delegate and verify | [Agent engineering](AGENT-ENGINEERING.md): Codex, Deep Agents, Agents SDK, ECC, Superpowers | sub-agents, context management, sandboxing, execution discipline |
| package a skill or plugin, or connect a tool through MCP | [Agent Skills spec](https://github.com/sonomaserena/acp-agent-engineering/blob/0f284d0ac10f4dbd7b5cb365ab8c96eb2416423b/extracted/agent-engineering/agentskills/agentskills/README.md); [MCP reference servers](https://github.com/sonomaserena/acp-agent-engineering/blob/0f284d0ac10f4dbd7b5cb365ab8c96eb2416423b/extracted/agent-engineering/modelcontextprotocol/servers/README.md); [Agent engineering](AGENT-ENGINEERING.md) | SKILL.md, plugin manifests, MCP registry, ChatGPT bridges |
| explore names and pronunciation | [Phonesthetic intelligence](PHONESTHETIC.md) | IPA, phonotactics, sound symbolism |
| turn messy thoughts into plans | [voice-ramble-spec-agent](../reverse-engineering/upstream/tentenco/skills/skills/engineering/voice-ramble-spec-agent/SKILL.md); [OpenAI Skill Creator](../extracted/OpenAI%20Skill%20Creator--09762c38e93c/contents/skill-creator/SKILL.md); [writing-plans](../extracted/superpowers--13500a9df3ae/contents/superpowers/skills/writing-plans/SKILL.md) | REL-001, REL-002 |
| learn from reading and existing work | [Skill Seekers](../extracted/Skill_Seekers--e21ed126025f/contents/Skill_Seekers/README.md); [research-and-vault](../reverse-engineering/upstream/magnus919/agent-skills/research-and-vault/SKILL.md); [Gary Blankenship / Skill Learning](../reverse-engineering/upstream/garyblankenship/SKILL.md/README.md); [content-to-skill](../reverse-engineering/upstream/tentenco/skills/skills/engineering/content-to-skill/SKILL.md) | REL-005, REL-006, REL-007, REL-021 |
| improve AI instructions and workflows | [OpenAI Skill Creator](../extracted/OpenAI%20Skill%20Creator--09762c38e93c/contents/skill-creator/SKILL.md); [Anthropic Skill Creator](../extracted/Anthropic%20Skill%20Creator--e49fbc02df75/contents/Anthropic%20Skill%20Creator/SKILL.md); [Yao Meta Skill / Skill OS 2.0](../extracted/meta-skill-y--83bb653d4bcf/contents/meta-skill-y/README.md); [Skill Creator Pro](../extracted/skill-creator-pro--1e8a0f3b9915/contents/skill-creator-pro/SKILL.md); [workflow-architect](../reverse-engineering/upstream/magnus919/agent-skills/workflow-architect/SKILL.md); [writing-skills](../extracted/superpowers--13500a9df3ae/contents/superpowers/skills/writing-skills/SKILL.md) | REL-003, REL-004, REL-008, REL-022 |
| connect concepts and build a knowledge system | [ontology-engineering](../reverse-engineering/upstream/magnus919/agent-skills/ontology-engineering/SKILL.md); [research-and-vault](../reverse-engineering/upstream/magnus919/agent-skills/research-and-vault/SKILL.md); [Skill Seekers](../extracted/Skill_Seekers--e21ed126025f/contents/Skill_Seekers/README.md) | REL-009, REL-010, REL-013, REL-018, REL-021 |
| write, edit and publish | [writers-helper](../reverse-engineering/upstream/magnus919/agent-skills/writers-helper/SKILL.md); [copy-editor](../reverse-engineering/upstream/magnus919/agent-skills/copy-editor/SKILL.md); [managing-editor](../reverse-engineering/upstream/magnus919/agent-skills/managing-editor/SKILL.md); [impactful-titles](../reverse-engineering/upstream/sinedied/agent-skills/.agents/skills/impactful-titles/SKILL.md) | REL-011, REL-012, REL-013, REL-020 |
| understand and reconstruct a system | [Universal Reverse Engineering](../reverse-engineering/upstream/emiluzelac/universal-reverse-engineering/README.md); [reverse-spec](../reverse-engineering/upstream/sinedied/agent-skills/.agents/skills/reverse-spec/SKILL.md); [Reverse Requirements Engineering](../reverse-engineering/upstream/karthicktvmurugan/reverse-requirements-engineering/README.md); [software-architecture-analysis](../reverse-engineering/upstream/magnus919/agent-skills/software-architecture-analysis/SKILL.md) | REL-014, REL-015, REL-016 |
| design an audiovisual or environmental experience | [Foleykit](../extracted/foleykit/README.md); [BirdScape](../extracted/sound-conservatory/BirdScape/README.md); [ontology-engineering](../reverse-engineering/upstream/magnus919/agent-skills/ontology-engineering/SKILL.md) | REL-017, REL-018 |
| reduce AI cost and coordination overhead | [token-saving-prompt-enhancer](../reverse-engineering/upstream/tentenco/skills/skills/engineering/token-saving-prompt-enhancer/SKILL.md); [workflow-architect](../reverse-engineering/upstream/magnus919/agent-skills/workflow-architect/SKILL.md); [OpenAI Skill Creator](../extracted/OpenAI%20Skill%20Creator--09762c38e93c/contents/skill-creator/SKILL.md) | REL-019, REL-008 |
| explore unexpected possibilities | [ontology-engineering](../reverse-engineering/upstream/magnus919/agent-skills/ontology-engineering/SKILL.md); [workflow-architect](../reverse-engineering/upstream/magnus919/agent-skills/workflow-architect/SKILL.md); [Skill Seekers](../extracted/Skill_Seekers--e21ed126025f/contents/Skill_Seekers/README.md) | REL-009, REL-013, REL-018, REL-019, REL-021 |

## Discovery modes

- **Find:** return a short ranked list of resources with exact source paths and evidence levels.
- **Connect:** find complements, overlaps, potential handoffs and cross-domain analogies; explain why each relationship matters.
- **Inspire:** propose three meaningfully different things that could be built from two or more resources, including one unexpected pairing. Separate existing capabilities from new invention.
- **Audit:** compare a requested capability with current catalog coverage, identify gaps, and avoid assuming a missing record means the resource does not exist.
- **Curate:** propose new records or changed relationships after reading actual sources; persist only authorized changes.

## Output contract

For each recommendation: resource name and exact path; relevant evidence; practical use; connection mechanism (where applicable); expected output; dependencies/rights; smallest useful pilot; uncertainty. Use private project details only in the private conversation, never in the public index.

### Example creative transfer

Foleykit's procedural sound metadata + Ontology Engineering's structured concept relationships → a proposed sound-event vocabulary and recipe registry. Inspect both sources, identify actual fields, define types and constraints, then test a handful of events. This is a new synthesis, not a feature provided by either upstream project.

### Example cross-disciplinary transfer

Writer's Helper + Ontology Engineering → a proposed fiction development system that connects draft-stage decisions with fictional entities and canon rules. Establish author-controlled boundaries and test one small setting before expanding.
