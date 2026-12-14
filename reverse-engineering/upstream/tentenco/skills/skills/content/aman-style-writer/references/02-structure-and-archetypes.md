# Aman Editorial Corpus — Structural Analysis

**Corpus:** `corpus/top50/` — 50 articles, ranked 01–50.
**Method:** all 50 files read in full. Quantitative passes run over paragraph counts, card word counts, pull-quote counts, boilerplate frequency.
**Every quote below is verbatim from the file named.**

---

## 0. THE MASTER FRAME (applies to every archetype)

Two facts govern everything:

1. **Prose and cards are two different products bolted together.** 11/50 files have `(none)` in the CARD section — these are the pure editorial pieces (01, 03, 04, 15, 17, 19, 21, 23, 25, 28, 47). At the other end, 30-by-the-coast has 26 prose words and 460 card words. There is a near-perfect inverse relationship: **the more prose a piece has, the fewer cards, and vice versa.** A writer must decide up front which product they are making. There is no middle.

2. **Section headings are rare in the best pieces and dense in the worst.** Heading counts: the twelve highest-scoring narrative pieces (01, 03, 04, 11, 15, 17, 19, 21, 23, 25, 28, 37) have **zero** section headings between them. The commercial pages have 2–14 (47-aman-camps has 14). Headings are a symptom of catalogue, not of essay.

---

## 1. ARTICLE ARCHETYPES

Six distinct templates. Every one of the 50 files fits one.

---

### ARCHETYPE A — "THE MEDITATION" (commissioned first-person despatch)

**Purpose:** Prestige editorial. A named outside journalist and a named outside photographer are flown to one or two properties and file a literary essay. The property is the *setting*, not the subject; the subject is the place's culture, and the resort appears roughly one paragraph in every four.

**Length:** 890–2,210 prose words. Median ~1,180. 15–25 paragraphs.

**POV:** First person singular ("I") or first person plural ("we", meaning writer + photographer + guide). Present tense dominates (01, 02, 05, 06, 11, 18, 20, 37); past tense used when the piece is an expedition with a beginning and end (21).

**Exact section sequence, top to bottom:**

| # | Element | Notes |
|---|---|---|
| 1 | **Credit line** | `Photography by Jerome Galland Words by Lauren Ho` — photographer ALWAYS first, no comma, no pipe, no line break. 20/50 files. |
| 2 | **Property locator line** | `Amanfayun, Hangzou, China` — `Property, [City,] Country`. Always exactly one line. |
| 3 | **Opening scene** | 40–147 words. See §2. |
| 4 | **Body, 8–20 paragraphs** | 40–204 words each. Mean ~85. NO subheadings. |
| 5 | **Pull-quotes interleaved** | 2–4 free-standing quoted paragraphs, roughly one every 3–5 body paragraphs. See §4. |
| 6 | **Editorial closing paragraph** | See §5. |
| 7 | **RETROSPECTIVE STANDFIRST** | Placed *after* the story ends. See §3. |
| 8 | **Photographer bio** | 44–75 words, third person. |
| 9 | **Writer bio** | 55–95 words, third person. |
| 10 | *(optional)* **Footnote** | `*Information correct at time of writing.` (07, 11) |
| 11 | **CARD section** | Either `(none)` or 2–3 truncated "Read more" cards. |

Bio order is *not* fixed: photographer-first in 01, 05, 11, 18; writer-first in 02, 37.

**Examples:** `01-uncovering-the-city-of-heaven.md` (2,210w), `02-city-after-blossoms.md` (1,903w), `37-seeking-harmony-in-the-hills-of-the-gods.md` (1,571w), `21-pilgrimage-peaks.md` (1,364w), `05-in-search-of-shere-khan.md`, `20-jazzman-takes-flight.md`, `04-storied-elegance-of-palazzo-papadopoli.md`, `18-mist-and-mysticism-in-borobodur.md`.

---

### ARCHETYPE B — "THE VISUAL DIARY" (photographer-led portrait)

**Purpose:** Caption-scaffolding for a photo essay. Chris Colls + Alexandra Ágoston travel the Aman estate; the text exists to hold the pictures apart. Note that these are structurally near-identical, to the point of shared boilerplate.

**Length:** 421–593 prose words. 10–12 paragraphs. Always `card_words: 0`.

**POV:** Impersonal third person for the descriptive body, then **first person handed entirely to the photographer** in three unattributed block quotes.

**Exact section sequence:**

1. `Photography by Chris Colls` — photographer only, no writer credited. (Variant: `Photography by Chris Colls Interview by Dean Kissick` — 28.)
2. Property locator: `Amanpulo, Philippines`
3. **Arrival paragraph** — how the place reveals itself (43–99 words).
4. **The "continue their journey" paragraph** — always names the pair and always uses this construction: *"Photographer Chris Colls and his partner and muse, Alexandra Agoston continue their journey across the Aman globe here on Palawan's secluded shores"* (17); *"where photographer Chris Colls and his partner and muse, Alexandra Agoston continue their journey across the Aman globe"* (19); *"photographer Chris Colls and his partner and model Alexandra Agoston continued their visual journey across the Aman globe"* (23).
5. **Architect/heritage paragraph** — always names the architect, always with "the late": *"designed by the late Ed Tuttle"* (19), *"visionary Filipino architect, the late Francisco Mañosa"* (17), *"its architecture by the late Edward Tuttle"* (25), *"the vision of late architect Ed Tuttle"* (03).
6. **Exactly three free-standing photographer quotes**, no attribution tags, no lead-ins. The piece *ends* on the third.
7. Chris Colls bio — **identical 66-word boilerplate in all six files.**
8. Alexandra Agoston bio — **identical 73-word boilerplate.**
9. `Chris and Alexandra split their time between New York and Paris.` — 11 words, always the final line.
10. CARD: `(none)`.

**Examples:** `03-where-mountains-meet.md`, `17-a-world-by-the-water.md`, `19-place-beyond-time.md`, `23-waters-edge.md`, `25-echoes-of-ancient-greece.md`, `28-beyond-the-palms.md`.

---

### ARCHETYPE C — "THE SEASONAL / THEMATIC COLLECTION" (round-up)

**Purpose:** Hang 8–15 properties and 5–15 bookable offers off a season or an abstract noun. This is the commercial workhorse: 20+ of the 50 files.

**Length:** 88–743 prose words + **400–1,800 card words.** The cards are the article.

**POV:** Editorial "we" for the brand ("*we celebrate nature's patterns*"), second person for the reader ("*Snorkel into kaleidoscopic bays*"). Never "I".

**Exact section sequence:**

