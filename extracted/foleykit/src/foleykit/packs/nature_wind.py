"""Wind through grass, trees and gaps. All but wind_gust loop: render(name, loop=True)."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound
from . import nature_kit as kit

PACK = "nature"


def _body(g, duration, gust, low, high, octaves=1.1):
    """The broad rush of moving air, brighter and louder as `gust` rises."""
    return kit.air(g, duration, low + (high - low) * gust, octaves) * (0.25 + 0.9 * gust)


def rustle(g, duration, rate, low, high, shortest, longest, density):
    """Leaves or grass blades brushing: dense soft clicks that follow the wind."""
    return kit.pepper(g, duration, rate, kit.ticks(g, 10, low, high, shortest, longest, 1.6), 0.05, 0.5, density)


@sound(PACK, "A gentle breeze in tall grass", ("wind", "grass", "ambience", "soft"), loopable=True,
       use_when=("an open field or prairie", "a peaceful summer afternoon"))
def breeze_grass(rng, duration=10.0, intensity=0.5):
    def side(g):
        gust = kit.gusts(g, duration, 0.25, 0.05, 1.3)
        air = _body(g, duration, gust, 250, 700) * 0.15
        blades = rustle(g, duration, 6000 + 6000 * intensity, 2500, 9000, 0.001, 0.003, 0.1 + 0.9 * gust ** 1.5)
        swish = core.sweep_band(core.pink(g, duration), 2000 + 3000 * gust, 1.4) * (0.1 + gust ** 1.5) * 0.6
        return air + blades * 0.05 + swish

    return core.spread(rng, side)


@sound(PACK, "Wind in pine trees, a soft rushing hiss that swells and fades", ("wind", "trees", "forest",
       "ambience"), loopable=True, use_when=("a pine forest or mountain trail", "a calm, airy and lonely mood"))
def wind_in_pines(rng, duration=12.0, intensity=0.6):
    def side(g):
        gust = kit.gusts(g, duration, 0.12, 0.05, 1.4)
        sough = kit.air(g, duration, 900 + 1800 * gust, 1.4, colour=1.0) * (0.1 + (0.6 + 0.4 * intensity) * gust)
        needles = core.highpass(core.pink(g, duration), 4000) * gust ** 2 * 0.25
        low = _body(g, duration, gust, 180, 400) * 0.12
        return sough + needles + low

    return core.spread(rng, side)


@sound(PACK, "Wind rustling the leaves of tall trees", ("wind", "trees", "leaves", "ambience"), loopable=True,
       use_when=("a park or deciduous forest", "a summer day in the countryside"))
def wind_in_leaves(rng, duration=10.0, intensity=0.6):
    def side(g):
        gust = kit.gusts(g, duration, 0.2, 0.05, 1.2)
        air = _body(g, duration, gust, 300, 1100) * 0.3
        hush = core.sweep_band(core.pink(g, duration), 1500 + 2500 * gust, 1.3) * gust ** 1.5 * 0.5
        leaves = rustle(g, duration, 8000 + 6000 * intensity, 1200, 7000, 0.001, 0.004, 0.05 + 0.95 * gust ** 2)
        return air + hush + leaves * 0.06

    return core.spread(rng, side)


@sound(PACK, "Howling wind moaning around a house", ("wind", "storm", "ambience", "eerie"), loopable=True,
       use_when=("a haunted house or lonely cabin", "a cold stormy night"))
def howling_wind(rng, duration=12.0, intensity=0.6):
    def side(g):
        gust = kit.gusts(g, duration, 0.18, 0.1, 1.2)
        out = _body(g, duration, gust, 200, 700) * 0.5
        for _ in range(2):
            base = float(g.uniform(380, 700))
            pitch = base * (1 + 0.2 * core.drift(g, duration, 0.25))
            voice = core.sweep_band(core.white(g, duration), pitch, 0.05)
            out += voice * (kit.gusts(g, duration, 0.2) * gust) ** 1.5 * (2.0 + 2.0 * intensity)
        return out

    return core.spread(rng, side)


@sound(PACK, "A blizzard: fierce wind driving icy snow", ("wind", "snow", "storm", "winter", "ambience"),
       loopable=True, use_when=("an arctic expedition or snowstorm", "a survival scene in the cold"))
def blizzard(rng, duration=10.0, intensity=0.8):
    def side(g):
        gust = kit.gusts(g, duration, 0.3, 0.35, 1.0)
        body = _body(g, duration, gust, 300, 1300, 1.3)
        snow = core.highpass(core.pink(g, duration), 3500) * (0.15 + 0.35 * intensity) * gust
        whistle = core.sweep_band(core.white(g, duration), 950 * (1 + 0.15 * core.drift(g, duration, 0.4)), 0.06)
        return body + snow + whistle * gust ** 3 * 0.8

    return core.spread(rng, side)


@sound(PACK, "A sandstorm: roaring wind full of hissing sand", ("wind", "sand", "desert", "storm", "ambience"),
       loopable=True, use_when=("a desert crossing", "a harsh, dry and hostile landscape"))
def sandstorm(rng, duration=10.0, intensity=0.7):
    def side(g):
        gust = kit.gusts(g, duration, 0.35, 0.3, 1.0)
        body = _body(g, duration, gust, 200, 900, 1.2) * 0.8
        sand = kit.pepper(g, duration, 4000 + 4000 * intensity, kit.ticks(g, 8, 3000, 10000, 0.0003, 0.001), 0.05,
                          0.4, 0.2 + 0.8 * gust)
        return body + sand * 0.25

    return core.spread(rng, side)


@sound(PACK, "A strong gale buffeting and roaring", ("wind", "storm", "ambience", "heavy"), loopable=True,
       use_when=("a cliff top or ship deck in a storm", "an epic, hostile weather moment"))
def gale(rng, duration=10.0, intensity=0.8):
    def side(g):
        gust = kit.gusts(g, duration, 0.3, 0.3, 1.0)
        buffet = core.lowpass(core.brown(g, duration), 300) * kit.gusts(g, duration, 1.5, 0.0, 2.0) * (0.5 + 0.5 * intensity)
        body = _body(g, duration, gust, 150, 600, 1.4)
        return buffet + body * 0.7

    return core.spread(rng, side)


@sound(PACK, "Wind whistling through a gap in a door or window", ("wind", "whistle", "indoor", "ambience"),
       loopable=True, use_when=("an old drafty house in winter", "a quiet but uneasy interior"))
def wind_whistle(rng, duration=10.0, intensity=0.6):
    def side(g):
        gust = kit.gusts(g, duration, 0.2, 0.15, 1.0)
        air = _body(g, duration, gust, 250, 600) * 0.3
        pitch = float(g.uniform(850, 1150)) * (1 + 0.12 * core.drift(g, duration, 0.3))
        tone = core.sweep_band(core.white(g, duration), pitch, 0.02) * gust ** 2 * (3.0 + 2.0 * intensity)
        overtone = core.sweep_band(core.white(g, duration), pitch * 2.01, 0.02) * gust ** 3 * 0.8
        return air + tone + overtone

    return core.spread(rng, side)


@sound(PACK, "A single gust of wind rushing past", ("wind", "gust", "one-shot", "air"),
       use_when=("a door opening onto a windy landscape", "a ghostly presence passing by"))
def wind_gust(rng, duration=4.0, intensity=0.7):
    swell = kit.hump(duration, 0.4, 0.15) * core.curve([(0, 1), (0.8, 1), (1, 0)], duration)

    def side(g):
        body = kit.air(g, duration, 250 + (700 + 900 * intensity) * swell, 1.2) * swell
        leaves = core.lowpass(rustle(g, duration, 4000, 1200, 5000, 0.002, 0.005, swell ** 3), 6000) * 0.1
        return body + leaves

    return kit.settle(core.spread(rng, side), 0.3)
