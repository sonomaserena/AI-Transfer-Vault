# A Place of Inquiry: activation record

Decision: 2026-12-16 (Pacific). The owner asked for A Place of Inquiry to be marked active. Until then the manifest listed it as a planned, private, non-operational placeholder that nothing routed to.

## What A Place of Inquiry is now

Serena's research library, kept in its own repository. Its stacks hold full copies of the 21 repositories on her list for it: Dots, cross-agent bridges and messaging, persistent agents and memory, and multi-agent coordination. Each holding has an accession number (`ACC-0001` to `ACC-0021`) and a catalog card. Its inquiries hold her research programs, beginning with Adaptive AI Operating Ecosystems. The repository was rebuilt to this shape on 2026-12-16, and the research-repository specification it was first scaffolded from was retired.

## Activation requirements, as the manifest listed them

| Requirement | How it was met |
|---|---|
| Owner approval | The owner asked for the activation on 2026-12-16. |
| Descriptor at the affiliate's root | `affiliate.json`, present at the pinned commit `9ada9da3ffd459ce23f70bd4f97b510e904f3ce9`. |
| Hub member index | [`catalog/index/members/a-place-of-inquiry.json`](../index/members/a-place-of-inquiry.json), built from the affiliate's own `card-catalog/holdings.json` at the pinned commit. It lists 21 holdings, each with its copy, its card and its upstream commit. |
| Owned paths that don't overlap | An affiliate claims no paths in the hub, and the schema forbids it. None of the 21 upstream repositories appears in any hub record, so its holdings don't duplicate the hub's or the satellites'. |
| Rights and visibility review | Visibility read through the GitHub REST API on 2026-12-16: public. Licenses were read by a person for each holding and are stated on its card. Two holdings, `ACC-0010` frederik-uni/dots-voice and `ACC-0013` mgoelz/ChatGPT-reversed, have no license and are held for study at the owner's direction. `ACC-0018` quivent/Dots has no license for the project itself, though its bundled Qwen Code is Apache-2.0. |
| Intake record | This page. |

## What changed in the hub

- The manifest entry is now `status: active`, `operational: true`, public, pinned, with a descriptor, member index, URL patterns, subjects, keywords and constraints.
- `check_federation.py` still enforces the planned-affiliate rules for any affiliate that isn't operational. For an active affiliate it now checks the pin, the URL patterns, the member index's pin and visibility, qualified and unique holding IDs, and that every location points at the affiliate at the pinned commit. With clones (`--members ..`) it also checks that the descriptor and every holding location exist at that commit. On 2026-12-16 it reported 218 verified, 0 failed and 2 not-checked, the two being the Cookbook clone and the agent-engineering compile. A deliberately broken copy of the index, with a mistyped path and an unqualified ID, failed both relevant checks.
- The live guides now describe A Place of Inquiry as active: README.md, AGENTS.md, CLAUDE.md, catalog/START.md, catalog/FEDERATION.md, library/README.md and the intake procedure. Dated records of earlier decisions and test runs are unchanged. Two of them, the handoff and the Cookbook pause, gained a pointer to this page.

## Not done

- **Library views weren't regenerated.** The refresh needs compiles of both satellites, one of them the private Cookbook. The editorial summaries in `library/updates.json` for README.md, AGENTS.md, CLAUDE.md and catalog/START.md still describe A Place of Inquiry as inactive. Their fingerprints no longer match, so the next full refresh will queue them in `library/views/changes.json` for review, which is the intended path. They weren't rewritten here, because they belong to another reviewer.
- **Acceptance test T8 isn't rerun.** It tested the planned state and passed. Its record stays as evidence of that state.
- **No intent routes** in `catalog/index/intents.json` point at the affiliate yet. Discovery reaches it through the manifest, the federation guide and the member index.
