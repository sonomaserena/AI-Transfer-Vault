"""Footsteps on natural ground, and things that snap, fall and crack outdoors. All one-shots."""
from __future__ import annotations

import numpy as np
from scipy import signal as sg

from .. import core
from ..registry import sound
from . import nature_kit as kit
from .nature import _tearing

PACK = "nature"


# ---------------------------------------------------------------- footsteps
def _heel(g, seconds=0.2, cutoff=300):
    """The weight landing: a dull, soft low thump."""
    return core.lowpass(core.white(g, seconds), cutoff) * core.decay(seconds, 0.03, 0.012)


def _press(seconds, attack, release, roll, toe=0.7):
    """Heel then toe: an envelope with two soft peaks."""
    t = core.timeline(seconds)
    heel = np.clip(t / attack, 0, 1) * np.exp(-t / release)
    second = np.clip((t - roll) / attack, 0, 1) * np.exp(-np.clip(t - roll, 0, None) / release) * toe
    return np.clip(heel + second, 0, 1)


def _steps(rng, duration, count, pace, step):
    return kit.settle(core.stereo(kit.walk(rng, duration, count, step, pace)), 0.3)


@sound(PACK, "Footsteps on grass", ("footsteps", "grass", "walking", "one-shot"),
       use_when=("someone crossing a lawn or field", "a quiet approach outdoors"))
def steps_grass(rng, duration=3.4, count=5, pace=0.58):
    def step(g):
        seconds = 0.35
        press = _press(seconds, 0.02, 0.06, 0.09)
        swish = kit.bed(g, seconds, 800, 7000) * press
        blades = kit.pepper(g, seconds, 6000, kit.ticks(g, 6, 1500, 4500, 0.003, 0.008), 0.05, 0.4, press)
        return core.fit(_heel(g), core.samples(seconds)) * 0.4 + swish * 0.4 + blades * 0.05

    return _steps(rng, duration, count, pace, step)


@sound(PACK, "Footsteps on gravel", ("footsteps", "gravel", "walking", "one-shot"),
       use_when=("walking up a driveway or path", "a tense approach outside a house"))
def steps_gravel(rng, duration=3.4, count=5, pace=0.58):
    def step(g):
        seconds = 0.35
        press = _press(seconds, 0.008, 0.05, 0.08)
        stones = kit.pepper(g, seconds, 4000, kit.ticks(g, 10, 700, 4000, 0.004, 0.01, 1.2), 0.1, 1.0, press ** 1.5)
        return core.fit(_heel(g), core.samples(seconds)) * 0.5 + stones * 0.15

    return _steps(rng, duration, count, pace, step)


@sound(PACK, "Footsteps crunching through fresh snow", ("footsteps", "snow", "winter", "walking", "one-shot"),
       use_when=("a winter walk", "a lone figure crossing a snowy field"))
def steps_snow(rng, duration=3.6, count=5, pace=0.62):
    def step(g):
        seconds = 0.4
        t = core.timeline(seconds)
        press = np.clip(t / 0.12, 0, 1) ** 1.5 * np.exp(-np.clip(t - 0.12, 0, None) / 0.04)
        squeak = kit.pepper(g, seconds, 5000, kit.ticks(g, 16, 800, 3500, 0.004, 0.01, 1.4), 0.1, 1.0, press ** 1.5)
        packed = core.bandpass(core.white(g, seconds), 250, 1200) * press * 0.3
        return core.fit(_heel(g, cutoff=200), core.samples(seconds)) * 0.4 + squeak * 0.2 + packed

    return _steps(rng, duration, count, pace, step)


def _leaf_crunch(g, seconds, ramp=0.1, hold=0.1, rustle=0.12):
    """A foot pressing into dry leaf litter: dense brittle crackle and a few bigger crumples as the weight rolls on."""
    t = core.timeline(seconds)
    press = np.clip(t / ramp, 0, 1) ** 1.5 * np.exp(-np.clip(t - ramp, 0, None) / hold)
    crackle = kit.pepper(g, seconds, 8000, kit.ticks(g, 14, 1500, 6000, 0.0015, 0.005, 1.4), 0.05, 0.4, press)
    crumple = kit.pepper(g, seconds, 400, kit.ticks(g, 6, 600, 2000, 0.003, 0.008, 1.2), 0.05, 0.6, press)
    hiss = kit.bed(g, seconds, 1500, 6000) * press
    heel = core.fit(_heel(g, 0.15, 200), len(t))
    return core.edges(heel * 0.3 + crackle * 0.2 + crumple * 0.1 + hiss * rustle, 0.0, 0.04)


