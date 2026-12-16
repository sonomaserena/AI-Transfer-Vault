# Rights remediation assessment

Prepared 2026-12-16 for the Phase 2 federation branch. This is a curator's assessment of what the files say about themselves. It is not legal advice. Nothing described here has been carried out: no visibility change, deletion, history rewrite or snapshot change. Each option needs the owner's separate authorization.

## Where things stand

No file in the 19 snapshots forbids redistribution. Everything copied carries its upstream license and notices unchanged, and the conditions that come with them (attribution, share-alike for CC BY-SA, source availability for GPL and LGPL) are met by keeping those files intact. Four concerns remain open. None of them has been resolved, and none should be read as a permission someone has verified.

## 1. Cookbook third-party datasets

The OpenAI Cookbook is MIT-licensed by OpenAI. A license can only come from the owner, though, and about twenty example datasets in `examples/data/` originate elsewhere: Wikipedia text, Kaggle wine and food reviews, Amazon product samples, AG News, IMDB, RecipeNLG, SciFact, SNLI, DBpedia, the Chinook database, Lyft and Uber annual reports, an FIA regulation and an unattributed video clip. The Cookbook doesn't say under what terms it redistributes them. Some sources are permissive, Wikipedia (CC BY-SA) and SciFact for instance, but those findings come from general knowledge, not from checking each file. Others, including the Kaggle and Amazon samples, may carry terms that limit redistribution. All of them are listed with sizes and stated origins in the Cookbook satellite's RIGHTS.md.

**Status: unverified.** Moving the satellite to private storage reduced exposure, but it isn't a finding that redistribution is permitted.

**What would settle it:** a per-dataset check of each named origin's published terms, at no cost, recorded in the satellite's RIGHTS.md with the date and the source of each finding. Until then, treat these files as research references, not reusable data.

## 2. Bundled fonts and attribution gaps

Fonts sit in four snapshots, nearly all under the SIL Open Font License, which requires the license text to travel with the font. Three gaps were found:

- R16 (Anthropic skills), `skills/canvas-design/canvas-fonts/InstrumentSerif-Regular.ttf` and `InstrumentSerif-Italic.ttf`, have no license file beside them, unlike every other family in that folder. Instrument Serif is generally distributed under the OFL, but that is an inference, not something found in the snapshot.
- R10 (Hashi), `hashi/static/dist/assets/`, bundles five JetBrains Mono files without the OFL text. JetBrains Mono is OFL upstream.
- R22 (Cookbook), `OpenAISansVariable.woff2`, is OpenAI's brand typeface, distributed in OpenAI's MIT repository with no font-specific license.

**Status: attribution incomplete, as the upstream repositories ship them.**

**What would settle it without touching a snapshot:** add an attribution file in each satellite, outside `extracted/`, that names each font, its license and the upstream source of the license text. Snapshots stay byte-for-byte. For the OpenAI brand font, the honest options are to record the gap, as RIGHTS.md already does, or to ask OpenAI.

## 3. Curator-authored documentation and annotations

The catalog pages, registers, provenance ledgers, member indexes, reviewed descriptions, satellite READMEs and RIGHTS files were written for A Common Place. Neither the hub nor the satellites has a license file, so these are public but carry no stated reuse terms. In practice anyone may read them and no one has clear permission to reuse them. The compiled libraries repeat titles, excerpts and paths from their sources, so they inherit each source's license. Only the reviewed one-sentence descriptions in them are curator-authored.

**Status: unassigned.** This is the owner's decision.

**Options:** keep the status quo (all rights reserved by default); add a license for the curator's own text only, for example CC BY 4.0 for prose and CC0 for the machine-readable indexes, with a note that third-party material keeps its own terms; or state in the README that the indexes may be reused for discovery. Any of these can be added later without changing a record.

## 4. Public exposure through the acquisition branch

The acquisition branch, `claude/exciting-wozniak-tkedk7`, is still published in the public hub at `c68a2388`. It holds every snapshot, the complete Cookbook with its datasets among them, so the private satellite does not by itself take those files out of public view. Every file is also public in its upstream repository at the same commit, which limits how much this branch adds to the files' exposure. But it does mean A Common Place itself is redistributing the unverified datasets.

The Phase 2 integration branch was built from `main` and doesn't descend from the acquisition branch. It carries no snapshot file and no Cookbook data. Its only Cookbook content is a hub-side summary of the compiled library: titles, kinds, paths, excerpts of at most 280 characters, and links to OpenAI's public copy. All of that comes from OpenAI's MIT-licensed text. Merging it would add no third-party dataset to `main`.

**Status: exposed until Phase 3.**

**Options that lose nothing:**

1. Phase 3 as proposed. Bundle the branch, verify that the bundle restores all seven commits, store the bundle privately (for example as a release asset of the private Cookbook satellite), then delete the branch. Deleting a branch removes it from view, but GitHub may keep unreferenced objects reachable by commit hash until its own cleanup runs. GitHub Support can be asked to purge them if that matters.
2. Keep the branch until the dataset check in section 1 is done, then decide. That's the cheapest choice if the datasets turn out to be redistributable.
3. Leave it as it is, accepting that A Common Place redistributes what OpenAI already publishes.

## Not affected

The agent-engineering satellite is public. Its conditional licenses (CC BY-SA, GPL-3.0-or-later and LGPL parts, CC BY 4.0 documentation) permit public redistribution with the notices kept, and they are kept. R01 and R07 have no license and were never copied. The restricted LiteLLM enterprise subtree and the unlicensed parts of R13, R15 and R16 were left out at acquisition and appear nowhere in the network.

## Suggested order

Settle section 1 first, because it decides how much section 4 matters. Section 2 is a small documentation commit in each satellite. Section 3 can wait until the owner chooses. Section 4 is Phase 3.
