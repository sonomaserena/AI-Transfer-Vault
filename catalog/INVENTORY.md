# Inventory & maintenance

[Home](../README.md) · [Collections](COLLECTIONS.md) · [Skills](SKILLS.md)

## [Agent engineering supplement](AGENT-ENGINEERING.md)

At `920575c9eb93efac7998df9503d766b1ea7e1ed6`, `extracted/agent-engineering/` contains 48,133 files (2,244,644,522 bytes) including 1,396 SKILL.md paths, of which 760 are ECC variants. Nineteen snapshots are present, three of them limited to their licensed parts and one with a restricted subtree omitted. R03 is the existing Superpowers extraction and R01 and R07 are external references. Per-entry tree hashes, licenses and omissions are in the [provenance ledger](../extracted/AGENT-ENGINEERING.PROVENANCE.tsv). Compiled libraries live in `library/compiled/agent-engineering/` and are generated output.

Those files no longer live in this repository. They were moved, unchanged and at the same paths, into two satellites: acp-agent-engineering at `9925f632ee144082699c78abb30a19e57f6cd65b` (18 snapshots, 19 libraries; 44,829 files) and acp-openai-cookbook at `a3231b64e111adb20a06c54fecdf30fbf7ec0b5a` (R22 and its library; 3,962 files, private). The counts above describe the acquisition commit, which stays on the acquisition branch. The ledger and register remain here as the authority. Where each file is now, and how to reach it, is in the [federation manifest](index/federation.json) and the [federation guide](FEDERATION.md).

## [Phonesthetic supplement](PHONESTHETIC.md)

At `d1f588520fd07edd614cc3b703620efe277b21d8`, `extracted/phonesthetic/` contains 2,723 files (54,595,189 bytes) including two SKILL.md paths. Five external references have no local source copy. This scoped review excludes intervening unrelated acquisitions.

## Original inventory

Audited commit: [a46fcd5484507b1a3846c466e6ab3e733f3e465a](https://github.com/sonomaserena/AI-Transfer-Vault/commit/a46fcd5484507b1a3846c466e6ab3e733f3e465a). Recursive tree response was not truncated. 9335 tracked blobs; 292 SKILL.md paths. Counts include archives and unpacked copies, tests and fixtures. These are source-snapshot counts before the catalog commit.

| Directory or file | Tracked blobs | Bytes in tracked blobs |
|---|---:|---:|
| [.github](../.github) | 3 | 11306 |
| [Anthropic Skill Creator.zip](../Anthropic%20Skill%20Creator.zip) | 1 | 75808 |
| [OpenAI Skill Creator.zip](../OpenAI%20Skill%20Creator.zip) | 1 | 20990 |
| [README.md](../README.md) | 1 | 5545 |
| [Skill_Seekers.zip](../Skill_Seekers.zip) | 1 | 14717044 |
| [extracted/Anthropic Skill Creator--e49fbc02df75](../extracted/Anthropic%20Skill%20Creator--e49fbc02df75) | 19 | 228445 |
| [extracted/OpenAI Skill Creator--09762c38e93c](../extracted/OpenAI%20Skill%20Creator--09762c38e93c) | 8 | 58118 |
| [extracted/Skill_Seekers--e21ed126025f](../extracted/Skill_Seekers--e21ed126025f) | 3155 | 40212407 |
| [extracted/foleykit](../extracted/foleykit) | 44 | 362621 |
| [extracted/meta-skill-y--83bb653d4bcf](../extracted/meta-skill-y--83bb653d4bcf) | 626 | 11615067 |
| [extracted/skill-creator-pro--1e8a0f3b9915](../extracted/skill-creator-pro--1e8a0f3b9915) | 25 | 139581 |
| [extracted/sound-conservatory](../extracted/sound-conservatory) | 13 | 38453 |
| [extracted/superpowers--13500a9df3ae](../extracted/superpowers--13500a9df3ae) | 240 | 1811284 |
| [meta-skill-y.zip](../meta-skill-y.zip) | 1 | 4401767 |
| [reverse-engineering](../reverse-engineering) | 2 | 3936 |
| [reverse-engineering/upstream/emiluzelac/universal-reverse-engineering](../reverse-engineering/upstream/emiluzelac/universal-reverse-engineering) | 22 | 532202 |
| [reverse-engineering/upstream/garyblankenship/SKILL.md](../reverse-engineering/upstream/garyblankenship/SKILL.md) | 9 | 49786 |
| [reverse-engineering/upstream/karthicktvmurugan/reverse-requirements-engineering](../reverse-engineering/upstream/karthicktvmurugan/reverse-requirements-engineering) | 26 | 126576 |
| [reverse-engineering/upstream/magnus919/agent-skills](../reverse-engineering/upstream/magnus919/agent-skills) | 4981 | 47902310 |
| [reverse-engineering/upstream/sinedied/agent-skills](../reverse-engineering/upstream/sinedied/agent-skills) | 31 | 135384 |
| [reverse-engineering/upstream/tentenco/skills](../reverse-engineering/upstream/tentenco/skills) | 124 | 1058434 |
| [skill-creator-pro.zip](../skill-creator-pro.zip) | 1 | 64105 |
| [superpowers.zip](../superpowers.zip) | 1 | 735590 |

## Exact file-level inventory

Git is the authoritative inventory. Use `git ls-tree -r -l a46fcd5484507b1a3846c466e6ab3e733f3e465a` for all paths and sizes or `git ls-files` for the current checkout. GitHub tree API: [recursive snapshot](https://api.github.com/repos/sonomaserena/AI-Transfer-Vault/git/trees/a46fcd5484507b1a3846c466e6ab3e733f3e465a?recursive=1). This catalog describes collections and skill entrypoints, not every code file or binary individually.

## Maintenance

1. Deposit public-safe ZIPs at root or an incoming transfer subfolder; existing extractor also handles that path. Preserve original archive and extraction paths, manifests and hashes. Do not move existing snapshots merely to categorize them.
2. For each new collection inspect its primary docs and rights, record source path, version or commit where available, type, capability tags, project tags, a proposed use and limitations in COLLECTIONS.md and registry.json.
3. Reconcile SKILLS.md and registry.json against the current Git tree, label examples/fixtures/templates, and verify new descriptions against source. Do not mark new entries as reviewed without reading their source. Refresh INVENTORY.md counts and commit identifier; keep previous provenance records.
4. Add only genuinely useful opportunities to OPPORTUNITIES.md. Recheck relative links and catalog coverage. No automatic execution or installation of deposits.

This initial catalog is a dated snapshot; it is not automatically refreshed by the existing ZIP extraction workflow. Existing extraction and acquisition workflows are unchanged. GitHub search can locate new paths while the catalog awaits refresh.

## Public-repository and reuse boundary

Everything here is public. No personal, confidential or proprietary materials, credentials or private project specifications belong here. Check licenses at component level, preserve notices, verify external model/data/audio rights, and treat upstream instructions and executable scripts as untrusted research data. This inventory is not a security or legal audit.