1. *(optional)* Credit: `Photography by Ronan Gallagher Words by Luke Abrahams` (09, 13, 16)
2. *(optional)* Inline CTA: `Plan your summer stay`
3. **Dek paragraph 1** — abstract, fragment-heavy, no brand name. 43–68 words.
4. **Dek paragraph 2** — names Aman, states the mission. **Always contains the formula "This season/summer/year, as X …, we celebrate Y."** 52–71 words.
5. **2–4 themed section headings** (H2/H3), each optionally followed by a 5–8 word sub-dek.
6. Under each heading, **2–4 property paragraphs**, each geographically hopped from the last.
7. **1–2 pull-quotes.**
8. **Destination card grid** — 8–12 cards, LOCATION / PROPERTY / 20–30-word blurb.
9. **Offer card grid** — 5–15 cards, DATE RANGE / OFFER NAME / 35–55-word blurb.
10. **Reservations boilerplate** — `No request is too great and no detail too small…`
11. `Book now` / `Make an enquiry`
12. **`AMAN SHOP` / `aman essentials` product card.**

**Examples:** `12-natures-patterns.md`, `09-spirit-of-adventure.md`, `16-spirit-of-summer.md`, `13-the-spirit-of-togetherness.md`, `26-new-dawn.md`, `22-rare-adventures.md`, `49-savour-summer.md`.

---

### ARCHETYPE D — "THE SINGLE-PROPERTY PORTRAIT" (unbylined brand voice)

**Purpose:** A property or a single event gets a self-contained page. No journalist, no photographer, no "I". Written in-house.

**Length:** 143–891 prose words. Uses **H4 subheads** — the only archetype that does.

**Exact section sequence:**

1. Property locator (`Aman Tokyo, Japan`) or property + dates (`Amanzoe, Greece22 May to 31 October 2026`).
2. **Thesis sentence, present-perfect:** *"Aman Tokyo has always stood apart."* (41)
3. Inline CTA mid-flow: `Check availability at Aman Tokyo`
4. **Four H4 sections**, each 2–3 paragraphs. Headings are Title Case, 2–3 words, adjective+noun: `Arrival Above the Skyline` / `Cultural Connection` / `Craftsmanship-Led Cuisine` / `Ritualistic Wellness` (41).
5. 1–2 pull-quotes.
6. **Closing paragraph that repeats the headline verbatim:** *"Aman Tokyo remains a timeless beacon."* (title: "A Timeless Beacon")
7. Terminal CTA lines: `Discover Aman Tokyo` / `EXPLORE JAPAN`
8. Cards: reservations boilerplate + 1–2 cross-sell cards.

**Examples:** `41-aman-tokyo-a-timeless-beacon.md`, `08-an-amanzoe-exhibition.md`, `46-desert-heights.md`.

---

### ARCHETYPE E — "THE ITINERARY / JOURNEY PROGRAMME"

**Purpose:** Sell a specific multi-property routing. Prose is vestigial (26–133 words); the structure is a numbered day-ladder.

**Length:** 26–743 prose words, 116–662 card words.

**Exact section sequence:**

1. One-paragraph journey framing (26–55 words): *"Across the Americas, landscapes shift from desert plains to alpine peaks and onward to endless Caribbean shores."* (31)
2. One-paragraph mechanics: *"Combine stays at Aman Nai Lert Bangkok, Thailand, Amansara, Cambodia and Amantaka, Laos, travelling effortlessly by private jet between each destination."* (36)
3. Dates block, run together with no separators: `19-27 September 2026 (eight nights)10-18 October 2026 (eight nights)…` (36)
4. Contact line with phone + email.
5. Disclaimer: *"Please note that this is a sample itinerary and can be tailored to individual needs and length of stay."*
6. **`Day One` … `Day Nine` blocks.** Inside each day, items are **TitleRunTogetherWithDescription** with no separator: `Arrive at Aman Nai Lert BangkokSettle into your private sanctuary in the heart of Bangkok`; `90-minute Signature Spa TreatmentExperience a treatment at Aman Spa blending traditional Thai healing practices with modern wellness`.
7. `All stays include` / `Terms & Conditions`
8. Two-line property cards (location / property, **no body copy**).
9. Terminal contact repeat.

**Variant** (47-aman-camps): H2 = property + place, H3 = `Four days in the desert` / `Four days in the wild` / `Four days by the sea`, H4 = `Day 1`–`Day 4`. The prose is fully-formed but each day is a single 20–48-word paragraph.

**Examples:** `36-indochina-private-jet-journey.md`, `47-aman-camps.md`, `24-two-worlds-one-journey.md`, `31-journey-across-the-americas.md`, `10-journey-through-indonesia.md`.

---

### ARCHETYPE F — "THE AMBASSADOR / PERSONALITY PROFILE"

**Purpose:** Announce a partnership. Extremely short prose; the person's own words carry it.

**Length:** 19–347 prose words, 186–559 card words.

**Exact section sequence:**

1. **One-line positioning dek** (the *only* archetype where the dek precedes everything): *"A commanding wellness philosophy from Aman Global Ambassador & Wellness Advisor"* (14); *"A merger of leading voices in the wellness space. Aman's wellbeing-led approach combines with Maria Sharapova's elite performance regime."* (45 — this is the *entire* prose section, 19 words).
2. Shoot credit, location only: `Photographed at Amanjena, Morocco`
3. **Opens on the subject's quote** — the only archetype that does: *"'Aman is the place I go to reconnect with myself and appreciate what is often forgotten,' explains Novak Djokovic, tennis legend and Aman's Global Ambassador and Wellness Advisor."*
4. Inline CTA: `Explore Novak Djokovic's Programmes`
5. 2–3 short philosophy paragraphs (36–72 words).
6. **Attributed block quote** on its own, with the name on a separate line preceded by a hyphen:
   `"In the peace of Aman resorts, I find balance. My mind softens; body relaxes…"` / `- Novak Djokovic`
7. Programme paragraph naming specific properties and durations.
8. Partnership-terms paragraph (*"Entering a multi-year partnership, he brings a wealth of expertise…"*).
9. Cards: programme description → disclaimer (*"Please note, these programmes are curated in collaboration with Novak Djokovic. He will not be in attendance."*) → two-line property list → `AMAN ESSENTIALS` product card → newsletter sign-up.

**Guest-columnist variant** (`40-aman-japan-kyoko.md`): credit is `Written by Kyoko Sekine`, not "Words by"; first person throughout; signs off `- Kyoko Sekine`.

**Examples:** `14-global-ambassador-novak-djokovic.md`, `45-introducing-global-wellness-ambassador-maria-shara.md`, `40-aman-japan-kyoko.md`.

---

## 2. OPENING MOVES

All 50 opening sentences were extracted. Fifteen classified:

