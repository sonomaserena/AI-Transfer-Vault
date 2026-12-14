"""Machines, metal and science fiction."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound

PACK = "mecha"

PLATE = ((96, 14, 1.0), (143, 14, 0.8), (211, 18, 0.7), (317, 20, 0.6), (486, 22, 0.5), (733, 30, 0.38), (1130, 30, 0.22), (1840, 40, 0.12))


@sound(PACK, "Iron creaking in strained bursts under a heavy load", ("metal", "giant", "creak"),
       use_when=("an old ship hull or bridge under stress", "a giant machine starting to move"))
def metal_groan(rng, duration=3.0, intensity=0.8, pitch=0.0):
    """Stick-slip friction: irregular grains pushed through a bank of plate resonances."""
    k = core.semitones(pitch)
    t = core.timeline(duration)
    rate = 18 + 25 * intensity * core.drift(rng, duration, 2.5) + 5
    track = core.blank(duration)
    window = np.hanning(core.samples(0.004))
    at = 0.0
    while at < duration:
        core.place(track, core.lowpass(core.white(rng, 0.004), 4000) * window, at, rng.uniform(0.3, 1.0))
        now = np.interp(at, t, rate)
        at += float(rng.exponential(1.0 / now)) * 0.5 + 0.5 / now
    modes = [(hz * 3.0 * k * rng.uniform(0.9, 1.1), q * 1.5, amp) for hz, q, amp in PLATE]
    envelope = core.curve([(0, 0), (0.08, 1), (0.5, 0.5), (0.65, 1), (0.88, 0.6), (1, 0)], duration)
    return core.reverb(core.resonate(track, modes) * envelope, 1.4, 0.2, rng, tone=3500, tail=True)


@sound(PACK, "Heavy metal plate strike", ("metal", "impact"),
       use_when=("something heavy hits metal", "a door or hatch slams"))
def metal_impact(rng, duration=2.2, intensity=0.85, pitch=0.0):
    root = 176 * core.semitones(pitch) * rng.uniform(0.96, 1.04)
    ratios = (1, 1.47, 2.09, 2.56, 3.24, 4.1, 5.3, 6.9)
    modes = [(root * r, 0.62 / (1 + i * 0.55), 1 / (1 + i * 0.3)) for i, r in enumerate(ratios)]
    t = core.timeline(duration)
    ring = core.modal(modes, duration)
    thud = core.sine(46 * (1 + np.exp(-t / 0.03)), duration) * core.decay(duration, 0.16, 0.002)
    crack = core.highpass(core.white(rng, duration), 1800) * np.exp(-t / 0.005)
    return core.reverb(core.saturate(ring * 0.55 + thud * intensity + crack * 0.9, 1.7), 1.3, 0.24, rng, tone=3300)


@sound(PACK, "Servo motor whirring as a robot joint moves", ("motor", "robot"),
       use_when=("a robot arm or head turns", "a camera or turret rotates"))
def servo(rng, duration=0.9, intensity=0.7, pitch=0.0):
    k = core.semitones(pitch)
    frequency = k * core.curve([(0, 240), (0.16, 340), (0.7, 380), (0.85, 230), (1, 200)], duration)
    whine = core.lowpass(core.saw(frequency, duration), 2600)
    gears = 0.75 + 0.25 * np.tanh(3 * np.sin(2 * np.pi * core.phase(frequency / 9, duration)))
    rattle = core.bandpass(core.white(rng, duration), 1800, 5200) * 0.12
    envelope = core.curve([(0, 0), (0.06, 1), (0.78, 0.85), (0.86, 0), (1, 0)], duration)
    track = (whine * gears * 0.6 + rattle) * envelope
    stop = core.modal([(1300, 0.012, 1), (2900, 0.006, 0.5)], 0.08)
    core.place(track, stop, duration * 0.84, 0.5 * intensity)
    return core.reverb(track, 0.2, 0.06, rng, tone=4000)


@sound(PACK, "Hydraulic pressure release and clunk", ("machine", "air"),
       use_when=("a hatch or piston releases", "a robot settles after moving"))
def hydraulic(rng, duration=1.6, intensity=0.8):
    u = np.linspace(0, 1, core.samples(duration))
    center = 5400 * (1100 / 5400) ** u
    hiss = core.sweep_band(core.white(rng, duration), center, 0.9) * np.exp(-u * 3.4) * np.minimum(u / 0.015, 1)
    track = hiss * 2.6
    t = core.timeline(0.5)
    clunk = core.sine(68 * (1 + 0.8 * np.exp(-t / 0.02)), 0.5) * core.decay(0.5, 0.08, 0.002)
    knock = core.modal([(410, 0.04, 1), (980, 0.02, 0.5)], 0.5)
    core.place(track, clunk + knock * 0.5, 0.0, 0.8 * intensity)
    return core.reverb(track, 0.7, 0.14, rng, tone=3400)


@sound(PACK, "Big diesel engine idling", ("engine", "machine"), loopable=True,
       use_when=("a truck, boat or generator waiting", "a workshop or dock background"))
def engine_idle(rng, duration=6.0, intensity=0.6):
    rate = 24 + 12 * intensity
    thump = core.lowpass(core.sine(70, 0.08), 400) * core.decay(0.08, 0.02, 0.003)
    track = core.blank(duration)
    at = 0.0
    while at < duration:
        knock = core.bandpass(core.white(rng, 0.03), 700, 3500) * core.decay(0.03, 0.006, 0.0015)
        core.place(track, thump, at, rng.uniform(0.7, 1.0))
        core.place(track, knock, at + 0.004, rng.uniform(0.25, 0.6))
        at += (1 / rate) * rng.uniform(0.97, 1.03)
    exhaust = core.lowpass(core.brown(rng, duration), 260)
    clatter = core.bandpass(core.pink(rng, duration), 1000, 4000) * 0.04
    return core.reverb(core.saturate(track + exhaust * 0.35 + clatter, 1.4), 0.3, 0.1, rng, tone=2000)


@sound(PACK, "Jet turbine spinning up and catching", ("engine", "ignition", "rocket"),
       use_when=("a jet, rocket or hover craft starting", "a big machine powering on"))
def engine_ignite(rng, duration=5.0, intensity=0.9):
    catch = duration * 0.42
    t = core.timeline(duration)
    frequency = 180 + 2500 * np.minimum(t / (catch * 1.6), 1) ** 1.7
    whine = core.sine(frequency, duration) * 0.5 + core.sine(frequency * 1.502, duration) * 0.22
    whine = whine * core.curve([(0, 0), (0.2, 0.12), (0.5, 0.4), (0.9, 0.3), (1, 0)], duration)
    on = np.clip((t - catch) / 0.08, 0, 1)
    roar = core.lowpass(core.pink(rng, duration), 1500) * on * core.curve([(0, 1), (0.8, 1), (1, 0)], duration)
    rumble = core.lowpass(core.brown(rng, duration), 150) * on
    x = whine + roar * 1.1 * intensity + rumble * 1.4 * intensity
    tt = core.timeline(1.5)
    core.place(x, core.sine(32 * (1 + 2 * np.exp(-tt / 0.03)), 1.5) * core.decay(1.5, 0.36, 0.002), catch, 1.2 * intensity)
    return core.reverb(core.saturate(x, 1.8), 1.4, 0.2, rng, tone=2400)


@sound(PACK, "Energy shot falling in pitch", ("weapon", "scifi", "short"),
       use_when=("a sci-fi blaster fires", "a beam or zap effect"))
def laser(rng, duration=0.45, intensity=0.8, pitch=0.0):
    u = np.linspace(0, 1, core.samples(duration))
    frequency = core.semitones(pitch) * (230 + 2500 * (1 - u) ** 3.2)
    tone = core.square(frequency, duration) * 0.42 + core.sine(frequency / 2, duration)
    shot = core.lowpass(tone, 6500) * np.exp(-u * 4.2) * np.minimum(u / 0.01, 1)
    track = shot.copy()
    core.place(track, shot, 0.06, 0.3)
    core.place(track, shot, 0.12, 0.12)
    return core.reverb(core.saturate(track, 1.2 + intensity), 0.5, 0.14, rng, tone=5000, tail=True)


@sound(PACK, "Humming energy shield with slow beats", ("scifi", "ambience", "drone"), loopable=True,
       use_when=("a force field or reactor room", "a sci-fi background hum"))
def force_hum(rng, duration=6.0, intensity=0.5, pitch=0.0):
    root = 58 * core.semitones(pitch)
    x = sum(core.sine(root * h * (1 + detune), duration) * amp
            for h, amp, detune in ((1, 1, 0), (1, 0.8, 0.008), (2, 0.5, 0), (3, 0.3, 0.003), (4, 0.18, -0.002)))
    swell = 0.7 + 0.3 * core.drift(rng, duration, 0.7)
    fizz = core.bandpass(core.white(rng, duration), 2600, 7000) * core.drift(rng, duration, 11) ** 4 * 0.5 * intensity
    return core.reverb(core.saturate(x * swell * 0.4, 1.3) + fizz, 0.8, 0.16, rng, tone=2400)


@sound(PACK, "Heavy robot footstep: a deep thud with a metal clank", ("giant", "impact", "metal"),
       use_when=("a giant robot or mech walking", "a heavy armored step"))
def heavy_step(rng, duration=1.6, intensity=0.85):
    t = core.timeline(duration)
    thud = core.sine(44 * (1 + 1.1 * np.exp(-t / 0.024)), duration) * core.decay(duration, 0.15, 0.002)
    clank = core.modal([(233, 0.08, 1), (377, 0.06, 0.8), (611, 0.04, 0.6), (1010, 0.02, 0.4)], duration)
    grit = core.bandpass(core.pink(rng, duration), 500, 4000) * np.exp(-t / 0.05)
    debris = core.scatter(rng, duration, 26, lambda g: core.bandpass(core.white(g, 0.012), 900, 5000) * core.decay(0.012, 0.003), lambda g: g.uniform(0.05, 0.3))
    debris *= np.clip(1.2 - t / (duration * 0.7), 0, 1)
    x = thud * 1.2 * intensity + clank * 0.3 + grit * 0.5 + debris
    return core.reverb(core.saturate(x, 1.6), 1.2, 0.2, rng, tone=2100)


@sound(PACK, "Submarine sonar ping", ("scifi", "alert"),
       use_when=("an underwater or radar scan", "a slow tense countdown"))
def sonar_ping(rng, duration=4.0, intensity=0.6, pitch=0.0):
    hz = 1180 * core.semitones(pitch)
    ping = core.sine(hz, duration) * core.decay(duration, 0.2, 0.003)
    return core.reverb(ping, duration * 0.85, 0.7 + 0.6 * intensity, rng, tone=3000)
