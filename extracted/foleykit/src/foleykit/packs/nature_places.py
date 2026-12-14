"""Whole places: a few layers of weather, water and wildlife mixed into one bed.

All of them loop: render(name, loop=True).
"""
from __future__ import annotations

import numpy as np
from scipy import signal as sg

from .. import core
from ..registry import sound
from . import nature_kit as kit
from .nature_life import _cicada, _note, chorus, cricket_bed, frog, katydids, rasp
from .nature_water import _sea
from .nature_wind import _body, rustle

PACK = "nature"


@sound(PACK, "A swamp at night: frogs, insects and dripping water", ("swamp", "frogs", "insects", "night",
       "ambience"), loopable=True, use_when=("a bayou, marsh or swamp", "a humid, murky or creepy night"))
def swamp(rng, duration=12.0, intensity=0.6):
    def side(g):
        voices = [frog(g, (60, 110), (180, 300)), frog(g, (20, 45), (400, 700))]
        frogs = core.scatter(g, duration, 1.0 + 2.0 * intensity, lambda r: voices[int(r.integers(0, 2))](r),
                             lambda r: r.uniform(0.1, 0.5))
        drone = _cicada(g, duration, kit.gusts(g, duration, 0.1, 0.5)) * 0.02
        drips = kit.pepper(g, duration, 2, kit.bubbles(g, 4, 400, 900, 0.02, 0.035, 0.4), 0.1, 0.5)
        murk = kit.bed(g, duration, 80, 700) * 0.02
        return frogs + drone + drips * 0.2 + murk

    return core.reverb(core.spread(rng, side), 1.2, 0.35, rng, tone=3000)


@sound(PACK, "A humid jungle full of insects and calling birds", ("jungle", "birds", "insects", "tropical",
       "ambience"), loopable=True, use_when=("a rainforest or tropical island", "an expedition or adventure scene"))
def jungle(rng, duration=12.0, intensity=0.6):
    def side(g):
        drone = sum(_cicada(g, duration, kit.gusts(g, duration, 0.12, 0.3)) for _ in range(3)) * 0.05
        birds = chorus(g, duration, 1.0 + 2.0 * intensity, 6, 900, 4000, (0.05, 0.3))
        night = katydids(g, duration, 0.5) * 0.1
        air = kit.bed(g, duration, 100, 1200) * 0.03
        return drone + birds + night + air

    return core.reverb(core.spread(rng, side), 1.8, 0.45, rng, tone=4500)


@sound(PACK, "A summer meadow with insects and birds", ("meadow", "insects", "birds", "summer", "ambience"),
       loopable=True, use_when=("a picnic or walk in a sunny field", "a carefree summer afternoon"))
def summer_meadow(rng, duration=12.0, intensity=0.6):
    def side(g):
        gust = kit.gusts(g, duration, 0.2, 0.0, 1.5)
        breeze = core.sweep_band(core.pink(g, duration), 2000 + 2500 * gust, 1.4) * (0.05 + gust) * 0.15
        hoppers = core.scatter(g, duration, 1.0 + 1.5 * intensity, lambda r: rasp(r, r.uniform(0.4, 1.2), r.uniform(25, 55),
                                                                                      4000, 11000), lambda r: r.uniform(0.1, 0.4))
        birds = chorus(g, duration, 0.6 + 0.8 * intensity, 3, 3000, 6000, (0.03, 0.12))
        return breeze + hoppers * 0.4 + birds

    return core.reverb(core.spread(rng, side), 1.0, 0.2, rng, tone=6000)


@sound(PACK, "A beach at night: soft waves and crickets", ("beach", "sea", "night", "crickets", "ambience"),
       loopable=True, use_when=("a quiet coastal night", "a romantic or reflective seaside scene"))
def beach_night(rng, duration=16.0, intensity=0.5):
    def side(g):
        sea = _sea(g, duration, 0.3 + 0.3 * intensity, (6.0, 9.0), 2.6, 3.0, 0.0)[0] * 0.7
        crickets = cricket_bed(g, duration, 3) * 0.04
        return sea + crickets

    return core.spread(rng, side)


@sound(PACK, "Inside a cave: hollow air and distant dripping water", ("cave", "water", "dark", "ambience"),
       loopable=True, use_when=("exploring a cave, mine or dungeon", "a dark, isolated or suspenseful moment"))
def cave_ambience(rng, duration=12.0, intensity=0.5):
    def side(g):
        hollow = core.resonate(core.brown(g, duration), [(55, 4, 1.0), (92, 5, 0.6), (140, 6, 0.3)]) * 0.15
        draught = kit.air(g, duration, 300 + 300 * kit.gusts(g, duration, 0.1), 1.0) * 0.06
        drops = kit.pepper(g, duration, 0.6 + 1.2 * intensity, kit.bubbles(g, 5, 500, 1300, 0.02, 0.035, 0.6), 0.2, 1.0)
        return hollow + draught + drops * 0.4

    return core.reverb(core.spread(rng, side), 3.5, 0.8, rng, tone=3000)


@sound(PACK, "Cold wind on a high mountain top", ("mountain", "wind", "cold", "ambience"), loopable=True,
       use_when=("a summit or high pass", "an epic, lonely or exposed moment"))
def mountain_top(rng, duration=12.0, intensity=0.6):
    def side(g):
        gust = kit.gusts(g, duration, 0.15, 0.2, 1.3)
        body = _body(g, duration, gust, 180, 900, 1.3) * (0.6 + 0.4 * intensity)
        rumble = core.lowpass(core.brown(g, duration), 120) * gust * 0.3
        whistle = core.sweep_band(core.white(g, duration), 700 * (1 + 0.15 * core.drift(g, duration, 0.2)), 0.05)
        return body + rumble + whistle * gust ** 3 * 0.6

    return core.spread(rng, side)


