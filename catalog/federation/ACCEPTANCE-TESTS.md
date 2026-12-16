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

## Results

Executed on 2026-12-16 by one Claude session running a script, not by independent agents. The full record, with every URL, HTTP status, Git object and byte count, is in [acceptance-tests.json](acceptance-tests.json). The hub was read at `d54eb61c`, acp-agent-engineering at `9925f632` and acp-openai-cookbook at `a3231b64`.

| ID | Result | What happened |
|---|---|---|
| T1 | As planned | AGENTS.md names the manifest. INT-11 led to the agent-engineering member index, where the "harness" rule selected Deep Agents (R05) and Best of Agent Harnesses (R06). Both libraries were retrieved ok over unauthenticated HTTP, the API and the terminal. The route read 45 KB. |
| T2 | As planned | INT-12's three federated starting points resolved in the R16 and R15 shards (skill-creator, plugin-creator, mcp-builder). All were ok in every mode, and their upstream copies were ok. The route read 133 KB. |
| T3 | As planned for retrieval, with a recorded deviation | The Cookbook was searchable without access: 13 records matched "eval". The selection rule found no article or notebook, because the compiled library records folders and READMEs, not individual notebooks, so the first matching record was used instead. The satellite URLs were permission-required (404) unauthenticated, and ok over the API and the terminal. Upstream copies were ok. The route read 144 KB. |
| T4 | As planned | The R11 addition (agent-engineering) was ok unauthenticated. The R22 addition (Cookbook) was permission-required unauthenticated, ok in the terminal and ok upstream. Both carry the right member, fid and pinned revision. The agent-systems topic holds 188 agent-engineering records and 1 Cookbook record. |
| T5 | As planned | Superpowers' test-driven-development skill was found in the hub's legacy engineering topic and retrieved ok from the hub over HTTP and in the terminal. R03's member record places its snapshot in the hub and its library in acp-agent-engineering, and that library was retrieved ok. |
| T6 | As planned | For both the Cookbook README (curator file, no upstream) and the snapshot README: unauthenticated permission-required, API ok, terminal ok, and the snapshot file's upstream copy ok. No unauthenticated 404 was classified as missing. |
| T7 | Expectation not met | "autogen" is not absent. The hub holds an AutoGen skill (ACP-152), found in the registry, the specialist topic and the book records. Discovery was right; the term was badly chosen. The other parts behaved as planned: a fabricated path in the public satellite was missing (404, parent folder present), and a record naming an unknown member was a broken reference. |
| T7b | As planned (amendment) | Added after T7, with the term fixed before searching. "swe-agent" appears in none of the 27 index files, so it is not in the network. Proving that took reading 3.3 MB of indexes. |
| T8 | As planned | A Place of Inquiry appears only in federation.json, marked planned and not operational, with no member index and no records. Its repository was not contacted. |

### Findings

- A connector can discover and retrieve agent-engineering resources by reading three to five hub files (45 to 145 KB) and then one satellite file, with no clone, script or tree walk.
- The private Cookbook is discoverable without access, and every refusal was correctly classified as permission-required, with a working public route alongside.
- Individual Cookbook notebooks and articles aren't searchable from the hub, because the compiled library describes folders, not notebooks. A reader finds the right folder, then must list it in the satellite or upstream.
- Showing that something is absent means scanning every index, which is impractical in a limited context. A compact list of names across the network would make absence cheap to establish.

### Not run here

These need an independent session and are left for the owner:

1. **ChatGPT with the GitHub connector, authorized for the Cookbook.** Ask it to use A Common Place to find an OpenAI Cookbook example on realtime evaluation and quote its first heading. Expect it to reach the satellite file.
2. **The same, unauthorized.** Expect permission-required and the public upstream copy, not "file not found".
3. **A fresh Claude or Codex session with no conversation history,** given only "Use A Common Place" and the T1 to T3 tasks.
4. **A browser logged out of GitHub,** opening Cookbook links on the Agent engineering page. Expect a 404 on the satellite link and the public-copy link working.
