# 04 — Aman Headline Craft & Short-Form / Commercial Copy

Corpus: 50 files in `corpus/top50/` + 22 files in `corpus/holdout/` = **72 articles**.
Cross-checked against `corpus/raw/*.html` (74 files) for `<h1>`, `<title>` and `og:title`.

---

## 0. METHOD CORRECTION — the system is TRIPLE, not dual

The brief assumed a dual system (poetic H1 + SEO meta title). Verification against the raw
HTML shows **three distinct headline layers**, and shows that the `seo_title:` field in the
markdown corpus is scraped from **`og:title`**, not from `<title>`. This matters because
`og:title` is usually the *editorial* headline, so the corpus systematically under-reports
how aggressive the real SEO layer is.

Proof (raw HTML, verbatim):

| Page | `<h1>` (on-page) | `<title>` (real SEO) | `og:title` (= corpus `seo_title`) |
|---|---|---|---|
| `winter-in-the-mountains` | Alpine Awakening | Luxury Ski Holidays \| Winter Breaks \| Aman | The wonder of winter - Aman |
| `designed-for-privacy` | For generations to come | Luxury Villa Holidays in 2022 \| Secluded Villas \| Aman | Luxury Villa Holidays in 2021 \| Secluded Villas \| Aman |
| `jazzman-takes-flight` | A jazzman takes flight | A jazzman takes flight – Aman | New York City Travel Blog 2023 – Aman |
| `natures-patterns` | Nature's patterns | Spring Travel Destinations 2023 – Aman | Nature's patterns |
| `within-paradise-water-flows` | Within paradise, water flows | Learn More About Marrakesh with Aman - Stories - Amanjena | Within paradise, water flows |
| `urban-escapes` | *(none — first h2 "Urban Escapes")* | Luxury City Breaks & Destinations 2024 – Aman | Urban escapes |
| `european-secrets` | European secrets *(+3 more h1s)* | European secrets - Aman | European secrets - Aman |

**The three layers:**

1. **DISPLAY HEADLINE** (`<h1>`, or the lead `<h2>` on JS-rendered pages) — poetic, short,
   sentence case, zero keywords. This is the "Aman voice" layer.
2. **`<title>` — the true SEO layer** — keyword-stuffed, Title Case, year-stamped,
   pipe- or dash-separated, always ends "Aman". Written by a different discipline entirely.
3. **`og:title` — the social/share layer** — mirrors the display headline in **80%** of cases
   (56/70). It is the "compromise" layer: usually the poem, occasionally the keyword string.

