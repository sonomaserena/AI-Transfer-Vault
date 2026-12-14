"""Fire: hearths, bonfires, torches and embers. The ambiences loop: render(name, loop=True)."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound
from . import nature_kit as kit

PACK = "nature"


def _crackles(g, count=12, low=800, high=4000):
    """Wood crackle: short bright noise snaps."""
    return kit.ticks(g, count, low, high, 0.002, 0.009, 1.3)


def _pops(g, count=5, low=250, high=700):
    """Louder wood pops: a snap that rings briefly in the wood."""
    return [kit.layer(t, p, 0.5) for t, p in zip(kit.ticks(g, count, 1000, 3500, 0.003, 0.008),
                                                   kit.thuds(g, count, low, high, tau=0.01))]


def _roar(g, duration, cutoff, rate, depth):
    """The flame body: low noise that flutters."""
    flutter = kit.gusts(g, duration, rate, 1 - depth)
    return core.lowpass(core.brown(g, duration), cutoff) * flutter


@sound(PACK, "A fireplace crackling softly indoors", ("fire", "fireplace", "indoor", "ambience", "cozy"),
       loopable=True, use_when=("a cozy living room or cabin", "a warm winter evening background"))
def fireplace(rng, duration=10.0, intensity=0.5):
    def side(g):
        roar = _roar(g, duration, 250, 1.5, 0.5) * 0.5
        hiss = core.highpass(core.pink(g, duration), 3000) * 0.04
        crackle = kit.pepper(g, duration, 15 + 30 * intensity, _crackles(g), 0.1, 1.0)
        pops = kit.pepper(g, duration, 0.6 + 1.0 * intensity, _pops(g), 0.4, 1.0)
        return roar + hiss + crackle * 0.5 + pops * 0.6

    return core.reverb(core.spread(rng, side), 0.6, 0.15, rng, tone=4000)


@sound(PACK, "A large bonfire roaring and crackling", ("fire", "bonfire", "outdoor", "ambience", "loud"),
       loopable=True, use_when=("a beach party or camp at night", "a ritual or gathering around a fire"))
def bonfire(rng, duration=10.0, intensity=0.7):
    def side(g):
        roar = _roar(g, duration, 450, 2.5, 0.6) * (0.6 + 0.4 * intensity)
        surge = kit.gusts(g, duration, 0.4, 0.0, 2.0)
        whoosh = kit.air(g, duration, 300 + 600 * surge, 1.0) * surge * 0.4
        crackle = kit.pepper(g, duration, 40 + 60 * intensity, _crackles(g, 14, 700, 5000), 0.1, 1.0)
        pops = kit.pepper(g, duration, 1.5 + 2 * intensity, _pops(g, 6, 200, 600), 0.4, 1.0)
        hiss = core.highpass(core.pink(g, duration), 2800) * 0.12
        return roar + whoosh + hiss + crackle * 0.55 + pops * 0.6

    return core.spread(rng, side)


@sound(PACK, "A burning torch fluttering in the wind", ("fire", "torch", "flame", "ambience"), loopable=True,
       use_when=("a dungeon corridor or castle wall", "a night procession or cave exploration"))
def torch(rng, duration=8.0, intensity=0.6):
    def side(g):
        flutter = kit.gusts(g, duration, 9.0, 0.2, 1.5)
        flame = core.lowpass(core.brown(g, duration), 700) * flutter
        flap = kit.air(g, duration, 250 + 500 * kit.gusts(g, duration, 0.8), 1.0) * kit.gusts(g, duration, 0.5, 0.2) * 0.3
        crackle = kit.pepper(g, duration, 3 + 6 * intensity, _crackles(g, 8, 1000, 4000), 0.1, 0.7)
        hiss = core.highpass(core.pink(g, duration), 2800) * 0.08 * flutter
        return flame * (0.6 + 0.4 * intensity) + flap + hiss + crackle * 0.3

    return core.spread(rng, side)


@sound(PACK, "Glowing embers ticking and hissing softly", ("fire", "embers", "ambience", "quiet"), loopable=True,
       use_when=("the end of a campfire night", "a quiet, intimate or sleepy moment"))
def embers(rng, duration=10.0, intensity=0.4):
    def side(g):
        glow = core.lowpass(core.brown(g, duration), 150) * 0.15
        hiss = core.highpass(core.pink(g, duration), 2500) * 0.05 * kit.gusts(g, duration, 0.3, 0.4)
        crackle = kit.pepper(g, duration, 4 + 10 * intensity, _crackles(g, 8, 1200, 5000), 0.05, 0.6)
        tinks = kit.pepper(g, duration, 1 + 2 * intensity, kit.pings(g, 4, 3000, 6000, tau=0.004), 0.1, 0.4)
        return glow + hiss + crackle * 0.5 + tinks * 0.15

    return core.spread(rng, side)


@sound(PACK, "A raging forest fire roaring with cracking wood", ("fire", "wildfire", "disaster", "ambience", "loud"),
       loopable=True, use_when=("a wildfire or burning building", "a disaster or war scene"))
def wildfire(rng, duration=12.0, intensity=0.8):
    def side(g):
        roar = _roar(g, duration, 600, 2.0, 0.5) * (0.8 + 0.4 * intensity)
        surge = kit.gusts(g, duration, 0.3, 0.2, 1.5)
        whoosh = kit.air(g, duration, 250 + 700 * surge, 1.2) * surge * 0.6
        bursts = kit.gusts(g, duration, 0.6, 0.0, 3.0)
        crackle = kit.pepper(g, duration, 200 + 200 * intensity, _crackles(g, 16, 600, 5000), 0.1, 1.0, 0.2 + 0.8 * bursts)
        pops = kit.pepper(g, duration, 3 + 3 * intensity, _pops(g, 6, 150, 500), 0.4, 1.0)
        hiss = core.highpass(core.pink(g, duration), 2800) * 0.15
        return roar + whoosh + hiss + crackle * 0.5 + pops * 0.7

    return core.spread(rng, side)


@sound(PACK, "A fire igniting with a soft whoosh and starting to crackle", ("fire", "ignite", "one-shot", "whoosh"),
       use_when=("lighting a campfire, stove or torch", "a fire spell or flame power-up"))
def fire_ignite(rng, duration=4.0, intensity=0.7):
    t = core.timeline(duration)
    flare = kit.shape([(0, 0), (0.25, 1.0), (0.6, 0.55), (3.6, 0.0)], duration)

    def side(g):
        whump = core.lowpass(core.brown(g, duration), 160) * kit.hump(duration, 0.06, 0.03) * 1.2
        whoosh = kit.air(g, duration, 300 + 1200 * flare ** 2, 1.1) * flare
        roar = _roar(g, duration, 400, 3.0, 0.5) * flare * 0.6
        crackle = kit.pepper(g, duration, 30 + 30 * intensity, _crackles(g, 8), 0.1, 0.8, np.clip((t - 0.2) * 3, 0, 1) * flare)
        hiss = core.highpass(core.pink(g, duration), 2800) * 0.1 * flare
        return whump + whoosh * (0.6 + 0.4 * intensity) + roar + hiss + crackle * 0.4

    return kit.settle(core.spread(rng, side), 0.4)


@sound(PACK, "Water poured on a fire, hissing and steaming", ("fire", "water", "steam", "one-shot"),
       use_when=("putting out a campfire", "a quench, cool-down or defeat moment"))
def fire_douse(rng, duration=4.0, intensity=0.7):
    t = core.timeline(duration)
    steam = kit.shape([(0, 0), (0.12, 1.0), (0.8, 0.6), (3.5, 0.0)], duration)

    def side(g):
        pour = kit.bed(g, duration, 300, 4000) * kit.shape([(0, 0), (0.05, 1), (0.6, 0.5), (1.0, 0)], duration) * 0.4
        hiss = core.highpass(core.white(g, duration), 2500) * steam * (0.4 + 0.3 * intensity)
        sizzle = kit.pepper(g, duration, 400, kit.ticks(g, 8, 2500, 7000, 0.002, 0.006), 0.05, 0.6, steam)
        boil = kit.pepper(g, duration, 120, kit.bubbles(g, 8, 500, 1600, 0.01, 0.03, 0.3), 0.1, 0.6, steam * np.clip(t - 0.1, 0, 1))
        return pour + hiss + sizzle * 0.3 + boil * 0.2

    return kit.settle(core.spread(rng, side), 0.4)


@sound(PACK, "Burning logs collapsing in a crackling fire", ("fire", "wood", "one-shot", "collapse"),
       use_when=("a campfire settling late at night", "a quiet beat in a fireside conversation"))
def log_collapse(rng, duration=3.5, intensity=0.7):
    t = core.timeline(duration)

    def side(g):
        track = core.blank(duration)
        at = 0.02
        for _ in range(int(g.integers(3, 6))):
            knock = kit.thuds(g, 1, 140, 380, tau=0.03)[0]
            core.place(track, knock, at, g.uniform(0.5, 1.0) * (0.6 + 0.4 * intensity))
            at += float(g.uniform(0.06, 0.2))
        rubble = kit.pepper(g, duration, 400, _crackles(g, 10, 900, 5000), 0.1, 0.8, core.decay(duration, 0.35, 0.01))
        flare = core.lowpass(core.brown(g, duration), 400) * kit.hump(duration, 0.15, 0.08) * 0.5
        tinkle = kit.pepper(g, duration, 6, kit.pings(g, 4, 2500, 5000, tau=0.005), 0.1, 0.4, np.clip((t - 0.3), 0, 1) * np.exp(-t / 1.2))
        bed = _roar(g, duration, 300, 1.5, 0.5) * 0.25 * np.exp(-t / 2.5)
        hiss = core.highpass(core.pink(g, duration), 2800) * 0.06 * np.exp(-t / 2.5)
        return track + rubble * 0.4 + flare + tinkle * 0.2 + bed + hiss

    return kit.settle(core.spread(rng, side), 0.4)