@sound(PACK, "Walking through dry leaves", ("footsteps", "leaves", "autumn", "walking", "one-shot"),
       use_when=("an autumn walk in a park or forest", "someone sneaking through the woods"))
def steps_leaves(rng, duration=3.6, count=5, pace=0.62):
    return _steps(rng, duration, count, pace, lambda g: _leaf_crunch(g, 0.5))


@sound(PACK, "Footsteps squelching through thick mud", ("footsteps", "mud", "wet", "walking", "one-shot"),
       use_when=("trudging through a swamp or farm", "a hard, slow slog in bad weather"))
def steps_mud(rng, duration=4.0, count=4, pace=0.85):
    def step(g):
        seconds = 0.75
        t = core.timeline(seconds)
        # the foot sinking in: a soft thud and a wet, clumpy squish
        plant = np.clip(t / 0.015, 0, 1) * np.exp(-t / 0.09)
        thud = core.lowpass(core.white(g, seconds), 160) * core.decay(seconds, 0.05, 0.012)
        squish = core.bandpass(core.white(g, seconds), 200, 1500) * plant * kit.chatter(g, seconds, 90)
        # pulling it out against the suction: the squelch rises as air gets under the boot
        lift = float(g.uniform(0.32, 0.4))
        pull = kit.shape([(0, 0), (lift, 0), (lift + 0.06, 1.0), (lift + 0.18, 0.2), (lift + 0.25, 0)], seconds)
        suck = core.sweep_band(core.white(g, seconds), 250 + 900 * np.clip((t - lift) / 0.2, 0, 1), 0.5) * pull
        smacks = kit.pepper(g, seconds, 80, kit.bubbles(g, 6, 150, 400, 0.015, 0.03, 0.2), 0.2, 1.0, plant + pull)
        return core.lowpass(thud * 0.15 + squish + suck * kit.chatter(g, seconds, 70) + smacks * 0.2, 3000)

    return _steps(rng, duration, count, pace, step)


@sound(PACK, "Footsteps on soft sand", ("footsteps", "sand", "beach", "walking", "one-shot"),
       use_when=("a walk along a beach or desert", "a slow, warm holiday scene"))
def steps_sand(rng, duration=3.6, count=5, pace=0.62):
    def step(g):
        seconds = 0.4
        press = _press(seconds, 0.03, 0.07, 0.1)
        shift = kit.bed(g, seconds, 300, 4000) * press * 0.35
        grains = kit.pepper(g, seconds, 6000, kit.ticks(g, 8, 1500, 4000, 0.003, 0.006), 0.05, 0.4, press)
        return core.fit(_heel(g, cutoff=220), core.samples(seconds)) * 0.6 + shift + grains * 0.04

    return _steps(rng, duration, count, pace, step)


@sound(PACK, "Wading through shallow water", ("footsteps", "water", "splash", "walking", "one-shot"),
       use_when=("crossing a stream or flooded path", "walking in the shallows at the beach"))
def steps_water(rng, duration=4.0, count=4, pace=0.8):
    def step(g):
        seconds = 0.9
        t = core.timeline(seconds)
        push = kit.hump(seconds, 0.22, 0.1)
        slosh = kit.air(g, seconds, 300 + 700 * push, 1.0, colour=1.0) * push * (0.5 + 0.5 * kit.chatter(g, seconds, 25))
        # the foot breaking the surface throws up spray; the leg drags a cloud of bubbles; water runs off as it lifts
        entry = np.clip(t / 0.01, 0, 1) * np.exp(-t / 0.06)
        spray = kit.pepper(g, seconds, 2500, kit.bubbles(g, 12, 900, 3500, 0.006, 0.02, 0.6), 0.05, 0.8, entry)
        cloud = kit.pepper(g, seconds, 700, kit.bubbles(g, 12, 250, 1200, 0.012, 0.04, 0.5), 0.05, 1.0, push)
        fall = np.clip((t - 0.25) / 0.05, 0, 1) * np.exp(-np.clip(t - 0.25, 0, None) / 0.2)
        drips = kit.pepper(g, seconds, 120, kit.bubbles(g, 8, 800, 2500, 0.01, 0.025, 0.6), 0.1, 0.8, fall)
        return slosh * 0.5 + spray * 0.2 + cloud * 0.25 + drips * 0.25

    return _steps(rng, duration, count, pace, step)


