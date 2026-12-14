# Measured style spec

Every number here was computed from the distillation corpus: the 50 highest-ranked
English articles on aman.com/stories, crawled 2026-08-13. 26,388 words of long-form
prose and 21,396 words of card copy, 47,784 words in total.

Bands are the **10th–90th percentile of per-article measurements**, not a pooled
average. That distinction matters: pooling across articles inflates variance and
produces targets no single real article can hit. Every band below was validated by
running `scripts/aman_style_check.py` over the corpus itself — 26/26 long-form
samples and 27/27 card samples pass with zero failures.

## Two registers, not one

The single most important quantitative finding is that Aman writes in **two
measurably different registers**, and using the wrong one is the fastest way to
sound off-brand.

| | Long-form editorial | Card / short-form copy |
|---|---|---|
| Median sentence length | 19.8 words | 24.0 words |
| Sentences ≤ 8 words | 10.1% | 1.9% |
| Sentences ≥ 30 words | 21.0% | 28.6% |
| Exclamation marks | 0 | 0 |
| Question marks | 0 (median) | 0 (absolute) |
| First-person "I" | 8.7 /1000w | 1.2 /1000w |
| "guests" | 1.3 /1000w | 4.7 /1000w |
| Words per paragraph | 59.9 | 45.9 |

Long-form prose is **rhythmic**: it alternates long, subordinate-heavy sentences
with very short ones, and one sentence in ten is eight words or fewer. Card copy is
**smooth**: sentences run longer and more evenly, short sentences almost vanish, and
the percussion disappears entirely. Card copy is also where the brand speaks in the
third person about "guests"; long-form is where a named writer says "I".

## Long-form targets

| Measure | p10 | Median (aim here) | p90 |
|---|---|---|---|
| Article length (words) | 416 | 810 | 1,373 |
| Paragraphs per article | 7 | 13.5 | 20 |
| Words per paragraph | 47 | 60 | 74 |
| Sentences per article | 18 | 36 | 81 |
| Mean sentence length | 16.7 | 20.7 | 27.2 |
| Median sentence length | 15 | 19.8 | 24 |
| Sentence-length SD | 7.5 | 9.9 | 12.5 |
| 90th-percentile sentence | 28 | 33.5 | 40 |
| Sentences ≤ 5 words | 0% | 2.4% | 11.1% |
| Sentences ≤ 8 words | 0% | 10.1% | 19.2% |
| Sentences ≥ 30 words | 8.0% | 21.0% | 38.9% |
| Sentences ≥ 40 words | 0% | 4.2% | 13.9% |
| Fronted-adverbial openings | 10.2% | 18.7% | 28.6% |
| -ly adverbs | 4.1 /1000w | 8.0 | 12.7 |
| Passive constructions | 1.4 /1000w | 4.7 | 7.8 |
| Parenthetical dashes | 0 /1000w | 3.6 | 8.3 |
| Semicolons | 0 /1000w | 0 | 3.0 |
| Consecutive same-word openers | 0% | 3.9% | 6.5% |

## Card-copy targets

| Measure | p10 | Median (aim here) | p90 |
|---|---|---|---|
| Words per card body | 29 | 46 | 63 |
| Mean sentence length | 20.3 | 25.4 | 27.5 |
| Median sentence length | 19 | 24 | 27.5 |
| Sentence-length SD | 7.4 | 9.4 | 11.9 |
| Sentences ≤ 8 words | 0% | 1.9% | 9.1% |
| Sentences ≥ 30 words | 11.1% | 28.6% | 43.5% |
| Fronted-adverbial openings | 6.1% | 20.3% | 33.3% |
| -ly adverbs | 4.7 /1000w | 8.3 | 13.0 |
| Parenthetical dashes | 0 /1000w | 4.0 | 9.9 |

## Sentence-length distribution to reproduce

Long-form prose, share of all sentences:

```
 1-5 w   4.0%  ██
 6-10 w 13.1%  ██████
11-15 w 19.6%  █████████
16-20 w 18.0%  █████████
21-25 w 16.1%  ████████
26-30 w 12.5%  ██████
31-40 w 11.5%  █████
41+  w  5.2%  ██
```

Roughly a third of sentences sit in the 11–20 word band, a sixth run past 30 words,
and one in twenty-five is five words or fewer. A draft where almost everything lands
between 15 and 25 words reads competent and sounds nothing like Aman.

## Punctuation house style

- **Parenthetical dashes are spaced en dashes ( – ), not em dashes.** In the corpus:
  86 spaced en dashes against 7 spaced em dashes in prose; 102 against 2 in cards.
  This is British publishing convention and it is consistent.
- **Curly apostrophes and quotation marks** throughout (’ ‘ ’ “ ”).
- **Semicolons are rare** — median zero per article. Colons are similarly scarce.
- **No exclamation marks in any of the 50 articles**, in either register.
- **Question marks**: zero in 21,561 words of card copy. In long-form, seven
  across 26,388 words, and every one of them is the narrator's own reflection or a
  reported sound — never a question put to the reader. See `01-voice-dna.md`.

## Fronted adverbials

About one sentence in five opens with a preposition or subordinator rather than its
subject: *In*, *At*, *From*, *With*, *Across*, *Along*, *Beyond*, *As*, *When*,
*Having*. This is the corpus's most characteristic syntactic habit — it places the
reader in a location or a moment before telling them what happens there.

Most common sentence-opening words in long-form prose:
`the (137), a (56), in (55), we (37), it (36), I (34), at (33), as (30), this (22), from (19)`

## How to use the checker

```bash
python3 scripts/aman_style_check.py draft.md                # long-form
python3 scripts/aman_style_check.py draft.md --mode card    # card copy
python3 scripts/aman_style_check.py draft.md --verbose      # show passes + flagged sentences
python3 scripts/aman_style_check.py draft.md --json         # machine-readable
```

Exit code is 0 when nothing fails, 1 otherwise, so it can gate a publishing pipeline.

A FAIL means the draft breaks a rule the corpus never breaks. A WARN means it falls
outside the range real Aman articles occupy — sometimes defensible, always worth a
second look. Do not chase every WARN to zero: real Aman articles carry two or three.
