# foleykit

Sound effects written as code. There are no samples in this repository: every
sound is computed from noise and oscillators, so it can be re-pitched,
stretched and re-rolled with a number. Every rendered sound is CC0.

335 sounds in four packs:

| Pack | What is in it |
|---|---|
| `ui` (106) | Interface sounds in three matching sets, `soft`, `glass` and `mechanical`, with the same roles in each (click, toggle, hover, success, error, notification ...) |
| `nature` (110) | Seamless ambience loops (rain, wind, water, fire, insects, birds, places) and one-shots (thunder, splashes, footsteps) |
| `mecha` (109) | Machine and engine loops, metal, robots, electricity and sci-fi |
| `trailer` (10) | Whooshes, hits, risers and drops for film cuts |

**[Listen to every sound](https://rudqlsdla.github.io/foleykit)** · [catalog.json](https://rudqlsdla.github.io/foleykit/catalog.json) · [agent skill](https://rudqlsdla.github.io/foleykit/skill.zip)

## Use it

### In a web app (shadcn)

```bash
npx shadcn add https://rudqlsdla.github.io/foleykit/r/ui-glass-click.json      # one sound + a tiny Web Audio player
npx shadcn add https://rudqlsdla.github.io/foleykit/r/use-sound.json           # optional React hook
npx shadcn add https://rudqlsdla.github.io/foleykit/r/ui-glass-all.json        # a whole set
```

```tsx
import { useSound } from "@/hooks/use-sound"
import { uiGlassClick } from "@/lib/sounds/ui-glass-click"

const [play] = useSound(uiGlassClick, { volume: 0.6 })
<button onClick={() => play()}>Save</button>
```

Short sounds are embedded in the file. Loops and long sounds are fetched from the site, so your bundle stays small.

### From Python or the command line

```bash
pip install "git+https://github.com/rudqlsdla/foleykit"
```

```python
import foleykit

audio = foleykit.render("mecha.metal_groan", seed=3, duration=4.0, pitch=-5)
foleykit.save(audio, "groan.wav")

loop = foleykit.render("nature.rain", loop=True, intensity=0.8)  # seamless
```

```bash
foleykit find rain on a tin roof            # search descriptions and use cases
foleykit list --pack ui --tag glass
foleykit render trailer.impact --seed 7 --set pitch=-3 --out impact.wav
foleykit render nature.rain --loop --set duration=60 --out rain.wav
foleykit export --out sounds                # every sound as WAV
foleykit catalog --out catalog.json         # descriptions, timing, loudness
```

### With an AI agent

The agent skill (`skill.zip`) lists every sound with when to use it, and how to place it on a cut: each record in
`catalog.json` has `onset`, `peak` and `end` in seconds, so a hit can be started at `cut - peak`. Unzip it into your
agent's skills folder (for Claude Code: `~/.claude/skills/`).

### All files at once

Every sound as 24-bit WAV is attached to each [GitHub release](https://github.com/rudqlsdla/foleykit/releases).

## Why code instead of files

- **Endless takes.** On noise-based sounds a new `seed` is a new performance, so repeats do not fatigue. Tuned interface sounds stay consistent on purpose: change `pitch` instead.
- **Real parameters.** Duration, intensity and pitch change the synthesis, not a stretched recording.
- **Seamless loops.** Ambience renders to any length and repeats without a seam.
- **Clear rights.** Nothing was recorded or sampled, so no sound library licence comes along with it.
- **Even loudness.** Every sound is rendered to about -16 LUFS (loudest 400 ms) with a true peak of at most -1 dBTP.

## Add a sound

A sound is one function in `src/foleykit/packs/`. It receives a random generator
and returns mono or stereo samples. The same seed must give the same audio.

```python
@sound("ui", "Short descending blip", ("button",), use_when=("a list item is removed",))
def blip(rng, duration=0.12, pitch=0.0):
    frequency = 900 * core.semitones(pitch) * np.exp(-core.timeline(duration) * 6)
    return core.sine(frequency, duration) * core.decay(duration, 0.03)
```

`variant(...)` registers a second sound from the same recipe with other settings, when those settings make a sound
people hear as different. A test rejects variants that differ less than a new seed would.

Please do not recreate a recognisable sound from a film, game or brand, and do
not name sounds after them. Sounds that are distinctive to a product can be
protected even when they are rebuilt from scratch.

## Quality

`pytest` checks every sound for level, true peak, clicks at the end, repeatability, loop seams, metadata, where its
energy sits, and that variants really differ. Measurements cannot tell you whether a sound is good, so samples are
reviewed by ear before a release (`scripts/build_reel.py`).

The code was written with AI assistance (Claude Code).

## Removal requests

If a sound here resembles a sound you own or that is distinctive to your product, open an issue titled
"Removal request" with the sound id and what it resembles. It will be removed or changed.

## Licence

Code: [MIT](LICENSE). Sounds you render: [CC0](LICENSE-SOUNDS.md), free for any
use with no credit required.
