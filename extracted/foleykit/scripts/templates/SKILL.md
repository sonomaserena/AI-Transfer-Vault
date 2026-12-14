---
name: foleykit-sounds
description: Pick, render and place CC0 sound effects synthesised in code - interface sounds (soft, glass and mechanical sets), seamless nature and machine ambience loops, sci-fi and trailer effects - with measured timing to land them on a cut. Use when a video, product demo, game or web app needs a sound effect or a background loop.
---

# foleykit sounds

__COUNT__ sound effects made in code by foleykit (__REPO__). Every sound is CC0: use it anywhere, no credit needed.
Nothing is sampled, so a sound can be re-rolled (`seed`), re-pitched and stretched with parameters.

## Get a sound

Install once (Python 3.10+):

```bash
pip install "git+__REPO__"
```

Then:

```bash
foleykit find rain on a tin roof                # search descriptions, tags and use cases
foleykit list --pack ui --tag glass             # browse
foleykit render ui.glass_success --out success.wav
foleykit render nature.rain --loop --set duration=30 --out rain.wav      # seamless loop
foleykit render trailer.impact --seed 4 --set pitch=-3 --out hit.wav     # another take, lower
foleykit catalog --out catalog.json             # the catalogue as JSON
```

Without installing, every default render is also on the web: `__SITE__/audio/<id>.mp3`.

## Choose

1. Search with `foleykit find <words>` (or grep `catalog.md` in this folder), then match the moment to `use when`.
2. Prefer one UI set (`soft`, `glass` or `mechanical`) for a whole app, so the sounds feel like one family.
3. For background, use a loop (`loop: yes`) and render it at least as long as the scene with `--set duration=N`.

## Place it on the picture

`catalog.json` gives three times per sound, in seconds from the start of the file:
`onset` (first audible), `peak` (loudest moment), `end` (faded out).

- A hit, click or impact should peak on the cut: start the file at `cut_time - peak`.
- A riser, swell or whoosh builds into the cut: also align its `peak` with the cut.
- Leave `end - peak` of room after the cut before the next sound of the same kind.

## Level

Every sound is rendered to about -16 LUFS (its loudest 400 ms), true peak at most -1 dBTP; very short clicks
stay quieter because of the peak limit. Under speech or music start around -12 dB for effects and -20 dB for
ambience loops, then adjust by ear.

## Catalogue

Every sound with its description, use cases, length and peak time is in `catalog.md` next to this file
(`catalog.json` has the same data plus onset, end and loudness). Read only the pack you need.

__INDEX__
