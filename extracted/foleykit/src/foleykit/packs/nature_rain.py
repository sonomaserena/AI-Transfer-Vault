"""Rain and hail on different surfaces. All but hail_burst loop: render(name, loop=True)."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound
from . import nature_kit as kit

PACK = "nature"


@sound(PACK, "Light drizzle pattering softly on leaves and pavement", ("rain", "weather", "ambience", "soft"),
       loopable=True, use_when=("a quiet grey rainy day", "a gentle sleep or study background"))
def drizzle(rng, duration=10.0, intensity=0.5):
    def side(g):
        hush = kit.gusts(g, duration, 0.15, 0.6)
        wash = kit.bed(g, duration, 700, 9000) * 0.2 * hush
        leaves = kit.pepper(g, duration, 150 * (0.5 + intensity), kit.ticks(g, 10, 700, 4500, 0.002, 0.006, 1.4), 0.05, 0.6)
        pavement = kit.pepper(g, duration, 500 * (0.5 + intensity), kit.ticks(g, 8, 2000, 8000, 0.0006, 0.002), 0.05, 0.4)
        drips = kit.pepper(g, duration, 2 * (0.5 + intensity), kit.ticks(g, 5, 300, 900, 0.006, 0.015), 0.3, 1.0)
        return wash + leaves * 0.3 + pavement * 0.2 + drips * 0.3

    return core.spread(rng, side)


@sound(PACK, "Rain hitting a window pane", ("rain", "weather", "ambience", "indoor", "glass"), loopable=True,
       use_when=("a cozy room on a rainy day", "a sad or reflective moment indoors"))
def rain_on_window(rng, duration=10.0, intensity=0.5):
    def side(g):
        outside = core.lowpass(kit.bed(g, duration, 300, 7000), 3000) * 0.35 * kit.gusts(g, duration, 0.15, 0.6)
        glass = kit.pings(g, 8, 2600, 5200, tau=0.0015, ratios=(1.0, 1.73, 2.9))
        taps = kit.pepper(g, duration, 60 + 140 * intensity, glass, 0.05, 0.8)
        knocks = kit.pepper(g, duration, 150 + 250 * intensity, kit.ticks(g, 8, 1200, 5000, 0.001, 0.003), 0.05, 0.7)
        return outside + taps * 0.12 + knocks * 0.3

    return core.spread(rng, side)


@sound(PACK, "Rain pattering on a tin roof", ("rain", "weather", "ambience", "metal"), loopable=True,
       use_when=("a shed, barn or shack in the rain", "a rural or rustic rainy night"))
def rain_on_tin_roof(rng, duration=10.0, intensity=0.6):
    def side(g):
        tin = [kit.layer(t, p, 0.35) for p, t in zip(kit.pings(g, 12, 1100, 3400, tau=0.008, ratios=(1.0, 2.32, 4.25, 6.63)),
                                                   kit.ticks(g, 12, 1500, 6000, 0.001, 0.003))]
        drum = kit.pepper(g, duration, 300 + 600 * intensity, tin, 0.05, 0.7)
        hum = core.resonate(core.brown(g, duration), [(140, 6, 1.0), (233, 8, 0.6), (410, 10, 0.3)]) * 0.04
        wash = kit.bed(g, duration, 600, 8000) * 0.3
        return drum * 0.3 + hum + wash

    return core.spread(rng, side)


@sound(PACK, "Rain pattering on a tent canvas, heard from inside", ("rain", "weather", "ambience", "camping"),
       loopable=True, use_when=("camping or hiking at night", "a snug shelter from a storm"))
def rain_on_tent(rng, duration=10.0, intensity=0.6):
    def side(g):
        canvas = [kit.layer(k, t, 0.6) for k, t in zip(kit.thuds(g, 8, 190, 240, tau=0.006),
                                                       kit.ticks(g, 8, 500, 1800, 0.003, 0.008))]
        pats = kit.pepper(g, duration, 200 + 400 * intensity, canvas, 0.05, 0.7)
        outside = core.lowpass(kit.bed(g, duration, 200, 4000), 2200) * 0.12
        return pats * 0.35 + outside

    return core.spread(rng, side)


@sound(PACK, "Rain pattering on an umbrella overhead", ("rain", "weather", "ambience", "city"), loopable=True,
       use_when=("walking in the rain", "waiting at a bus stop in a shower"))
def rain_on_umbrella(rng, duration=10.0, intensity=0.6):
    def side(g):
        fabric = kit.ticks(g, 10, 600, 2600, 0.002, 0.005, width=1.2)
        skin = kit.thuds(g, 6, 380, 720, tau=0.006)
        taps = kit.pepper(g, duration, 150 + 300 * intensity, fabric, 0.05, 0.8)
        drum = kit.pepper(g, duration, 60 + 120 * intensity, skin, 0.05, 0.5)
        street = kit.bed(g, duration, 1200, 9000) * 0.12
        splashes = kit.pepper(g, duration, 300 + 500 * intensity, kit.ticks(g, 6, 2500, 8000, 0.0006, 0.002), 0.05, 0.3)
        return taps * 0.35 + drum * 0.25 + street + splashes * 0.2

    return core.spread(rng, side)


@sound(PACK, "Torrential downpour roaring on the ground", ("rain", "weather", "ambience", "heavy"), loopable=True,
       use_when=("a monsoon or flash-flood scene", "a dramatic storm outside"))
def downpour(rng, duration=10.0, intensity=0.8):
    def side(g):
        surge = kit.gusts(g, duration, 0.2, 0.6)
        roar = kit.bed(g, duration, 250, 10000) * (0.45 + 0.25 * intensity) * surge
        low = core.lowpass(core.brown(g, duration), 260) * 0.2 * surge
        ticks = kit.pepper(g, duration, 1500 + 1500 * intensity, kit.ticks(g, 10, 1500, 7000), 0.05, 0.6)
        plops = kit.pepper(g, duration, 60 + 80 * intensity, kit.ticks(g, 6, 300, 1200, 0.004, 0.012), 0.1, 0.7)
        return roar + low + ticks * 0.4 + plops * 0.3

    return core.spread(rng, side)


@sound(PACK, "Rain falling through forest leaves, with big drops from the canopy", ("rain", "weather", "ambience",
       "forest"), loopable=True, use_when=("a forest or jungle in the rain", "a calm nature background"))
def rain_on_leaves(rng, duration=10.0, intensity=0.6):
    def side(g):
        leaves = kit.pepper(g, duration, 300 + 500 * intensity, kit.ticks(g, 10, 700, 4500, 0.002, 0.006, 1.4), 0.05, 0.6)
        drips = kit.pepper(g, duration, 3 + 4 * intensity, kit.ticks(g, 5, 300, 900, 0.006, 0.015), 0.3, 1.0)
        canopy = kit.bed(g, duration, 500, 6000) * 0.14 * kit.gusts(g, duration, 0.2, 0.6)
        return leaves * 0.35 + drips * 0.45 + canopy

    return core.spread(rng, side)


@sound(PACK, "Rain falling into puddles", ("rain", "weather", "ambience", "water"), loopable=True,
       use_when=("a wet street or courtyard", "a rainy calm after the storm"))
def rain_on_puddles(rng, duration=10.0, intensity=0.5):
    def side(g):
        plinks = kit.pepper(g, duration, 40 + 100 * intensity, kit.bubbles(g, 14, 600, 2200, 0.01, 0.03, rise=0.4), 0.05, 0.8)
        hiss = kit.pepper(g, duration, 400 + 600 * intensity, kit.ticks(g, 8, 2000, 8000, 0.0006, 0.002), 0.05, 0.4)
        wash = kit.bed(g, duration, 600, 8000) * 0.08
        return plinks * 0.35 + hiss * 0.25 + wash

    return core.spread(rng, side)


@sound(PACK, "Rain drumming on a car roof, heard from inside the car", ("rain", "weather", "ambience", "car",
       "indoor"), loopable=True, use_when=("a character waiting in a parked car", "a road trip in bad weather"))
def rain_on_car(rng, duration=10.0, intensity=0.6):
    def side(g):
        roof = kit.pings(g, 10, 350, 1100, tau=0.006, ratios=(1.0, 2.1, 3.7))
        drum = kit.pepper(g, duration, 180 + 350 * intensity, roof, 0.05, 0.7)
        knocks = kit.pepper(g, duration, 80 + 120 * intensity, kit.thuds(g, 6, 90, 220, tau=0.01), 0.05, 0.5)
        outside = core.lowpass(kit.bed(g, duration, 150, 5000), 900) * 0.25
        cabin = core.resonate(core.brown(g, duration), [(85, 5, 1.0), (160, 6, 0.5)]) * 0.08
        return core.lowpass(drum * 0.35 + knocks * 0.3, 4000) + outside + cabin

    return core.spread(rng, side)


@sound(PACK, "Rainwater dripping and trickling from a gutter", ("rain", "water", "ambience", "drip"), loopable=True,
       use_when=("the quiet after a rain shower", "a back alley or porch at night"))
def gutter_drip(rng, duration=10.0, intensity=0.5):
    def side(g):
        trickle = kit.pepper(g, duration, 60 + 120 * intensity, kit.bubbles(g, 10, 900, 2600, 0.008, 0.02), 0.05, 0.4)
        drops = kit.pepper(g, duration, 2.5 + 4 * intensity, kit.bubbles(g, 6, 550, 1000, 0.02, 0.03, rise=0.45), 0.4, 1.0)
        splats = kit.pepper(g, duration, 2.5 + 4 * intensity, kit.ticks(g, 4, 800, 3000, 0.002, 0.006), 0.2, 0.6)
        drizzle = kit.bed(g, duration, 1500, 8000) * 0.08
        return core.reverb(trickle * 0.3 + drops * 0.6 + splats * 0.25 + drizzle, 0.5, 0.12, g, tone=5000)[:, 0]

    return core.spread(rng, side)


def _hailstone(g):
    """One hailstone: a hard bright click and one or two smaller bounces."""
    seconds = 0.12
    stone = np.zeros(core.samples(seconds))
    at, gain = 0.0, 1.0
    for _ in range(int(g.integers(1, 4))):
        click = kit.ticks(g, 1, 1500, 5000, 0.0015, 0.004, 1.5)[0]
        core.place(stone, click, at, gain)
        at += float(g.uniform(0.02, 0.05))
        gain *= float(g.uniform(0.25, 0.5))
    return stone


@sound(PACK, "Hailstones rattling hard on a roof and ground", ("hail", "weather", "ambience", "ice"), loopable=True,
       use_when=("a sudden violent summer storm", "a harsh or hostile weather scene"))
def hail(rng, duration=10.0, intensity=0.6):
    def side(g):
        stones = kit.pepper(g, duration, 150 + 300 * intensity, [_hailstone(g) for _ in range(10)], 0.1, 1.0)
        roof = kit.pepper(g, duration, 40 + 60 * intensity, kit.pings(g, 6, 900, 2400, tau=0.015), 0.1, 0.6)
        wash = kit.bed(g, duration, 600, 8000) * 0.2
        return stones * 0.4 + roof * 0.2 + wash

    return core.spread(rng, side)


@sound(PACK, "Rain outside heard from a quiet room, soft and muffled", ("rain", "weather", "ambience", "indoor",
       "sleep"), loopable=True, use_when=("a sleep or relaxation track", "a quiet bedroom or study on a rainy night"))
def rain_indoors(rng, duration=10.0, intensity=0.6):
    def side(g):
        wash = kit.bed(g, duration, 150, 4000) * (0.2 + 0.1 * intensity) * kit.gusts(g, duration, 0.12, 0.7)
        patter = kit.pepper(g, duration, 2500 * (0.5 + intensity), kit.ticks(g, 10, 500, 3000, 0.002, 0.006), 0.03, 0.6)
        pane = kit.pepper(g, duration, 6 + 10 * intensity, kit.ticks(g, 6, 2000, 5000, 0.001, 0.003), 0.1, 1.0)
        # a gutter outside the window dripping on its own slow beat
        drip = core.blank(duration)
        at, period = float(g.uniform(0, 0.5)), float(g.uniform(0.35, 0.6))
        while at < duration:
            core.place(drip, kit.bubbles(g, 1, 700, 1300, 0.02, 0.035, 0.5)[0], at, g.uniform(0.5, 1.0))
            at += period * g.uniform(0.7, 1.3)
        room = kit.bed(g, duration, 60, 300) * 0.01
        return core.lowpass(wash + patter * 0.3, 2500) + core.lowpass(pane, 6000) * 0.16 + core.lowpass(drip, 3000) * 0.09 + room

    return core.spread(rng, side)


@sound(PACK, "A short burst of hail clattering down and stopping", ("hail", "weather", "ice", "one-shot"),
       use_when=("a brief hail shower in a cutscene", "ice pellets hitting a car or roof"))
def hail_burst(rng, duration=4.0, intensity=0.7):
    density = core.curve([(0, 0), (0.06, 1.0), (0.45, 0.7), (0.75, 0.04), (1, 0.0)], duration)

    def side(g):
        stones = kit.pepper(g, duration, 300 * (0.4 + intensity), [_hailstone(g) for _ in range(8)], 0.1, 1.0, density)
        roof = kit.pepper(g, duration, 80, kit.pings(g, 5, 900, 2400, tau=0.015), 0.1, 0.6, density)
        wash = kit.bed(g, duration, 800, 8000) * 0.15 * kit.shape([(0, 0), (0.25, 1.0), (2.6, 0.5), (3.4, 0)], duration)
        return stones * 0.45 + roof * 0.2 + wash

    return kit.settle(core.reverb(core.spread(rng, side), 1.0, 0.2, rng, tone=5000), 0.5)