| # | File | Opening sentence (verbatim) | Technique |
|---|---|---|---|
| 1 | 01 | "It's dawn in Hangzhou, where a subtle pastel wash from the sunrise is beginning to illuminate the hazy sky." | **Time-stamped sensory scene.** Time-of-day + place-name in the first six words. |
| 2 | 21 | "We left Amangani just before dawn, with our skis and packs loaded into the back of the car." | **Departure in media res.** Past tense, plural, kit inventory. |
| 3 | 05 | "In the late-April heatwave last spring, we left the pearly tents of Aman-i-Khás at the crack of dawn for the Ranthambore Tiger Reserve." | **Seasonal timestamp + departure.** |
| 4 | 04 | "According to local legend, it was 1600 years ago, in 421AD, that a band of exiles fled the mainland, and the marauder Attila, to find solace in the netherworld that is the Venetian lagoon." | **Deep-time founding myth.** Exact year, named antagonist. |
| 5 | 19 | "'In Morocco, never be surprised…' or so the proverb goes." | **Proverb**, quoted, with an explicit "or so the proverb goes" tag. |
| 6 | 02 | "The last of the cherry blossoms have come and gone throughout Honshu, the main island in Japan." | **Absence opener.** Begins with what the reader has *missed*. |
| 7 | 37 | "At the tail end of the Annamite Range, arid Ninh Thuan province is a contradiction in a country more commonly associated with palm fronds than hardy desert." | **Geographic paradox.** Sets up the place as an exception. |
| 8 | 20 | "The saxophonist moves downstage to take his solo." | **Pure in-media-res action.** No place, no name, no context — nine words. |
| 9 | 15 | "Marrakech is a city of contrasts." | **Six-word aphoristic declarative.** |
| 10 | 06 | "The Balinese believe that any visitor to the island is the reincarnated soul of an ancestor who has returned to visit." | **Indigenous belief as premise.** "The [people] believe that…" |
| 11 | 07 | "Indochina may be a dated term, but the French grandeur of the last century lives on." | **Concession-then-assertion.** "X may be Y, but Z." |
| 12 | 03 | "Pace slows as altitude heightens." | **Five-word parallel-clause aphorism.** |
| 13 | 11 | "Wooded glades studded with chir pines surround us, as I dial into the calming and reflective gurgle of a humble babbling brook." | **Sound-first sensory immersion.** |
| 14 | 18 | "Having visited the tropical island twice previously, the photographer Jérôme Galland is all too aware of Java's riches." | **Opens on the collaborator, not the writer.** |
| 15 | 09 | "Adventure. The word alone conjures up thoughts of literary nostalgia." | **One-word sentence + gloss.** |
| 16 | 42 | "Water comprises two-thirds of the planet, and as much as three quarters of the human body." | **Elemental statistic.** |
| 17 | 33 | "We are the sum of our experiences." | **Universal aphorism, first-person plural.** |
| 18 | 28 | "When Amanpuri first opened in 1988, stories of it soon journeyed across the Gulf of Thailand, over the Java and the Timor Sea." | **Brand origin-myth**, dated, with the story travelling geographically. |
| 19 | 47 | "Some stories open your mind, shift your perspective, and change how you think." | **Tricolon abstract.** |
| 20 | 41 | "Aman Tokyo has always stood apart." | **Brand thesis declarative** (Archetype D only). |

### What NEVER appears in an opening — checked across all 50

