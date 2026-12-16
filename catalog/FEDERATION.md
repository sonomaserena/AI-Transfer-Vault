# The library network

**Operating notice — Cookbook paused:** The private OpenAI Cookbook satellite is frozen (`operational: false`) by owner decision. Preserve its records, pins and provenance, but exclude it from routine discovery, acquisition, refresh and retrieval. This applies to legacy topic, library and collection routes as well as member indexes. Explicit owner-directed Cookbook work and reactivation require separate authorization. A Place of Inquiry is an active research affiliate (owner decision, 2026-12-16). See [federation operating decision](federation/COOKBOOK-PAUSE.md).

[Start](START.md) · [Federation manifest](index/federation.json) · [Schema](index/federation.schema.json) · [Member indexes](index/members/) · [Agent engineering](AGENT-ENGINEERING.md)

Evidence: [acceptance tests](federation/ACCEPTANCE-TESTS.md) · [fingerprint reconciliation](federation/fingerprint-reconciliation.json) · [rights remediation assessment](federation/RIGHTS-REMEDIATION.md) · [handoff](federation/HANDOFF.md) · [editorial backlog](federation/EDITORIAL-BACKLOG.md)

A Common Place is the one place to start. Some holdings are too large to keep in a single repository, so their files live in satellite repositories, while every record that describes them stays here: the catalogs, registers, provenance ledgers, skill records and routes. Nobody has to know a satellite's name in advance. Search here, choose a resource, and the record tells you exactly where its file is.

## Members