# ---------------------------------------------------------------- snaps, falls and cracks
def _snap(g, size):
    """A dry branch breaking: fibres creaking, a hard crack, then splinters tearing apart."""
    seconds = 0.7 * size
    t = core.timeline(seconds)
    bend = kit.pepper(g, seconds, 600, kit.ticks(g, 6, 600, 3000, 0.002, 0.006), 0.05, 0.4,
                      kit.shape([(0, 0), (0.08 * size, 1.0), (0.1 * size, 0)], seconds))
    crack = core.highpass(_tearing(g, seconds, 0.12 * size, 900), 250)
    crack = np.roll(crack, core.samples(0.1 * size)) * (t > 0.1 * size)
    hz = float(g.uniform(500, 900)) / size
    wood = np.roll(core.modal([(hz, 0.008 * size, 1.0), (hz * 2.3, 0.005 * size, 0.5)], seconds), core.samples(0.1 * size))
    splinter = kit.pepper(g, seconds, 500, kit.ticks(g, 6, 800, 4000, 0.003, 0.008), 0.05, 0.6,
                          np.clip((t - 0.1 * size) * 200, 0, 1) * np.exp(-np.clip(t - 0.1 * size, 0, None) / (0.08 * size)))
    return bend * 0.2 + crack * 0.8 + wood * 0.15 + splinter * 0.3


@sound(PACK, "A dry stick breaking with a sharp snap", ("wood", "branch", "snap", "forest", "one-shot"),
       use_when=("someone stepping on a branch in the woods", "a sudden noise that gives a hider away"))
def branch_snap(rng, duration=1.6, size=1.0):
    track = core.blank(duration)
    core.place(track, _snap(rng, size), 0.02)
    return kit.settle(core.reverb(track, 0.9, 0.25, rng, tone=5000), 0.3)


def _crack(g, size=1.0, clicks=(2, 5)):
    """Wood fibres giving way: a few sharp clicks milliseconds apart, each ringing short, dry woody modes."""
    out = core.blank(0.12)
    at = 0.0
    hz = float(g.uniform(1400, 2600)) / size
    for i in range(int(g.integers(*clicks))):
        modes = [(hz * r * g.uniform(0.9, 1.1), tau * size, a) for r, tau, a in ((1.0, 0.006, 1.0), (2.4, 0.004, 0.6),
                                                                                 (4.1, 0.002, 0.4))]
        click = kit.layer(core.modal(modes, 0.04), core.highpass(core.white(g, 0.001), 1500) * 3)
        core.place(out, click, at, g.uniform(0.3, 1.0) * (1.0 if i == 0 else 0.7))
        at += float(g.uniform(0.002, 0.015)) * size
    return out


@sound(PACK, "A small twig cracking underfoot", ("wood", "twig", "snap", "forest", "one-shot", "small"),
       use_when=("a careful step in the forest", "a small tense sound in the dark"))
def twig_snap(rng, duration=0.9, size=0.45):
    track = core.blank(duration)
    core.place(track, _leaf_crunch(rng, 0.4, 0.03, 0.08, 0.05), 0.0, 0.6)  # the foot on the forest floor
    snap_at = 0.03 + float(rng.uniform(0.0, 0.03))
    core.place(track, _crack(rng, size * 2), snap_at)
    core.place(track, _snap(rng, size * 0.6), snap_at - 0.06 * size, 0.3)
    core.place(track, _crack(rng, size * 1.6, (1, 3)), snap_at + float(rng.uniform(0.04, 0.09)), 0.5)
    return kit.settle(core.reverb(track, 0.5, 0.15, rng, tone=6000), 0.2)


def _stone(g, size=1.0):
    """A rock knocking against rock: hard, short and slightly ringing."""
    hz = float(kit.log_uniform(g, 500, 2500)) / size
    ring = core.modal([(hz, 0.012, 1.0), (hz * 1.6, 0.008, 0.6), (hz * 2.7, 0.005, 0.4)], 0.1)
    knock = kit.ticks(g, 1, 800 / size, 4000 / size, 0.004, 0.01, 1.5)[0]
    thud = _heel(g, 0.1, 200 / size) * 0.5
    return kit.layer(kit.layer(ring * 0.5, knock, 0.6), thud)


@sound(PACK, "Rocks tumbling down a slope", ("rocks", "stones", "fall", "mountain", "one-shot"),
       use_when=("a small rockslide on a mountain path", "something disturbed above in a cave"))
def rock_fall(rng, duration=4.0, intensity=0.7):
    track = core.blank(duration)
    at, gain = 0.03, 1.0
    while at < duration - 0.8 and gain > 0.05:
        size = float(rng.uniform(0.6, 1.6))
        core.place(track, _stone(rng, size), at, gain * rng.uniform(0.4, 1.0))
        at += float(rng.exponential(0.07))
        gain *= float(rng.uniform(0.9, 0.99))
    dust = core.bandpass(core.pink(rng, duration), 300, 4000) * core.decay(duration, 1.0, 0.1) * 0.05 * intensity
    return kit.settle(core.reverb(track + dust, 1.2, 0.3, rng, tone=4000), 0.4)


