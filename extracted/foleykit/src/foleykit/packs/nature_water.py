"""Rivers, sea, lakes and splashes. The ambiences loop: render(name, loop=True)."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound
from . import nature_kit as kit

PACK = "nature"


# ---------------------------------------------------------------- flowing water
@sound(PACK, "A wide river flowing steadily", ("water", "river", "ambience"), loopable=True,
       use_when=("a riverbank or bridge scene", "a calm flowing background"))
def river(rng, duration=10.0, intensity=0.6):
    def side(g):
        flow = kit.gusts(g, duration, 0.6, 0.5)
        body = kit.air(g, duration, 500 + 400 * flow, 1.8, colour=1.0) * 0.5
        low = core.lowpass(core.brown(g, duration), 220) * 0.3
        gurgle = kit.pepper(g, duration, 150 + 250 * intensity, kit.bubbles(g, 16, 250, 900, 0.015, 0.04, 0.4), 0.05, 0.5)
        return body + low + gurgle * 0.3

    return core.spread(rng, side)


@sound(PACK, "Whitewater rapids rushing over rocks", ("water", "river", "ambience", "loud"), loopable=True,
       use_when=("a rafting or canyon scene", "a wild mountain river"))
def rapids(rng, duration=10.0, intensity=0.8):
    def side(g):
        flutter = kit.gusts(g, duration, 3.0, 0.6)
        body = kit.bed(g, duration, 200, 9000) * 0.7 * flutter
        low = core.lowpass(core.brown(g, duration), 300) * 0.4
        splashes = kit.pepper(g, duration, 20 + 30 * intensity, kit.bursts(g, 8, 600, 4000, 0.03, 0.12), 0.2, 1.0)
        gurgle = kit.pepper(g, duration, 300 + 300 * intensity, kit.bubbles(g, 16, 300, 1500, 0.01, 0.03, 0.5), 0.05, 0.5)
        return body + low + splashes * 0.35 + gurgle * 0.3

    return core.spread(rng, side)


@sound(PACK, "A waterfall roaring into a pool", ("water", "waterfall", "ambience", "loud"), loopable=True,
       use_when=("a jungle or mountain waterfall", "steady white noise for focus"))
def waterfall(rng, duration=10.0, intensity=0.7):
    def side(g):
        roar = core.lowpass(core.brown(g, duration), 400) * (0.4 + 0.3 * intensity)
        fall = kit.bed(g, duration, 150, 10000) * 0.8 * kit.gusts(g, duration, 0.5, 0.85)
        spray = core.highpass(core.white(g, duration), 5000) * 0.05
        pool = kit.pepper(g, duration, 600, kit.bubbles(g, 16, 200, 900, 0.015, 0.04, 0.4), 0.05, 0.4)
        return roar + fall + spray + pool * 0.2

    return core.spread(rng, side)


@sound(PACK, "A small stream trickling over pebbles", ("water", "stream", "ambience", "small"), loopable=True,
       use_when=("a garden or rock pool", "a delicate, calm nature detail"))
def trickle(rng, duration=10.0, intensity=0.5):
    def side(g):
        flow = kit.gusts(g, duration, 1.2, 0.4)
        body = kit.air(g, duration, 1200 + 800 * flow, 1.5, colour=1.0) * 0.3
        bubbles = kit.pepper(g, duration, 300 + 300 * intensity, kit.bubbles(g, 16, 600, 2200, 0.01, 0.03, 0.4), 0.05, 0.5)
        return body + bubbles * 0.3

    return core.spread(rng, side)


@sound(PACK, "A garden fountain splashing into a stone basin", ("water", "fountain", "ambience", "city"),
       loopable=True, use_when=("a courtyard, park or plaza", "a calm spa or garden scene"))
def fountain(rng, duration=10.0, intensity=0.6):
    def side(g):
        spray = kit.bed(g, duration, 600, 9000) * (0.25 + 0.15 * intensity)
        bubbles = kit.pepper(g, duration, 400, kit.bubbles(g, 16, 700, 2500, 0.01, 0.03, 0.5), 0.05, 0.4)
        plops = kit.pepper(g, duration, 40 + 60 * intensity, kit.ticks(g, 6, 300, 1500, 0.003, 0.01), 0.1, 0.6)
        basin = core.lowpass(core.brown(g, duration), 350) * 0.15
        return spray + bubbles * 0.25 + plops * 0.25 + basin

    return core.spread(rng, side)


@sound(PACK, "A tap dripping slowly into a sink of water", ("water", "drip", "indoor", "ambience"), loopable=True,
       use_when=("a quiet kitchen or bathroom", "an awkward silence or sleepless night"))
def dripping_tap(rng, duration=8.0, intensity=0.5):
    period = 0.95 - 0.4 * intensity
    track = core.blank(duration)
    at = float(rng.uniform(0.0, period))
    while at < duration:
        drop = kit.bubbles(rng, 1, 1100, 1500, 0.02, 0.028, 0.6)[0]
        splash = kit.ticks(rng, 1, 2000, 6000, 0.001, 0.003)[0] * 0.2
        core.place(track, kit.layer(drop, splash), at, rng.uniform(0.7, 1.0))
        at += period * rng.uniform(0.85, 1.15)
    room = kit.bed(rng, duration, 80, 600) * 0.004
    return core.reverb(track + room, 0.9, 0.45, rng, tone=7000)


@sound(PACK, "Thick mud bubbling and plopping in a hot pool", ("water", "mud", "volcanic", "ambience"),
       loopable=True, use_when=("a volcanic or geothermal landscape", "a witch's cauldron or swamp"))
def bubbling_mud(rng, duration=10.0, intensity=0.6):
    def blop(g):
        seconds = float(g.uniform(0.06, 0.14))
        t = core.timeline(seconds)
        hz = float(g.uniform(90, 220)) * (1 - 0.1 * t / seconds)
        body = core.sine(hz, seconds) + 0.3 * core.sine(hz * 2.1, seconds)
        pop = kit.ticks(g, 1, 300, 1200, 0.004, 0.008)[0]
        return kit.layer(body * core.decay(seconds, seconds * 0.35, 0.006), pop, 0.4)

    def side(g):
        blops = core.scatter(g, duration, 3 + 6 * intensity, blop, lambda r: r.uniform(0.3, 1.0))
        simmer = kit.pepper(g, duration, 80, kit.bubbles(g, 10, 250, 700, 0.015, 0.03, 0.15), 0.05, 0.3)
        steam = core.highpass(core.pink(g, duration), 3000) * 0.03
        return core.lowpass(blops + simmer * 0.4, 2500) + steam

    return core.spread(rng, side)


# ---------------------------------------------------------------- lakes and sea
def _lap(g, hull=None):
    """One small wave reaching the shore (or a hull): a slosh, a soft slap and a gurgle."""
    seconds = float(g.uniform(0.7, 1.1))
    swell = kit.shape([(0, 0), (0.1, 1.0), (0.3, 0.5), (seconds * 0.9, 0)], seconds)
    slosh = kit.bed(g, seconds, 250, 2500) * swell
    slap = core.fit(kit.bursts(g, 1, 700, 2000, 0.02, 0.04, 0.008)[0], len(swell))
    gurgle = kit.pepper(g, seconds, 600, kit.bubbles(g, 8, 300, 1500, 0.015, 0.035, 0.15), 0.1, 0.8, swell)
    out = slosh * 0.3 + np.roll(slap, core.samples(0.1)) * 0.4 + gurgle * 0.3
    if hull:
        out = out + core.resonate(out, [(hull, 6, 0.6), (hull * 2.3, 8, 0.3)])
    return out


@sound(PACK, "Small waves sloshing gently against a lakeshore", ("water", "lake", "ambience", "calm"), loopable=True,
       use_when=("a quiet lake or pond", "a calm reflective moment by the water"))
def lake_lapping(rng, duration=12.0, intensity=0.5):
    def side(g):
        # a ripple every second or two: it washes up, clops into a hollow between the stones and runs back fizzing
        swell, crests = kit.swells(g, duration, (1.2, 2.4), 0.5, 0.6, (0.4, 1.0))
        water = kit.air(g, duration, 400 + (750 + 900 * intensity) * swell, 1.4, colour=1.0) * (0.1 + swell) * 0.5
        wash = core.highpass(core.pink(g, duration), 2000) * swell ** 2 * 0.25
        back = kit.receding(swell)
        fizz = kit.pepper(g, duration, 2000, kit.ticks(g, 8, 2000, 7000, 0.001, 0.004), 0.05, 0.4, back)
        gurgle = kit.pepper(g, duration, 200, kit.bubbles(g, 8, 400, 1500, 0.01, 0.03, 0.3), 0.05, 0.6, back)
        out = water + wash + fizz * 0.1 + gurgle * 0.05
        for at in crests:
            hz = float(g.uniform(160, 320))
            slap = core.fit(kit.bursts(g, 1, 400, 1200, 0.015, 0.03, 0.006)[0], core.samples(0.12))
            clop = core.edges(core.resonate(slap, [(hz, 4, 1.0), (hz * 2.3, 6, 0.3)]), 0.0, 0.03)
            core.place(out, clop, max(at - 0.03, 0.0), 0.7 * g.uniform(0.4, 1.0))
        return out

    return core.spread(rng, side)


def _sea(g, duration, intensity, spacing, rise, fall, crash):
    swell, crests = kit.swells(g, duration, spacing, rise, fall)
    water = kit.air(g, duration, 280 + (800 + 1200 * intensity) * swell, 1.6, colour=1.0) * (0.16 + swell)
    foam = core.highpass(core.pink(g, duration), 2600) * swell ** 2 * 0.4
    floor = core.lowpass(core.brown(g, duration), 140) * swell * 0.6
    fizz = kit.pepper(g, duration, 3000, kit.ticks(g, 8, 2500, 8000, 0.002, 0.005), 0.05, 0.4, kit.receding(swell))
    out = water + foam + floor + fizz * 0.15
    if crash:
        for at in crests:
            seconds = float(g.uniform(0.8, 1.4))
            hit = kit.bed(g, seconds, 150, 8000) * core.decay(seconds, seconds * 0.3, 0.03)
            core.place(out, hit, max(at - 0.05, 0.0), crash * g.uniform(0.6, 1.0))
    return out, swell


@sound(PACK, "Calm ocean waves washing onto a beach", ("water", "sea", "beach", "ambience", "calm"),
       loopable=True, use_when=("a quiet beach or seaside holiday", "a meditation or sleep background"))
def calm_sea(rng, duration=16.0, intensity=0.4):
    return core.spread(rng, lambda g: _sea(g, duration, intensity, (6.0, 9.0), 2.6, 3.0, 0.0)[0] * 0.8)


@sound(PACK, "Waves crashing on a rocky shore", ("water", "sea", "coast", "ambience", "rocks"), loopable=True,
       use_when=("a cliff or rocky coastline", "a lighthouse or windswept shore"))
def rocky_shore(rng, duration=16.0, intensity=0.7):
    def side(g):
        sea, swell = _sea(g, duration, intensity, (4.5, 7.0), 1.6, 2.0, 0.9)
        pebbles = kit.pepper(g, duration, 900, kit.ticks(g, 10, 1200, 6000, 0.002, 0.006), 0.05, 0.7,
                             kit.receding(swell, 0.6))
        return sea + pebbles * 0.3

    return core.spread(rng, side)


@sound(PACK, "A rough sea with big waves breaking", ("water", "sea", "storm", "ambience", "heavy"), loopable=True,
       use_when=("a ship at sea in a storm", "a dramatic coastal scene"))
def stormy_sea(rng, duration=16.0, intensity=0.9):
    def side(g):
        sea, _ = _sea(g, duration, intensity, (3.5, 5.5), 1.5, 2.2, 1.3)
        wind = kit.air(g, duration, 300 + 700 * kit.gusts(g, duration, 0.3), 1.2) * 0.3
        roar = core.lowpass(core.brown(g, duration), 200) * 0.3
        return sea + wind + roar

    return core.spread(rng, side)


@sound(PACK, "Water sloshing against a wooden boat hull", ("water", "boat", "lake", "ambience"), loopable=True,
       use_when=("sitting in a rowing boat or on a pier", "a fishing or harbour scene"))
def boat_lapping(rng, duration=10.0, intensity=0.5):
    def side(g):
        track = core.blank(duration)
        at = float(g.uniform(0, 0.8))
        hull = float(g.uniform(160, 240))
        while at < duration:
            core.place(track, _lap(g, hull), at, g.uniform(0.4, 1.0))
            at += float(g.uniform(0.6, 1.6)) * (1.4 - 0.6 * intensity)
        water = kit.bed(g, duration, 200, 2500) * 0.05
        return track + water

    return core.spread(rng, side)


@sound(PACK, "Being underwater: a muffled low rumble and drifting bubbles", ("water", "underwater", "ambience",
       "muffled"), loopable=True, use_when=("a diving or swimming scene", "a dreamy, isolated or sinking moment"))
def underwater(rng, duration=10.0, intensity=0.5):
    def side(g):
        swell = kit.gusts(g, duration, 0.15, 0.4)
        rumble = core.lowpass(core.brown(g, duration), 300) * swell
        murk = kit.bed(g, duration, 80, 600) * 0.3
        bubbles = kit.pepper(g, duration, 6 + 12 * intensity, kit.bubbles(g, 10, 180, 600, 0.025, 0.045, 0.5), 0.1, 1.0)
        return core.lowpass(rumble + murk + bubbles * 0.25, 900)

    return core.spread(rng, side)


# ---------------------------------------------------------------- one-shots
def _plunk(seconds, low, high):
    """The air pocket closing behind something entering water: a hollow tone whose pitch rises fast."""
    hz = low * (high / low) ** (core.timeline(seconds) / seconds)
    return core.edges(core.sine(hz, seconds) * core.decay(seconds, seconds * 0.3, 0.003), 0.0, seconds * 0.3)


def _droplets(g, seconds, rate, density, low=900, high=4000):
    """Spray: many small drops, each a tiny bubble ping or a tick, following `density` (0..1)."""
    pings = kit.pepper(g, seconds, rate, kit.bubbles(g, 12, low, high, 0.004, 0.015, 0.8), 0.05, 0.8, density)
    ticks = kit.pepper(g, seconds, rate * 0.6, kit.ticks(g, 8, low * 1.5, high * 1.5, 0.002, 0.004), 0.05, 0.6, density)
    return pings + ticks * 0.5


def _splash(g, duration, size):
    """An object entering water: a thump, the crown of spray, the pocket closing, a bubble cloud and drops falling back."""
    t = core.timeline(duration)
    thump = core.lowpass(core.white(g, duration), 200 + 200 / size) * core.decay(duration, 0.03 * size, 0.006)
    crown = np.clip(t / 0.01, 0, 1) * np.exp(-t / (0.08 * size))
    sheet = kit.bed(g, duration, 400, 6000) * crown * (0.4 + 0.6 * kit.chatter(g, duration, 60))
    spray = _droplets(g, duration, 3000, crown)
    cloud = kit.pepper(g, duration, 400, kit.bubbles(g, 12, 300 / size ** 0.5, 1400, 0.01, 0.03, 0.5), 0.1, 0.8,
                       kit.shape([(0, 0), (0.03, 1), (0.25 * size, 0.2), (0.5 * size, 0)], duration))
    fall = np.clip((t - 0.2 * size) / 0.1, 0, 1) * np.exp(-np.clip(t - 0.2 * size, 0, None) / (0.35 * size))
    drops = _droplets(g, duration, 250 * size, fall, 700, 3000)
    pocket = np.roll(core.fit(_plunk(0.06 * size, 120 / size, 450 / size), len(t)), core.samples(0.04 * size))
    return thump * 0.3 + sheet * 0.4 + spray * 0.3 + cloud * 0.25 + drops * 0.35 + pocket * 0.3


@sound(PACK, "An object plunging into water with a splash", ("water", "splash", "one-shot"),
       use_when=("something thrown into a lake or river", "a character dropping an item in water"))
def splash(rng, duration=2.5, size=1.0):
    wet = core.spread(rng, lambda g: _splash(g, duration, size))
    return kit.settle(core.reverb(wet, 0.8, 0.2, rng, tone=5000), 0.4)


@sound(PACK, "A person jumping into water with a big splash, spray raining back down", ("water", "splash",
       "one-shot", "big"), use_when=("a swimmer diving into a pool or lake", "a body falling overboard"))
def big_splash(rng, duration=4.0, intensity=0.8):
    t = core.timeline(duration)
    rain = np.clip((t - 0.2) / 0.15, 0, 1) * np.exp(-np.clip(t - 0.2, 0, None) / 0.6)

    def side(g):
        whump = core.lowpass(core.brown(g, duration), 140) * core.decay(duration, 0.2, 0.01) * 0.6
        sheet = kit.bed(g, duration, 250, 8000) * core.decay(duration, 0.25, 0.01) * (0.6 + 0.4 * intensity)
        cloud = kit.pepper(g, duration, 600, kit.bubbles(g, 10, 200, 1000, 0.015, 0.04, 0.4), 0.1, 0.8,
                           kit.shape([(0, 0), (0.05, 1), (0.6, 0.1), (1.2, 0)], duration))
        spray = kit.pepper(g, duration, 2500, kit.ticks(g, 8, 1500, 5000, 0.003, 0.008, 1.1), 0.1, 0.6, rain)
        return whump + sheet + cloud * 0.15 + spray * 0.3

    return kit.settle(core.reverb(core.spread(rng, side), 0.8, 0.2, rng, tone=5000), 0.6)


@sound(PACK, "A small pebble dropping into water with a plop", ("water", "plop", "one-shot", "small"),
       use_when=("a stone skipped or tossed into a pond", "a tiny reveal or idea moment"))
def pebble_plop(rng, duration=1.2, pitch=0.0):
    hz = float(rng.uniform(380, 480)) * core.semitones(pitch)
    seconds = 0.04
    t = core.timeline(seconds)
    plop = core.sine(hz * (1 + 1.0 * t / seconds), seconds) * core.decay(seconds, 0.014, 0.002)
    track = core.blank(duration)
    core.place(track, kit.ticks(rng, 1, 1500, 5000, 0.001, 0.003)[0], 0.0, 0.3)
    core.place(track, core.edges(plop, 0.001, 0.01), 0.005)
    fizz = kit.pepper(rng, 0.4, 60, kit.bubbles(rng, 6, 900, 2400, 0.008, 0.02, 0.5), 0.05, 0.4, core.decay(0.4, 0.1, 0.02))
    core.place(track, fizz, 0.05, 0.3)
    return kit.settle(core.reverb(track, 0.6, 0.15, rng, tone=6000), 0.3)


@sound(PACK, "A foot stomping into a puddle", ("water", "splash", "footstep", "one-shot"),
       use_when=("running through a wet street", "a kid jumping in puddles"))
def puddle_splash(rng, duration=1.4, intensity=0.8):
    def side(g):
        t = core.timeline(duration)
        slap = core.bandpass(core.white(g, duration), 400, 2500) * core.decay(duration, 0.012, 0.001)
        stomp = core.lowpass(core.white(g, duration), 200) * core.decay(duration, 0.03, 0.003)
        crown = np.clip(t / 0.008, 0, 1) * np.exp(-t / 0.07)
        sheet = kit.bed(g, duration, 500, 6000) * crown * (0.4 + 0.6 * kit.chatter(g, duration, 60)) * intensity
        spray = _droplets(g, duration, 4000, crown)
        fall = np.clip((t - 0.12) / 0.05, 0, 1) * np.exp(-np.clip(t - 0.12, 0, None) / 0.18)
        drops = _droplets(g, duration, 400, fall, 800, 3500)
        return slap * 0.4 + stomp * 0.6 + sheet * 0.5 + spray * 0.4 * intensity + drops * 0.4

    return kit.settle(core.reverb(core.spread(rng, side), 0.5, 0.15, rng, tone=5000), 0.3)


@sound(PACK, "A single ocean wave crashing and washing up the beach", ("water", "sea", "wave", "one-shot"),
       use_when=("a beach establishing shot", "a transition into a seaside scene"))
def wave_crash(rng, duration=8.0, intensity=0.8):
    t = core.timeline(duration)
    build = np.clip(t / 1.6, 0, 1) ** 2
    after = np.exp(-np.clip(t - 1.6, 0, None) / 1.6)
    swell = build * after

    def side(g):
        water = kit.air(g, duration, 300 + (900 + 1200 * intensity) * swell, 1.6, colour=1.0) * swell
        crash = kit.bed(g, duration, 150, 9000) * core.decay(duration, 0.5, 0.05) * np.clip((t - 1.5) * 20, 0, 1)
        floor = core.lowpass(core.brown(g, duration), 150) * swell * 0.7
        wash = np.clip((t - 2.2) / 0.5, 0, 1) * np.exp(-np.clip(t - 2.2, 0, None) / 1.4)
        fizz = kit.pepper(g, duration, 4000, kit.ticks(g, 8, 2000, 5000, 0.004, 0.01), 0.05, 0.3, wash ** 2)
        return water + crash * intensity + floor + core.lowpass(fizz, 7000) * 0.3

    return kit.settle(core.spread(rng, side), 1.0)


@sound(PACK, "A single water drop falling into a still pool", ("water", "drop", "one-shot", "small"),
       use_when=("a calm or meditative accent", "a cave, well or quiet bathroom"))
def water_drop(rng, duration=1.8, pitch=0.0):
    hz = float(rng.uniform(800, 1000)) * core.semitones(pitch)
    seconds = 0.035
    t = core.timeline(seconds)
    plink = core.sine(hz * (1 + 0.7 * t / seconds), seconds) * core.decay(seconds, 0.012, 0.001)
    track = core.blank(duration)
    core.place(track, kit.ticks(rng, 1, 2000, 6000, 0.0008, 0.002)[0], 0.0, 0.15)
    core.place(track, core.edges(plink, 0.001, 0.008), 0.002)
    return kit.settle(core.reverb(track, 1.2, 0.3, rng, tone=5000), 0.5)


@sound(PACK, "A burst of air bubbles rising underwater", ("water", "underwater", "bubbles", "one-shot"),
       use_when=("a diver exhaling or a sinking object", "a potion or aquarium accent"))
def bubbles_rising(rng, duration=2.5, intensity=0.7):
    density = core.curve([(0, 0), (0.05, 1), (0.4, 0.6), (0.75, 0), (1, 0)], duration)

    def side(g):
        cloud = kit.pepper(g, duration, 80 + 120 * intensity, kit.bubbles(g, 14, 200, 900, 0.015, 0.04, 0.5), 0.1, 1.0, density)
        murk = core.lowpass(core.brown(g, duration), 250) * density * 0.2
        return core.lowpass(cloud * 0.6 + murk, 2500)

    return kit.settle(core.spread(rng, side), 0.4)


@sound(PACK, "A paddle stroking through water", ("water", "paddle", "boat", "one-shot"),
       use_when=("canoeing or rowing on a lake", "a slow journey across water"))
def paddle_stroke(rng, duration=2.0, intensity=0.6):
    t = core.timeline(duration)
    pull = kit.hump(duration, 0.25, 0.09)

    def side(g):
        # the blade dipping in: a little splash and the hollow plunk of the air it drags under
        dip = np.clip(t / 0.006, 0, 1) * np.exp(-t / 0.05)
        sheet = kit.bed(g, duration, 400, 5000) * dip * (0.4 + 0.6 * kit.chatter(g, duration, 60))
        catch = _droplets(g, duration, 1500, dip) * 0.3 + core.fit(_plunk(0.05, 150, 500), len(t)) * 0.4 + sheet * 0.3
        # the pull: water churning past the blade
        churn = kit.air(g, duration, 500 + 1200 * pull, 1.0, colour=1.0) * pull * (0.4 + 0.6 * kit.chatter(g, duration, 25))
        gurgle = kit.pepper(g, duration, 200, kit.bubbles(g, 10, 200, 900, 0.015, 0.04, 0.4), 0.1, 0.8, pull)
        # the lift: water running and dripping off the blade
        lift = np.clip((t - 0.75) / 0.05, 0, 1) * np.exp(-np.clip(t - 0.75, 0, None) / 0.3)
        drips = kit.pepper(g, duration, 40, kit.bubbles(g, 6, 700, 2000, 0.012, 0.025, 0.6), 0.1, 0.8, lift)
        runoff = _droplets(g, duration, 300, lift * np.exp(-np.clip(t - 0.75, 0, None) / 0.1), 1000, 3500)
        return catch + churn * (0.6 + 0.4 * intensity) + gurgle * 0.12 + drips * 0.3 + runoff * 0.25

    return kit.settle(core.spread(rng, side), 0.3)