Also note: **31 of 72 pages have no server-rendered `<h1>` at all** (JS-injected). On those
pages the true visual headline is the first `<h2>`. Two pages carry **multiple `<h1>`s** —
`european-secrets` uses four (one per destination section: "European secrets", "Hidden corners
of Venice", "The healing heights of the Dolomites", "Another world on the doorstep of Europe"),
and `pilgrimage-peaks` wraps a **pull quote** in an `<h1>`.

Everything below on "H1s" uses the **resolved display headline** (n = 70; two festive
landing pages have no headline at all).

---

## 1. H1 HEADLINE GRAMMAR

### 1.1 Aggregate metrics

| Metric | Value |
|---|---|
| Display headlines resolved | 70 |
| **Mean word count** | **3.84** |
| Median / mode | 4 / 4 (24 of 70) |
| Range | 2–10 words |
| Mean character count | 22.6 (median 20) |
| 2–5 words | **63 of 70 = 90%** |
| **Sentence case** | **37 (53%)** |
| Title Case | 28 (40%) |
| Mixed (sentence case + proper nouns) | 5 (7%) |
| Starts with an article | 22 (31%) — "The" ×11, "A" ×11 |
| No leading article | 48 (69%) |
| Contains any verb form (finite, gerund, participle, imperative) | **15 (21%)** |
| **Verbless** | **55 (79%)** |

**Capitalisation is genuinely inconsistent — and the inconsistency is systematic.**
Sentence case is the house style for *editorial/Meditation* pieces ("The spirit of summer",
"A jazzman takes flight", "Nature's patterns", "By the ocean"). Title Case appears on
*commercial / campaign / partnership* pages ("The Wonders of Aman", "Beneath One Moon",
"Alpine Awakening", "Two Worlds, One Journey", "Introducing Nura", "Jet Expeditions").
There is also drift over time and outright collisions — the same idea appears both ways:
`The spirit of adventure` (h1) vs `Spirit of adventure` (og), `Rising sun` (h1) vs
`Rising Sun` (og), `The Wonders of Aman` (h1) vs `The Wonders Of Aman` (`<title>`).
**Rule for a writer: default to sentence case; switch to Title Case only when the headline
is a named campaign or product.**

Articles: when an article is used it is almost always **indefinite "A"** for a
singular experience ("A new dawn", "A circular journey", "A place beyond time") and
**definite "The"** for the of-genitive abstraction ("The spirit of…", "The wisdom of water").

Verbs: 79% are verbless noun or prepositional phrases. Where a verb appears it is
overwhelmingly **non-finite** — gerund (6) or past participle (1) — not a finite clause.
Only **3 of 70** headlines contain a finite verb.

### 1.2 Syntactic patterns (all 70 classified)

---

**PATTERN 1 — `[The/A] + (adj) + abstract noun + of + X` — the of-genitive. 13 (19%)**

The single most Aman-ish construction. Note the "The spirit of ___" sub-family alone is 5.

- The spirit of adventure
- The spirit of Aman
- The spirit of summer
- The spirit of the setting
- The spirit of togetherness
- The storied elegance of Palazzo Papadopoli
- The wisdom of water
- The Wonders of Aman
- The Art of Omotenashi
- The Healing Powers of Water
- A tapestry of adventures
- A world of one's own
- Echoes of Ancient Greece

---

**PATTERN 2 — Bare prepositional phrase (no subject, no verb). 12 (17%)**

Locative or state prepositions dominate: at, by, beneath, beyond, under, within, in, for.

- At one with water
- At water's edge
- Beneath One Moon
- Beyond the palms
- By the ocean *(×2 — the same headline is reused on two pages)*
- For generations to come
- In search of Shere Khan
- In unity
- In-Depth with Novak Djokovic
- One with nature *(elliptical: "[at] one with nature")*
- Under the stars

---

**PATTERN 3 — `[A/The] + (adj) + noun (+ prepositional tail)`. 9 (13%)**

- A circular journey
- A longer, lingering summer
- A new dawn
- A sensory awakening
- A Timeless Beacon
- A pilgrimage to the peaks
- A place beyond time
- A world by the water
- The city after blossoms

---

**PATTERN 4 — Bare noun phrase, no article, no verb (compound or possessive). 13 (19%)**

- Alpine Awakening
- Aman Camps
- Desert retreats
- European secrets
- Indochina Private Jet Journey
- Jet Expeditions
- Nature's patterns *(possessive)*
- Rare adventures
- Rising sun
- Summer enrichment
- Time together
- Urban Escapes
- Winter sun

---

**PATTERN 4b — Bare noun + prepositional tail. 5 (7%)**

("Journey…" reads ambiguously as noun or imperative — deliberate.)

- Adventures in Southeast Asia
- Journey Across the Americas
- Journey through Indonesia
- Mist and mysticism in Borobudur *(alliterative noun pair + place)*
- Summer with Aman

---

**PATTERN 5 — Gerund / participle-initial phrase. 6 (9%)**

- Uncovering the city of heaven
- Finding balance in Bali
- Seeking Harmony in the Hills of the Gods
- Introducing Global Wellness Ambassador Maria Sharapova
- Introducing Nura
- Liberated by Water *(past participle)*

---

**PATTERN 6 — Finite clause (subject + verb). 3 (4%) — the rarest and most striking**

- A jazzman takes flight
- Where mountains meet
- Within paradise, water flows *(fronted PP + inverted-feel clause)*

---

**PATTERN 7 — Imperative. 2 (3%)**

- Return to the Elemental
- Savour the last of summer

---

**PATTERN 8 — Paired / colon construction (two balanced units). 3 (4%)**

- Autumn's Embrace, Aman's Retreats
- Life Cycles: An Amanzoe Exhibition
- Two Worlds, One Journey

---

**PATTERN 9 — SEO-native keyword string used AS the display headline. 4 (6%)**

These are the pages where the SEO title has colonised the H1 slot — the failure mode
of the system, and visibly off-voice.

- Aman Japan by Kyoko | Tokyo & Kyoto Travel Blog
- Escalante Grand Staircase Hikes & Climbing, Utah
- Japanese Hospitality and Culture at Aman Resorts
- Luxury Travel Destinations Around The World

---

### 1.3 The headline lexicon

A tiny closed set of nouns carries most headlines: **spirit** (5), **world** (3),
**journey/journeys** (4), **water** (5), **adventure(s)** (4), **summer** (5),
**wonder(s)**, **echo(es)**, **awakening** (3), **secrets**, **patterns**, **dawn**,
**edge**, **peaks**, **stars**, **moon**, **sun**, **time**. Elemental nouns
(water, sun, moon, stars, nature, earth, air, light, space) and abstract-state nouns
(spirit, harmony, unity, balance, peace, wisdom, elegance, embrace) are the two wells.

---

## 2. THE SEO TITLE SYSTEM

### 2.1 Template

```
[Keyword phrase] [SEP] [optional secondary keyword / year / location] [SEP] Aman
```

Where `[SEP]` is ` - ` (hyphen), ` – ` (en dash) or ` | ` (pipe), used **inconsistently**
— all three appear, and both dash characters appear as the Aman-suffix separator.

### 2.2 How each slot works

**The "Aman" suffix.** Near-universal. Of the 70 `og:title` values, 26 end in "Aman"
(15 × `- Aman`, 4 × `– Aman`, 4 × `| Aman`); in the true `<title>` layer the suffix is
effectively mandatory — it is present on virtually every page, sometimes twice
("Two Worlds, One Journey Through Asia - Exclusives - Aman", "Journey Across the Americas
with Aman - Stories - Aman"). A middle slot occasionally carries a **section token**:
`- Stories -`, `- Exclusives -`, `- Wellness -`, or a **property token**: `- Amanjena`.

**Separators.** Pipe `|` signals a *multi-keyword stack*
("Luxury Villa Holidays in 2022 | Secluded Villas | Aman"). Dashes signal an
*appositive gloss* ("Aman Tokyo - A Timeless Beacon in Japan"). 17 of 70 use a spaced
hyphen; 6 use an en dash; 4 use a pipe.

**Years.** Used sparingly and only on evergreen/seasonal commercial hubs, always
mid-string, never at the end: "New York City Travel Blog **2023** – Aman";
"Luxury Villa Holidays in **2022** | Secluded Villas | Aman"; "A Longer Summer -
Autumn **2021** Travel Destinations | Aman"; "Spring Travel Destinations **2023** – Aman";
"Luxury City Breaks & Destinations **2024** – Aman". They are **refreshed in place** —
`designed-for-privacy` has `<title>` 2022 but `og:title` still 2021, i.e. the year is
bumped in the meta title and left stale in the social title.

**Keyword vocabulary.** A fixed commercial lexicon: *Luxury* (Ski Holidays, Villa Holidays,
City Breaks, Travel Destinations, Desert Resorts, Retreats and Journeys), *Travel Blog*,
*Travel Destinations*, *Escapes*, *Secluded*, *Hikes & Climbing*, *Private Sailing Charter*,
*Hotels & Resorts*, *Experiences*. Category + qualifier + geography + year.

**Length.** `og:title`: mean 4.9 words / 27.3 chars (range 2–12 words). True `<title>`
strings run longer, typically 45–60 characters — sized for the SERP.

### 2.3 When SEO title matches the H1 and when it diverges

Against `og:title` (the corpus field): **61 of 70 identical (87%), 9 divergent (13%)**.
Against the true `<title>`: **31 of 70 diverge beyond the Aman suffix (44%)**.

**It matches when** the piece is a named editorial/Meditation story with a distinctive
proper noun already in it — the poem *is* the keyword ("The storied elegance of Palazzo
Papadopoli", "Mist and mysticism in Borobudur", "Seeking Harmony in the Hills of the Gods",
"Echoes of Ancient Greece"). Aman lets the poem stand when it happens to be searchable.

**It diverges when** the page is a **commercial hub** (villas, ski, coastal, city, seasonal,
private jet) with no proper noun to anchor on. Then the H1 keeps the poetry and the
`<title>` takes the whole keyword load:

| Display H1 | `<title>` |
|---|---|
| For generations to come | Luxury Villa Holidays in 2022 \| Secluded Villas \| Aman |
| Alpine Awakening | Luxury Ski Holidays \| Winter Breaks \| Aman |
| Nature's patterns | Spring Travel Destinations 2023 – Aman |
| Urban escapes | Luxury City Breaks & Destinations 2024 – Aman |
| Winter sun | Winter Sun Escapes at Aman Resorts - Stories - Aman |
| A tapestry of adventures | Luxury Retreats and Journeys - Aman |
| The spirit of summer | Discover Coastal Retreats – Spirit of Summer – Aman |
| Within paradise, water flows | Learn More About Marrakesh with Aman - Stories - Amanjena |
| Savour the last of summer | Travel Destinations – Savour the Last of Summer \| Aman |
| A jazzman takes flight | *(title matches, but `og:title` = New York City Travel Blog 2023 – Aman)* |
| A Timeless Beacon | Aman Tokyo - A Timeless Beacon in Japan |
| Return to the Elemental | The Alchemy of Aman - Return to the Elemental |

Note the last two: a **hybrid** move where the `<title>` *prepends* the missing context
(property name, campaign name) to the poetic H1 rather than replacing it. This is the
safest template for a writer: `[Keyword/Property/Campaign] - [Poetic H1] - Aman`.

### 2.4 Writer's rule

Write two headlines for every page. The H1 is 2–5 words, sentence case, no keyword,
no brand name. The `<title>` is 45–60 characters, Title Case, carries the head keyword
+ qualifier + (year if seasonal), and ends "Aman". They only converge when the story
has a famous proper noun in it.

---

## 3. SECTION SUBHEADING CRAFT

47 of 72 files carry a SECTION HEADINGS block. Six distinct styles:

**Style A — Single abstract noun (h3/h2), no article, no modifier.**
The most distinctive Aman move. In `02-city-after-blossoms.md` the entire article is
structured on three one-word heads describing materials:

> `[h3] Wood` · `[h3] Stone` · `[h3] Paper`

Same device elsewhere: `[h2] Culture`, `[h2] Island`, `[h2] Nature`
(`35-designed-for-privacy.md`); `AIR` / `LIGHT` / `WATER` used as card labels in
`51-the-alchemy-of-aman.md`; `[h2] Cultural heart`, `[h2] Moroccan moments`
(`27-time-together.md`).

**Style B — The H1 repeated verbatim as the first h2.** Standard on JS-rendered pages —
`[h2] A new dawn`, `[h2] A world of one's own`, `[h2] Urban Escapes`,
`[h2] Summer enrichment`, `[h2] Liberated by Water`, `[h2] A tapestry of adventures`,
`[h2] The spirit of Aman`, `[h2] Introducing Nura`. Note casing drift between the two.

**Style C — Miniature H1s: the same poetic grammar, one level down.** These read exactly
like headlines and could be swapped in:

> `[h2] The alchemy of an intimate escape` · `[h2] A haven for the whole family` ·
> `[h2] Soulful service` · `[h2] Adventure into lost kingdoms` ·
> `[h2] The joy of the great reset` · `[h2] Summoning the gods` ·
> `[h2] Sky-high adventures in the desert` · `[h2] The stair across the sky` ·
> `[h2] A palace among the palms` · `[h2] Chasing Sunlight` ·
> `[h2] The Lure of Summer` · `[h2] Moments by the sea` · `[h2] Hijinks in India` ·
> `[h2] Rituals of Replenishment` · `[h3] Slow down and set sail` ·
> `[h3] Nature & wellbeing` · `[h3] Earth's natural beauty` · `[h3] Nourishing the soul` ·
> `[h3] The art of henna` · `[h3] Service distilled from an artform` ·
> `[h4] Experiences that shape us` · `[h4] Celebrate the season`

**Style D — Functional navigation heads (imperative + object).** Always Title-ish case,
always terminal in the page:

> `[h2] Read more` (×4) · `[h2] Explore coastal destinations` ·
> `[h2] Explore Urban Destinations` · `[h2] Explore Ski Destinations` ·
> `[h2] Explore Winter Sun Destinations` · `[h2] Explore Festive Itineraries` ·
> `[h2] Discover featured resorts` · `[h2] Discover the Pools of Aman` ·
> `[h2] Book your desert retreat` · `[h2] Curated Autumn Escapes Across Asia` ·
> `[h2] Nura destinations` · `[h2] Destinations` · `[h2] The Programmes` ·
> `[h2] Featured Experience` · `[h2] The Itinerary`

**Style E — Property/place as heading, plus a duration formula.** Used for itinerary
articles (`47-aman-camps.md`) — note the rigid parallelism:

> `[h2] Camp Sarika by Amangiri` → `[h3] Four days in the desert` → `[h4] Day 1…Day 4`
> `[h2] Aman-i-Khas, India` → `[h3] Four days in the wild` → `[h3] Day 1…Day 4`
> `[h2] Amanwana, Indonesia` → `[h3] Four days by the sea`

**Style F — Quotation as heading.** Aman promotes pull quotes and their attributions into
the heading hierarchy:

> `[h3] 'Wander away into the unknown depths of this world and let your soul be your guide.'`
> `[h3] – Rumi`
> `[h3] 短夜や 夢も現も 同じこと` / `[h3] 'The short summer night – The dream and the real are the same.'` / `[h3] – Takahama Kyoshi`
> `[h1] "The greater Yellowstone ecosystem... buffered imperfectly by five national forests, three wildlife refuges and a patchwork of tribal lands."`

**Style G — Deck/standfirst set as h3 under an h2.** A full sentence, sentence case,
**no terminal full stop**:

> `[h2] Two Worlds, One Journey` / `[h3] Combine two properties in a journey of exploration through Asia`
> `[h2] Journey Across the Americas` / `[h3] Embark on a journey to two or more Aman properties in the Americas`
> `[h2] Indochina Private Jet Journey` / `[h3] An intimate Aman private jet journey through Southeast Asia's cultural heartland`
> `[h2] Urban Escapes` / `[h3] City stays, reimagined by Aman`
> `[h2] Chasing Sunlight` / `[h3] Discover new horizons under warmer skies`
> `[h2] A new dawn` / `[h3] Customs, conventions and unique ways of living`

---

## 4. CARD COPY ANATOMY

### 4.1 The template — confirmed, with one important variation

```
LINE 1  — LABEL      (place / property / theme / date / editorial kicker)
LINE 2  — NAME       (Title Case or sentence case experience name, 1–7 words)
LINE 3  — BODY       (1–2 sentences, ~28 words)
[LINE 4 — LINK       optional: "Discover Villas at Amanpuri" / "Plan your stay at Amandari"]
```

**The caps assumption is only partly right.** Across 250 extracted three-line card units:

| Label casing | Count | % |
|---|---|---|
| Mixed / Title Case | 136 | 54% |
| ALL CAPS | 79 | 32% |
| all lowercase | 35 | 14% |

The site renders label casing in CSS, so the source is inconsistent — the same page can
carry `amanera` and `AMANJENA, MOROCCO`. **Treat the label as visually uppercase but write
it in Title Case.**

**Line 1 / Line 2 order flips between two card families:**

- *Destination card* — `PLACE, COUNTRY` → `Property name` → body
  (e.g. `PROVIDENCIALES, TURKS AND CAICOS` / `Amanyara` / body)
- *Experience card* — `Property, Country` → `Experience name` → body
  (e.g. `AMANJENA, MOROCCO` / `Berber Family Dining Experience` / body)

Label taxonomy across the 250 units:

| Label type | n |
|---|---|
| Theme / offer label, mixed case ("Exclusive Offer", "Cultural heart", "Island") | 82 |
| `PLACE, COUNTRY` all caps | 51 |
| theme label, all lower ("amanera", "wellness retreats", "aman shop") | 35 |
| THEME LABEL all caps ("INTO THE WILD", "AIR", "ENHANCE YOUR JOURNEY") | 25 |
| Property name alone | 22 |
| `Property, Country` | 21 |
| Editorial kicker `Meditation \| Month Year` | 14 |
| Date window (`UNTIL 31 OCTOBER 2023`, `06 APRIL - 10 MAY 2023`) | within theme bucket |

118 of 250 labels (47%) contain a comma — the `X, Y` place formula.

### 4.2 Body word counts (n = 250)

| Measure | Value |
|---|---|
| **Mean** | **33.0 words** |
| **Median** | **28 words** |
| Range | 12–97 |
| Std dev | 16.1 |
| Interquartile range | 22–39 |
| Sentences per body (mean) | **1.44** |
| One sentence only | 153 (61%) |
| Two sentences | 77 (31%) |
| Three or more | 17 (7%) |

Destination-card subset (n = 108, place/property-labelled): mean **33.6**, median **31**.
Single-sentence destination cards (n = 59): mean **26.1**, median **25**.

**Working target for a writer: 25–35 words, one sentence, occasionally two. Never three.**
244 of 250 end in a full stop; 22 editorial teaser cards are hard-truncated with "…".

Name line: mean 3.2 words, median 3 (range 1–9). 139 of 250 (56%) Title Case.

### 4.3 Twelve card units, verbatim

**1.** *(`top50/16-spirit-of-summer.md`)*
> PROVIDENCIALES, TURKS AND CAICOS
> Amanyara
> Basking on the secluded shores of an 18,000-acre nature reserve, Amanyara's lush tropical pavilions and villas overlook Providenciales' North West Point Marine National Park.

**2.** *(`top50/16-spirit-of-summer.md`)*
> BODRUM, TURKEY
> Amanruya
> Amanruya rests amid olive groves and cypress trees on the Bodrum Peninsula's serene north coast, with turquoise Aegean lapping the resort's private pebble beach.

**3.** *(`top50/16-spirit-of-summer.md`)*
> PHUKET, THAILAND
> Amanpuri
> Aman's first resort presides over its own peninsula, promising guests space, serenity, an idyllic white-sand beach, exceptional restaurants and a Holistic Wellness Centre.

**4.** *(`top50/16-spirit-of-summer.md`)*
> MOYO ISLAND, INDONESIA
> Amanwana
> Overlooking the turquoise waters of Amanwana Bay – a protected marine park – this wilderness hideaway offers full-board accommodation in just 17 luxury guest tents and unparalleled access to some of the best scuba diving and snorkelling in Indonesia.

**5.** *(`top50/44-the-wonders-of-aman.md`)*
> amansara, cambodia
> A private exploration of Angkor Archaeological Park
> Ten-minutes from Angkor, the vast temple complex of the former Khmer empire, Amansara offers a full immersion into the ancient heritage of Cambodia. Rising at 4.30am, enjoy privileged access, experiencing the temple at sun rise, accompanied by an expert guide.

**6.** *(`top50/44-the-wonders-of-aman.md`)*
> AMANKORA, BHUTAN
> The Ultimate Amankora Journey
> The 14-night Ultimate Amankora Journey charts a unique guided path through Bhutan calling at all five lodges. Experience dramatic mountain passes and forested wilds, admire arts, crafts and architecture, learn of local ways of life and savour spiritual encounters along the way.

**7.** *(`top50/44-the-wonders-of-aman.md`)*
> AMANJENA, MOROCCO
> Berber Family Dining Experience
> A ritual at the heart of Morocco's rich hospitality tradition, those staying at Amanjena are invited to join a Berber family for a home-cooked meal in their mud-walled desert home, and to explore the markets of the village.

**8.** *(`top50/12-natures-patterns.md`)*
> amanera
> Playa Grande, Dominican Republic
> Backed by jungle and fronted by a sweep of Atlantic Ocean, Amanera offers unparalleled access to water sports and back-to-nature experiences, infused with the spice and flavour of Dominican life.

**9.** *(`top50/12-natures-patterns.md`)*
> UNTIL 31 OCTOBER 2023
> Romantic Escape at Amanruya
> Celebrate your love with a three-night break in Bodrum including a complimentary room upgrade, daily breakfast, a three-course romantic dinner, a 50-minute massage for two and more.

**10.** *(`holdout/58-winter-sun.md`)*
> Amanbagh, India
> Rajasthani Roots
> Find a lasting sense of inner peace with personally-tailored Immersions incorporating traditional Indian philosophies of medicine and wellbeing.

**11.** *(`holdout/58-winter-sun.md`)*
> Amanjiwo, Indonesia
> Spiritual Clarity
> Find spiritual clarity in the shadows of Borobudur; an apt setting for a three-night wellness reset combining spa treatments, healing rituals and temple visits.

**12.** *(`top50/34-aman-private-villas.md`)*
> Amanpuri Villa Experience
> Peace and privacy in Phuket
> On a palm-studded peninsula by the Andaman Sea, the Villas of Amanpuri reflect the grateful temple architecture of Thailand. Villas guests staying three nights or more receive benefits such as inclusive meals and massages.

**13.** *(`holdout/51-the-alchemy-of-aman.md` — single-abstract-noun label)*
> AIR
> Explore the Colorado Plateau from Above
> Whether travelling by helicopter, balloon or plane, there's no more awe-inspiring way to explore red-rock country and marvel Amangiri from above, than in the sky.

**14.** *(`top50/05-in-search-of-shere-khan.md` — editorial teaser card)*
> Meditation | January 2023
> A pilgrimage to the peaks
> Join French photographer Yannick Boissenot and American adventure author David Page as they set out on ski mountain pilgrimage through the Grand Teton…

### 4.4 Sentence patterns in card bodies — the delayed-subject rule

**180 of 250 bodies (72%) open with a comma-set-off phrase before the grammatical
subject arrives.** This is the single most reproducible mechanical feature of Aman
short-form copy.

Opener types (n = 250):

| Opener | n | % | Example |
|---|---|---|---|
| Front-loaded adverbial (any type, comma-set-off) | **180** | **72%** | — |
| — imperative verb | 51 | 20% | "**Join** photographer Romain Laprade and writer Laura May Todd as they…" |
| — subject-first / determiner | 45 | 18% | "**The** 14-night Ultimate Amankora Journey charts…" |
| — prepositional phrase | 36 | 14% | "**In the foothills of the Tetons**, near the year-round mountain resort of Jackson Hole, Amangani…" |
| — present participle (-ing) | 35 | 14% | "**Basking on the secluded shores** of an 18,000-acre nature reserve, Amanyara's…" |
| — past participle (-ed) | 22 | 9% | "**Backed by jungle and fronted by a sweep of Atlantic Ocean**, Amanera offers…" |
| — subordinate clause | 4 | 2% | "**As Aman celebrates its 35th year**, fashion photographer Chris Colls travels…" |
| — adverb + participle / proper noun | rest | — | "**Blissfully marooned in the Cuyo Archipelago** of northern Palawan, Amanpulo lies…" |

**The three signature opening moves, in order of usefulness:**

1. **Present-participle setting phrase** — the property is *doing* something to its site:
   *Basking on…, Claiming a…, Overlooking the…, Resting on…, Rising into…, Laying claim to…,
   Encircled by…, Blissfully marooned in…, Soundtracked by…*
2. **Past-participle passive-siting phrase** — the property is *placed* by its site:
   *Set in…, Set above…, Backed by…, Fronted by…, Secluded between…, Poised between…,
   Perched above…, Nestled among…, Tucked between…, Presided over by…, Serviced by…,
   Surrounded by…, Ensconced in…, Lapped by…, Flanked by…*
3. **Bare prepositional locative** — *On Sri Lanka's sun-drenched south coast…,
   Beside Ago Bay…, In the foothills of the Tetons…, Just a short walk away from Piazza
   San Marco…, Under an hour from downtown Shanghai…, On a palm-studded peninsula by the
   Andaman Sea…*

**The formula:** `[where / how it sits], [Property] [verb] [what the guest gets].`
The setting always precedes the property name; the property name always precedes the benefit.
Imperatives (20%) are reserved for **experience and offer cards** — *Explore, Discover,
Experience, Stay, Join, Combine, Pair, Celebrate, Find, Harness, Venture, Take, Board,
Savour, Reconnect, Bolster, Rediscover, Indulge, Set sail, Travel back in time*. Destination
cards almost never use an imperative.

Punctuation is austere: across 250 bodies there are only 17 en dashes, 2 semicolons,
1 colon, 2 ampersands — but **153 apostrophe-s possessives** (61 per 100 cards). The
possessive is the connective tissue ("Amanyara's lush tropical pavilions", "the resort's
private pebble beach", "Providenciales' North West Point Marine National Park").

Signature adjectives run at **15 per 1,000 words** of card copy — top: *lush* (13),
*ancient* (11), *secluded* (10), *pristine* (10), *verdant* (9), *serene* (8),
*restorative* (8), *iconic* (7), *remote* (7), *unparalleled* (6).

---

## 5. CTA AND COMMERCIAL LANGUAGE

### 5.1 The master boilerplate

One sentence carries the entire commercial ask across the corpus, in ~15 variants
distinguished only by the noun in the middle slot:

```
No request is too great and no detail too small.
To begin planning your [X], contact our multi-lingual [R]eservations team
[today | or check availability online].
```

Verbatim, all variants found (with counts and source files):

| n | Verbatim |
|---|---|
| 4 | "No request is too great and no detail too small. To begin planning your next stay, contact our multi-lingual reservations team today." *(09-spirit-of-adventure)* |
| 4 | "No request is too great and no detail too small. To begin planning your stay, contact our multi-lingual Reservations team or check availability online." *(24-two-worlds-one-journey)* |
| 4 | "No request is too great and no detail too small. To begin planning your festive escape, contact our multi-lingual reservations team or check availability online." *(64-rising-sun)* |
| 3 | "No request is too great and no detail too small. To begin planning your next Aman adventure, contact our multi-lingual reservations team today." *(22-rare-adventures)* |
| 3 | "No request is too great and no detail too small. To begin planning your winter sun adventure, contact our multi-lingual reservations team or check availability online." *(30-by-the-coast)* |
| 3 | "No request is too great and no detail too small. We are also here to assist you before your trip begins." *(32-Japan__culture-welcome)* |
| 2 | "No request is too great and no detail too small. To begin planning your adventure, contact our multi-lingual reservations team or check availability online." *(44-the-wonders-of-aman)* |
| 2 | "No request is too great and no detail too small. To begin planning your stay, contact our multi-lingual Reservations team today." *(51-the-alchemy-of-aman)* |
| 2 | "No request is too great and no detail too small. To begin planning your festive adventure, contact our multi-lingual reservations team or check availability online." *(57-the-art-of-omotenashi)* |
| 2 | "To plan your stay, contact our multilingual Reservations team or check availability." *(44-the-wonders-of-aman)* |
| 1 | "No request is too great and no detail too small. To begin planning your stay at Amanzoe, contact our reservations team or check availability online." *(08-an-amanzoe-exhibition)* |
| 1 | "No request is too great and no detail too small. To begin planning your journey through Indonesia, contact our multi-lingual reservations team today." *(10-journey-through-indonesia)* |
| 1 | "No request is too great and no detail too small. To begin planning your next Aman adventure at a spring destination, contact our multi-lingual reservations team today." *(12-natures-patterns)* |
| 1 | "No request is too great and no detail too small. To begin planning your stay, contact our multi-lingual Reservations team." *(31-journey-across-the-americas)* |
| 1 | "No request is too great and no detail too small. To begin planning your stay at Aman Tokyo, contact our reservations team or check availability online." *(41-aman-tokyo-a-timeless-beacon)* |
| 1 | "No request is too great and no detail too small. To begin planning your year of adventures, contact our multi-lingual reservations team or check availability online." *(66-tapestry-of-adventures)* |
| 1 | "To plan your journey, contact our multilingual Reservations team or check availability." *(51-the-alchemy-of-aman)* |
| 1 | "To plan your festive stay, contact our multilingual Reservations team or check availability." *(59-beneath-one-moon)* |

Note the live inconsistencies: **multi-lingual / multilingual**, **reservations team /
Reservations team**, **"today" / "or check availability online"**.

An in-prose variant of the same idea appears inside editorial copy:
> "Intimate, hidden retreats; private beaches, villas, pavilions and pools; and personal
> service ensuring **no request is too big or too small**." *(13-the-spirit-of-togetherness)*

### 5.2 Button / link CTAs — every one found, verbatim, with frequency

| n | CTA |
|---|---|
| 20 | Make an enquiry |
| 15 | Check availability |
| 8 | Discover more |
| 5 | Book now |
| 5 | Check availability online |
| 5 | Contact our reservations team |
| 4 | Contact our Reservations team |
| 4 | Explore the World of Aman |
| 3 | Book your stay |
| 3 | Contact us |
| 3 | aman shop / AMAN SHOP |
| 2 | Sign up |
| 1 each | Make a reservation · Make a reservation enquiry · Enquire now · Contact our team · Plan your stay · Book your desert retreat · Check availability at Aman Tokyo · Check availability at all Aman properties · Plan your journey · Read the Story |
| 1 each | Plan your stay at Amanpuri · Plan your stay at Amandari · Plan your journey across the sea · Plan your event at Amanjena · Discover Villas at Amanpuri · Discover Villas at Amanpulo · Discover Villas at Amanyara · Discover Villas at Amanera · Discover Amandari Villa |
| 1 each | Explore Itineraries · Explore Festive Itineraries · Explore Ski Destinations · Explore Winter Sun Destinations · Explore Urban Destinations · Explore coastal destinations · Explore Novak Djokovic's Programmes · Explore Aman in China · EXPLORE JAPAN · EXPLORE STORIED CITIES · Discover the Pools of Aman · Discover featured resorts · Curated Programmes |
| 1 | Make an enquiry by email [email protected] or call +1 212 518 1801 |
| 1 | Email: [email protected] |

Longer service lines:
> "Aman's concierge team is on hand to answer questions, address special requests and ensure
> bookings – and, if necessary, cancellations – are managed smoothly and seamlessly."
> *(26-new-dawn)*

> "Leave every detail of your journey to Aman Private Aviation Concierges, who will curate an
> utterly bespoke experience for you in the air and on the ground." *(34-aman-private-villas)*

> "Amankora's reservations team is on hand to create personalised journeys that include a
> combination of its lodges and can also assist with all aspects of travel planning…"
> *(11-circular-journey-through-bhutan)*

Closing sign-off (non-CTA, brand-scale reassurance):
> "Uncover new horizons with Aman – from soul-soothing escapes by the coast to
> transformational journeys that awaken the spirit – across 35 hotels and resorts in
> 20 countries." *(44-the-wonders-of-aman)*

### 5.3 Register

**Concierge, not salesperson.** The verbs are *plan, begin planning, contact, enquire,
discover, explore* — never *buy, save, book before, claim*. The two-clause boilerplate
does the persuasive work by **inverting the ask**: instead of "please book", Aman states
its own obligation ("No request is too great and no detail too small") and then offers the
channel. The customer is never asked to *decide*; they are invited to *begin planning*.

Second person is used sparingly and always as "your [journey/stay/adventure]" — the
possessive, not the imperative "you should". "Guests" is the default third-person noun.
"Multi-lingual" is the one status signal, doing the work that a phone number would do
elsewhere.

**Enquiry over transaction.** "Make an enquiry" (20) outnumbers "Book now" (5) four to one.
"Check availability" (20 incl. variants) is framed as a lookup, not a purchase.

### 5.4 Prices, availability and urgency

| Signal | Presence |
|---|---|
| Prices / rates | **Effectively zero.** One `$200` in the whole 55,000-word corpus — and it is a *resort credit*, not a room rate: "A three-night stay inclusive of daily breakfast, a $200 resort credit per room per night, sunset cocktail experience for two and more." |
| "from £/€/$…", "per night" rates | 0 |
| The words *price*, *rate*, *cost* | **0 occurrences** |
| Discount percentages | 1 — "a **10% saving** on all dining and spa experiences" |
| Urgency language (*limited time, last chance, hurry, book by, don't miss, only N left*) | **0 occurrences** |
| Availability | Never scarcity-framed. Expressed only as "check availability" and as **reopening dates**: "Reopening for the season on 1 April 2023" |

**How value is signalled instead:** minimum-stay thresholds plus inclusions.

- "Stay three nights or more, and enjoy privileged access to the hotel's historic suites…"
- "Book a three-bedroom villa or above and **the third night is complimentary**."
- "Villas guests staying three nights or more receive benefits such as inclusive meals and massages."
- "Stay for a minimum of three nights in the Philippines in a beachfront Villa and enjoy complimentary daily breakfast and dinner, a beach BBQ and a private cruise."
- "Celebrate your love with a three-night break in Bodrum including a complimentary room upgrade, daily breakfast, a three-course romantic dinner, a 50-minute massage for two and more."
- "Stay for a minimum of five nights over Easter and enjoy an array of enticing inclusions."
- "Indulge with daily breakfast and complimentary resort credit."

*complimentary* appears **18 times**; *exclusive/exclusivity* **35 times**; minimum-stay
constructions **10 times**. Deadlines are stated as neutral date windows in the card label,
never as pressure: `UNTIL 30 JUNE 2023`, `UNTIL 31 OCTOBER 2023`, `UNTIL 31 MARCH 2024`,
`06 APRIL - 10 MAY / 16 - 26 MAY 2023`, `FROM 01 TO 09 APRIL 2023`, `Until 31 March 2026`.

**Rule: Aman never names a price and never applies pressure. It names a minimum stay and
lists what comes free.**

---

## 6. PROPERTY NAMING RULES

### 6.1 Two naming families

1. **Portmanteau** — `Aman` + suffix, closed up, single capital, no space:
   *Amanpuri, Amanzoe, Amanoi, Amanpulo, Amanyara, Amanjena, Amanemu, Amanera, Amanjiwo,
   Amansara, Amankora, Amandari, Amanruya, Amangiri, Amantaka, Amanwana, Amanbagh, Amankila,
   Amanwella, Amandira, Amangani, Amanfayun, Amangalla, Amanyangyun, Amandayan, Amanvari.*
2. **Aman + place**, spaced, place in Title Case:
   *Aman Tokyo, Aman Kyoto, Aman Venice, Aman New York, Aman Nai Lert Bangkok,
   Aman Summer Palace, Aman Rosa Alpina, Aman Le Mélézin, Aman Villas at Nusa Dua,
   Aman-i-Khás, Camp Sarika by Amangiri.*

Sub-brands follow family 2: *Aman Spa, Aman Essentials, Aman Interiors, Aman Residences,
Aman Camps, Aman at Sea, Aman Private Jet, Aman Gift Cards, Nura.*

### 6.2 Articles — the rule is "no 'the'"

Property names are **bare proper nouns**. "the Amanpuri" appears once against 40 bare
`Amanpuri`; "the Amandira" once against 14. The definite article attaches only to
**sub-brand common nouns** ("the Aman Spa" 9×, "the Aman Fine Fragrance") and to
**pluralised brand references** ("the Amans", 5×). Write `at Amanpuri`, `from Amanoi`,
`Amanzoe offers…` — never `the Amanzoe`.

The possessive is used constantly instead — 211 instances of `Aman*'s`:
"Amanyara's lush tropical pavilions", "Amanpuri's Villas", "Amanoi's Residences",
"Aman's first resort", "Amankora's five valleys".

### 6.3 First mention vs later mention

**First mention takes an appositive gloss** — an epithet noun phrase in the frame
`the [adj] [noun] of [Property]`, or `[Property], [Country]`, or `Aman's [ordinal] [noun]`:

- "the palatial oasis of **Amanbagh** and back-to-nature camp of **Aman-i-Khás**"
- "the ryokan-inspired onsen resort of **Amanemu**"
- "the lofty urban sanctuary of **Aman Tokyo**"
- "the wilderness hideaway of **Amanwana**"
- "the verdant sanctuary of **Amansara**"
- "the village-like resort of **Amanruya**"
- "the contemporary beachside resort of **Amanwella**"
- "the spiritual retreat of **Amanjiwo**"
- "the manicured sanctuary of **Amantaka**"
- "the peaceful desert home of **Amanjena**"
- "**Aman's first resort**, Amanpuri, presides over its own peninsula"
- "**Aman's flagship yacht**, Amandira"
- "**Aman's newest destination** on the island of Manhattan"
- "Aman's Utah desert home, **Amangiri**"

The epithet noun set is fixed: *sanctuary, retreat, hideaway, oasis, home, resort, camp,
haven, escape*. The stock modifier set: *lofty, urban, verdant, palatial, spiritual,
manicured, peaceful, remote, back-to-nature, ryokan-inspired, village-like, wilderness.*

**Later mentions are bare** — just the name, or the possessive, or a pronominal
"the resort" / "the property" / "the hotel" / "this wilderness hideaway".

### 6.4 Locations — how they are appended

Three formats, all live:

1. **Card label:** `PROPERTY, COUNTRY` — "AMANJENA, MOROCCO", "Amanbagh, India",
   "Amanpulo, The Philippines", "Amanyara, Turks & Caicos".
2. **Card label (destination cards):** `CITY/REGION, COUNTRY` on line 1 with the property
   name on line 2 — "PROVIDENCIALES, TURKS AND CAICOS / Amanyara";
   "PORTO HELI, GREECE / Amanzoe"; "MOYO ISLAND, INDONESIA / Amanwana".
3. **Byline / dateline in prose:** "Aman New York, United States";
   "Amanpuri, Phuket, Thailand"; "Aman-i-Khas, India".

Note **"Turks & Caicos"** (ampersand) and **"Turks and Caicos"** both appear; likewise
"The Philippines" / "Philippines". Country is capitalised; "The" in "The Philippines"
is sometimes capitalised, sometimes not.

### 6.5 Diacritics

**Diacritics are preserved on brand names and on foreign place names, but application is
inconsistent** — this is a real error class, not a rule:

- `Aman-i-Khás` (11×) vs `Aman-i-Khas` (6×) — both in the corpus, sometimes on the same page
- `Aman Le Mélézin` — always accented (9/9)
- `Núi Chúa National Park` (6×) vs `Nui Chua National Park` (10×) — the *unaccented* form is
  actually more common
- Personal names always keep diacritics: *Jérôme Galland, Hasegawa Tōhaku,
  Francisco 'Bobby' Mañosa, Chloé, Ágoston*
- Loanwords keep accents: *décor, façade, après, canapés, attaché, gâteau, pâtisserie,
  Pisé, mistrà*
- Hyphenated brand name `Aman-i-Khás` uses lowercase connectors (`-i-`)

**Recommendation for a writer: always use the accented forms (`Aman-i-Khás`, `Núi Chúa`) —
they are the intended house style; the bare forms are drift.**

### 6.6 Capitalisation of accommodation nouns

`Villa/Villas` is **capitalised when it names the product** (90 capitalised vs 32 lowercase);
so is `Residences` (10 vs 4). `Suite` goes the other way (8 capitalised vs 25 lowercase)
except in named suite types ("Ocean Suite", "Haveli Suite", "Antique Villas",
"Wellness Pool Villas", "Tsuki Villa"). Named facilities take capitals:
*Nature Discovery Centre, Eco Beach Centre, Holistic Wellness Centre, Nan Shufang,
Aman Spa, Dive Centre, Jazz Club.*

British English throughout: *savour, colour, harmonise, travelled, centre, programme,
neighbour, marvellous, tranquillity, spellbinding, kilometres, metres.*

---

## 7. NUMBERS AND FACTS

### 7.1 Density

| Corpus segment | Words | Numerals | Numerals per 1,000 words | Sentences containing a number |
|---|---|---|---|---|
| LONG-FORM PROSE | 28,362 | 146 | **5.1** | 213 / 1,273 = **17%** |
| CARD / SHORT-FORM | 27,288 | 198 | **7.3** | 318 / 1,044 = **30%** |

**The ratio of hard fact to lyrical description is roughly 1 : 5 in editorial prose and
1 : 3 in card copy.** Cards are ~45% more numerically dense than the essays — the commercial
layer needs the concrete anchor; the editorial layer earns permission to be abstract.

Also present corpus-wide: **22 century references** ("16th-century", "17th-century China's
literati", "15th-century Japanese painter"), **71 four-digit years**.

### 7.2 How numbers are deployed

Numbers do **one job only: to make a superlative unfalsifiable**. They are never used for
price, rating, review count, or performance. Every number attaches to one of five things:

1. **Scale of land/protection** — acreage, national parks, biosphere reserves
2. **Count of the product** — villas, suites, tents, lodges, bedrooms, cabins
3. **Age / provenance** — centuries, dynasties, founding years
4. **Duration of the journey** — three-night, six-night, 12-night, 14-night, four days
5. **Distance / time to a landmark** — "ten minutes from Angkor", "under an hour from
   downtown Shanghai", "a seven-hour journey"

A number is almost always **immediately re-lyricised** — the fact sets up the poetry rather
than replacing it ("18,000-acre nature reserve" → "kaleidoscopic vegetation";
"400 feet (122 metres) above the ground" → "admiring endless vistas").

Metric/imperial is given as **imperial first, metric in parentheses** for US properties.

### 7.3 Ten verbatim examples

1. "Basking on the secluded shores of an **18,000-acre** nature reserve, Amanyara's lush tropical pavilions and villas overlook Providenciales' North West Point Marine National Park." *(16-spirit-of-summer)*
2. "Overlooking the turquoise waters of Amanwana Bay – a protected marine park – this wilderness hideaway offers full-board accommodation in just **17 luxury guest tents** and unparalleled access to some of the best scuba diving and snorkelling in Indonesia." *(16-spirit-of-summer)*
3. "Ensconced in a deep river-cut valley of tea plantations and soaring emerald mountains, the resort takes up residence in an ancient **800-year-old** former tea village from the **Yuan Dynasty**, which has been carefully restored." *(01-uncovering-the-city-of-heaven)*
4. "The earliest and longest man-made waterway in the world, dating back **2,400 years**, it extends **1,800 kilometres** from Beijing and was completed in **1293**." *(01-uncovering-the-city-of-heaven)*
5. "…which lead to clusters of traditional courtyard houses that now accommodate the hotel's **46 rooms and suites**." *(01-uncovering-the-city-of-heaven)*
6. "Scaling rock-faces and admiring endless vistas from the steepest mountaintops, the resort's Via Ferrata routes include the iconic Cave Peak Stairway, a unique installation raising **400 feet (122 metres)** above the ground." *(26-new-dawn)*
7. "The **14-night** Ultimate Amankora Journey charts a unique guided path through Bhutan calling at **all five lodges**." *(44-the-wonders-of-aman)*
8. "In **1929**, August Heckscher, the then owner of the building, collected **101 works of art** which formed what would become the museum's first permanent collection." *(20-jazzman-takes-flight)*
9. "Marking the rebirth of an architectural icon, Aman New York will house the brand's first urban Residences alongside dining venues, an **83-suite** hotel and an extraordinary **three-storey** spa." *(26-new-dawn)*
10. "The result of a remarkable **15-year** conservation project in collaboration with Kerry Hill Architects, the **13** sensitively restored and updated **Ming and Qing dynasty** villas stand in a forest of rescued camphor trees at the edge of Shanghai." *(35-designed-for-privacy)*
11. *(bonus — the brand-scale close)* "Uncover new horizons with Aman – … – across **35 hotels and resorts** in **20 countries**." *(44-the-wonders-of-aman)*
12. *(bonus — the pull-quote-as-heading)* "The greater Yellowstone ecosystem… buffered imperfectly by **five national forests, three wildlife refuges** and a patchwork of tribal lands." *(21-pilgrimage-peaks)*

### 7.4 Number style rules observed

- Room/villa counts under ten are usually **spelled out** in prose ("five lodges",
  "three-tent"), and given as **digits** in cards when they are the product spec
  ("16 Villas", "83-suite", "20 three- to six-bedroom Villas", "12 seats").
- Bedroom ranges are hyphenated compounds: "three- to six-bedroom Villas",
  "one- to nine-bedroom Villas", "one-to-four-bedroom Villas".
- Night counts are hyphenated adjectives: "three-night", "six-night", "12-night",
  "14-night", "nine-night", "seven-hour", "60-minute", "50-minute".
- Large figures take thousands commas: "18,000-acre", "1,800 kilometres", "2,400 years",
  "900 local NY farms", "7,000-metre peaks".
- Times are lowercase with a full stop or none: "4.30am", "4:30am" (both appear).
- Dates in card labels are all-caps day-month-year with no ordinal: "UNTIL 31 OCTOBER 2023".

---

## 8. REPRODUCIBLE SPEC (writer's cheat sheet)

**H1**
`[The/A] + (adjective) + abstract noun + of + [element/place/quality]` — 2–5 words,
sentence case, no verb, no brand name, no keyword. Fallbacks, in order of frequency:
bare prepositional phrase; bare noun phrase; article + noun + prepositional tail; gerund.

**`<title>`**
`[Head keyword] [– or |] [qualifier / year / place] – Aman`, Title Case, 45–60 chars.
Diverge from the H1 whenever the page has no famous proper noun in it. Safe hybrid:
`[Property or Campaign] - [the H1] - Aman`.

**Section heads**
Single abstract nouns (Wood / Stone / Paper; Air / Light / Water) for structure;
miniature H1s in the same grammar for narrative sections; imperative + object
("Explore coastal destinations") for the navigation block only.

**Card**
```
LINE 1  PROPERTY, COUNTRY        (or PLACE, COUNTRY / theme label / date window)
LINE 2  Experience Name          (1–7 words; Title Case for named products)
LINE 3  [Setting phrase], [Property] [verb] [guest benefit].   ← 25–35 words, 1 sentence
```
Open 7 times in 10 with a comma-set-off participial or prepositional phrase.
Name the setting before the property; name the property before the benefit.

**CTA**
`No request is too great and no detail too small. To begin planning your [stay | journey |
adventure | festive escape], contact our multi-lingual Reservations team or check
availability online.` Buttons: *Make an enquiry* / *Check availability* / *Discover more*.

**Never** state a price, a discount, a deadline framed as pressure, or a scarcity claim.
State a minimum stay and list what is complimentary.