@sound(PACK, "A landslide: a deep rumble and a roar of falling rocks", ("rocks", "landslide", "disaster", "rumble",
       "one-shot"), use_when=("an avalanche or collapsing cliff", "a disaster or earthquake scene"))
def landslide(rng, duration=8.0, intensity=0.8):
    t = core.timeline(duration)
    swell = np.clip(t / 1.2, 0, 1) * np.exp(-np.clip(t - 1.2, 0, None) / 1.6)

    def side(g):
        rumble = core.lowpass(core.brown(g, duration), 180) * swell * (1.0 + 0.5 * intensity)
        rubble = kit.pepper(g, duration, 400, [_stone(g, s) for s in (0.7, 1.0, 1.4, 2.0, 0.8, 1.2)], 0.05, 0.8, swell)
        debris = kit.bed(g, duration, 300, 5000) * swell * 0.3
        return rumble + rubble * 0.3 + debris

    return kit.settle(core.reverb(core.spread(rng, side), 2.0, 0.4, rng, tone=2500), 1.2)


@sound(PACK, "Ice cracking and splintering underfoot", ("ice", "crack", "winter", "one-shot"),
       use_when=("someone stepping onto thin ice", "a cold, brittle or dangerous moment"))
def ice_crack(rng, duration=3.0, intensity=0.7):
    t = core.timeline(duration)
    give = kit.shape([(0, 0), (0.02, 1.0), (0.12, 0.5), (0.35, 0.8), (0.5, 0.2), (1.2, 0)], duration)

    def side(g):
        crackle = kit.pepper(g, duration, 1500 + 1500 * intensity, kit.ticks(g, 10, 1500, 7000, 0.002, 0.006), 0.05, 1.0, give)
        glass = kit.pepper(g, duration, 120, kit.pings(g, 6, 2500, 6000, tau=0.012, ratios=(1.0, 1.6, 2.7)), 0.1, 0.8, give)
        crack = core.highpass(_tearing(g, duration, 0.25, 600), 400) * 0.6
        groan = core.lowpass(core.white(g, duration), 150) * give * 0.3
        return crackle * 0.25 + glass * 0.2 + crack + groan

    return kit.settle(core.reverb(core.spread(rng, side), 1.2, 0.3, rng, tone=6000), 0.4)


@sound(PACK, "A tree creaking, cracking and crashing to the ground", ("tree", "wood", "crash", "forest", "one-shot"),
       use_when=("logging or a storm felling a tree", "a big collapse in the forest"))
def tree_fall(rng, duration=7.0, intensity=0.8):
    t = core.timeline(duration)
    track = core.blank(duration)
    creak_len = 1.2
    rate = 18 + 25 * core.drift(rng, creak_len, 3.0)
    creak = core.resonate(sg.oaconvolve(_creak_pulses(rate, creak_len), core.white(rng, 0.002)),
                          [(420, 8, 1.0), (980, 10, 0.5), (1700, 12, 0.3)])
    core.place(track, core.fit(creak, core.samples(creak_len)) * kit.hump(creak_len, 0.5, 0.3), 0.05, 0.6)
    core.place(track, core.highpass(_tearing(rng, 1.0, 0.6, 300), 200), 1.0, 0.7)
    fall = kit.hump(duration, 2.4 / duration, 0.4 / duration)
    swish = kit.air(rng, duration, 600 + 1500 * fall, 1.2) * fall * 0.4
    impact_at = 3.0
    hit = np.clip((t - impact_at) * 100, 0, 1) * np.exp(-np.clip(t - impact_at, 0, None) / 0.5)
    crash = core.lowpass(core.brown(rng, duration), 150) * hit * 2.0
    leaves = kit.pepper(rng, duration, 3000, kit.ticks(rng, 10, 900, 6000, 0.003, 0.008), 0.05, 0.6, hit)
    out = track + swish + crash + leaves * 0.3 * intensity
    return kit.settle(core.reverb(out, 2.0, 0.4, rng, tone=3500), 0.8)


def _creak_pulses(rate, seconds):
    """Stick-slip pulses at a rate (Hz, a curve) that wanders: the grain of a creak."""
    out = np.zeros(core.samples(seconds))
    phase = core.phase(rate, seconds)
    out[np.flatnonzero(np.diff(np.floor(phase)) > 0)] = 1.0
    return out