- **No question marks. Zero.** Not one of the 50 pieces opens with a question. (Questions appear only mid-body, e.g. 20: *"What colour is the sound of a jazzman in flight?"*)
- **No exclamation marks anywhere in an opening.**
- **No dateline** ("MARRAKECH —"). Location is carried by the separate locator line, never inside the prose opening.
- **No "Imagine…"**, no "Picture this", no hypothetical second person.
- **No second-person imperative** in any editorial archetype (A, B, D, F). It appears as an opener *only* on pure offer pages: 24 *"Open your mind to the profoundly enriching effects…"* and 44 *"Surrounded by remarkable beauty, unlock unprecedented access…"*
- **No price, no room count, no star rating, no superlative brand claim** in the first sentence.
- **No writer self-introduction** ("As a travel writer of twenty years…"). The "I" is never explained.
- **No dialogue as the first sentence**, except Archetype F (14 opens on Djokovic's quote).
- **The corporate word "Aman" never opens a Meditation.** Where a name appears in sentence one it is always a *property* name and always a place being departed from or arrived at ("We left Amangani…", "we left the pearly tents of Aman-i-Khás…").
- **No weather-as-small-talk** and no "nestled". The word "nestled" appears exactly twice in the corpus and never in an opening.

---

## 3. THE STANDFIRST / DEK

**The single most counter-intuitive finding in the corpus: in Archetype A the standfirst runs at the FOOT of the piece, not the head.** It sits between the last editorial paragraph and the contributor bios. The reader meets it only after finishing.

It is a **third-person summary of the assignment**, 42–57 words, one or two sentences, and it does three jobs: (1) names the writer and photographer with an honorific adjective, (2) names the property, (3) states what they were looking for. Five files use the identical opening clause "In the latest of Aman's Meditations".

**Eight verbatim examples:**

1. **21-pilgrimage-peaks.md** (55w)
   > "In the latest of Aman's Meditations, photographer Yannick Boissenot, adventure author David Page set out on ski mountain pilgrimage through the Grand Teton National Park. Starting in its foothills - Amangani's peaceful home – they crisscross perfectly powdered peaks, coming face to face with the most challenging terrain and returning to tell their gallant tales."

2. **06-finding-balance-bali.md** (44w)
   > "In the latest of Aman's Meditations, photographer Jérôme Galland and writer and editor Xerxes Cook travel together to Amandari and find balance in the ceremonial spirituality and nature-first philosophy of Bali, while capturing the vivid events of the festival of Galungan along the way."

3. **18-mist-and-mysticism-in-borobodur.md** (42w)
   > "In the latest of Aman's Meditations, celebrated photographer Jérôme Galland and award-winning editor Xerxes Cook travel together to Amanjiwo. Through their own mediums, they share the secrets of Central Java's cultural heartland firsthand, capturing its landscapes, natural beauty and stories of old."

4. **20-jazzman-takes-flight.md** (48w)
   > "In the latest of Aman's Meditations, writer Sala Elise Patterson and photographer Jack Davison uncover the rhythms and riffs beneath the legendary gilded roof of Aman New York. Meandering through the streets of Manhattan they find moments where art, music, and time merge to take centre stage."

5. **05-in-search-of-shere-khan.md** (57w) — opens with a season instead
   > "It's spring in India when writer Bandana Tewari and photographer Bharat Sikka travel to Amanbagh and Aman-i-Khás. On their journey through rural Rajasthan, they patiently await an appearance of the majestic Bengal tiger, all the while observing the abundance of nature, history and spirituality - three elements at interplay that guide the way of local life."

6. **04-storied-elegance-of-palazzo-papadopoli.md** (50w) — opens with the setting
   > "With the historic Palazzo Papodopoli as a stirring base, the essence of Venice is captured through photography and the written word. Accompanied by British photographer Alexander Ingham-Brooke, American journalist Chris Wallace reflects on time spent in the floating city - no place better suited to revealing the transformative nature of travel."

7. **15-within-paradise-water-flows.md** (54w) — opens with the honorifics
   > "Revered British photographer Jo Metson Scott and acclaimed American writer Monica Nelson embark on a sensory journey to Amanjena enamoured by its contrasting sights and sounds. Through their own mediums, they unpack the colourful history of the city, revealed though a network of fountains and bassins - sacred water sources that contrast the summer heat."

8. **12-natures-patterns.md** — the Archetype C two-paragraph top dek (53w + 54w)
   > "There is a certainty in the recurring rhythms of nature. The sequences of sun and moon. The steadfastness of the seasons, guaranteed to come and go. These constants in a world ever-changing offer reassurance – the first blossom of spring sparking feelings of joy and renewal – a sentiment echoed across the globe.
   >
   > Aman has long revelled in the beauty of nature, paying homage to its patterns through minimalist design, its bounty through nourishing cuisine, and its powerful healing properties through a holistic approach to wellness. This season, as signs of spring begin to appear, we celebrate nature's patterns and the exceptional environments that Aman calls home."

### How the top-of-page dek works (Archetypes C, D, E)

Rigid two-paragraph shape, 45–70 words each:

- **P1 — evocative, brand-free, fragment-heavy.** No "Aman". Sentence fragments do the lifting: *"Snapshots of golden hours. Long green walks and the warm summer sun. The salt of the ocean."* (16); *"Distant lands crowned by fire skies. The rapturous musical hum of desert sands wisping through the air."* (09); *"Moments of stillness, where the stresses of daily life are forgotten"* (27).
- **P2 — names Aman, states the mission.** Always ends on the formula **"This season / This year / This summer, as X…, we celebrate Y"**:
  - *"This season, as signs of spring begin to appear, we celebrate nature's patterns and the exceptional environments that Aman calls home."* (12)
  - *"This year, as the summer takes hold, we celebrate the enduring allure of our coastal hideaways and the way they encapsulate the season."* (16)
  - *"As summer rapture takes over, we celebrate the unforgettable places to come together this season and bask in moments of deep connection."* (13)
  - *"In 2023, as Aman marks 35 years of transformational travel, we celebrate the unique Aman journeys designed to enrich our lives and awaken our senses"* (22)

### Relationship to the headline

**The headline is harvested from a phrase inside the piece — and more often from the END than from the dek.**

- `01 Uncovering the city of heaven` ← from the *penultimate* paragraph: *"Marco Polo once described it as 'the City of Heaven'"*
- `06 Finding balance in Bali` ← from the *final* sentence: *"what we are feeling is balanced"*
- `41 A Timeless Beacon` ← from the *final* sentence: *"Aman Tokyo remains a timeless beacon"*
- `12 Nature's patterns` ← from the dek: *"we celebrate nature's patterns"*
- `26 A new dawn` ← from the dek: *"in this, travel's new dawn"*
- `05 In search of Shere Khan` ← from mid-body: *"in search of the Bengal Tiger"*

Headline form is always a **2–5 word noun phrase**, lower-case after the first word, no colon, no number, no "Best of". Where an SEO title diverges it is a bolt-on, and it always reads worse: `seo_title: New York City Travel Blog 2023 – Aman` for the piece headlined *"A jazzman takes flight"* (20).

---

## 4. MIDDLE ARCHITECTURE

### 4a. Long pieces have no subheadings — the spine is TIME

The twelve strongest narrative pieces carry zero headings. Movement is achieved entirely by **sentence-initial time-stamps**. `01-uncovering-the-city-of-heaven.md` runs a complete, unbroken diurnal ladder across 2,210 words:

> "It's dawn in Hangzhou…"
> "It's mid-winter when I visit."
> "The next day, at 5:30am, a short buggy ride through the resort's grounds brings me to Yongfu Temple."
> "Later on, the gentle morning sun casts a soft glow on the rows of simple wooden communal tables in the dining hall."
> "With a light drizzle beginning to fall, I seek refuge in a nearby teahouse, tucked away amid the woods, close to Lingyin Temple."
> "It's late afternoon when I arrive back at Amanfayun, the sky is still thick with creamy stacks of cumulus clouds."
> "The next morning, in the warmth of the sunlight streaming through the floor-to-ceiling windows at Amanfayun's main restaurant and bar, I feast on a traditional breakfast…"
> "On my last morning, I rise with the sun, catching a glimpse of it emerging from behind the landscape of clay tiled roofs."
> "I spend the afternoon in the Bath House…"
> "And so, on my final evening, long after the sun had set, I make my way back to the lake."

Same device, `37-seeking-harmony-in-the-hills-of-the-gods.md`:
> "The next morning, we rise and set off for nearby Goga Peak…"
> "At dusk, we venture down to Vinh Hy for a glimpse of daily life."
> "As the sun rises the next day, we head to the provincial capital of Ninh Thuan, Phan Rang."
> "On our last day, we turn inwards, setting off on a trek to the mountain village of the Raglai people…"

Same device, `02-city-after-blossoms.md`:
> "At the spa that evening, my therapist explains that Sen no Rikyu would place toothpicks made from kuromoji trees next to chagashi (tea sweets)."
> "When we next meet Chef Musashi, it is five o'clock in the morning and we are heading to Toyosu Fish Market."
> "On our final morning, as the blind opens to reveal a clear and crisp morning, the eager sun caresses the pale chestnut floors…"

**"On our/my last morning" or "On our final evening" is a near-mandatory penultimate-scene marker** — it appears in 01, 02, 06, 37.

### 4b. Where time is replaced by ALTITUDE

`21-pilgrimage-peaks.md` substitutes a **topographic ladder** for the diurnal one. Each transition is a spatial waypoint on an ascent-then-descent:

> "At the top of the tram the whole world spread out below us, cold and clear…"
> "At the boundary gate was a beacon checker that flashed from red to green to confirm you were transmitting a signal."
> "At the base of the ridge we strapped our skis to our packs, scrambled hand over hand in ski boots up an exposed outcropping of loose rock and sugar snow…"
> "At the saddle we stood well back from the overhanging, yacht-sized cornices."
> "We dove in, one after another."
> "We had the taste of it now."
> "And then it was over."

### 4c. Property-hopping transitions (multi-property narratives)

`07-adventures-in-southeast-asia.md` personifies the three countries as sisters and uses that as the section spine — no headings needed:
> "Laos is the least explored. She holds deep secrets and traditions that she whispers only to her visitors."
> "Cambodia, the peaceful sister, is the most eminent of the trio of countries."
> "The bravest sister is Vietnam. She's the one with the lust for life, and the big ideas."

Its physical transitions are transport beats:
> "An almost ineffable flight brings me to Siem Reap."
> "From Siem Reap, a short plane hop south and you're where you need to be."

`11-circular-journey-through-bhutan.md` numbers the lodges explicitly:
> "It's almost dusk as we arrive at the first of five Amankora lodges in the Himalayan kingdom."
> "It is with Nima, and our courteous and abstemious driver, Karma, that we make for Punakha the next day."
> "The journey to our third Amankora stop, Gangtey Lodge, is the most memorable."
> "This includes our next stop, Bumthang, where the 16-suite Aman awaits adjacent to the Wangdicholing Palace."
> "For many, Amankora's 24-room Paro Lodge is the launching-off point of a journey to the Land of the Thunder Dragon. For us, though … it is the grand finale."

### 4d. Geographic hopping in round-ups — a fixed set of connectors

Round-ups move between properties using a closed vocabulary of ~six connectors:

- *"In the Caribbean, tropical jungles, the marvels of the deep blue ocean and sun-kissed sands deliver endless hours of exploration at Amanera."* (09)
- *"On the other side of the world at Amanoi, set within the seas of Vinh Hy Bay in Vietnam, admire the rainbow coral reefs…"* (09)
- *"The pursuit for adventure continues in the Philippines at Amanpulo."* (09)
- *"Across the globe at Amanyara, kickstart your health regime via the Legends Program…"* (09)
- *"Skip across to the staggering natural beauty of Vietnam and the search for inner peace continues at Amanoi."* (09)
- *"From Asia to the coastlines of Europe, at Amanzoe, the natural environment also forms the basis for wellness."* (12)
- *"Across Asia in Cambodia, Japanese wellness traditions are further appreciated at Amansara…"* (12)
- *"Similarly, in Europe, on the untouched Aegean coastline, Amanruya offers on-the-water discovery by way of tailor-made sailing experiences."* (12)
- *"From the Crusoe-esque seas of the Caribbean, the healing wonders of Amanzoe borrow ancient callings from the wisdom of the gods."* (16)
- *"Then there's off grid Amanoi, Aman's magnificent and serene retreat in Vietnam."* (16)
- *"Meanwhile, in the Philippines, opportunities to come together are plentiful at Amanpulo."* (16)

### 4e. The pull-quote mechanic

**Pull-quotes are verbatim re-runs of the body copy, set as their own paragraph in double quotes, with elisions marked by `…` or `[…]`.** They are not new writing. Present in 21/50 files, 1–4 per piece, roughly every 3–5 body paragraphs.

Example pair from `06-finding-balance-bali.md` — body sentence:
> "A thin plume of frangipani smoke wafts towards us, incense from an offering to the spirits which inhabit this secret spot, given quite recently. A reminder that the secret of living is giving, and what we are feeling is balanced."

…re-run as a pull-quote with an elision bracket:
> "A thin plume of frangipani smoke wafts towards us, incense from an offering to the spirits [...]. A reminder that the secret of living is giving, and what we are feeling is balanced."

Example from `21-pilgrimage-peaks.md`, cut mid-sentence with a trailing ellipsis:
> "At the top of the tram the whole world spread out below us, cold and clear..."

**Critically: the two longest pieces (01 at 2,210w and 37 at 1,571w) use zero pull-quotes.** Pull-quotes are a mid-length device (roughly 400–1,400 words); at full essay length the prose is left alone.

### 4f. Subheading harvesting

`02-city-after-blossoms.md` carries three H3s — `Wood`, `Stone`, `Paper` — and they are lifted directly from a sentence inside the body:
> "The minimal, bright space is designed using the three foundational elements of Japanese design: wood, stone, paper."

Round-up headings are 2–5 word noun phrases and come in matched sets of 2–4:
- `Adventure into lost kingdoms` / `The joy of the great reset` (09)
- `Nature & wellbeing` / `Earth's natural beauty` / `Nourishing the soul` (12)
- `The alchemy of an intimate escape` / `A haven for the whole family` / `Soulful service` (13)
- `GREAT ESCAPES` / `INTO THE WILD` / `JOURNEYS OF A LIFETIME` (22)
- `Cultural riches` / `Earth's adventures` / `Signature journeys` (26)
- Single-word set: `Adventure` / `Island` / `Culture` / `Culinary` (35)

Section heads may carry a **5–8 word sub-dek** on the following line:
> `Earth's adventures` → *"The natural world through the eyes of Aman"* (26)
> `Signature journeys` → *"Unforgettable itineraries in regions unknown"* (26)

Property subheads in thematic round-ups are always `Property, Country`, case inconsistent: `Amanjiwo, Indonesia` / `Amanjena, Morocco` / `Aman Tokyo, Japan` (38); `Amanruya, turkey` / `AMAN VENICE, ITALY` / `AMANZOE, GREECE` / `ROSA ALPINA, ITALY` (33).

---

## 5. CLOSING MOVES

**Fundamental rule: the editorial ending and the CTA block are physically and tonally separate, and they never both appear in an Archetype A or B piece.** The 17 files containing the reservations boilerplate are all Archetype C/D/E. In a Meditation, the last thing on the page is a contributor bio; in a Visual Diary it is the line *"Chris and Alexandra split their time between New York and Paris."*

### The editorial endings — fifteen verbatim, classified

| # | File | Final editorial sentence(s) | Technique |
|---|---|---|---|
| 1 | 01 | "The poetic simplicity of its landscapes and the enduring charm of its cultural legacy unfolds like a classical painting that will continue to inspire artists and writers for centuries to come." | **Returns to the opening image and opens out.** Opening: "The surface of the lake is mirror flat, like a silent canvas." Closing: "unfolds like a classical painting". |
| 2 | 02 | "Now, I will observe the ritual of asaburo (morning bathing) before my Japanese breakfast, and a latté, arrives." | **Deliberate anticlimax.** After Fuji-san appears, the piece lands on "and a latté". |
| 3 | 37 | "Both extensions of their surroundings. Both leaving you open to introspection – and revelation." | **Fragment coda with anaphora.** Two verbless sentences; abstract noun as the last word. |
| 4 | 21 | "The smell of hamburgers on a grill." | **Sensory fragment, deliberately banal.** The piece ends on re-entry to civilisation, not on the summit. |
| 5 | 05 | "This daydreaming takes us into spiritual wellbeing while we wait for Shere Khan." | **Refused resolution.** The tiger of the title never appears; the quest is left open. |
| 6 | 06 | "A reminder that the secret of living is giving, and what we are feeling is balanced." | **Aphorism that lands the title word** ("balance"). |
| 7 | 04 | "That here, in the Venetian lagoon, one can exist in a little eddy outside of the flow, in a kind of mythic safe haven where all of history exists in the same moment, and yet no time is passing at all." | **Paradox / time-suspension.** |
| 8 | 15 | "As the light drives across the pink walls of the city like a sundial, hard lines creating an ambient movable shelter, with palm dates casting long shadows as life keeps moving, weaving in and out of the darkness and light, the wafts of jasmine or a felled lime keeping you centred in this landscape of contrasts." | **One unresolved run-on with no main clause.** Returns to the opening word ("contrasts"). |
| 9 | 18 | "'Some painters paint the same scene over and over again because it's the same but not the same every time. If I lived here, I would photograph Borobudur from the restaurant every day, it is that beautiful. Stripping away the choice of what you want to photograph is an act of becoming aware, of becoming mindful, to the ongoing moment.'" | **Hands the last word to the collaborator.** The writer disappears. |
| 10 | 20 | "…having a perfect coda to a day moving between art and myself, the world outside and the expanse of my personal interior." | **Self-referential musical term** ("coda") in a jazz piece. |
| 11 | 11 | "It's a significant bookend to an enlightening journey that has been more edifying than any novel." | **Explicit "bookend" metaphor**, naming its own structure. |
| 12 | 07 | "It isn't enlightenment per se; it is something more important – a small glimpse into the healing power of stillness." | **Negate-then-assert.** |
| 13 | 41 | "As the city too continues to transform all around, Aman Tokyo remains a timeless beacon. A guardian of Japan's cultural authenticity, timeless craftsmanship and enduring spirit for years to come." | **Repeats the headline verbatim + future-facing.** Brand-voice signature. |
| 14 | 03 | "'My favourite time to shoot was at the break of dawn, when the first rays of sunlight illuminated the village, and an ambient glow engulfed the valley. In the stillness of morning, there's an underlying energy of excitement for the promise of the day ahead and the enriching experiences it might hold.'" | **Ends on an unattributed photographer quote** (Archetype B signature). |
| 15 | 28 | "'I always search for beauty in everything I see. I really want my photography to make people feel something, not just see something.'" | Same — unattributed photographer quote as terminal line. |
| 16 | 23 | "'We visited in height of summer which meant benefiting from some of the most beautiful skies. As the light changed throughout the day so too did the architecture, seemingly changing form. At times the pavilions appeared translucent, as if floating.'" | Same. |
| 17 | 09 | "A private steam room, cold plunge pool and modern hammam with dedicated therapists on hand to offer treatments from dawn until dusk." | **No ending at all** — a verbless amenity list. Archetype C simply stops. |
| 18 | 13 | "…or create a seamless itinerary of exploration with dedicated villa hosts and butlers on hand around the clock." | Same — stops mid-service-list. |
| 19 | 16 | "The beauty of summer lies in the unknown - from the entrancing shores of Turkey which provide the perfect backdrop for a long summer romance to the impossibly white sands and remote beaches of Asia." | **Ends on a pull-quote**, not on body copy. |
| 20 | 27 | "Aman's dedicated event teams craft extraordinary, shared experiences and nights to remember, inspired by their unique settings." | **Brand-capability summary.** |

**Distribution:** of the 12 Archetype A pieces, **7 return to the opening image or the title word** (01, 06, 11, 15, 41, 04, 20), **3 open out without resolving** (05, 37, 07), and **2 undercut with a small physical detail** (02, 21). None resolves neatly. **None ends on the property.** None contains a call to action.

### The boilerplate CTA block — a separate, formulaic slab

Present in 17/50 files, always after the last editorial line, always three or four lines. The verbatim variants:

- *"No request is too great and no detail too small. To begin planning your next stay, contact our multi-lingual reservations team today."* → `Book now` → `Make an enquiry` (13, 16)
- *"No request is too great and no detail too small. To begin planning your next Aman adventure, contact our multi-lingual reservations team today."* → `Book your stay` → `Make an enquiry` (22, 39)
- *"No request is too great and no detail too small. To begin planning your stay at Aman Tokyo, contact our reservations team or check availability online."* → `Check availability` → `Make an enquiry` (41)
- *"No request is too great and no detail too small. We are also here to assist you before your trip begins."* → `Contact us` → `Tel: +65 3165 4865` → `Email: [email protected]` (38, 46)
- *"Aman's concierge team is on hand to answer questions, address special requests and ensure bookings – and, if necessary, cancellations – are managed smoothly and seamlessly."* → `Contact us` (26)
- *"Aman's dedicated team designs and delivers bespoke events of every scale, seamlessly managing every aspect of organisation and execution. Nothing is ever too ambitious. No detail is ever too small. Contact the Aman events team and make the extraordinary a reality."* → `Enquire now` (48)

The stock sentence is invariant: **"No request is too great and no detail too small."** Only the clause after it changes to match the page's topic.

After the CTA, one final optional slab: the **`AMAN SHOP` / `aman essentials` product card** (09, 12, 13, 16, 29, 38, 45).

---

## 6. BYLINE & CREDIT CONVENTIONS

### Placement and wording

The credit is the **first line of the body copy**, above the locator line, above everything.

**Canonical form:** `Photography by [Full Name] Words by [Full Name]` — photographer always first, no comma, no pipe, no separator at all. Verbatim instances:

- `Photography by Jerome Galland Words by Lauren Ho` (01)
- `Photography by Martin Bruno Words by Akiko Kurematsu` (02)
- `Photography by Bharat Sikka Words by Bandana Tewari` (05)
- `Photography by Jérôme Galland Words by Xerxes Cook` (06)
- `Photography by Alexander Ingham-Brooke Words by Chris Wallace` (04)
- `Photography by Jack Davison Words by Sala Elise Patterson` (20)
- `Photography by Andrew JacobsWords by Dan Q. Dao` (37 — run together, no space)
- `Photography by Ronan Gallagher Words by Luke Abrahams` (09, 13, 16)

**Documented variants:**
- Writer only: `Words by Daniel Scheffler` (07)
- Photographer only: `Photography by Chris Colls` (03, 17, 19, 23, 25)
- Interview credit: `Photography by Chris Colls Interview by Dean Kissick` (28)
- Guest columnist: `Written by Kyoko Sekine` (40) — "Written by", never "Words by"
- Location-of-shoot credit, no names: `Photographed at Amanjena, Morocco` (14)
- **Inverted order** — locator first, credit second: `Amangani, Jackson Hole, United States` then `Photography by Yannick Boissenot Words by David Page` (21)

**Locator line** always follows (or precedes) the credit, always `Property, [City,] Country`:
`Amanfayun, Hangzou, China` (01) · `Aman Tokyo, Japan` (02) · `Amanbagh & Aman-i-Khas, India` (05) · `Amanoi, Vietnam` (37) · `Amantaka, Laos Amansara, Cambodia Amanoi, Vietnam` (07, three run together).

**Footnote convention:** an inline asterisk in the body — *"a member of the Lao royal family.\*"* (07) — resolved at the very bottom, after the bios: `*Information correct at time of writing.` (07, 11)

### In-body attribution style

- Speech tags are minimal and inverted: *"'That is not a warm river,' said Whiteford."* (21) · *"'It is the leather walls,' Bianca Arrivabene says."* (04) · *"'Don't go down that way,' said Andrew"* (21)
- Local people get a **one-clause CV appositive** on first mention: *"blond-bearded Andrew Whiteford, naturalist, historian, and one of the most respected skiers in Jackson Hole"* (21) · *"Rambabu Meena, or Rambo for short, who has worked with Amanbagh for 16 years"* (05) · *"Poyo, who grew up in a village in the shadow of the hills and has been guiding Amanjiwo's guests around Magelang ever since it opened 25 years ago"* (18) · *"Nithakhong Somsanith, my new friend and a member of the Lao royal family"* (07)
- **Architects are always credited and always "the late":** *"the late Ed Tuttle"* (18, 19, 25, 35, 42) · *"the late Kerry Hill"* (41) · *"visionary Filipino architect, the late Francisco Mañosa"* (17) · *"the great Filipino architect Francisco 'Bobby' Mañosa"* (35) · *"Jean-Michel Gathy of Denniston"* (35)
- **Epigraph block quotes** sit alone with the attribution on the next line, prefixed by a hyphen or em-dash: `"If you truly love nature you will find beauty everywhere."` / `- Vincent Van Gogh` (12). Others used: `— Charles E Burchfield` (34), `– Ed Tuttle` (42), `– Carl Jung` (38), `- Russell Norman` (48), `– Georges Duhamel` (35), `– Rumi` (43), `– Takahama Kyoshi` (50), `- Adam H. Graham` (10).

### Contributor bios — three quoted in full

All bios are third person, full name first, 44–95 words, and follow the same three-beat template: **(1) nationality/base + role → (2) what characterises the work → (3) where it has appeared / who they've worked for.**

**Bio 1 — photographer, 44 words** (`01-uncovering-the-city-of-heaven.md`; reused verbatim in 06, 11, 18):
> "Jérôme Galland is a French photographer specializing in travel and architecture. Renowned for his story-telling and textured imagery that transport and inspire, his work has featured in publications such as Architectural Digest, while collaborations include luxury designers such as Hermès and Pierre Yovanovitch."

**Bio 2 — writer, 70 words** (`01-uncovering-the-city-of-heaven.md`):
> "Lauren Ho is a South African-born freelance travel journalist and author who travels the globe covering luxury travel, design and architecture. She is the European Academy Chair for the World's 50 Best Hotel Awards, the contributing travel editor at Wallpaper* and Country & Town House, and regularly contributes to a range of international publications including Condé Nast Traveller, Harper's Bazaar, House & Garden, Robb Report and the Telegraph among others."

**Bio 3 — writer, 68 words** (`21-pilgrimage-peaks.md`):
> "David Page is an award-winning journalist who has written for several US-national publications including the Discovery Channel, Los Angeles Times Magazine, The New York Times and Outside. His series on decision-making in avalanche terrain, The Human Factor, was a finalist for the 2015 National Magazine Award. A collection of David's stories of exploration have also been anthologised in Travel Stories from Around the Globe, edited by National Geographic Traveller."

Two further reference bios showing the range — the personal-life close (`37`):
> "Dan Q. Dao is a culture and travel writer who splits his time between Ho Chi Minh and New York City. His work can be found in the New York Times, Condé Nast Traveler, GQ, Paper, and more. Beyond writing, he's the founder of District One Studios, a NYC-based media consultancy for food and drink brands."

…and the Archetype B boilerplate, byte-identical in 03, 17, 19, 23, 25, 28:
> "New York based fashion photographer, Chris Colls, developed his creative expression through his interest in photography, art, and architecture which he continues to pursue with a relentless passion. Chris' imagery and artistic vision have contributed to internationally renowned fashion publications such as Interview Magazine & Vogue. He works with many established luxury brands, and his celebrity collaborations includes actors, musicians and models from across the globe."
>
> "Australian born model and artist, Alexandra Agoston, has graced the covers of Vogue and Harper's Bazaar. After being scouted walking down the streets of Paris, Alexandra made her runway debut for Christian Dior by John Galliano. She has since worked alongside some of the industry's most respected creatives, as the muse of Jean Paul Gaultier and Comme des Garçon. Alexandra is an ambassador for Parley, an organization taking action to protect our oceans."
>
> "Chris and Alexandra split their time between New York and Paris."

Bios never contain: an email, a social handle, a website, a hometown-of-birth beyond nationality, or the word "passionate about travel".

---

## 7. THE CARD / BLURB FORMAT

### Anatomy of one card — three stacked lines

Measured across **161 complete three-part cards** in the corpus:

| Line | Content | Word count |
|---|---|---|
| **1. LABEL / kicker** | Place, date, series, or category | **1–6 words, mean 2.7** |
| **2. TITLE** | Property name or offer name | **1–8 words, mean 3.0** |
| **3. BODY** | One or two sentences | **20–97 words, mean 38.7, median 35** |

The body distribution is bimodal:
- **Destination card: 20–30 words**, one sentence. Present tense. Opens on a **participial or prepositional phrase**, never on the property name — the property name lands mid-sentence.
- **Offer card: 35–55 words**, two sentences. Opens with an imperative or a `Stay for X … and enjoy Y` construction. Ends on a concrete inclusions list.
- Only ~10 cards exceed 60 words; these are the lead card in a section.

### The four label types

**(a) Geographic** — `PALAWAN, THE PHILIPPINES` · `NINH THUAN, VIETNAM` · `CANYON POINT, UTAH, USA` · `Porto Heli, Greece` · `MOYO ISLAND, INDONESIA`
**(b) Date/validity** — `UNTIL 30 JUNE 2023` · `06 APRIL - 10 MAY / 16 - 26 MAY 2023` · `Until 31 March 2026` · `selected dates throughout 2023` · `FROM 01 TO 09 APRIL 2023` · `UNTIL 31 MARCH 2024`
**(c) Series + date** — `MEDITATION | FEBRUARY 2023` · `Meditation | August 2022` · `Meditations I June 2022` (the pipe mis-set as a capital I; preserved as-is across two files)
**(d) Category** — `AMAN SHOP` · `aman essentials` · `AMAN FINE FRAGRANCE` · `ACCESSORIES` · `SKINCARE` · `Exclusive Offer` · `Wellness` · `Experience` · `Accommodation` · `the destination` · `ENHANCE YOUR JOURNEY`

**Case is deliberately unstable.** Within a single file (13) the labels run `amanzoe`, `Amangiri`, `amanera`, `amandari`, `amanoi`, `Amanjena`, `Amanyara`, `amanpulo`, `amanwana`. All-caps, Title Case and all-lowercase coexist on the same page. A reproducer should not normalise this.

**Label/title order flips by grid type:** location-first for destination grids (`PALAWAN, THE PHILIPPINES` / `Amanpulo`, file 09); property-first for seasonal grids (`Amanzoe` / `Porto Heli, Greece`, file 12).

**Two-line cards** (label + title, no body) exist for pure property lists: `Bangkok, Thailand` / `Aman Nai Lert Bangkok` (24, 31, 14).

**Truncated "Read more" cards** end mid-sentence on a literal ellipsis — a distinct, third form used only in Archetype A card sections.

### Ten complete cards, verbatim

**1.** `09-spirit-of-adventure.md` — destination card, 33-word body
> PALAWAN, THE PHILIPPINES
> Amanpulo
> Blissfully marooned in the Cuyo Archipelago of northern Palawan in the Philippines, Amanpulo's tropical paradise is lapped by calm clear seas ideal for water sports, while sandy tracks lead to deserted coves and jungle-clad lookouts.

**2.** `09-spirit-of-adventure.md` — destination card, 34-word body
> CANYON POINT, UTAH, USA
> Amangiri
> Amangiri blends into untouched red-rock country, over 900 acres of the vast and majestic Colorado Plateau, the original Wild West. In this desert landscape of canyons, mesas, ridges and gorges, explore adventure excursions by air, bike, boat or on horseback.

**3.** `16-spirit-of-summer.md` — destination card, 22-word body (the short end)
> BODRUM, TURKEY
> Amanruya
> Amanruya rests amid olive groves and cypress trees on the Bodrum Peninsula's serene north coast, with turquoise Aegean lapping the resort's private pebble beach.

**4.** `12-natures-patterns.md` — seasonal card, property-first, 27-word body
> Amanzoe
> Porto Heli, Greece
> Reopening for the season on 1 April 2023, Amanzoe's Peloponnese peninsula flourishes in spring, when the scent of wildflowers and herbaceous plants fills the air.

**5.** `12-natures-patterns.md` — dated offer card, 36-word body
> 06 APRIL - 10 MAY / 16 - 26 MAY 2023
> Amanzoe Optimal Living Mindfulness Retreat
> Amanzoe's five-day Optimal Living Mindfulness Retreat offers guests a comprehensive programme of mindfulness, breathwork and meditative movement classes, equipping participants with the tools to overcome mental barriers and obstacles in everyday life.

**6.** `12-natures-patterns.md` — dated offer card, 31-word body
> UNTIL 31 OCTOBER 2023
> Romantic Escape at Amanruya
> Celebrate your love with a three-night break in Bodrum including a complimentary room upgrade, daily breakfast, a three-course romantic dinner, a 50-minute massage for two and more.

**7.** `39-spirit-aman.md` — heritage card, 44-word body
> AMANSARA , cambodia
> The edge of Angkor Wat
> Once a residence for guests of the King, Amansara is a masterpiece of 1960's New Khmer architecture. Harnessed by a tree-lined canopy, the resort's Suites, gardens and hidden pool serve as a magnificent backdrop for discovering Cambodia's historic riches, with exclusive access to Angkor, the world's largest temple complex.

**8.** `44-the-wonders-of-aman.md` — experience card, 38-word body
> AMANKORA, BHUTAN
> The Ultimate Amankora Journey
> The 14-night Ultimate Amankora Journey charts a unique guided path through Bhutan calling at all five lodges. Experience dramatic mountain passes and forested wilds, admire arts, crafts and architecture, learn of local ways of life and savour spiritual encounters along the way.

**9.** `34-aman-private-villas.md` — villa offer card, 40-word body
> Amanyara Villa Experince
> Caribbean shoreside escape
> With views of the ocean or direct access to a sublime stretch of sugar-white beach, Amanyara's Villas bring a perfect balance of spaciousness and privacy, with dedicated staff to ensure every stay runs seamlessly. Book a three-bedroom villa or above and the third night is complimentary.

**10.** `05-in-search-of-shere-khan.md` — truncated "Read more" card
> MEDITATION | FEBRUARY 2023
> Beyond the palms
> As Aman celebrates its 35th year, fashion photographer Chris Colls travels across the globe, capturing the brand's most iconic destinations as they've...

Two more of the truncated form, for the pattern:

> Meditation | August 2022
> Mist and mysticism in Borobodur
> Join Webby-honoured editor Xerxes Cook and celebrated French photographer Jérôme Galland as they uncover Central Java's cultural heartland from...

> Meditation | January 2023
> A pilgrimage to the peaks
> Join French photographer Yannick Boissenot and American adventure author David Page as they set out on ski mountain pilgrimage through the Grand Teton...

Note the recurring **"Join [honorific] [name] and [honorific] [name] as they …"** construction — the standard opener for a Read-more blurb, distinct from the on-page standfirst which uses "In the latest of Aman's Meditations…".

### Card-body syntax rules observed

- **Never opens with the property name.** Always a participial (`Blissfully marooned…`, `Basking on…`, `Backed by jungle…`, `Claiming a spectacular stretch…`, `Resting on…`, `Set above…`, `Overlooking…`, `Soundtracked by…`, `Surrounded by…`) or a prepositional phrase (`On Sri Lanka's sun-drenched south coast…`, `In the foothills of the Tetons…`, `Beside Ago Bay…`).
- **No second sentence in a 20–30 word destination card.** One sentence, one comma-spliced clause, done.
- **Offer cards always end on inclusions**: *"…daily breakfast, a three-course romantic dinner, a 50-minute massage for two and more."*
- **Numbers are always specific**: `18,000-acre`, `900 acres`, `17 luxury guest tents`, `52-metre sailing yacht`, `14-night`, `2,000-mile shoreline`, `86 Bengal tigers`, `30-metre swimming pool`.
- **The same card body is reused verbatim across files.** `Amanyara`'s blurb — *"Basking on the secluded shores of an 18,000-acre nature reserve, Amanyara's lush tropical pavilions and villas overlook half a mile of white sand beaches and the turquoise waters of Providenciales' North West Point Marine National Park."* — appears in 09, 16 (trimmed) and 30 (trimmed). Cards are a reusable component library, not fresh writing.

---

## 8. QUICK-REFERENCE RULES FOR A REPRODUCER

1. Decide the archetype first — prose and cards are inversely proportional and never balanced.
2. Credit line above everything: `Photography by X Words by Y`, photographer first, no punctuation between.
3. Locator line second: `Property, [City,] Country`.
4. Open on a time-stamp, a sensory scene, a proverb, a deep-time fact or an aphorism. Never a question, never an imperative, never "Aman".
5. In a long piece, use no subheadings; use time-stamps as the spine, ending with "On our last morning…".
6. Pull-quotes are copy-pasted body sentences, 2–4 per piece, only in the 400–1,400 word range.
7. End on an image, a paradox, an anticlimax or a collaborator's quote. Never on a CTA, never on the property.
8. Put the standfirst **after** the story.
9. Bios last, third person, 44–95 words, three-beat template.
10. Cards: label 3 words / title 3 words / body 35 words. Body never starts with the property name.
