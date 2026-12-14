"""Nature and ambience. Most of these can loop: render(name, loop=True)."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound

PACK = "nature"


@sound(PACK, "Open wind with slow gusts", ("ambience", "air"), loopable=True,
       use_when=("an open landscape or mountain top", "a lonely or cold mood"))
def wind(rng, duration=10.0, intensity=0.6):
    def side(generator):
        gust = core.drift(generator, duration, 0.28)
        air = core.brown(generator, duration) * 0.7 + core.pink(generator, duration) * 0.3
        body = core.sweep_band(air, 190 + (420 + 600 * intensity) * gust, 1.1) * (0.3 + 0.9 * gust)
        whistle = core.sweep_band(core.white(generator, duration), 700 + 1500 * gust, 0.1)
        return body + whistle * gust ** 2 * 0.8 * intensity

    return core.spread(rng, side)


def _tick(generator):
    seconds = float(generator.uniform(0.001, 0.004))
    low = generator.uniform(1500, 5000)
    return core.bandpass(core.white(generator, seconds), low, low * 2.2) * core.decay(seconds, seconds * 0.3, 0.0001)


def _plop(generator):
    low = generator.uniform(300, 900)
    return core.bandpass(core.white(generator, 0.02), low, low * 2.5) * core.decay(0.02, 0.004, 0.0005)


@sound(PACK, "Steady heavy rain on leaves and ground", ("ambience", "water", "weather"), loopable=True,
       use_when=("a rainy street or forest scene", "a calm background for focus or sleep"))
def rain(rng, duration=10.0, intensity=0.6):
    def side(generator):
        bed = core.lowpass(core.highpass(core.pink(generator, duration), 500), 7000)
        # A drawn bank of drops keeps the render time flat: a thousand filter designs a second was the slow part.
        tick_bank = [_tick(generator) for _ in range(96)]
        plop_bank = [_plop(generator) for _ in range(24)]
        ticks = core.scatter(generator, duration, 400 + 900 * intensity, lambda g: tick_bank[g.integers(96)],
                             lambda g: g.uniform(0.1, 0.6))
        plops = core.scatter(generator, duration, 12 + 20 * intensity, lambda g: plop_bank[g.integers(24)],
                             lambda g: g.uniform(0.2, 0.7))
        return bed * 0.45 + ticks * 0.9 + plops * 0.5

    return core.spread(rng, side)


def _tearing(rng, duration, until, density):
    """The crack: a run of short noise bursts that thins out."""
    track = core.blank(duration)
    at = 0.0
    while at < until:
        seconds = float(rng.uniform(0.003, 0.03))
        burst = core.highpass(core.white(rng, seconds), 400) * core.decay(seconds, seconds * 0.5, 0.0005)
        core.place(track, burst, at, rng.uniform(0.2, 1.0) * np.exp(-at / (until * 0.5)))
        at += float(rng.exponential(1 / density))
    return core.lowpass(track, 5000)


@sound(PACK, "Thunder: a tearing crack and low rolling rumble", ("weather", "low"),
       use_when=("a storm begins", "a dramatic reveal outdoors"))
def thunder(rng, duration=9.0, distance=0.3):
    t = core.timeline(duration)
    rolls = np.zeros_like(t)
    for at in np.sort(rng.uniform(0.1, duration * 0.5, 5)):
        width = rng.uniform(0.4, 1.4)
        rolls += rng.uniform(0.4, 1.0) * np.exp(-0.5 * ((t - at - width) / width) ** 2)
    rolls *= np.exp(-t / 3.5)
    rumble = core.lowpass(core.brown(rng, duration), 160) * rolls
    growl = core.bandpass(core.pink(rng, duration), 60, 400) * rolls
    crack = _tearing(rng, duration, 1.2, 150) * (0.8 - 0.6 * distance)
    return core.reverb(rumble * 1.4 + growl * 0.8 + crack, 3.0, 0.4, rng, tone=1200)


def _crackle(generator):
    seconds = float(generator.uniform(0.002, 0.009))
    burst = core.white(generator, seconds) * core.decay(seconds, seconds * 0.26, 0.0002)
    low = generator.uniform(800, 2800)
    return core.bandpass(burst, low, low * generator.uniform(1.6, 3.0))


@sound(PACK, "Campfire: low roar, snaps and pops", ("ambience", "fire"), loopable=True,
       use_when=("a campfire or fireplace scene", "a warm cozy background"))
def fire(rng, duration=10.0, intensity=0.6):
    def side(generator):
        flutter = core.drift(generator, duration, 1.8)
        roar = core.lowpass(core.brown(generator, duration), 300) * (0.4 + 0.6 * flutter)
        hiss = core.highpass(core.pink(generator, duration), 2800) * 0.16
        snaps = core.scatter(generator, duration, 5 + 16 * intensity, _crackle, lambda g: g.lognormal(0.1, 0.8))
        return roar + hiss + snaps * 0.9

    return core.spread(rng, side)


def _bubble(generator):
    seconds = float(generator.uniform(0.016, 0.05))
    t = core.timeline(seconds)
    frequency = generator.uniform(420, 1500) * (1 + 0.65 * t / seconds)
    return core.sine(frequency, seconds) * core.decay(seconds, seconds * 0.28, 0.0015)


@sound(PACK, "Small stream over stones", ("ambience", "water"), loopable=True,
       use_when=("a forest walk near water", "a calm nature background"))
def stream(rng, duration=10.0, intensity=0.6):
    def side(generator):
        flutter = core.drift(generator, duration, 2.5)
        bed = core.bandpass(core.pink(generator, duration), 320, 2600) * (0.55 + 0.45 * flutter)
        bubbles = core.scatter(generator, duration, 34 + 80 * intensity, _bubble, lambda g: g.uniform(0.08, 0.5))
        return bed * 0.6 + bubbles

    return core.spread(rng, side)


@sound(PACK, "Waves rolling in and drawing back", ("ambience", "water"), loopable=True,
       use_when=("a beach or coast scene", "a slow relaxing background"))
def ocean(rng, duration=16.0, intensity=0.6):
    def side(generator):
        t = core.timeline(duration)
        swell = np.zeros_like(t)
        at = generator.uniform(-2.0, 1.0)
        while at < duration:
            rise = np.clip((t - at) / 2.0, 0, 1) ** 2
            fall = np.exp(-np.clip(t - at - 2.0, 0, None) / 2.3)
            swell = np.maximum(swell, rise * fall * generator.uniform(0.6, 1.0))
            at += generator.uniform(5.5, 9.0)
        water = core.sweep_band(core.pink(generator, duration), 280 + (900 + 1300 * intensity) * swell, 1.6)
        foam = core.highpass(core.pink(generator, duration), 2600) * swell ** 2
        floor = core.lowpass(core.brown(generator, duration), 130) * swell
        return water * (0.16 + swell) + foam * 0.4 + floor * 0.6

    return core.spread(rng, side)


def _bird(generator):
    parts = []
    for _ in range(int(generator.integers(2, 6))):
        seconds = float(generator.uniform(0.05, 0.16))
        start = generator.uniform(2800, 5200)
        frequency = np.linspace(start, start * generator.uniform(0.8, 1.3), core.samples(seconds))
        frequency = frequency + 170 * np.sin(2 * np.pi * core.phase(22.0, seconds))
        parts.append(core.sine(frequency, seconds) * np.hanning(core.samples(seconds)))
        parts.append(np.zeros(core.samples(float(generator.uniform(0.02, 0.1)))))
    return np.concatenate(parts)


@sound(PACK, "Forest air with scattered morning birds", ("ambience", "animals"), loopable=True,
       use_when=("a morning in the woods", "a fresh start or wake-up scene"))
def forest_dawn(rng, duration=12.0, intensity=0.5):
    def side(generator):
        gust = core.drift(generator, duration, 0.2)
        air = core.bandpass(core.pink(generator, duration), 160, 1000) * (0.14 + 0.2 * gust)
        birds = core.scatter(generator, duration, 0.5 + 1.1 * intensity, _bird, lambda g: g.uniform(0.04, 0.2))
        return air + birds

    return core.reverb(core.spread(rng, side), 1.5, 0.3, rng, tone=5200)


@sound(PACK, "Crickets on a warm night", ("ambience", "animals", "night"), loopable=True,
       use_when=("a summer night outdoors", "a quiet scene after dark"))
def crickets(rng, duration=10.0, intensity=0.6):
    track = core.blank(duration, stereo=True)
    t = core.timeline(duration)
    for _ in range(2 + int(round(3 * intensity))):
        carrier = rng.uniform(3900, 4800)
        beat = rng.uniform(1.3, 2.4)
        gate = (t * beat + rng.uniform()) % 1.0 < 0.2
        pulse = 0.5 + 0.5 * np.sin(2 * np.pi * 30 * t + rng.uniform(0, 6))
        smooth = np.convolve(gate * pulse, np.hanning(300) / 150, "same")
        track += core.pan(core.sine(carrier, duration) * smooth * rng.uniform(0.3, 1.0), rng.uniform(-0.8, 0.8))
    night = core.spread(rng, lambda g: core.bandpass(core.pink(g, duration), 120, 600) * 0.05)
    return track * 0.28 + night


@sound(PACK, "Single drops falling in a cave", ("ambience", "water", "dark"),
       use_when=("a cave or cellar", "a tense quiet scene"))
def cave_drip(rng, duration=8.0, intensity=0.5):
    track = core.blank(duration)
    at = 0.2
    while at < duration - 0.5:
        seconds = float(rng.uniform(0.022, 0.04))
        t = core.timeline(seconds)
        frequency = rng.uniform(420, 620) * (1 + 1.5 * (t / seconds) ** 1.5)
        core.place(track, core.sine(frequency, seconds) * core.decay(seconds, seconds * 0.4, 0.0008), at, rng.uniform(0.5, 1.0))
        at += rng.uniform(1.6, 2.8) * (1.3 - intensity)
    return core.reverb(track, 3.0, 0.9, rng, tone=3400)