@sound(PACK, "A quiet countryside morning with distant birds", ("countryside", "birds", "morning", "ambience",
       "calm"), loopable=True, use_when=("a farm or village at dawn", "a slow, peaceful opening scene"))
def countryside_morning(rng, duration=12.0, intensity=0.5):
    def side(g):
        air = kit.bed(g, duration, 80, 900) * 0.03 * kit.gusts(g, duration, 0.1, 0.5)
        far = core.lowpass(chorus(g, duration, 0.6 + 0.8 * intensity, 4, 2000, 4500, (0.05, 0.2)), 4000)
        near = chorus(g, duration, 0.15 + 0.2 * intensity, 2, 2500, 5000, (0.1, 0.3))
        return air + far * 0.5 + near

    return core.reverb(core.spread(rng, side), 2.0, 0.5, rng, tone=4500)


@sound(PACK, "A forest at night: crickets and a soft breeze", ("forest", "night", "crickets", "ambience"),
       loopable=True, use_when=("a campsite or forest after dark", "a calm but slightly uneasy night"))
def forest_night(rng, duration=14.0, intensity=0.5):
    def side(g):
        gust = kit.gusts(g, duration, 0.12, 0.1, 1.3)
        breeze = kit.air(g, duration, 800 + 1500 * gust, 1.0, colour=1.0) * gust * 0.05
        leaves = rustle(g, duration, 3000, 1500, 6000, 0.001, 0.003, 0.05 + 0.6 * gust ** 2) * 0.02
        near = sum(_field_cricket(g, duration, float(g.uniform(4000, 4800)), float(g.uniform(1.2, 2.5)), int(g.integers(3, 5)))
                   * g.uniform(0.3, 1.0) for _ in range(2 + int(round(3 * intensity))))
        # further off, many crickets blur into a soft pulsing trill
        t = core.timeline(duration)
        far = sum(core.sine(float(g.uniform(3500, 4500)), duration) * (0.5 + 0.5 * np.sin(2 * np.pi * float(g.uniform(25, 45)) * t)) ** 2
                  * kit.gusts(g, duration, 0.2, 0.3) for _ in range(4))
        return breeze + leaves + near * 0.06 + far * 0.02

    return core.reverb(core.spread(rng, side), 2.0, 0.4, rng, tone=3500)


def _field_cricket(g, duration, hz, rate, pulses):
    """One cricket: a chirp of a few short pulses (about 15 ms each), repeated `rate` times a second."""
    syllable = _note(0.014, hz * 1.01, hz * 0.99, overtone=0.0)
    gap = core.samples(0.03)
    chirp = np.zeros(gap * pulses + len(syllable))
    for k in range(pulses):
        chirp[k * gap:k * gap + len(syllable)] += syllable
    return sg.oaconvolve(kit.train(g, duration, rate, 0.04), chirp)[: core.samples(duration)]


@sound(PACK, "A riverbank with flowing water and singing birds", ("river", "birds", "water", "ambience"),
       loopable=True, use_when=("a picnic or fishing spot", "a fresh, green and lively outdoor scene"))
def riverside(rng, duration=12.0, intensity=0.6):
    def side(g):
        flow = kit.gusts(g, duration, 0.6, 0.5)
        water = kit.air(g, duration, 500 + 400 * flow, 1.8, colour=1.0) * 0.25
        gurgle = kit.pepper(g, duration, 200, kit.bubbles(g, 12, 300, 1200, 0.015, 0.04, 0.4), 0.05, 0.4)
        birds = chorus(g, duration, 0.8 + 1.2 * intensity, 4, 2500, 5000, (0.05, 0.25))
        return water + gurgle * 0.15 + birds

    return core.spread(rng, side)


@sound(PACK, "A quiet snowy forest with a soft cold wind blowing", ("forest", "snow", "winter", "wind", "ambience"),
       loopable=True, use_when=("a winter walk or cabin in the woods", "a silent, cold and still scene"))
def winter_forest(rng, duration=12.0, intensity=0.4):
    def side(g):
        gust = kit.gusts(g, duration, 0.12, 0.05, 1.6)
        hush = kit.air(g, duration, 500 + 1200 * gust, 1.3, colour=1.2) * (0.05 + gust) * (0.5 + 0.5 * intensity)
        low = _body(g, duration, gust, 150, 350) * 0.1
        return hush + low

    return core.spread(rng, side)


@sound(PACK, "Wind rustling dry leaves in an autumn forest", ("forest", "autumn", "leaves", "wind", "ambience"),
       loopable=True, use_when=("an autumn walk in the woods", "a nostalgic or melancholic mood"))
def autumn_forest(rng, duration=12.0, intensity=0.6):
    def side(g):
        gust = kit.gusts(g, duration, 0.18, 0.05, 1.5)
        air = _body(g, duration, gust, 300, 900) * 0.25
        hush = core.sweep_band(core.pink(g, duration), 2000 + 3000 * gust, 1.3) * gust ** 1.5 * 0.5
        leaves = rustle(g, duration, 10000 + 6000 * intensity, 1500, 8000, 0.001, 0.003, 0.05 + 0.95 * gust ** 2)
        return air + hush + leaves * 0.06

    return core.reverb(core.spread(rng, side), 1.2, 0.2, rng, tone=5000)
