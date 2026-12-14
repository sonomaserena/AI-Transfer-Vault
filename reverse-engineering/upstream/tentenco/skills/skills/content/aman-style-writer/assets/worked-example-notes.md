# Notes on the worked example

`worked-example.md` is an original piece written to this skill from scratch, for a
**fictional property** (Sonalu, on Portugal's Alentejo coast). Nothing in it
describes a real hotel. It exists to prove the rules transfer to a brand that is
not Aman — which is the point of having the skill at all.

It is deliberately kept as clean prose with no commentary inside the file, so it can
be fed straight to the checker.

## How it scores

```
871 words, 43 sentences, 15 paragraphs
0 fail, 2 warn
```

Two warnings is the right answer, not a defect. Real articles from the corpus
carry two or three each. A draft tuned to zero warnings has usually been sanded
into something more regular than anything Aman actually publishes.

The two warnings here are `passive constructions: 9.2/1000w` — inflated by the
contributor bios, where "has been published" is the correct register — and
`type-token ratio 0.447` against a 0.46 floor, which is what happens when a piece
stays on one coastline for 871 words.

## Which rules it is demonstrating

| Rule | Where |
|---|---|
| Credit line first, photographer first, no punctuation between | Line 1 |
| Locator line `Property, Region, Country` | Line 3 |
| Opens on a time-stamped sensory scene, no brand name | "It is an hour before dawn…" |
| Long sentence, then a very short one | 54-word cliff sentence → "Nothing moves." |
| Intensifier attaches to the world, never the property | The coast is enormous; the building merely "turns its shoulder" |
| Luxury described, not asserted | Stone, spring water, silence, the roofline held below the dune grass |
| Architect credited as "the late" | "the late Amadeu Pinto" |
| Local people as named individuals with a one-clause CV | "Dona Maria Fonseca… a knife she has had for thirty-one years" |
| Time-stamps carry the structure, no subheadings | "I have come here in February" → "At seven" → "Later that morning" → "In the afternoon" → "On my last morning" |
| Near-mandatory penultimate marker | "On my last morning…" |
| Silence "interrupted only by" one small named sound | "interrupted only by the occasional knock of the pipes" |
| Specific numbers | ninety kilometres, four hundred metres, eleven houses, thirty-eight degrees |
| Generic "you" meaning *one*, never a prospect | "You notice this on the second day rather than the first." |
| Ending refuses to resolve and undercuts with the banal | "the coast has given me a man with a bucket" |
| Standfirst at the FOOT, third person | Penultimate paragraph |
| Bios last, third person, three-beat template | Final two paragraphs |
| No CTA anywhere in a bylined piece | — |
| Zero exclamation marks, zero reader-addressed questions | — |

## One thing the checker got wrong

The first draft failed on `hurry`, from the phrase *"the patience of something that
has never once been in a hurry"*. That is a literary use; the banned entry targets
`Hurry — book now`. Word-list matching cannot tell them apart.

This is worth knowing about the tool generally: **the list flags, the writer
judges.** A FAIL is a prompt to look, not an automatic rewrite. The line was
changed to "never once been hurried" because the demo file should pass cleanly,
not because the original was wrong.
