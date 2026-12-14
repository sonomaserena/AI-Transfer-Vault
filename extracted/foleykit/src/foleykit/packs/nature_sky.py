"""Thunder, lightning and storms."""
from __future__ import annotations

import numpy as np
from scipy import signal as sg

from .. import core
from ..registry import sound
from . import nature_kit as kit
from .nature import _tearing

PACK = "nature"


def _rumble(g, duration, envelope, cutoff=180, grit=1.0):
    """Thunder's roll: low noise that rattles irregularly, many small claps blurred together.

    `grit` 0 gives a smooth far-off roll, 1 a rattling one.
    """
    deep = core.lowpass(core.brown(g, duration), cutoff)
    rattle = kit.gusts(g, duration, 25.0, 0.05, 3.0) * kit.gusts(g, duration, 2.5, 0.2)
    growl = core.bandpass(core.pink(g, duration), 60, 400 + 500 * grit) * (1 - grit + grit * rattle)
    return (deep * (1.4 - 0.6 * grit) + growl * (0.6 + 0.6 * grit)) * envelope


def _light_rain(g, duration, level):
    """A faint rain bed under thunder; `level` 0 leaves the thunder dry for layering."""
    return core.lowpass(core.highpass(core.pink(g, duration), 500), 7000) * 0.05 * level


@sound(PACK, "A thunder clap in the rain: a sharp crack overhead and a heavy rumble", ("thunder", "weather",
       "storm", "one-shot"), use_when=("lightning strikes close by", "a sudden shock in a storm scene"))
def thunder_clap(rng, duration=9.0, intensity=0.8, rain=1.0):
    t = core.timeline(duration)
    crack = core.highpass(_tearing(rng, duration, 0.6, 500), 300) * (0.8 + 0.6 * intensity)
    boom = core.lowpass(core.brown(rng, duration), 120) * core.decay(duration, 0.7, 0.01) * 1.5
    envelope = kit.rolls(rng, duration, 4, 0.1, 2.5, (0.3, 1.0)) * np.exp(-t / 1.8)
    out = crack + boom + _rumble(rng, duration, envelope) + _light_rain(rng, duration, rain * 2)
    return kit.settle(core.reverb(out, 3.0, 0.45, rng, tone=1500), 2.0)


@sound(PACK, "Distant thunder rumbling over light rain", ("thunder", "weather", "storm", "one-shot", "low"),
       use_when=("a storm approaching on the horizon", "an ominous calm before trouble"))
def thunder_distant(rng, duration=9.0, intensity=0.6, rain=1.0):
    t = core.timeline(duration)
    envelope = kit.rolls(rng, duration, 6, 0.3, 4.0, (0.6, 1.6)) * np.exp(-t / 2.6)
    out = _rumble(rng, duration, envelope, 110 + 60 * intensity) + _light_rain(rng, duration, rain)
    return kit.settle(core.reverb(out, 3.5, 0.6, rng, tone=1500), 2.5)


@sound(PACK, "Thunder rolling across the sky in the rain, from one side to the other", ("thunder", "weather",
       "storm", "one-shot", "stereo"), use_when=("a wide storm over open land", "a big sky establishing shot"))
def thunder_rolling(rng, duration=10.0, intensity=0.7, rain=1.0):
    t = core.timeline(duration)
    envelope = kit.rolls(rng, duration, 8, 0.2, 5.5, (0.4, 1.2)) * np.exp(-t / 3.2)
    crack = core.lowpass(_tearing(rng, duration, 0.8, 120), 2500) * 0.4 * intensity
    mono = crack + _rumble(rng, duration, envelope, 200) + _light_rain(rng, duration, rain * 1.5)
    moving = core.pan(mono, np.clip(-0.8 + 1.6 * t / (duration * 0.7), -0.8, 0.8))
    return kit.settle(core.reverb(moving, 3.0, 0.5, rng, tone=1200), 2.0)


@sound(PACK, "A lightning strike in the rain: an electric sizzle and an explosive thunder crack", ("thunder",
       "lightning", "weather", "one-shot", "impact"), use_when=("a lightning bolt hits a tree or tower",
       "a magic or power strike"))
def lightning_strike(rng, duration=7.0, intensity=0.9, rain=1.0):
    t = core.timeline(duration)
    flicker = kit.impulses(rng, duration, 900, 0.1, 1.0, core.curve([(0, 1), (0.035, 1), (0.05, 0), (1, 0)], duration))
    sizzle = core.highpass(sg.oaconvolve(flicker, core.white(rng, 0.002), "same"), 2500)
    crack = core.highpass(_tearing(rng, duration, 0.35, 900), 200) * 1.4
    crack = np.concatenate([np.zeros(core.samples(0.25)), crack])[: len(t)]
    boom = core.lowpass(core.brown(rng, duration), 150) * core.decay(duration, 0.6, 0.005) * np.clip((t - 0.25) * 50, 0, 1)
    envelope = kit.rolls(rng, duration, 3, 0.4, 2.0, (0.3, 0.8)) * np.exp(-t / 1.5)
    out = sizzle * 0.5 + crack * intensity + boom * 1.8 + _rumble(rng, duration, envelope) + _light_rain(rng, duration, rain * 2)
    return kit.settle(core.reverb(out, 2.5, 0.4, rng, tone=2500), 1.8)


def _storm_rain(g, duration, level):
    wash = core.lowpass(core.highpass(core.pink(g, duration), 500), 7000) * 0.45 * level
    drops = kit.pepper(g, duration, 1200, kit.ticks(g, 8, 1500, 5000, 0.001, 0.004, 1.1), 0.1, 0.6)
    plops = kit.pepper(g, duration, 25, kit.ticks(g, 4, 300, 900, 0.004, 0.012, 1.3), 0.2, 0.7)
    return wash + (drops * 0.5 + plops * 0.3) * level


@sound(PACK, "A thunderstorm: heavy rain, wind and rumbling thunder", ("thunder", "rain", "storm", "weather",
       "ambience"), loopable=True, use_when=("a dramatic storm at night", "a tense or brooding scene indoors"))
def thunderstorm(rng, duration=16.0, intensity=0.7):
    def side(g):
        rain = _storm_rain(g, duration, 0.5)
        wind = kit.air(g, duration, 300 + 600 * kit.gusts(g, duration, 0.2), 1.2) * 0.25
        envelope = kit.rolls(g, duration, 4, -2.0, duration, (0.8, 2.0), (0.4, 1.0)) * (0.6 + 1.0 * intensity)
        return rain + wind + _rumble(g, duration, envelope, 160, grit=0.4)

    return core.spread(rng, side)


@sound(PACK, "Rain with distant thunder rumbling", ("thunder", "rain", "weather", "ambience", "calm"), loopable=True,
       use_when=("a calm rainy evening", "a sleep or relaxation track"))
def rain_and_thunder(rng, duration=16.0, intensity=0.5):
    def side(g):
        rain = _storm_rain(g, duration, 0.3)
        envelope = kit.rolls(g, duration, 3, -2.0, duration, (1.2, 2.5), (0.5, 1.0)) * (0.5 + 0.8 * intensity)
        return rain + _rumble(g, duration, envelope, 120, grit=0.2)

    return core.spread(rng, side)
