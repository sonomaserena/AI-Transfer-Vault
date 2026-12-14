"""Metal, steam, air and electricity."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound, variant
from .mecha import PLATE
from .mecha_kit import grain, hum, lock, tick, whirr

PACK = "mecha"

BAR = (1.0, 2.756, 5.404, 8.933, 13.34)          # free-free bar or pipe
SHEET = (1.0, 1.59, 2.14, 2.30, 2.65, 2.92, 3.16, 3.50, 4.15)          # thin plate
BEAM = (1.0, 1.47, 2.09, 2.56, 3.24, 4.1, 5.3, 6.9)
ANVIL = (1.0, 2.31, 3.92, 5.67, 7.8, 9.1)


def _strike(rng, seconds, root, ratios, tau, hardness=0.6, damp=0.55):
    """One metal hit: inharmonic partials, higher ones dying sooner, plus a contact click."""
    modes = [(root * r * rng.uniform(0.995, 1.005), tau / (1 + i * damp), 1 / (1 + i * (1.2 - hardness)))
             for i, r in enumerate(ratios)]
    t = core.timeline(seconds)
    click = core.highpass(core.white(rng, seconds), 2000) * np.exp(-t / 0.0015) * np.minimum(t / 0.0003, 1) * hardness
    return core.modal(modes, seconds) + click * 0.8


# ---------------------------------------------------------------- struck metal
@sound(PACK, "Metal pipe clanging when struck", ("metal", "impact", "pipe"),
       use_when=("someone bangs a pipe", "a hollow industrial hit"))
def pipe_clank(rng, duration=2.5, intensity=0.8, root=380.0, shape="pipe", tau=0.9, hits=1, smack=0.0, damp=0.55):
    """A struck pipe; `shape` beam or anvil changes the partials, `smack` the hammer contact, `hits` repeats the blow."""
    ratios = {"pipe": BAR, "beam": BEAM, "anvil": ANVIL}[shape]
    track = core.blank(duration)
    t = core.timeline(0.3)
    contact = np.exp(-t / 0.008) * np.minimum(t / 0.0004, 1)
    for i in range(hits):
        at = 0.01 + i * 0.42 * rng.uniform(0.95, 1.05)
        level = 1.0 if i == 0 else rng.uniform(0.6, 0.9)
        hit = _strike(rng, duration, root * rng.uniform(0.98, 1.02), ratios, tau, 0.4 + 0.4 * intensity, damp)
        core.place(track, hit, at, level)
        core.place(track, core.bandpass(core.white(rng, 0.3), 450, 9000) * contact * smack, at, level)
    thump = core.sine(root * 0.3, duration) * core.decay(duration, 0.03, 0.001) * 0.05
    tail = core.curve([(0, 1), (0.85, 1), (1, 0)], duration)
    return core.reverb((track + thump) * tail, 1.2 + 0.2 * (shape == "beam"), 0.18, rng, tone=5000, tail=True)


variant(PACK, "girder_hit", pipe_clank, "Steel beam struck hard and ringing for a long time", ("metal", "impact", "heavy"),
        use_when=("a construction site or shipyard", "a huge, lingering industrial hit"),
        duration=5.0, root=260.0, shape="beam", tau=1.5, intensity=1.0, smack=2.0, damp=0.4)
variant(PACK, "anvil", pipe_clank, "Hammer striking an anvil three times", ("metal", "anvil", "blacksmith"),
        use_when=("a blacksmith forging a blade", "a fantasy smithy or medieval workshop"),
        duration=2.4, root=1500.0, shape="anvil", tau=0.2, hits=3, intensity=1.0, smack=2.0, damp=0.9)


@sound(PACK, "Metal pipe dropped on a concrete floor, bouncing and rolling", ("metal", "drop", "pipe"),
       use_when=("someone drops a tool or a pipe", "a clumsy moment in a workshop"))
def pipe_drop(rng, duration=3.0, intensity=0.8):
    track = core.blank(duration)
    at, gap, level = 0.02, 0.24, 1.0
    root = 520 * rng.uniform(0.95, 1.05)
    while level > 0.08 and at < duration * 0.6:
        hit = _strike(rng, 1.2, root, BAR, 0.5, 0.7)
        tilt = [(root * r, 0.3, rng.uniform(0.2, 1.0)) for r in (1.0, 2.756, 5.404)]
        core.place(track, hit + core.modal(tilt, 1.2) * 0.4, at, level)
        at += gap
        gap *= rng.uniform(0.62, 0.75)
        level *= rng.uniform(0.5, 0.7)
    t = core.timeline(duration)
    roll = core.bandpass(core.pink(rng, duration), 800, 4000) * np.clip((t - at) / 0.05, 0, 1) * np.exp(-np.maximum(t - at, 0) / 0.5)
    roll *= 0.6 + 0.4 * core.drift(rng, duration, 12)
    return core.reverb((track + roll * 0.15) * intensity, 1.0, 0.2, rng, tone=4500, tail=True)


def _link_clink(g):
    hz = g.uniform(1800, 4200)
    return core.modal([(hz, 0.04, 1.0), (hz * 1.63, 0.03, 0.6), (hz * 2.71, 0.02, 0.4)], 0.12)


def _clink(g, low, high, tau, noise):
    hz = g.uniform(low, high)
    ring = core.modal([(hz, tau, 1.0), (hz * 1.37, tau * 0.7, 0.8), (hz * 2.13, tau * 0.5, 0.6), (hz * 2.9, tau * 0.4, 0.4)], 0.12)
    return ring + grain(g, 0.12, 1500, 9000, 0.004) * noise


@sound(PACK, "Heavy chain rattling", ("metal", "chain"),
       use_when=("a prisoner in chains or a dungeon", "a gate or anchor chain moving"))
def chain_rattle(rng, duration=2.5, intensity=0.8):
    t = core.timeline(duration)
    move = core.curve([(0, 0), (0.1, 1), (0.35, 0.4), (0.55, 1), (0.8, 0.3), (1, 0)], duration)
    density = 20 + 120 * move
    track = core.blank(duration)
    at = 0.0
    while at < duration:
        core.place(track, _clink(rng, 1200, 3500, 0.012, 1.0), at, float(np.interp(at, t, move)) * rng.uniform(0.3, 1.0))
        at += float(rng.exponential(1 / np.interp(at, t, density)))
    return core.reverb(core.edges(track, 0, 0.02) * intensity, 0.7, 0.15, rng, tone=5000, tail=True)


@sound(PACK, "Metal chain dropping into a pile", ("metal", "chain", "drop"),
       use_when=("an anchor chain dropped on deck", "chains falling to the ground"))
def chain_drop(rng, duration=2.0, intensity=0.8):
    t = core.timeline(duration)
    track = core.blank(duration)
    at = 0.01
    while at < duration * 0.7:
        level = np.exp(-at / 0.35)
        core.place(track, _link_clink(rng) * 0.7 + grain(rng, 0.12, 300, 2000, 0.02), at, level * rng.uniform(0.3, 1.0))
        at += float(rng.exponential(1 / (220 * np.exp(-at / 0.5) + 10)))
    thud = core.lowpass(core.pink(rng, duration), 400) * np.exp(-t / 0.08) * np.minimum(t / 0.005, 1)
    return core.reverb((track + thud * 0.8) * intensity, 0.8, 0.15, rng, tone=4500, tail=True)


@sound(PACK, "A ratchet clicking", ("metal", "tool", "ratchet"),
       use_when=("a mechanic tightening a bolt", "tension winding up"))
def ratchet(rng, duration=1.8, intensity=0.7):
    track = core.blank(duration)
    for stroke in (0.05, 0.95):
        for i in range(int(rng.integers(7, 10))):
            core.place(track, tick(rng, 3100 * rng.uniform(0.97, 1.03)), stroke + i * 0.072 * rng.uniform(0.95, 1.05), rng.uniform(0.7, 1.0))
    floor = core.bandpass(core.pink(rng, duration), 300, 3000) * 0.002
    return core.reverb((track + floor) * intensity, 0.3, 0.08, rng, tone=6000, tail=True)


@sound(PACK, "Heavy metal hatch creaking open", ("metal", "creak", "door", "hatch"),
       use_when=("opening a ship or bunker hatch", "a slow, ominous reveal"))
def hatch_creak(rng, duration=3.5, intensity=0.8):
    """Stick-slip grains, slower and lower than metal_groan, then the hatch knocks against its stop."""
    t = core.timeline(duration)
    rate = 15 + 30 * core.drift(rng, duration, 2.0)
    track = core.blank(duration)
    window = np.hanning(core.samples(0.004))
    at = 0.0
    while at < duration:
        core.place(track, core.lowpass(core.white(rng, 0.004), 4000) * window, at, rng.uniform(0.3, 1.0))
        now = np.interp(at, t, rate)
        at += float(rng.exponential(1.0 / now)) * 0.4 + 0.6 / now
    modes = [(hz * 2.4 * rng.uniform(0.9, 1.1), q * 1.5, amp) for hz, q, amp in PLATE]
    level = core.curve([(0, 0), (0.05, 0.6), (0.3, 1), (0.6, 0.7), (0.8, 0.9), (0.86, 0), (1, 0)], duration)
    x = core.resonate(track, modes) * level
    core.place(x, _strike(rng, 0.45, 140, BEAM, 0.12, 0.3) * 0.3, duration * 0.86)
    return core.reverb(core.edges(x, 0, 0.02) * intensity, 1.4, 0.25, rng, tone=3500, tail=True)


@sound(PACK, "A metal garage door rolling open", ("metal", "door", "rattle", "garage"),
       use_when=("a garage or shop opening", "a warehouse door rising"))
def roller_door(rng, duration=4.5, intensity=0.7):
    """Loose slats knock in their guides at random; every knock rings the same corrugated sheet, which also booms."""
    t = core.timeline(duration)
    n = core.samples(duration)
    run = np.clip(t / 0.3, 0, 1) * np.clip((duration * 0.8 - t) / 0.2, 0, 1)
    knocks = (rng.uniform(size=n) < 30.0 * (0.6 + 0.4 * core.drift(rng, duration, 4)) / core.SR) * rng.gamma(1.2, 1.0, n)
    sheet = core.resonate(core.lowpass(knocks, 6000), [(hz, 25, a) for hz, a in ((180, 1.0), (285, 0.8), (390, 0.7), (520, 0.6),
                                                                                (690, 0.5), (910, 0.4), (1270, 0.3), (1750, 0.2))])
    clatter = core.resonate(core.lowpass(knocks, 6000), ((2300, 30, 1.0), (3400, 30, 0.6))) * 0.3
    snap = core.highpass(np.convolve(knocks, np.hanning(16), "same"), 1500)  # bright but with a soft onset
    rumble = core.bandpass(core.pink(rng, duration), 60, 600) * (0.7 + 0.3 * core.drift(rng, duration, 3))
    boom = core.resonate(core.lowpass(core.pink(rng, duration), 200), ((70, 10, 1.0), (110, 10, 0.6))) * 0.3
    motor = whirr(rng, duration, 70.0, 6, 2, (100, 2000), 0.3) * 0.5
    track = (sheet * 1.5 + clatter + snap * 0.2 + rumble * 0.5 + boom + motor) * run
    core.place(track, _strike(rng, 0.8, 160, SHEET, 0.15, 0.5), duration * 0.8, 0.5)
    return core.reverb(core.edges(track, 0, 0.02) * intensity, 1.3, 0.25, rng, tone=3500, tail=True)


@sound(PACK, "Banging on metal pipes", ("metal", "pipe", "knock", "house"),
       use_when=("an old building at night", "a prisoner or plumber banging on pipes"))
def pipe_knock(rng, duration=3.0, intensity=0.8):
    track = core.blank(duration)
    t = core.timeline(0.5)
    at = 0.05
    for _ in range(6):
        bang = core.lowpass(core.white(rng, 0.5), 1500) * np.exp(-t / 0.01) * np.minimum(t / 0.0005, 1)
        body = core.resonate(bang, ((180, 8, 1.0), (420, 10, 0.6), (950, 12, 0.3)))
        core.place(track, core.edges(body * 0.6 + bang * 0.5, 0.0, 0.02), at, rng.uniform(0.5, 1.0))
        at += float(rng.choice([0.12, 0.2, 0.35, 0.5])) * rng.uniform(0.9, 1.1)
    return core.reverb(track * intensity, 1.0, 0.3, rng, tone=2000, tail=True)


@sound(PACK, "Steam valve releasing a loud burst of pressure", ("steam", "air", "hiss", "valve"),
       use_when=("a boiler or engine room vents", "a steampunk machine releasing pressure"))
def steam_release(rng, duration=2.8, intensity=0.85):
    u = np.linspace(0, 1, core.samples(duration))
    level = np.minimum(u / 0.02, 1) * core.curve([(0, 1), (0.45, 0.8), (1, 0)], duration) ** 2
    jet = core.sweep_band(core.white(rng, duration), 4200 * (1 - 0.3 * u), 1.4)
    roar = core.bandpass(core.pink(rng, duration), 300, 2500) * 0.4
    x = (jet * 2.5 + roar) * level * intensity
    clunk = core.modal([(330, 0.05, 1.0), (760, 0.03, 0.5)], 0.3) + core.sine(70, 0.3) * core.decay(0.3, 0.04, 0.002)
    core.place(x, clunk, 0.0, 0.4)
    return core.reverb(x, 1.2, 0.2, rng, tone=4500, tail=True)


@sound(PACK, "A handful of small screws scattering on a table", ("metal", "small", "drop"),
       use_when=("spilling parts while repairing something", "a tense tinkering close-up"))
def screws_scatter(rng, duration=1.6, intensity=0.7):
    track = core.blank(duration)
    at = 0.01
    while at < duration * 0.55:
        # small screws barely ring: a 3 ms ping inside a bright contact click
        hz = rng.uniform(2500, 6000)
        click = core.modal([(hz, 0.003, 1.0), (hz * 1.6, 0.0021, 0.6), (hz * 2.4, 0.0015, 0.4)], 0.05)
        click = click + grain(rng, 0.05, 1500, 9000, 0.0015) * 1.2
        core.place(track, click, at, np.exp(-at / 0.3) * rng.uniform(0.2, 1.0))
        at += float(rng.exponential(1 / (150 * np.exp(-at / 0.3) + 6)))
    table = core.resonate(track, ((210, 8, 1.0), (470, 10, 0.6), (980, 10, 0.4)))
    return core.reverb((track + table) * intensity, 0.4, 0.1, rng, tone=6000, tail=True)


# ---------------------------------------------------------------- electricity (one-shots)
def _crackle(rng, seconds, rate, low=1500.0, high=9000.0):
    """Sparse little discharges: windowed noise grains at Poisson times, filtered together."""
    def spark(g):
        n = core.samples(float(g.uniform(0.001, 0.006)))
        return g.normal(size=n) * np.hanning(n + 2)[1:-1]

    return core.bandpass(core.scatter(rng, seconds, rate, spark, lambda g: g.uniform(0.1, 1.0) ** 2), low, high)


@sound(PACK, "Electric arc zapping", ("electric", "zap", "spark"),
       use_when=("a high-voltage shock or trap", "a mad scientist's lab"))
def arc_zap(rng, duration=1.2, intensity=0.85):
    span = core.curve([(0, 0), (0.01, 1), (0.35, 0.8), (0.45, 0), (1, 0)], duration)
    buzz = core.bandpass(core.saw(100.0, duration), 100, 6000) * 0.25
    crack = _crackle(rng, duration, 900, 800, 10000)
    hiss = core.bandpass(core.white(rng, duration), 3000, 10000) * 0.3
    x = (buzz + crack * 1.2 + hiss) * span
    return core.reverb(core.saturate(x * intensity, 1.5), 0.6, 0.15, rng, tone=6000, tail=True)


@sound(PACK, "Electrical sparks crackling and fizzing", ("electric", "spark", "crackle"),
       use_when=("a damaged cable or broken machine", "sparks flying from a console"))
def sparks(rng, duration=2.0, intensity=0.8):
    bursts = core.blank(duration)
    for at in np.sort(rng.uniform(0, duration * 0.7, 4)):
        length = float(rng.uniform(0.08, 0.3))
        burst = _crackle(rng, length, 600) * core.curve([(0, 0), (0.05, 1), (1, 0)], length)
        burst += core.bandpass(core.white(rng, length), 4000, 11000) * core.decay(length, length * 0.3, 0.003) * 0.3
        core.place(bursts, burst, float(at), rng.uniform(0.5, 1.0))
    fizz = core.bandpass(core.white(rng, duration), 5000, 12000) * core.drift(rng, duration, 12) ** 3 * 0.2
    fizz *= core.curve([(0, 0), (0.05, 1), (0.8, 0.6), (1, 0)], duration)
    return core.reverb((bursts + fizz) * intensity, 0.5, 0.12, rng, tone=7000, tail=True)


@sound(PACK, "An electrical fuse blowing with a pop", ("electric", "pop", "fuse"),
       use_when=("the lights go out", "an overloaded circuit"))
def fuse_pop(rng, duration=1.6, intensity=0.85):
    t = core.timeline(duration)
    pop = core.bandpass(core.white(rng, duration), 400, 8000) * np.exp(-t / 0.006) * np.minimum(t / 0.0005, 1)
    buzz = core.bandpass(hum(100.0, duration, ((1, 1), (2, 0.8), (3, 0.6), (5, 0.4), (7, 0.3))), 100, 4000)
    sizzle = core.bandpass(core.white(rng, duration), 3000, 10000) * np.exp(-t / 0.4) * np.minimum(t / 0.03, 1)
    sizzle *= 0.6 + 0.4 * core.drift(rng, duration, 25)
    x = pop * 2 + buzz * core.decay(duration, 0.25, 0.002) * 0.4 + sizzle * 0.5 + _crackle(rng, duration, 150) * np.exp(-t / 0.4)
    return core.reverb(x * intensity, 0.6, 0.15, rng, tone=5000, tail=True)


@sound(PACK, "Power surge: an electric buzz swelling louder, then a loud pop", ("electric", "surge", "buzz"),
       use_when=("a machine overloads", "a lab experiment goes wrong"))
def power_surge(rng, duration=3.0, intensity=0.85):
    t = core.timeline(duration)
    burst_at = duration * 0.6
    swell = core.lowpass(np.clip(t / burst_at, 0, 1) ** 2 * (t < burst_at), 200)
    # scattered phases keep the buzz from lining up into a train of clicks
    buzz = sum(core.sine(100.0 * h, duration, rng.uniform(0, 2 * np.pi)) / h ** 0.7 for h in range(1, 30))
    buzz = core.saturate(buzz * (0.3 + swell), 1.5) * swell
    x = buzz * 0.4 + _crackle(rng, duration, 400) * swell ** 2 * np.clip((swell - 0.2) / 0.2, 0, 1)
    pop = core.bandpass(core.white(rng, 1.2), 100, 8000) * core.decay(1.2, 0.03, 0.0008)
    pop += core.sine(60, 1.2) * core.decay(1.2, 0.12, 0.002) * 0.8
    pop += _crackle(rng, 1.2, 200) * core.decay(1.2, 0.25, 0.01)
    core.place(x, pop, burst_at, 1.5)
    return core.reverb(x * intensity, 1.2, 0.25, rng, tone=4000, tail=True)


# ---------------------------------------------------------------- loops
@sound(PACK, "Steady steam hissing from a leaking pipe", ("steam", "hiss", "air"), loopable=True,
       use_when=("a boiler room or old submarine", "a steampunk workshop"))
def steam_leak(rng, duration=8.0, intensity=0.6):
    def side(g):
        jet = core.bandpass(core.white(g, duration), 2500, 9000) * (0.85 + 0.15 * core.drift(g, duration, 3))
        body = core.bandpass(core.pink(g, duration), 600, 2500) * 0.2
        sputter = core.scatter(g, duration, 3.0, lambda h: grain(h, 0.06, 800, 4000, 0.02), lambda h: h.uniform(0.1, 0.4))
        return jet + body + sputter * 0.5

    return core.spread(rng, side) * (0.5 + intensity)


@sound(PACK, "Electrical transformer buzzing", ("electric", "hum", "buzz"), loopable=True,
       use_when=("a substation or power room", "a tense, charged atmosphere"))
def transformer_buzz(rng, duration=8.0, intensity=0.6):
    root = lock(100.0, duration)
    buzz = hum(root, duration, ((1, 1.0), (2, 0.7), (3, 0.6), (4, 0.4), (5, 0.35), (6, 0.2), (8, 0.12), (10, 0.08)))
    buzz = core.saturate(buzz * (0.5 + intensity), 1.8)
    sizzle = core.bandpass(core.white(rng, duration), 3000, 9000) * 0.02 * (0.5 + core.drift(rng, duration, 0.5))
    return core.reverb(buzz * 0.4 + sizzle, 0.9, 0.2, rng, tone=3000)


@sound(PACK, "Continuous high-voltage electric arc crackling", ("electric", "arc", "crackle"), loopable=True,
       use_when=("a tesla coil or lab experiment", "a sci-fi power conduit"))
def arc_crackle(rng, duration=8.0, intensity=0.7):
    buzz = core.bandpass(hum(lock(120.0, duration), duration, ((1, 1), (2, 0.8), (3, 0.6), (5, 0.4), (7, 0.3))), 100, 4000)
    flare = core.lowpass(core.drift(rng, duration, 4.0) ** 3, 30)
    crack = _crackle(rng, duration, 500) * (0.3 + flare)
    hiss = core.bandpass(core.white(rng, duration), 3000, 10000) * (0.2 + flare) * 0.3
    x = buzz * 0.15 * (0.4 + flare) + crack * intensity + hiss
    return core.reverb(core.saturate(x, 1.4), 0.7, 0.15, rng, tone=6000)


@sound(PACK, "Large mechanical gears turning and clicking", ("metal", "gears", "machine", "clockwork"), loopable=True,
       use_when=("inside a clock tower or a big machine", "a steampunk or puzzle mechanism"))
def gears_turning(rng, duration=8.0, intensity=0.6):
    rate = lock(4.0, duration)
    track = core.blank(duration)
    for i in range(int(duration * rate) + 1):
        core.place(track, tick(rng, 900) + grain(rng, 0.06, 200, 1500, 0.015), i / rate + 0.01, rng.uniform(0.7, 1.0))
        core.place(track, tick(rng, 1400) * 0.5, (i + 0.5) / rate, rng.uniform(0.4, 0.6))
    grind = core.bandpass(core.pink(rng, duration), 100, 1500) * (0.6 + 0.4 * core.drift(rng, duration, 0.5)) * 0.4
    motor = whirr(rng, duration, lock(40.0, duration), 12, 2, (100, 2000), 0.3) * 0.2
    return core.reverb(track * (0.5 + intensity) + grind + motor, 1.4, 0.3, rng, tone=3500)


@sound(PACK, "High-voltage power lines humming with a faint crackle", ("electric", "hum", "outdoor"), loopable=True,
       use_when=("a field under pylons", "an eerie rural night"))
def power_lines(rng, duration=10.0, intensity=0.5):
    root = lock(100.0, duration)
    tone = hum(root, duration, ((1, 1.0), (2, 0.3), (3, 0.5), (5, 0.25)))
    tone = tone * (0.8 + 0.2 * core.drift(rng, duration, 0.2))
    corona = core.bandpass(core.white(rng, duration), 2000, 8000) * (0.4 + 0.6 * core.drift(rng, duration, 2)) * 0.05
    ticks = _crackle(rng, duration, 6 + 10 * intensity, 2000, 8000) * 0.3
    air = core.lowpass(core.pink(rng, duration), 400) * 0.05
    return core.reverb(tone * 0.15 + corona + ticks + air, 2.0, 0.3, rng, tone=3000)


@sound(PACK, "Fluorescent light buzzing", ("electric", "buzz", "light", "room tone"), loopable=True,
       use_when=("an office, hospital or garage at night", "an uneasy, sterile room"))
def fluorescent_buzz(rng, duration=8.0, intensity=0.5):
    root = lock(100.0, duration)
    buzz = core.bandpass(hum(root, duration, tuple((h, 1 / h ** 0.6) for h in range(1, 30))), 150, 8000)
    flick = 1 - 0.12 * core.drift(rng, duration, 3.0) ** 8
    # the arc in the tube restarts every half cycle of the mains: a fizz pulsing at 100 Hz
    p = root * core.timeline(duration)
    arc = core.bandpass(core.white(rng, duration), 2500, 10000) * (0.3 + (0.5 + 0.5 * np.cos(2 * np.pi * p)) ** 6) * 0.02
    whine = core.sine(lock(15200.0, duration, quarter=True), duration) * 0.004
    room = core.lowpass(core.pink(rng, duration), 600) * 0.05
    return core.stereo(buzz * 0.08 * flick * (0.5 + intensity) + arc * flick + whine + room)


@sound(PACK, "Boiler room with rumbling pipes and hissing steam", ("steam", "ambience", "industrial", "pipe"), loopable=True,
       use_when=("a ship engine room or basement", "a dark, industrial hideout"))
def boiler_room(rng, duration=10.0, intensity=0.6):
    rumble = core.lowpass(core.brown(rng, duration), 120)
    burner = core.bandpass(core.pink(rng, duration), 100, 800) * (0.7 + 0.3 * core.drift(rng, duration, 2.0))
    hum_ = hum(lock(60.0, duration), duration, ((1, 1), (2, 0.5), (3, 0.3))) * 0.05

    def side(g):
        hiss = core.bandpass(core.white(g, duration), 3000, 8000) * core.drift(g, duration, 0.3) ** 3 * 0.25
        knocks = core.scatter(g, duration, 0.4, lambda h: core.lowpass(_strike(h, 0.8, h.uniform(150, 300), BAR, 0.3, 0.3), 1500),
                              lambda h: h.uniform(0.1, 0.4))
        return hiss + knocks * 0.5

    bed = core.stereo(rumble * 0.8 + burner * 0.4 + hum_)
    return core.reverb(bed + core.spread(rng, side) * (0.5 + intensity), 1.8, 0.4, rng, tone=2500)


@sound(PACK, "Clockwork mechanism ticking", ("clockwork", "tick", "mechanism"), loopable=True,
       use_when=("a clock shop or old study", "a countdown or puzzle box"))
def clockwork(rng, duration=8.0, intensity=0.6):
    rate = lock(2.0, duration)
    track = core.blank(duration)
    for i in range(int(duration * rate) + 1):
        core.place(track, tick(rng, 2600 if i % 2 else 2000), i / rate + 0.005, rng.uniform(0.85, 1.0))
    room = core.lowpass(core.pink(rng, duration), 800) * 0.01
    return core.reverb((track + room) * (0.5 + intensity), 0.5, 0.15, rng, tone=6000)
