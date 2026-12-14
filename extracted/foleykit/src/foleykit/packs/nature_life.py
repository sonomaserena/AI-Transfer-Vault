"""Birds, frogs and insects. These are generic voices, not any particular species' recorded song.

The ambiences loop: render(name, loop=True).
"""
from __future__ import annotations

import numpy as np
from scipy import signal as sg

from .. import core
from ..registry import sound
from . import nature_kit as kit

PACK = "nature"


# ---------------------------------------------------------------- birds
def _note(seconds, start, end, wobble=0.0, rate=0.0, overtone=0.12):
    """One sung note: a glide from start to end Hz with optional fast vibrato."""
    n = core.samples(seconds)
    hz = np.geomspace(start, end, n)
    if wobble:
        hz = hz * (1 + wobble * np.sin(2 * np.pi * core.phase(rate, seconds)))
    tone = core.sine(hz, seconds) + overtone * core.sine(hz * 2, seconds)
    return tone * np.hanning(n)


def _gap(seconds):
    return np.zeros(core.samples(seconds))


def species(g, low=2200, high=5200, style=None):
    """Draw a made-up bird: a pitch, a style and a phrase shape. Returns song(rng) -> mono phrase.

    Rising glides are kept short (under ~45 ms) or small, as real ones mostly are.
    """
    base = float(kit.log_uniform(g, low, high))
    style = int(g.integers(0, 4)) if style is None else style
    notes = int(g.integers(3, 8))
    length = float(g.uniform(0.04, 0.12))
    fall = float(g.uniform(0.65, 0.95))

    def song(r):
        parts = []
        b = base * r.uniform(0.95, 1.05)
        if style == 0:  # a run of falling chirps
            for _ in range(notes + int(r.integers(-1, 2))):
                parts += [_note(length * r.uniform(0.8, 1.2), b * 1.3, b * fall), _gap(r.uniform(0.04, 0.1))]
        elif style == 1:  # a trill: many very short notes
            for _ in range(notes * 3):
                parts += [_note(0.022, b * 1.12, b * 0.92), _gap(0.03)]
        elif style == 2:  # a few clear whistles, flat or falling
            for _ in range(max(2, notes // 2)):
                start = b * r.uniform(0.9, 1.1)
                parts += [_note(r.uniform(0.12, 0.3), start, start * r.uniform(0.75, 1.02), 0.015, 7.0, 0.05),
                          _gap(r.uniform(0.08, 0.2))]
        else:  # a warble: fast vibrato
            parts += [_note(r.uniform(0.3, 0.8), b, b * r.uniform(0.9, 1.0), 0.08, r.uniform(30, 45))]
        return np.concatenate(parts)

    return song


def chorus(g, duration, rate, voices, low=2200, high=5200, gain=(0.05, 0.25)):
    """Several made-up species singing at random, `rate` phrases per second in all."""
    songs = [species(g, low, high) for _ in range(voices)]
    return core.scatter(g, duration, rate, lambda r: songs[int(r.integers(0, len(songs)))](r),
                        lambda r: r.uniform(*gain))


@sound(PACK, "Birds singing in the morning, many small songbirds", ("birds", "animals", "morning", "ambience"),
       loopable=True, use_when=("a spring morning in a garden or park", "a cheerful wake-up or new-day scene"))
def songbirds(rng, duration=12.0, intensity=0.6):
    def side(g):
        air = kit.bed(g, duration, 150, 1200) * 0.03
        return air + chorus(g, duration, 2.0 + 3.0 * intensity, 6)

    return core.reverb(core.spread(rng, side), 1.2, 0.25, rng, tone=6000)


@sound(PACK, "Distant birds calling across a valley", ("birds", "animals", "distant", "ambience"), loopable=True,
       use_when=("a wide landscape or valley view", "a calm, open and peaceful mood"))
def distant_birds(rng, duration=12.0, intensity=0.5):
    def side(g):
        air = kit.bed(g, duration, 100, 900) * 0.04 * kit.gusts(g, duration, 0.15, 0.5)
        return air + core.lowpass(chorus(g, duration, 0.6 + 0.8 * intensity, 4, 1800, 4000), 3500) * 0.6

    return core.reverb(core.spread(rng, side), 2.5, 0.8, rng, tone=3000)


@sound(PACK, "A small bird chirping a short call", ("birds", "animals", "one-shot", "chirp"),
       use_when=("a bird landing nearby", "a light, cute or hopeful accent"))
def bird_chirp(rng, duration=1.6, pitch=0.0):
    sing = species(rng, 3000 * core.semitones(pitch), 4200 * core.semitones(pitch), style=0)
    phrase = sing(rng)[: core.samples(0.9)]
    track = core.blank(duration)
    core.place(track, phrase, 0.02)
    return kit.settle(core.reverb(track, 0.6, 0.2, rng, tone=7000), 0.3)


def hoot(g, base, seconds):
    """An owl-like hoot: a soft round tone that sags a little, with breath."""
    n = core.samples(seconds)
    hz = base * np.linspace(1.02, 0.95, n)
    tone = core.sine(hz, seconds) + 0.2 * core.sine(hz * 2, seconds) + 0.05 * core.sine(hz * 3, seconds)
    breath = core.bandpass(core.white(g, seconds), base * 1.5, base * 4) * 0.05
    shape = np.minimum(np.linspace(0, 1, n) / 0.15, 1) * np.minimum(np.linspace(1, 0, n) / 0.35, 1)
    return (tone + breath) * shape ** 1.5


def owl_call(g, base):
    """A hoo ... hoo-hoo-hooo phrase."""
    parts = [hoot(g, base, g.uniform(0.35, 0.5)), _gap(g.uniform(0.35, 0.6))]
    for _ in range(int(g.integers(1, 3))):
        parts += [hoot(g, base, 0.18), _gap(0.12)]
    parts.append(hoot(g, base, g.uniform(0.5, 0.8)))
    return np.concatenate(parts)


@sound(PACK, "An owl hooting twice in the night", ("owl", "birds", "night", "one-shot"),
       use_when=("a spooky night forest", "a moment of watchfulness or mystery"))
def owl_hoot(rng, duration=4.5, pitch=0.0):
    base = float(rng.uniform(360, 420)) * core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, owl_call(rng, base), 0.05)
    return kit.settle(core.reverb(track, 1.5, 0.12, rng, tone=1200), 0.6)


@sound(PACK, "An owl hooting in a quiet night forest", ("owl", "birds", "night", "forest", "ambience"),
       loopable=True, use_when=("a night forest or graveyard", "a mysterious or spooky quiet scene"))
def owl_night(rng, duration=14.0, intensity=0.5):
    base = float(rng.uniform(360, 420))
    track = core.blank(duration)
    at = float(rng.uniform(0.3, 2.0))
    while at < duration:
        core.place(track, owl_call(rng, base), at, rng.uniform(0.6, 1.0))
        at += float(rng.uniform(4.5, 7.0)) * (1.3 - 0.6 * intensity)
    air = core.spread(rng, lambda g: kit.bed(g, duration, 100, 800) * 0.01 * kit.gusts(g, duration, 0.2, 0.4))
    return core.reverb(track, 2.0, 0.3, rng, tone=1500) + air


@sound(PACK, "A bird flapping its wings as it takes off", ("birds", "wings", "one-shot", "flutter"),
       use_when=("a bird or bat flying away", "a startle or escape moment"))
def wings_flap(rng, duration=2.0, size=1.0):
    track = core.blank(duration)
    at, gain, beat = 0.03, 1.0, 0
    while at < max(duration - 0.5, 0.04) and gain > 0.05:  # a short render still gets one flap
        # one downstroke: a push of air sweeping down in pitch, with the feathers crackling on it
        seconds = 0.08 * size
        t = core.timeline(seconds)
        stroke = kit.hump(seconds, 0.35, 0.18)
        push = kit.air(rng, seconds, (900 - 500 * t / seconds) / size, 1.0, colour=1.0) * stroke
        feathers = kit.pepper(rng, seconds, 6000, kit.ticks(rng, 8, 2000, 7000, 0.001, 0.003, 1.0), 0.05, 1.0, stroke)
        core.place(track, push + feathers * 0.3, at, gain * rng.uniform(0.8, 1.0))
        at += size / 11 * rng.uniform(0.85, 1.15)
        if beat >= 3:  # a few hard beats to lift off, then it flies away
            gain *= 0.9
        beat += 1
    out = core.pan(track, 0.0) + core.pan(core.lowpass(track, 1500) * 0.2, 0.5)
    return kit.settle(core.reverb(out, 0.6, 0.12, rng, tone=5000), 0.3)


@sound(PACK, "A woodpecker drumming fast on a tree trunk", ("birds", "woodpecker", "wood", "one-shot", "forest"),
       use_when=("a forest morning", "a busy, persistent or knocking rhythm"))
def woodpecker(rng, duration=2.5, pitch=0.0):
    hz = float(rng.uniform(800, 1100)) * core.semitones(pitch)
    track = core.blank(duration)
    rate = float(rng.uniform(16, 22))
    count = int(rng.integers(14, 22))
    for i in range(count):
        knock = core.modal([(hz * rng.uniform(0.97, 1.03), 0.012, 1.0), (hz * 1.93, 0.008, 0.5), (hz * 3.1, 0.005, 0.3),
                            (260, 0.03, 0.4)], 0.08)
        core.place(track, knock, 0.03 + i / rate * rng.uniform(0.98, 1.02), 0.6 + 0.4 * np.sin(np.pi * i / count))
    return kit.settle(core.reverb(track, 1.4, 0.35, rng, tone=5000), 0.4)


# ---------------------------------------------------------------- frogs
def croak(g, pulse, formants, seconds):
    """A frog call: a buzzy pulse train from the throat through a couple of resonances."""
    pulses = sg.oaconvolve(kit.train(g, seconds, pulse, 0.03), np.hanning(core.samples(0.003)))[: core.samples(seconds)]
    voiced = core.resonate(pulses, [(f, 6, 1.0 / (1 + i)) for i, f in enumerate(formants)])
    return voiced * kit.hump(seconds, 0.45, 0.25)


def frog(g, low=(20, 60), throat=(350, 700)):
    pulse = float(g.uniform(*low))
    f1 = float(g.uniform(*throat))
    formants = (f1, f1 * g.uniform(2.2, 3.0))

    def call(r):
        parts = []
        for _ in range(int(r.integers(1, 3))):
            parts += [croak(r, pulse * r.uniform(0.95, 1.05), formants, r.uniform(0.15, 0.35)), _gap(r.uniform(0.05, 0.15))]
        return np.concatenate(parts)

    return call


@sound(PACK, "A chorus of frogs croaking by a pond", ("frogs", "animals", "night", "pond", "ambience"),
       loopable=True, use_when=("a pond or marsh at dusk", "a humid summer night"))
def frogs(rng, duration=12.0, intensity=0.6):
    def side(g):
        voices = [frog(g) for _ in range(3)] + [frog(g, (60, 110), (200, 320))]
        calls = core.scatter(g, duration, 2.0 + 4.0 * intensity, lambda r: voices[int(r.integers(0, len(voices)))](r),
                             lambda r: r.uniform(0.1, 0.6))
        night = kit.bed(g, duration, 100, 1000) * 0.01
        return calls + night

    return core.reverb(core.spread(rng, side), 1.0, 0.3, rng, tone=3000)


@sound(PACK, "A single frog croaking twice", ("frogs", "animals", "one-shot", "pond"),
       use_when=("a frog by the water's edge", "a comic or awkward pause"))
def frog_croak(rng, duration=1.6, pitch=0.0):
    call = frog(rng, (28, 40), (420 * core.semitones(pitch), 520 * core.semitones(pitch)))
    track = core.blank(duration)
    core.place(track, croak(rng, 32, (470 * core.semitones(pitch), 1200 * core.semitones(pitch)), 0.3), 0.03)
    core.place(track, call(rng)[: core.samples(0.6)], 0.45, 0.8)
    return kit.settle(core.reverb(track, 0.8, 0.2, rng, tone=3000), 0.3)


@sound(PACK, "Tree frogs peeping in a chorus at night", ("frogs", "animals", "night", "ambience", "high"),
       loopable=True, use_when=("a spring night by a wetland", "a tropical night scene"))
def tree_frogs(rng, duration=10.0, intensity=0.6):
    def side(g):
        out = np.zeros(core.samples(duration))
        for _ in range(4 + int(round(6 * intensity))):
            hz = float(g.uniform(2700, 3100))
            seconds = float(g.uniform(0.04, 0.07))
            peep = _note(seconds, hz * 1.03, hz * 0.97, overtone=0.05)
            period = float(g.uniform(0.5, 1.2))
            times = kit.train(g, duration, 1 / period, 0.08)
            out += sg.oaconvolve(times, peep)[: len(out)] * g.uniform(0.2, 1.0)
        night = kit.bed(g, duration, 100, 900) * 0.01
        return out * 0.3 + night

    return core.reverb(core.spread(rng, side), 1.2, 0.35, rng, tone=5000)


# ---------------------------------------------------------------- insects
def buzzer(g, duration, hz, wander=0.03, rate=0.3, rasp=0.5):
    """A wing buzz: a buzzy tone whose pitch wanders, plus breathy noise pulsed by each wingbeat."""
    pitch = hz * (1 + wander * (2 * core.drift(g, duration, rate * 4) - 1))
    beat = (0.5 + 0.5 * np.cos(2 * np.pi * core.phase(pitch, duration))) ** 3
    air = core.bandpass(core.white(g, duration), hz, hz * 14) * beat
    return kit.buzz(pitch, duration) * (1 - rasp) + air * rasp * 4


def wingbeats(g, seconds, pitch, rough=0.2):
    """A wing buzz built beat by beat: one soft pulse per wingbeat, a little uneven, plus the puff of air it pushes.

    `pitch` is the wingbeat rate in Hz (a curve); `rough` (0..1) is how uneven and breathy the beats are.
    """
    hz = float(np.mean(pitch))
    phase = core.phase(pitch, seconds)
    pulses = np.zeros(len(phase))
    pulses[np.flatnonzero(np.diff(np.floor(phase)) > 0)] = 1.0
    pulses *= g.uniform(1 - rough, 1.0, len(pulses))
    tone = sg.oaconvolve(pulses, np.hanning(core.samples(0.0015)))[: len(pulses)]
    beat = (0.5 + 0.5 * np.cos(2 * np.pi * phase)) ** 4
    air = core.bandpass(core.white(g, seconds), hz * 2, hz * 25) * beat
    return core.bandpass(tone, 150, 5000) * 3 + air * 1.5 * (1 + 2 * rough)


def _flutter(g, seconds, hz, depth):
    """A flying insect's pitch: fast, irregular wobble as it steers, over a slower wander."""
    return hz * (1 + depth * (2 * core.drift(g, seconds, 14.0) - 1) + 0.5 * depth * (2 * core.drift(g, seconds, 3.0) - 1))


@sound(PACK, "Bees buzzing nearby, coming and going", ("bees", "insects", "buzz", "ambience", "garden"),
       loopable=True, use_when=("a garden or orchard in summer", "a busy, industrious mood"))
def bees(rng, duration=10.0, intensity=0.6):
    track = core.blank(duration, stereo=True)
    for _ in range(int(round((5 + 6 * intensity) * duration / 10))):
        # one bee darting past: louder and brighter while close, its pitch dipping a little as it leaves
        at, width = rng.uniform(-0.5, duration + 0.5), rng.uniform(0.3, 1.0)
        start = max(0.0, at - 40 * width)  # beyond 40 widths the bee is 95 dB down: render only its pass
        seconds = min(duration, at + 40 * width) - start
        if seconds < 0.05:
            continue
        passing = (core.timeline(seconds) + start - at) / width
        loud = (0.6 + 0.4 * core.drift(rng, seconds, 5.0)) / (1 + passing ** 2) ** 1.5
        pitch = _flutter(rng, seconds, float(rng.uniform(200, 250)), 0.025) * (1 - 0.02 * np.tanh(passing))
        b = wingbeats(rng, seconds, pitch)
        b = core.lowpass(b, 1500) * (1 - loud) + b * loud
        bee = core.pan(b * loud * rng.uniform(0.4, 1.0), np.clip(np.tanh(passing) * rng.uniform(-0.9, 0.9), -0.9, 0.9))
        core.place(track, bee, start)

    def background(g):
        hive = sum(wingbeats(g, duration, _flutter(g, duration, float(g.uniform(200, 250)), 0.03)) for _ in range(3))
        return core.lowpass(hive, 900) * kit.gusts(g, duration, 0.2, 0.3) * 0.1

    return track * 0.4 + core.spread(rng, background)


@sound(PACK, "Flies buzzing around a room", ("flies", "insects", "buzz", "ambience", "indoor"), loopable=True,
       use_when=("a hot stuffy room or barn", "decay, boredom or something rotten"))
def flies(rng, duration=10.0, intensity=0.5):
    track = core.blank(duration, stereo=True)
    for _ in range(2 + int(round(2 * intensity))):
        # bouts of flight between landings, when the fly is silent
        flying = np.zeros(core.samples(duration))
        at = float(rng.uniform(-1.0, 1.0))
        while at < duration:
            bout = float(rng.uniform(0.6, 2.5))
            core.place(flying, kit.shape([(0, 0), (0.04, 1), (bout - 0.1, 1), (bout, 0)], bout), max(at, 0.0))
            at += bout + float(rng.uniform(0.3, 2.0))
        # circling the room: louder and a touch higher (Doppler) while coming closer
        circle = core.drift(rng, duration, 2.0)
        near = 0.15 + 0.85 * circle ** 2
        closing = np.clip(np.gradient(circle) * core.SR / 2.0, -1, 1)
        pitch = _flutter(rng, duration, float(rng.uniform(170, 230)), 0.03) * (1 + 0.03 * closing)
        b = wingbeats(rng, duration, pitch, 0.3)
        b = core.lowpass(b, 1200) * (1 - near) + b * near
        track += core.pan(b * np.minimum(flying, 1.0) * near, 1.6 * core.drift(rng, duration, 0.5) - 0.8)
    room = core.spread(rng, lambda g: kit.bed(g, duration, 80, 600) * 0.003)
    return core.reverb(track, 0.6, 0.25, rng, tone=4000) + room


@sound(PACK, "Mosquitoes whining close to the ear", ("mosquito", "insects", "buzz", "ambience", "annoying"),
       loopable=True, use_when=("a sleepless night in the tropics", "an irritating, itchy moment"))
def mosquitoes(rng, duration=8.0, intensity=0.5):
    track = core.blank(duration, stereo=True)
    for _ in range(2 + int(round(3 * intensity))):
        near = kit.gusts(rng, duration, 0.5, 0.0, 2.0)
        whine = core.highpass(buzzer(rng, duration, float(rng.uniform(450, 650)), 0.05, 1.0), 400) * near
        track += core.pan(whine, 1.8 * core.drift(rng, duration, 0.5) - 0.9)
    return track * 0.3


@sound(PACK, "A bee flying past close by", ("bees", "insects", "buzz", "one-shot", "fly-by"),
       use_when=("a bee zipping past the camera", "a playful summer garden moment"))
def bee_fly_by(rng, duration=3.0, pitch=0.0):
    t = core.timeline(duration)
    passing = (t - rng.uniform(1.1, 1.3)) / rng.uniform(0.3, 0.4)
    hz = rng.uniform(205, 235) * core.semitones(pitch) * (1 - 0.05 * np.tanh(passing))
    loud = 1 / (1 + passing ** 2)
    wings = hz * (1 + 0.02 * np.sin(2 * np.pi * rng.uniform(5, 9) * t))
    beat = (0.5 + 0.5 * np.cos(2 * np.pi * core.phase(wings, duration))) ** 3
    air = core.bandpass(core.white(rng, duration), 200, 3000) * beat * 4
    buzz = (kit.buzz(wings, duration, 0.8 + 1.2 * loud) * 0.5 + air * 0.5) * loud
    return kit.settle(core.pan(buzz, np.clip(np.tanh(passing) * 0.8, -0.8, 0.8)), 0.4)


def _cicada(g, duration, swell):
    pulse = float(g.uniform(250, 450))
    clicks = kit.train(g, duration, pulse, 0.05)
    body = core.resonate(clicks, [(float(g.uniform(4200, 6500)), 4, 1.0), (float(g.uniform(8000, 10000)), 4, 0.3)])
    trem = 0.6 + 0.4 * np.sin(2 * np.pi * core.phase(float(g.uniform(10, 25)), duration))
    return body * trem * swell


@sound(PACK, "Cicadas buzzing loudly in the summer heat", ("cicadas", "insects", "summer", "ambience", "loud"),
       loopable=True, use_when=("a hot afternoon in the south or tropics", "a lazy, heavy summer mood"))
def cicadas(rng, duration=12.0, intensity=0.7):
    def side(g):
        out = np.zeros(core.samples(duration))
        for _ in range(3 + int(round(4 * intensity))):
            out += _cicada(g, duration, kit.gusts(g, duration, 0.15, 0.1, 1.5)) * g.uniform(0.3, 1.0)
        return out * 0.2

    return core.spread(rng, side)


def rasp(g, seconds, pulse, low, high):
    """Grasshopper or katydid stridulation: a quick train of scratches in a high band."""
    scratches = kit.train(g, seconds, pulse, 0.08)
    grain = 0.6 / pulse
    burst = sg.oaconvolve(scratches, core.white(g, grain) * np.hanning(core.samples(grain)))[: core.samples(seconds)]
    return core.bandpass(burst, low, high) * kit.hump(seconds, 0.5, 0.3)


@sound(PACK, "Grasshoppers rasping in a dry field", ("grasshoppers", "insects", "summer", "field", "ambience"),
       loopable=True, use_when=("a dry meadow at midday", "a hot, still afternoon in the countryside"))
def grasshoppers(rng, duration=10.0, intensity=0.6):
    def side(g):
        out = core.scatter(g, duration, 1.5 + 3 * intensity,
                           lambda r: rasp(r, r.uniform(0.4, 1.4), r.uniform(25, 60), 4000, 11000),
                           lambda r: r.uniform(0.2, 1.0))
        air = kit.bed(g, duration, 150, 1500) * 0.02
        return out * 0.4 + air

    return core.spread(rng, side)


def katydids(g, duration, rate):
    """Night insects that rasp in short groups of two or three."""
    def call(r):
        parts = []
        for _ in range(int(r.integers(2, 4))):
            parts += [rasp(r, r.uniform(0.05, 0.09), r.uniform(120, 200), 5000, 9500), _gap(r.uniform(0.06, 0.12))]
        return np.concatenate(parts)

    return core.scatter(g, duration, rate, call, lambda r: r.uniform(0.2, 1.0))


def cricket_bed(g, duration, voices, low=3800, high=4800):
    """Several crickets chirping, each on its own rhythm."""
    out = np.zeros(core.samples(duration))
    t = core.timeline(duration)
    for _ in range(voices):
        hz = float(g.uniform(low, high))
        rate = float(g.uniform(1.5, 3.0))
        chirp = _note(0.05, hz, hz * 0.99, overtone=0.0) * (0.6 + 0.4 * np.sin(2 * np.pi * 60 * core.timeline(0.05)))
        out += sg.oaconvolve(kit.train(g, duration, rate, 0.04), chirp)[: len(t)] * g.uniform(0.3, 1.0)
    return out


@sound(PACK, "Night insects chirping and trilling", ("insects", "night", "crickets", "ambience"), loopable=True,
       use_when=("a warm night in the countryside", "a camp or porch after dark"))
def night_insects(rng, duration=12.0, intensity=0.6):
    def side(g):
        crickets = cricket_bed(g, duration, 3 + int(round(3 * intensity)), 3600, 4200) * 0.2
        rasps = katydids(g, duration, 0.8 + 1.2 * intensity) * 0.3
        trill = _cicada(g, duration, kit.gusts(g, duration, 0.1, 0.4)) * 0.03
        night = kit.bed(g, duration, 100, 800) * 0.02
        return crickets + rasps + trill + night

    return core.spread(rng, side)
