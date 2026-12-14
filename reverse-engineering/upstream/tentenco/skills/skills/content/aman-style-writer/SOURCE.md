# Source

- **Subject:** the editorial library of Aman Resorts — https://www.aman.com/stories
- **Fetched:** 2026-08-13, by direct HTTP crawl honouring the `Crawl-delay: 1`
  declared in https://www.aman.com/robots.txt. `/stories` is not disallowed.
- **Scope of the crawl:** all 74 English article URLs listed in
  https://www.aman.com/sitemap.xml, plus 68 hub pages (homepage, section indexes,
  every resort/hotel landing page, destination pages) used only to compute
  internal-link weighting.
- **Distilled by:** Claude Code (Fable 5), from the working project
  `Distiller-Agent/08-13-Aman-Writer`. Four parallel analysis passes — structure,
  voice, lexicon, headlines — over the ranked corpus, followed by statistical
  calibration and validation.
- **Not distilled from:** any Aman brand guideline, internal document, agency deck
  or private material. Everything here was inferred from published pages.

## What was measured

72 of the 74 pages carry publishable copy. They were ranked by an
editorial-prominence proxy and the **top 50** formed the distillation corpus:
**47,784 words** — 26,388 of long-form editorial prose and 21,396 of card copy.
The remaining 22 were held back as a validation set.

Aman's actual traffic figures are private, so the ranking is a proxy built from
four computed signals: weighted internal inbound links from 68 hub pages (40%),
position on the `/stories` index (30%), content depth (20%) and localisation
breadth (10%). Sitemap `priority` and `lastmod` were tested and discarded —
priority is a uniform 0.5 across every article, and the dates cluster on two CMS
bulk-save timestamps rather than real editorial activity.

Spot-checked against organic search: the pieces ranked 1 and 5 hold the top
organic result for their topics, while the piece ranked 47 does not surface at
all. The proxy is directionally sound, but it measures **prominence, not
sessions**. Anyone with GA4 or Search Console access to a comparable site should
substitute real numbers.

## How the numbers were validated

Style targets are the **10th–90th percentile of per-article measurements**, not a
pooled average across the corpus. The first calibration pass pooled, and genuine
Aman articles failed the resulting checker; the bands were rebuilt per-article and
the checker re-run until it agreed with reality.

| Test | Result |
|---|---|
| 26 long-form corpus samples | 26/26 pass, zero failures |
| 27 card-copy corpus samples | 27/27 pass, zero failures |
| An original 871-word piece written to this skill | 0 fail, 2 warn |
| An original card set written to this skill | 0 fail, 3 warn |
| Generic luxury-travel copy (negative control) | 2 fail, 13 warn |

## Attribution and use of quoted material

The `references/` files quote passages from Aman's published articles — openings,
endings, standfirsts, card bodies and contributor bios — because a style
specification is not verifiable without the evidence it was drawn from. The
quotations exist for analysis and criticism, each is attributed to its source
article, and they are excerpts rather than whole works.

**The corpus itself is not redistributed here.** The 47,784-word body of Aman copy
stayed in the private working project. Nothing in this folder is intended to
substitute for reading the originals, and all quoted text remains the property of
Aman Group S.à r.l. and the named writers and photographers who produced it.
Contributor names appear as they were published, as factual attribution.

Aman is not affiliated with this skill and has not endorsed it.

## Using it on other brands

The skill is written to transfer. What generalises: the two-register split, the
measured rhythm targets, the rule that intensifiers attach to the world rather
than the brand, the person-switching rule at the point of commercial promise, the
harvested headline, and endings that refuse to sell. What does not: the proper
nouns, the house lexicon's place names, and the "Meditations" series framing.

Do not carry Aman's property names, factual claims, boilerplate or contributor
bios into work for another brand.