@sound(PACK, "Something rustling through bushes", ("leaves", "bush", "rustle", "animal", "one-shot"),
       use_when=("an animal moving in the undergrowth", "someone hiding in the shrubs"))
def bush_rustle(rng, duration=2.2, intensity=0.7):
    density = kit.shape([(0, 0), (0.1, 1.0), (0.45, 0.4), (0.7, 0.9), (1.3, 0.2), (1.8, 0)], duration)

    def side(g):
        out = core.blank(duration)
        at = 0.02
        while at < 1.7:
            # one branch pushed aside and springing back: a swish whose band moves, and its leaves fluttering
            seconds = float(g.uniform(0.12, 0.35))
            t = core.timeline(seconds)
            swish = core.sweep_band(core.pink(g, seconds), float(g.uniform(1500, 3500)) * (1 + 0.6 * np.sin(np.pi * t / seconds)), 0.8)
            leaves = kit.pepper(g, seconds, 6000, kit.ticks(g, 10, 1500, 7000, 0.0005, 0.002, 1.0), 0.02, 1.0,
                                kit.hump(seconds, 0.45, 0.22))
            gain = g.uniform(0.3, 1.0) * (0.3 + float(np.interp(at, core.timeline(duration), density)))
            core.place(out, swish * kit.hump(seconds, 0.4, 0.2) * 0.5 + leaves * 0.12, at, gain)
            at += float(g.uniform(0.05, 0.2))
        twig = kit.pepper(g, duration, 2, [_crack(g, 1.2)], 0.2, 0.5, density)
        return out * (0.6 + 0.4 * intensity) + twig * 0.15

    return kit.settle(core.spread(rng, side), 0.3)


@sound(PACK, "A handful of dry leaves rustling", ("leaves", "rustle", "autumn", "one-shot"),
       use_when=("leaves scooped up or kicked", "an autumn detail close to camera"))
def leaves_rustle(rng, duration=2.0, intensity=0.7):
    density = kit.hump(duration, 0.35, 0.15)

    def side(g):
        return kit.crinkle(g, duration, density * (0.6 + 0.4 * intensity), 1000, 8000)

    return kit.settle(core.spread(rng, side), 0.3)


@sound(PACK, "Digging in dirt", ("digging", "soil", "shovel", "one-shot"),
       use_when=("digging a hole or a grave", "gardening or a buried-treasure scene"))
def digging(rng, duration=3.0, intensity=0.7):
    def dig(g):
        seconds = 1.3
        t = core.timeline(seconds)
        # the spade driven in: a gritty crunch of soil, a dull thunk and the blade ticking on small stones
        cut = np.clip(t / 0.015, 0, 1) ** 1.5 * np.exp(-t / 0.09)
        crunch = kit.pepper(g, seconds, 7000, kit.ticks(g, 14, 300, 2500, 0.002, 0.005, 1.4), 0.05, 0.6, cut)
        body = core.bandpass(core.white(g, seconds), 200, 1200) * cut * 0.3
        thunk = core.lowpass(core.white(g, seconds), 250) * core.decay(seconds, 0.025, 0.003)
        blade = kit.pepper(g, seconds, 30, kit.pings(g, 4, 2000, 4500, tau=0.012), 0.2, 1.0, cut)
        # the soil thrown: a swish, then it lands with a soft thump and a pour of crumbs
        land = float(g.uniform(0.5, 0.6))
        toss = core.bandpass(core.pink(g, seconds), 400, 3000) * kit.hump(seconds, (land - 0.12) / seconds, 0.05 / seconds)
        fall = np.clip((t - land) / 0.01, 0, 1) * np.exp(-np.clip(t - land, 0, None) / 0.12)
        crumbs = kit.pepper(g, seconds, 6000, kit.ticks(g, 12, 500, 3000, 0.002, 0.005, 1.4), 0.05, 0.6, fall)
        thump = core.lowpass(core.white(g, seconds), 200) * fall ** 3
        return crunch * 0.3 + body + thunk * 0.5 + blade * 0.08 + toss * 0.25 + crumbs * 0.25 + thump * 0.4

    track = core.blank(duration)
    at = 0.03
    while at < max(duration - 1.04, 0.04):  # a short render still gets one dig
        core.place(track, dig(rng), at, rng.uniform(0.8, 1.0) * (0.6 + 0.4 * intensity))
        at += 1.4 * float(rng.uniform(0.9, 1.1))
    return kit.settle(core.reverb(track, 0.4, 0.1, rng, tone=5000), 0.3)
