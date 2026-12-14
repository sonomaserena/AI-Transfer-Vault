"""Film and trailer: movement, weight and tension."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound

PACK = "trailer"


@sound(PACK, "Air rushing past, left to right", ("transition", "movement"),
       use_when=("a scene change or slide transition", "something flies past the camera"))
def whoosh(rng, duration=1.2, intensity=0.8):
    shape = core.bump(duration, 0.56, 0.2)
    center = 280 + (1400 + 1800 * intensity) * shape
    air = core.sweep_band(core.pink(rng, duration), center, 1.25)
    body = core.lowpass(core.brown(rng, duration), 170)
    mono = air * shape + body * shape * 0.55 * intensity
    path = np.linspace(-0.8, 0.8, len(mono))
    return core.edges(core.reverb(core.pan(mono, path), 0.6, 0.12, rng), 0.0, duration * 0.25)


@sound(PACK, "Fast thin slice of air for cuts", ("transition", "fast"),
       use_when=("a quick cut or swipe", "text or a title flying in"))
def swish(rng, duration=0.35, intensity=0.8):
    shape = core.bump(duration, 0.5, 0.17)
    center = 1100 + (3600 + 3000 * intensity) * shape
    mono = core.sweep_band(core.white(rng, duration), center, 0.8) * shape
    return core.pan(mono, np.linspace(0.6, -0.6, len(mono)))


@sound(PACK, "Heavy cinematic hit with a long tail", ("impact", "low"),
       use_when=("a title card lands", "the cut at the end of a build"))
def impact(rng, duration=2.5, intensity=0.9, pitch=0.0):
    t = core.timeline(duration)
    frequency = 38 * core.semitones(pitch) * (1 + 1.7 * np.exp(-t / 0.028))
    sub = core.sine(frequency, duration) * core.decay(duration, 0.62, 0.002)
    crack = core.highpass(core.white(rng, duration), 2200) * np.exp(-t / 0.006)
    body = core.bandpass(core.pink(rng, duration), 170, 1200) * np.exp(-t / 0.1)
    hit = core.saturate(sub + crack * 0.9 * intensity + body * 1.1, 1.4 + 1.8 * intensity)
    return core.reverb(hit, 2.0, 0.34, rng, tone=1900)


@sound(PACK, "Sub bass that falls away", ("low", "transition"),
       use_when=("a drop after a riser", "a scene goes dark or heavy"))
def sub_drop(rng, duration=3.0, intensity=0.9):
    t = core.timeline(duration)
    frequency = 28 + 74 * np.exp(-t / (duration * 0.24))
    tone = core.sine(frequency, duration)
    grit = core.saturate(tone, 1.0 + 2.2 * intensity)
    envelope = core.curve([(0, 0), (0.01, 1), (0.6, 0.72), (1, 0)], duration)
    return (tone * 0.75 + grit * 0.25) * envelope


@sound(PACK, "Rising noise riser building to a cut", ("tension", "build"),
       use_when=("the seconds before a reveal", "a build into a drop or title"))
def riser(rng, duration=4.0, intensity=0.8):
    u = np.linspace(0, 1, core.samples(duration))
    center = 240 * (8500 / 240) ** (u ** 1.6)
    rate = 2.5 + 20 * u ** 2
    flutter = 1 - 0.55 * u * (0.5 + 0.5 * np.sin(2 * np.pi * core.phase(rate, duration)))
    amplitude = u ** (2.6 - 1.2 * intensity) * flutter

    def side(generator):
        return core.sweep_band(core.pink(generator, duration), center, 1.15) * amplitude

    return core.edges(core.spread(rng, side), 0.01, 0.018)


@sound(PACK, "Detuned chord climbing in pitch", ("tension", "build", "tonal"),
       use_when=("a musical build before a reveal", "rising tension under dialogue"))
def tonal_riser(rng, duration=4.0, intensity=0.8, pitch=0.0):
    u = np.linspace(0, 1, core.samples(duration))
    glide = 2 ** (u ** 1.7 * (0.6 + 0.6 * intensity))
    root = 110 * core.semitones(pitch)
    tones = [core.saw(root * ratio * glide * (1 + detune), duration)
             for ratio in (1, 1.5, 2) for detune in (-0.0035, 0.0034)]
    chord = sum(tones) / len(tones)
    center = 280 * (5200 / 280) ** (u ** 1.3)
    mono = core.sweep_band(chord, center, 1.5) * u ** 1.5
    return core.edges(core.reverb(mono, 1.1, 0.2, rng), 0.03, 0.02)


@sound(PACK, "Reversed piano-like chord swelling into the cut", ("transition", "build", "tonal"),
       use_when=("a swell into a scene change", "a dreamy or flashback transition"))
def reverse_swell(rng, duration=2.2, intensity=0.8, pitch=0.0):
    root = 174.6 * core.semitones(pitch)
    modes = [(root * ratio, duration * 0.3, amp)
             for ratio, amp in ((1, 1), (1.5, 0.8), (2, 0.7), (3, 0.3), (4.02, 0.2))]
    hit = core.modal(modes, duration)
    wet = core.reverb(hit, duration * 0.8, 0.8 + 0.8 * intensity, rng, tone=3200)
    return wet[::-1].copy()


@sound(PACK, "Huge low horn blast", ("impact", "tonal", "low"),
       use_when=("a dramatic title or logo reveal", "a giant arrives"))
def low_horn(rng, duration=3.2, intensity=0.9, pitch=0.0):
    root = 55 * core.semitones(pitch)
    voices = [core.saw(root * ratio * (1 + detune), duration)
              for ratio in (1, 1, 2, 3) for detune in (-0.004, 0.0, 0.0045)]
    stack = sum(voices) / len(voices)
    center = core.curve([(0, 180), (0.1, 1300 + 900 * intensity), (0.55, 520), (1, 170)], duration)
    tone = core.sweep_band(stack, center, 1.4)
    envelope = core.curve([(0, 0), (0.05, 1), (0.5, 0.74), (1, 0)], duration)
    return core.reverb(core.saturate(tone * envelope * 2, 1.5), 2.4, 0.32, rng, tone=2600)


def _tick(rng, low, seconds=0.025):
    """A clock escapement: a filtered noise knock and a sharp edge, no tone."""
    t = core.timeline(seconds)
    knock = core.bandpass(core.white(rng, seconds), low, low * 3) * np.exp(-t / 0.0025)
    edge = core.highpass(core.white(rng, seconds), 4000) * np.exp(-t / 0.0005)
    return knock + edge


@sound(PACK, "Clock ticks speeding up toward a cut", ("tension", "rhythm"),
       use_when=("a countdown or deadline", "building tension before a reveal"))
def tension_ticks(rng, duration=6.0, intensity=0.8):
    track = core.blank(duration)
    tick, tock = _tick(rng, 2000), _tick(rng, 1300)
    at, beat = 0.0, 0
    while at < duration - 0.1:
        progress = at / duration
        core.place(track, tick if beat % 2 == 0 else tock, at, 0.5 + 0.4 * progress)
        at += 0.5 * (1 - progress * 0.75 * intensity)
        beat += 1
    room = core.lowpass(core.pink(rng, duration), 3000) * 0.004
    return core.reverb(track + room, 0.25, 0.1, rng, tone=4000)


@sound(PACK, "Digital stutter that breaks apart", ("transition", "digital"),
       use_when=("a glitch transition", "a hacked or broken screen"))
def glitch_cut(rng, duration=1.0, intensity=0.8):
    track = core.blank(duration)
    at = 0.0
    while at < duration:
        size = float(rng.choice([0.018, 0.03, 0.05, 0.08]))
        repeats = int(rng.integers(1, 5))
        hz = float(rng.choice([110, 220, 330, 660, 1320, 2640]))
        grain = core.square(hz, size) * 0.3 + core.white(rng, size) * rng.uniform(0.2, 1.0)
        grain = core.edges(grain, 0.0006, 0.002)
        for _ in range(repeats):
            if rng.uniform() < 0.86:
                core.place(track, grain, at, rng.uniform(0.5, 1.0))
            at += size
    return core.reverb(core.saturate(track, 1.2 + intensity), 0.25, 0.1, rng)
