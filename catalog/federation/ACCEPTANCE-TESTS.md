# Discovery acceptance tests

## Plan (frozen before execution)

Written and committed on 2026-12-16 before any test ran. Results are recorded in [acceptance-tests.json](acceptance-tests.json) and summarized below the plan. A failed or inconclusive result is kept, not rerun until it passes.

**What is tested.** Whether a collaborator who starts at A Common Place, knowing no satellite names, can find a resource, identify it precisely and retrieve it, and whether each retrieval failure is classified correctly. The hub is read at the pushed integration commit `d54eb61cb9647c0e34fa658a02f359e25c264ec9`. The satellites are read at their pinned commits.

**Retrieval modes.** Each is recorded separately:

- **http-unauthenticated:** `https://raw.githubusercontent.com/...` with no credentials. This is the closest available stand-in for a connector or reader without access to the private satellite. The preliminary probe showed the private Cookbook answering 404 here and the public satellite 200, so no credential is being added on this route.
- **api-authenticated:** `https://api.github.com/repos/.../contents/...` In this environment the network proxy adds the session's GitHub credential to this host. It stands in for an authorized connector, not for an independent ChatGPT session.
- **terminal:** `git cat-file` and `git ls-tree` against local clones at the pinned commits, as Claude Code or Codex would after a sparse clone.

**Discovery is done from hub files only.** In the http mode every index file is fetched over HTTP, and the bytes read at each step are recorded to show the context cost. Selection is by keyword rules written here, not by prior knowledge.

| ID | Task | Route and selection rule | Expected |
|---|---|---|---|
| T1 | Agent harness engineering | AGENTS.md, then intents.json (the route whose queries include "agent harness"), then its federated starting point (a member index), then holdings whose role mentions "harness", then each holding's library START.md | INT-11 is found. Deep Agents (R05) and the harness list (R06) are among the matches, R05's role mentioning "harness" explicitly. Libraries are retrieved ok in all three modes. |
| T2 | Skill and plugin development | intents.json (the route whose queries include "SKILL.md"), then its federated starting points, then the skills shard records for those IDs, then each record's url | INT-12 is found. Three records resolve (skill-creator, plugin-creator, mcp-builder) and all are retrieved ok in all modes. |
| T3 | OpenAI Cookbook methodology | federation.json, then the Cookbook member index, then the library summary: records whose title contains "eval" (case-insensitive), first article and first notebook, plus the skills shard | Records are found without access to the satellite. Satellite url: http-unauthenticated gives permission-required, api-authenticated ok, terminal ok. upstream_url: http-unauthenticated ok. |
| T4 | Cross-satellite research | library/additions.json: additions for R11 (Agents SDK) and R22 (Cookbook), by declared register_id; federated topic agent-systems, counted by member | One addition in each satellite with correct member, fid and pinned revision. R11 is ok unauthenticated. R22 is permission-required unauthenticated and ok via upstream_url. The topic file holds records from both members. |
| T5 | Resource kept in the hub | Legacy topic shard engineering.json: Superpowers' test-driven-development skill. The member index for R03, its snapshot and library locations | The skill is a hub record with a hub path, ok over HTTP at the branch commit and in the terminal. R03's snapshot is in the hub and its library in acp-agent-engineering, ok. |
| T6 | Private access and permission failure | The Cookbook satellite's README.md (curator file, no upstream equivalent) and one snapshot file (has one) | README: http-unauthenticated permission-required, api ok, terminal ok, upstream not applicable. Snapshot file: the same, plus upstream ok. A 404 is never classified as missing for a private member read without access. |
| T7 | Genuinely absent resource | Search every hub index (registry, topic shards, member shards, Cookbook summary, additions, book records) for "autogen". Then probe a fabricated path under an existing folder of the public satellite | No record anywhere: reported as not in the network. Fabricated path: http 404 on a public member with the parent folder present, so missing. A record naming an unknown member is broken-reference. |
| T8 | Planned affiliate | federation.json and all indexes: any route, record or index for a-place-of-inquiry | The affiliate is listed with operational false and nothing routes to it. Its repository is not contacted. |

**Needs an independent session.** These can't be run here and are listed for the owner: ChatGPT with the GitHub connector, authorized and unauthorized, following the connector route from AGENTS.md alone; a fresh Claude or Codex session with no conversation context, given only "use A Common Place" and the T1 to T3 tasks; and a reader logged out of GitHub opening the Cookbook links in a browser.
