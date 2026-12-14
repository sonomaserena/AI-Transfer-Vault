"""Science fiction: energy weapons, shields, ships, doors and control rooms."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound, variant
from .mecha_kit import cycles, doppler, events, grain, hum, lock, pulse_shape, whirr

PACK = "mecha"


def _shot(rng, seconds, top, bottom, curve_power, noise, sub):
    """One energy shot: a falling tone with a sub drop under it and a noisy edge."""
    u = np.linspace(0, 1, core.samples(seconds))
    hz = bottom + (top - bottom) * (1 - u) ** curve_power
    tone = core.sine(hz, seconds) + core.sine(hz * 1.5, seconds) * 0.35 + core.sine(hz * 2.01, seconds) * 0.2
    edge = core.bandpass(core.white(rng, seconds), 1500, 9000) * np.exp(-u * 18) * noise
    low = core.sine(bottom * 0.5 + 60 * (1 - u) ** 4, seconds) * np.exp(-u * 6) * sub
    env = np.exp(-u * 5) * np.minimum(u / 0.01, 1)
    return (tone * 0.6 + edge + low) * env


# ---------------------------------------------------------------- weapons
@sound(PACK, "Sci-fi blaster shot", ("weapon", "scifi", "blaster"),
       use_when=("a laser gun firing in a space battle", "a sci-fi game weapon"))
def blaster(rng, duration=0.7, intensity=0.8, top=2200.0, bottom=320.0, shots=1, noise=0.6, sub=0.3, gap=0.11):
    """A falling energy shot; `shots` makes a burst, low `top` and `bottom` with `sub` make a heavy cannon."""
    track = core.blank(duration)
    length = min(duration * 0.6, 0.35 + 0.25 * sub)
    for i in range(shots):
        k = rng.uniform(0.97, 1.03)
        shot = _shot(rng, length, top * k, bottom * k, 2.6, noise, sub)
        core.place(track, shot, 0.005 + i * gap * rng.uniform(0.95, 1.05), 1.0 if i == 0 else rng.uniform(0.8, 1.0))
    return core.reverb(core.saturate(track * (0.6 + intensity), 1.4), 0.5 + sub, 0.15 + 0.15 * sub, rng, tone=5000, tail=True)


variant(PACK, "plasma_cannon", blaster, "Heavy plasma cannon blast with a deep boom", ("weapon", "scifi", "heavy"),
        use_when=("a ship or mech fires its main gun", "a big sci-fi explosion of energy"),
        duration=2.2, top=900.0, bottom=70.0, noise=1.2, sub=1.5)
variant(PACK, "blaster_burst", blaster, "Rapid burst of sci-fi laser shots", ("weapon", "scifi", "burst"),
        use_when=("an automatic energy rifle", "a turret opening fire"),
        duration=1.0, top=2600.0, bottom=500.0, shots=5, noise=0.4, sub=0.1, gap=0.1)


@sound(PACK, "Energy weapon charging up with a rising whine", ("weapon", "scifi", "charge"),
       use_when=("a cannon or power suit charging", "tension before a big shot"))
def charge_up(rng, duration=2.5, intensity=0.75):
    t = core.timeline(duration)
    u = t / duration
    hz = 180 + 1100 * u ** 1.8
    tone = core.sine(hz, duration) + core.sine(hz * 2.003, duration) * 0.4 + core.sine(hz * 0.5, duration) * 0.3
    trem = 0.75 + 0.25 * np.sin(2 * np.pi * core.phase(6 + 30 * u, duration))
    fizz = core.bandpass(core.white(rng, duration), 3000, 10000) * u ** 2 * 0.3
    level = core.curve([(0, 0), (0.6, 0.6), (0.92, 1), (1, 0)], duration)
    return core.reverb((tone * trem * 0.5 + fizz) * level * intensity, 0.8, 0.2, rng, tone=6000, tail=True)


@sound(PACK, "Energy shield absorbing a hit with a shimmering ring", ("scifi", "shield", "impact"),
       use_when=("a force field takes a hit", "armour blocks an energy attack"))
def shield_hit(rng, duration=1.8, intensity=0.8):
    t = core.timeline(duration)
    thump = core.sine(80 * (1 + np.exp(-t / 0.02)), duration) * core.decay(duration, 0.1, 0.002)
    crack = core.bandpass(core.white(rng, duration), 1000, 8000) * np.exp(-t / 0.015) * np.minimum(t / 0.0008, 1)
    vib = 1 + 0.01 * np.sin(2 * np.pi * 7 * t)
    shimmer = sum(core.sine(hz * vib, duration, i) * a for i, (hz, a) in enumerate(((523, 1.0), (787, 0.7), (1187, 0.5), (1663, 0.35))))
    shimmer = shimmer * core.decay(duration, 0.45, 0.01) * (0.7 + 0.3 * np.sin(2 * np.pi * 11 * t))
    x = thump * 0.8 + crack * 1.2 + shimmer * 0.3
    return core.reverb(x * intensity, 1.4, 0.3, rng, tone=6000, tail=True)


@sound(PACK, "Electromagnetic pulse blast with a low thump and fading crackle", ("scifi", "emp", "electric", "impact"),
       use_when=("a device knocks out all the electronics", "a power grid blackout in a sci-fi scene"))
def emp_blast(rng, duration=3.0, intensity=0.85):
    t = core.timeline(duration)
    thump = core.sine(40 * (1 + 1.5 * np.exp(-t / 0.03)), duration) * core.decay(duration, 0.35, 0.003)
    wave = core.sweep_band(core.white(rng, duration), 6000 * np.exp(-t / 0.3) + 200, 1.0) * core.decay(duration, 0.5, 0.005)
    crackle = events(rng, duration, 70.0, lambda g: grain(g, 0.005, 2000, 9000, 0.001), lambda g: g.uniform(0.1, 1.0))
    crackle *= np.exp(-t / 0.8) * np.clip((t - 0.05) / 0.05, 0, 1)
    x = thump * 1.2 + wave * 0.8 + crackle * 0.6
    return core.reverb(core.saturate(x * intensity, 1.5), 2.0, 0.3, rng, tone=3000, tail=True)


@sound(PACK, "Missile launching with a roaring whoosh", ("scifi", "missile", "rocket", "weapon"),
       use_when=("a rocket or missile fired", "a ship launching torpedoes"))
def missile_launch(rng, duration=3.0, intensity=0.85):
    """Ignition and a thump, then a tearing rocket roar flying off past the listener.

    Its echo off the ground arrives later by an amount that shrinks as it goes, sweeping a comb through the roar.
    """
    t = core.timeline(duration)
    span = duration + 0.5
    ignite = core.bandpass(core.white(rng, duration), 200, 6000) * np.exp(-t / 0.05) * np.minimum(t / 0.002, 1)
    thump = core.sine(50 * (1 + np.exp(-t / 0.02)), duration) * core.decay(duration, 0.15, 0.002)
    roar = core.lowpass(core.pink(rng, span), 3000) + core.lowpass(core.brown(rng, span), 150) * 0.6
    roar = roar + core.bandpass(core.white(rng, span), 800, 6000) * core.drift(rng, span, 50) ** 4  # the exhaust tears
    roar = roar * core.curve([(0, 0), (0.015, 1), (1, 1)], span)
    distance, ear = 8.0, 1.7
    mirror = np.hypot(distance, 2 * ear)
    echo = np.concatenate([np.zeros(core.samples((mirror - distance) / 343.0)), core.lowpass(roar, 2500)])  # grass soaks up the highs
    away = doppler(roar, duration, 80.0, distance, 0.25, dull=2000.0) + doppler(echo, duration, 80.0, mirror, 0.25, dull=2000.0) * 0.8
    x = away * 2.0 + core.stereo(ignite + thump * 0.5)
    x = x * core.curve([(0, 1), (0.8, 1), (1, 0)], duration)[:, None]
    return core.reverb(x * intensity, 2.0, 0.3, rng, tone=3000, tail=True)


# ---------------------------------------------------------------- travel
@sound(PACK, "Teleport shimmer with a sparkling sweep", ("scifi", "teleport", "magic"),
       use_when=("a character beams in or out", "an object materialises"))
def teleport(rng, duration=2.2, intensity=0.7):
    t = core.timeline(duration)
    swell = core.bump(duration, 0.45, 0.2)
    sparkle = events(rng, duration, 90.0, lambda g: core.edges(core.sine(float(g.uniform(2000, 7000)), 0.03), 0.002, 0.02),
                     lambda g: g.uniform(0.1, 0.6)) * swell
    air = core.sweep_band(core.white(rng, duration), 800 + 4000 * swell, 0.8) * swell
    chord = sum(core.sine(hz * (1 + 0.004 * np.sin(2 * np.pi * 5 * t + i)), duration) for i, hz in enumerate((440, 554, 659, 880)))
    x = sparkle * 0.6 + air * 0.6 + chord * swell * 0.08
    return core.reverb(x * intensity, 1.6, 0.35, rng, tone=7000, tail=True)


@sound(PACK, "Spaceship jumping to warp with a deep whoosh and a boom", ("scifi", "warp", "spaceship", "whoosh"),
       use_when=("a ship jumps to light speed", "a hard cut to a new location in space"))
def warp_jump(rng, duration=3.5, intensity=0.85):
    t = core.timeline(duration)
    jump = duration * 0.45
    build = np.clip(t / jump, 0, 1) ** 2 * (t < jump)
    pull = core.sweep_band(core.pink(rng, duration), 150 + 3000 * build, 0.9) * core.lowpass(build, 50)
    boom = core.sine(38 * (1 + np.exp(-np.maximum(t - jump, 0) / 0.04)), duration) * np.exp(-np.maximum(t - jump, 0) / 0.5) * (t >= jump)
    boom = core.lowpass(boom, 300)
    whoosh = core.bandpass(core.white(rng, duration), 400, 5000) * np.exp(-np.maximum(t - jump, 0) / 0.25) * np.clip((t - jump) / 0.01, 0, 1)
    x = pull * 0.9 + boom * 1.2 + whoosh * 0.7
    return core.reverb(core.edges(x, 0.0, 0.3) * intensity, 2.5, 0.35, rng, tone=3000, tail=True)


@sound(PACK, "Spaceship flying past with a whooshing roar", ("scifi", "spaceship", "pass", "whoosh"),
       use_when=("a fighter craft passes the camera", "a fleet flying by"))
def spaceship_flyby(rng, duration=3.5, intensity=0.85):
    span = duration + 0.5
    roar = core.lowpass(core.pink(rng, span), 4000) + core.lowpass(core.brown(rng, span), 200) * 0.6
    engine = whirr(rng, span, 110.0, 5, 2, (200, 3000), 0.6) * 0.4
    x = doppler(roar + engine, duration, 160.0, 25.0, duration * 0.42)
    return core.reverb(x * intensity, 1.5, 0.25, rng, tone=3000, tail=True)


@sound(PACK, "Sci-fi door sliding open with a pneumatic hiss", ("scifi", "door", "hiss"),
       use_when=("a spaceship or lab door opens", "entering a futuristic room"))
def door_open(rng, duration=1.4, intensity=0.75, closing=0.0):
    """Release, slide and stop; `closing` reverses the order and ends on a heavy seal."""
    t = core.timeline(duration)
    slide_at, slide_len = (0.1, 0.6) if not closing else (0.02, 0.5)
    move = np.clip((t - slide_at) / 0.08, 0, 1) * np.clip((slide_at + slide_len - t) / 0.08, 0, 1)
    travel = np.sin(np.pi * np.clip((t - slide_at) / slide_len, 0, 1))
    motor = whirr(rng, duration, 120 + 90 * travel, 6, 3, (200, 4000), 0.6) * move * 0.4  # the drive speeds up mid-travel
    rail = core.bandpass(core.pink(rng, duration), 150, 1200) * move * 0.3
    air = core.sweep_band(core.pink(rng, duration), 500 + 1500 * travel, 1.0) * move * 0.5
    track = motor + rail + air
    # the pneumatic hiss swells for a moment and falls in pitch as the pressure goes
    u = np.linspace(0, 1, core.samples(0.7))
    hiss = core.sweep_band(core.white(rng, 0.7), 5000 * (1 - 0.4 * u), 1.2) * core.curve([(0, 0), (0.11, 1), (0.4, 0.6), (1, 0)], 0.7)
    if closing:
        core.place(track, _seal(rng, 1.5), slide_at + slide_len - 0.02, 1.0)
        core.place(track, hiss * 0.5, slide_at + slide_len, 0.4)
    else:
        core.place(track, core.modal([(900, 0.02, 1.0), (2100, 0.012, 0.5)], 0.1) * 0.3, 0.0)  # the latch lets go
        core.place(track, hiss, 0.01, 0.8)
        core.place(track, _seal(rng, 0.4), slide_at + slide_len - 0.02, 0.5)
    return core.reverb(track * intensity, 0.7, 0.18, rng, tone=4500, tail=True)


def _seal(rng, weight):
    t = core.timeline(0.6)
    thud = core.sine(65 * (1 + 0.8 * np.exp(-t / 0.015)), 0.6) * core.decay(0.6, 0.06 + 0.06 * weight, 0.002)
    ring = core.modal([(310, 0.08, 1.0), (520, 0.06, 0.6), (870, 0.04, 0.4)], 0.6)
    return core.edges(thud * weight + ring * 0.25 + grain(rng, 0.6, 400, 3000, 0.01) * 0.4, 0.0, 0.01)


variant(PACK, "door_close", door_open, "Sci-fi door sliding shut with a heavy thud", ("scifi", "door", "impact"),
        use_when=("a bulkhead seals behind someone", "a lab locks down"), duration=1.2, closing=1.0)


@sound(PACK, "Airlock depressurising with a long hiss and a heavy clunk", ("scifi", "airlock", "hiss", "door"),
       use_when=("a spacewalk begins", "a hatch opening to space"))
def airlock(rng, duration=4.0, intensity=0.8):
    track = core.blank(duration)
    core.place(track, _seal(rng, 1.0), 0.02, 0.9)
    vent = core.bandpass(core.white(rng, duration), 1500, 8000) * core.curve([(0, 0), (0.08, 0), (0.12, 1), (0.6, 0.6), (0.95, 0), (1, 0)], duration)
    rush = core.lowpass(core.pink(rng, duration), 600) * core.curve([(0, 0), (0.1, 0), (0.15, 1), (0.7, 0.2), (0.95, 0), (1, 0)], duration)
    track += vent * 0.8 + rush * 0.6
    core.place(track, _beep_pair(), duration * 0.72, 0.2)
    return core.reverb(track * intensity, 1.4, 0.25, rng, tone=3500, tail=True)


def _beep_pair():
    a = core.edges(core.sine(990, 0.12), 0.005, 0.02)
    out = np.zeros(core.samples(0.35))
    core.place(out, a, 0.0)
    core.place(out, a, 0.2)
    return out


@sound(PACK, "Force field switching on with a swelling hum", ("scifi", "shield", "power"),
       use_when=("a barrier or shield activates", "a containment field closes"))
def force_field_on(rng, duration=2.0, intensity=0.75):
    t = core.timeline(duration)
    swell = core.curve([(0, 0), (0.35, 1), (0.8, 0.8), (1, 0)], duration)
    root = 98.0
    tone = hum(root, duration, ((1, 1), (2, 0.6), (3, 0.4), (4, 0.3), (6, 0.15)))
    tone = tone * (0.8 + 0.2 * np.sin(2 * np.pi * 9 * t))
    zap = core.bandpass(core.white(rng, duration), 2000, 9000) * np.exp(-t / 0.08) * np.minimum(t / 0.003, 1)
    fizz = core.bandpass(core.white(rng, duration), 4000, 10000) * core.drift(rng, duration, 15) ** 3 * 0.15
    x = core.saturate(tone * 0.4, 1.5) * swell + zap * 0.5 + fizz * swell
    return core.reverb(x * intensity, 1.0, 0.2, rng, tone=5000, tail=True)


@sound(PACK, "A digital glitch", ("scifi", "glitch", "digital", "computer"),
       use_when=("a hologram or screen glitches", "a hacking or corrupted-data moment"))
def digital_glitch(rng, duration=0.9, intensity=0.8):
    track = core.blank(duration)
    at = 0.005
    while at < duration * 0.75:
        length = float(rng.choice([0.01, 0.02, 0.035, 0.06]))
        kind = rng.integers(3)
        if kind == 0:
            piece = core.bandpass(core.white(rng, length), 500, 9000)
        elif kind == 1:
            piece = core.lowpass(core.square(float(rng.choice([110, 220, 880, 1760])), length), 6000) * 0.5
        else:
            piece = core.sine(float(rng.uniform(200, 4000)), length) * 0.8
        core.place(track, core.edges(piece, 0.001, 0.002), at, rng.uniform(0.4, 1.0))
        at += length + float(rng.choice([0.0, 0.005, 0.02]))
    return core.reverb(track * intensity, 0.2, 0.05, rng, tone=8000, tail=True)


# ---------------------------------------------------------------- loops
@sound(PACK, "Spaceship alarm klaxon blaring", ("scifi", "alarm", "alert"), loopable=True,
       use_when=("a ship under attack or on red alert", "a base lockdown"))
def alarm(rng, duration=6.0, intensity=0.75):
    rate = lock(1.25, duration)
    cycle, frac = cycles(rng, duration, rate)
    on = np.clip(frac / 0.03, 0, 1) * np.clip((0.55 - frac) / 0.05, 0, 1)
    hz = 420 + 95 * np.clip(frac / 0.5, 0, 1)
    # each blast starts from silence at a random phase, so the loop's crossfade sees unrelated blasts
    turn = core.phase(hz, duration)
    starts = np.r_[0, np.nonzero(np.diff(cycle))[0] + 1]
    turn = turn - np.repeat(turn[starts], np.diff(np.r_[starts, len(turn)])) + rng.uniform(size=int(cycle.max()) + 2)[cycle]
    horn = sum(np.sin(2 * np.pi * turn * h) * a for h, a in ((1, 1.0), (2, 0.5), (3, 0.3)))
    horn = core.saturate(horn, 2.0)
    horn = core.lowpass(horn, 4000) * on
    return core.reverb(horn * intensity, 1.8, 0.45, rng, tone=3500)


@sound(PACK, "A futuristic hologram humming and glitching", ("scifi", "hologram", "electric"), loopable=True,
       use_when=("a holographic display or message", "a projected interface in a sci-fi room"))
def hologram(rng, duration=8.0, intensity=0.6):
    t = core.timeline(duration)
    tone = hum(lock(220.0, duration), duration, ((1, 1), (2, 0.3), (1.5, 0.2)))
    shimmer = 0.8 + 0.2 * np.sin(2 * np.pi * lock(6.0, duration) * t)
    flicker = 1 - 0.7 * (core.drift(rng, duration, 6) > 0.85)
    flicker = core.lowpass(flicker, 60)
    fizz = core.bandpass(core.white(rng, duration), 3000, 9000) * core.drift(rng, duration, 10) ** 4 * 0.3
    glitches = core.scatter(rng, duration, 1.2, lambda g: core.edges(core.bandpass(core.white(g, 0.03), 800, 6000), 0.002, 0.005),
                            lambda g: g.uniform(0.1, 0.4))
    x = tone * 0.15 * shimmer * flicker + fizz + glitches * 0.5
    return core.reverb(x * (0.5 + intensity), 0.8, 0.2, rng, tone=6000)


@sound(PACK, "Tractor beam humming with a slow pulsing tone", ("scifi", "beam", "hum"), loopable=True,
       use_when=("a ship pulling something in", "an abduction or levitation scene"))
def tractor_beam(rng, duration=8.0, intensity=0.6):
    t = core.timeline(duration)
    root = lock(73.0, duration)
    pulse = 0.3 + 0.7 * np.sin(2 * np.pi * lock(0.75, duration) * t) ** 4
    tone = sum(core.sine(lock(root * h, duration, quarter=True), duration) * a for h, a in ((1, 1.0), (1.5, 0.5), (2, 0.6), (3, 0.3), (4.5, 0.15)))
    # upper partials doubled a hair sharp: they beat against the tone and shimmer
    tone = tone + sum(core.sine(lock(root * h * 1.004, duration, quarter=True), duration, 1.0) * a for h, a in ((2, 0.4), (3, 0.25), (4.5, 0.15)))
    air = core.bandpass(core.pink(rng, duration), 400, 1600) * 0.3 * pulse  # a steady band, pulsing, not sweeping
    field = core.bandpass(core.white(rng, duration), 3000, 8000) * (0.3 + 0.7 * pulse ** 3) * 0.1
    sparkle = core.bandpass(core.white(rng, duration), 4000, 9000) * core.drift(rng, duration, 3) ** 3 * 0.1
    return core.reverb((tone * 0.3 * pulse + air + field + sparkle) * (0.5 + intensity), 1.8, 0.35, rng, tone=4000)


@sound(PACK, "Reactor core humming with a deep pulsing throb", ("scifi", "reactor", "hum", "drone"), loopable=True,
       use_when=("a power plant or ship core room", "a dangerous energy source"))
def reactor_core(rng, duration=8.0, intensity=0.6):
    t = core.timeline(duration)
    root = lock(41.0, duration)
    throb = 0.55 + 0.45 * np.sin(2 * np.pi * lock(1.0, duration) * t) ** 4
    drone = hum(root, duration, ((1, 1.0), (2, 0.7), (3, 0.4), (5, 0.25), (7, 0.15)))
    buzz = core.bandpass(hum(lock(120.0, duration), duration, ((1, 1), (2, 0.8), (3, 0.6), (4, 0.4))), 200, 3000) * 0.08
    hiss = core.bandpass(core.white(rng, duration), 2500, 8000) * (0.4 + 0.6 * core.drift(rng, duration, 0.4)) * 0.04
    x = core.saturate(drone * 0.5 * throb, 1.4) + buzz + hiss
    return core.reverb(x * (0.5 + intensity), 2.2, 0.35, rng, tone=2500)


@sound(PACK, "Spaceship interior hum with air vents", ("scifi", "spaceship", "ambience", "room tone"), loopable=True,
       use_when=("a corridor or cabin on a starship", "a calm sci-fi background"))
def ship_interior(rng, duration=10.0, intensity=0.5):
    def side(g):
        vent = core.bandpass(core.pink(g, duration), 200, 3000) * (0.85 + 0.15 * core.drift(g, duration, 0.2))
        return vent * 0.3

    drone = hum(lock(55.0, duration), duration, ((1, 1.0), (2, 0.5), (3, 0.3), (4, 0.15))) * 0.12
    rumble = core.lowpass(core.brown(rng, duration), 90) * 0.5
    ticks = core.scatter(rng, duration, 0.4, lambda g: core.modal([(g.uniform(1500, 3000), 0.02, 1.0)], 0.06), lambda g: g.uniform(0.02, 0.06))
    return core.reverb(core.stereo(drone + rumble + ticks) + core.spread(rng, side) * (0.5 + intensity), 1.5, 0.3, rng, tone=3000)


@sound(PACK, "Spaceship engine room rumbling with heavy machinery", ("scifi", "spaceship", "engine", "ambience"), loopable=True,
       use_when=("below deck on a big starship", "a gritty sci-fi industrial room"))
def engine_room(rng, duration=10.0, intensity=0.6):
    rumble = core.lowpass(core.brown(rng, duration), 140)
    turbine = whirr(rng, duration, lock(62.0, duration), 9, 2, (100, 3000), 0.5) * 0.3
    drone = hum(lock(31.0, duration), duration, ((1, 1.0), (2, 0.8), (3, 0.5), (4, 0.3))) * 0.2
    piston = core.lowpass(pulse_shape(cycles(rng, duration, lock(1.6, duration))[1], 0.1) ** 2, 200) * core.bandpass(core.pink(rng, duration), 60, 600)

    def side(g):
        clanks = core.scatter(g, duration, 0.6, lambda h: core.modal([(h.uniform(300, 900) * r, 0.2 / (1 + i), 1 / (1 + i)) for i, r in enumerate((1, 1.5, 2.3, 3.2))], 0.6),
                              lambda h: h.uniform(0.05, 0.2))
        hiss = core.bandpass(core.white(g, duration), 3000, 8000) * core.drift(g, duration, 0.3) ** 4 * 0.15
        return clanks + hiss

    bed = core.stereo(rumble * 0.8 + turbine + drone + piston * 0.8)
    return core.reverb(bed + core.spread(rng, side) * (0.5 + intensity), 2.0, 0.4, rng, tone=2500)


@sound(PACK, "Computer room with whirring fans and soft data beeps", ("scifi", "computer", "ambience", "server"), loopable=True,
       use_when=("a server room or control centre", "a hacker den or mission control"))
def computer_room(rng, duration=10.0, intensity=0.5):
    fans = sum(whirr(rng, duration, lock(hz, duration), 3, 2, (200, 5000), 0.3) for hz in (120.0, 147.0, 163.0)) * 0.15
    air = core.bandpass(core.pink(rng, duration), 200, 4000) * 0.4
    tone = hum(lock(60.0, duration), duration, ((1, 1), (2, 0.4), (3, 0.3))) * 0.04

    def side(g):
        drives = core.scatter(g, duration, 3.0, lambda h: grain(h, 0.03, 1500, 6000, 0.006), lambda h: h.uniform(0.05, 0.2))
        beeps = core.scatter(g, duration, 0.6, lambda h: core.edges(core.sine(float(h.choice([1200, 1600, 2000, 2400])), 0.06), 0.004, 0.02),
                             lambda h: h.uniform(0.04, 0.1))
        return drives * 0.3 + beeps * 0.4

    return core.reverb(core.stereo(fans + air + tone) + core.spread(rng, side) * (0.5 + intensity), 0.9, 0.2, rng, tone=5000)


@sound(PACK, "Continuous laser beam firing with a fizzing buzz", ("scifi", "laser", "beam", "weapon"), loopable=True,
       use_when=("a mining laser or cutting beam", "a sustained death ray"))
def laser_beam(rng, duration=6.0, intensity=0.7):
    root = lock(180.0, duration)
    tone = hum(root, duration, ((1, 1.0), (2, 0.6), (3, 0.5), (4, 0.3), (6, 0.2)))
    beat = hum(lock(root * 1.01, duration), duration, ((1, 0.6), (3, 0.3)))
    fizz = core.bandpass(core.white(rng, duration), 2500, 10000) * (0.6 + 0.4 * core.drift(rng, duration, 20)) * 0.5
    crackle = events(rng, duration, 40.0, lambda g: grain(g, 0.004, 3000, 10000, 0.001), lambda g: g.uniform(0.1, 0.8))
    x = core.saturate((tone + beat) * 0.3, 2.0) + fizz * 0.5 + crackle * 0.4
    return core.reverb(x * intensity, 0.6, 0.15, rng, tone=6000)