| Member | Role | Holds | Visibility | Status | Pinned commit |
|---|---|---|---|---|---|
| a-common-place | Hub | Every index and record; the collections kept here, including Superpowers (R03) | Public | Active | the branch you are reading |
| [acp-agent-engineering](https://github.com/sonomaserena/acp-agent-engineering) | Satellite | Snapshots R02 and R04 to R21, 19 compiled libraries (R03's included), and 24 rights-scoped execution research snapshots (EX-01 to EX-25, except EX-21) with their libraries | Public | Active | `b947f5adb780d756762db1495e9102d02042b90b` |
| [acp-openai-cookbook](https://github.com/sonomaserena/acp-openai-cookbook) | Satellite | The complete OpenAI Cookbook snapshot (R22), datasets and media included, and its library | Private | Frozen | `a3231b64e111adb20a06c54fecdf30fbf7ec0b5a` |
| [A Place of Inquiry](https://github.com/sonomaserena/A-Place-of-Inquiry) | Research affiliate | 21 full repository copies (ACC-0001 to ACC-0021) on Dots, cross-agent bridges, persistent agents and coordination, plus Serena's inquiries | Public | Active | `9ada9da3ffd459ce23f70bd4f97b510e904f3ce9` |

Visibility was read from GitHub on 2026-12-16.

## Finding something

Search by what you need, exactly as before: the [Master Knowledge Library](../library/README.md), the [discovery desk](DISCOVERY.md), the [intent routes](index/intents.json), the [collection directory](COLLECTIONS.md). When a result belongs to a satellite, the record says so. A reviewed addition names it in `source.repository` and `source.member`. A skill record names it in `repository`. A collection record lists it in `held_in`.

For agent harnesses, skills, plugins and MCP tooling, the chain is short:

1. [Agent engineering](AGENT-ENGINEERING.md) for people, or the [member index](index/members/acp-agent-engineering.json) for machines. Each holding lists its snapshot, its compiled library and its upstream repository, all at pinned commits.
2. A federated topic file such as [agent-systems](index/members/topics/agent-systems.json) or [engineering](index/members/topics/engineering.json) for skills by subject. These are small and list canonical skills only.
3. One skills shard, such as [skills-R16.json](index/members/acp-agent-engineering/skills-R16.json), for full descriptions and exact URLs.

For Dots, cross-agent bridges and messaging, persistent agents and multi-agent coordination, go to A Place of Inquiry's [member index](index/members/a-place-of-inquiry.json). Each holding there gives its copy and its catalog card at the pinned commit, plus the upstream repository.
4. The file itself, from the record's `url`.

For explicit owner-directed Cookbook research only, the preserved historical route works the same way through its [member index](index/members/acp-openai-cookbook.json). Because that satellite is private, a [summary of its compiled library](index/members/acp-openai-cookbook/library-R22.json) is kept here, with every record's title, kind, path and a public upstream link, so it can be searched without access.

## Reaching a file

Every satellite record carries a precise location: the member, the path, the pinned commit and a ready URL. The member's `url_patterns` in the manifest build any other form from a path.

| You are | Use | Notes |
|---|---|---|
| ChatGPT with the GitHub connector, or any client that only fetches | The record's `url`, or the member's `api` pattern | Read AGENTS.md, then the manifest, then one member index or topic file, then one shard. No clone, script or tree walk is needed. |
| Claude Code, Codex or another terminal agent | The same files, or a sparse clone of one folder | `git clone --filter=blob:none --sparse <repository>`, then `git sparse-checkout set <folder>` and `git checkout <pinned commit>`. |
| A script calling an API | `raw` for public members; `api` with a token for private ones | `https://raw.githubusercontent.com/<owner>/<member>/<commit>/<path>` and `https://api.github.com/repos/<owner>/<member>/contents/<path>?ref=<commit>`. |
| A person on GitHub | The links on the collection and skill pages | Each opens the satellite at the pinned commit. Cookbook links are followed by a public copy. |

Pinned commits make every link stable: a later change in a satellite can't silently change what a record points to. Re-pinning is a recorded maintenance step.

## Private members and what a failure means

The Cookbook satellite is private. Readers the owner has given access to can read it through any route above, using their own GitHub permissions. Everyone else gets a 404, because GitHub doesn't reveal that a private repository exists. That 404 is not evidence that the file is missing.

Report every retrieval with one of the outcomes the manifest defines under `access.outcomes`:

| Outcome | Meaning | What to do |
|---|---|---|
| ok | Retrieved at the pinned commit. | Cite it as `<member>:<path>@<commit>` or by its qualified ID. |
| permission-required | A private member refused this reader. | Use the record's `upstream_url`, the same file in OpenAI's public repository at the same commit, or ask the owner for access. |
| missing | The path is absent at the pinned commit in a repository you can read. Confirm by listing the parent folder. | Report it; check the hub record for a typo or a later re-pin. |
| broken-reference | The record names a member, path or commit that the manifest doesn't define. | Report it as an index fault. |
| retrieval-failure | Rate limits, timeouts, server errors or size limits stopped the read. | Retry, or switch to another route in the table above. |
| not-checked | No attempt was made. | Say so rather than guessing. |

A public member answering 404 is missing. A private member answering 404 to a reader without access is permission-required. Only a reader who can list the private repository can call a file in it missing.

## Identity

The network uses one convention, `acp-fid@1`, written `<member>:<local-id>`. It changes no existing ID.

- **ACP-### editorial IDs** are minted only by the hub, so they're unique everywhere and need no prefix.
- **Repository Compiler `res-` IDs** are derived from a path inside one repository. Inside its own repository an ID needs no prefix. Anywhere else, write it qualified: `acp-agent-engineering:res-6124dece722f7f7424b9`. Root files such as AGENTS.md exist in every member with the same `res-` ID, so they must always be qualified.
- **Legacy skill IDs** (`skill:<collection>:<path>`) keep their form. Satellite skill records add the member in front: `acp-agent-engineering:skill:agent-engineering:extracted/...`.
- **Register entries** are written `agent-engineering:R02`.
- **Records inside a compiled library** are scoped by that library's folder: `<member>:<library path>#res-…`.

Satellites keep the paths their files had in the hub, so every path-derived ID and every fingerprint carried over unchanged, with one documented exception. For files a satellite owns, the satellite's own compiler records are authoritative. When the Cookbook and agent-engineering files moved, 333 package and guide records changed fingerprint. The compiler's A Common Place profile groups a package's code with it, while the generic rules a satellite compiles under list code entrypoints separately. None of those records had been reviewed, so no reviewed knowledge was lost. The record-by-record account is in [fingerprint-reconciliation.json](federation/fingerprint-reconciliation.json).

Members may not own overlapping paths. The manifest records each satellite's `owned_paths`, and the federation check enforces it.

## Why satellite skills aren't in the registry

The compiler's A Common Place profile requires every skill path in [registry.json](registry.json), the topic shards and the collection shards to exist in this repository. Listing satellite files there would break the hub's own compile. So the legacy catalog stays hub-only. The agent-engineering collection is registered with an empty skill list, and its 1,396 skill records live in the member indexes, which the profile doesn't read. Intent routes INT-11 and INT-12 carry their satellite starting points in `federated_starting_points`.

## Research affiliates

An affiliate is a related library that keeps its own repository and its own catalog, rather than a satellite holding files for the hub. A Place of Inquiry is Serena's research library and an active affiliate since 2026-12-16. Discovery runs in both directions: its holdings can be found from here through its member index, and its [descriptor](https://github.com/sonomaserena/A-Place-of-Inquiry/blob/9ada9da3ffd459ce23f70bd4f97b510e904f3ce9/affiliate.json) points back to this hub. Citations across repositories use the same `<member>:<local-id>` form, such as `a-place-of-inquiry:ACC-0016`.

The affiliate's own card catalog is authoritative; the member index here is a routing copy pinned to one commit. When A Place of Inquiry changes, re-pin it as you would a satellite: rebuild the member index from its `card-catalog/holdings.json` at the new commit, update `pinned_commit` and `url_patterns`, and rerun the checks. The hub doesn't acquire into it or change it. The schema still forbids an affiliate from claiming paths, and `check_federation.py` verifies the pin, the index and, with clones, every holding at the pinned commit. The [activation record](federation/A-PLACE-OF-INQUIRY-ACTIVATION.md) lists what was checked.

## Adding holdings

Every new acquisition is placed by looking at all of these together: storage size, subject and discipline, relevance and usefulness, licensing and redistribution, existing collection boundaries, and relationships to other holdings. The manifest's `intake.assessment_triggers` (25 MB packed, 1,000 files, a 50 MB file, a new discipline, rights that differ from a member's) prompt that review. They are not rules. The possible placements are the hub, an existing satellite, a new satellite (which needs the owner's approval to create), an external reference pinned by commit, or object storage (which needs the owner's cost approval). Record the decision with the acquisition.

## Maintenance

- Run `python3 catalog/check_federation.py` after any change to the manifest, a member index or a pinned commit. Without sibling clones it checks the hub's own records and marks satellite checks not-checked. With clones (`--members ../`) it also checks every path and fingerprint at the pinned commits.
- `python3 catalog/check_index.py --members ../` adds the same satellite checks to the hub index check.
- To re-pin a satellite: commit in the satellite, rebuild the member index, update `pinned_commit` and `url_patterns` in the manifest, rerun both checks and record why.
- A visibility change goes in the manifest with the date and method it was verified. A private satellite needs a `public_equivalent` or a stated reason there is none.
- Nothing here creates repositories, changes visibility or moves files on its own. Each of those needs the owner's authorization.
