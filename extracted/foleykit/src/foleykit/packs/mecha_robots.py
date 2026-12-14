"""Robots: servos, power cycles, footsteps and mechanisms."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound, variant
from .mecha import PLATE
from .mecha_kit import events, grain, hum, lock, tick, whirr
from .mecha_metal import BEAM, _strike

PACK = "mecha"


def _clunk(rng, seconds=0.5, hz=180.0, weight=1.0):
    t = core.timeline(seconds)
    thud = core.sine(hz * 0.4 * (1 + 0.6 * np.exp(-t / 0.01)), seconds) * core.decay(seconds, 0.05, 0.001)
    ring = core.modal([(hz * 2.2, 0.06, 1.0), (hz * 3.7, 0.04, 0.6), (hz * 6.1, 0.02, 0.4)], seconds)
    return core.edges(thud * weight + ring * 0.4 + grain(rng, seconds, 600, 5000, 0.004) * 0.5, 0.0, 0.01)


def _beep(hz, seconds=0.07, bright=0.3):
    """A soft-edged electronic beep: a sine with a little odd-harmonic edge."""
    tone = core.sine(hz, seconds) + core.sine(hz * 3, seconds) * bright * 0.3
    return core.edges(tone, 0.004, 0.012)


# ---------------------------------------------------------------- actuators
@sound(PACK, "Hydraulic piston extending with a hiss and a clunk", ("robot", "hydraulic", "piston", "air"),
       use_when=("a mech leg or loader arm extends", "a heavy machine part pushes out"))
def hydraulic_piston(rng, duration=1.6, intensity=0.8):
    """The pump strains as the rod pushes out (its pitch sags, the oil whines), the rod hits its stop, the valve vents."""
    u = np.linspace(0, 1, core.samples(duration))
    move = np.clip(u / 0.05, 0, 1) * np.clip((0.7 - u) / 0.04, 0, 1)
    hz = 95 * (1 - 0.15 * u)
    pump = whirr(rng, duration, hz, 7, 2, (80, 1500), 0.7) * 0.5
    whine = sum(core.sine(hz * 7 * h, duration) / h for h in (1, 2, 3)) * 0.05
    oil = core.resonate(core.bandpass(core.pink(rng, duration), 100, 1200), ((160, 5, 1.0), (420, 6, 0.6))) * 0.4
    hiss = core.sweep_band(core.white(rng, duration), 2600 + 1500 * u, 1.0)
    track = (pump + whine + oil + hiss) * move
    stop = _strike(rng, 0.8, 150, BEAM, 0.25, 0.7) * 0.5 + _clunk(rng, 0.8, 140, 1.4)
    core.place(track, stop, duration * 0.69, 0.9)
    vent = core.bandpass(core.white(rng, 0.6), 1800, 7000) * core.curve([(0, 0), (0.03, 1), (0.3, 0.6), (1, 0)], 0.6)
    core.place(track, vent, duration * 0.72, 0.5)
    return core.reverb(track * intensity, 0.7, 0.15, rng, tone=4000, tail=True)


# ---------------------------------------------------------------- power
@sound(PACK, "Robot powering up with a rising whir and two beeps", ("robot", "power", "start"),
       use_when=("a robot or machine comes online", "a suit or console boots"))
def robot_power_up(rng, duration=2.2, intensity=0.75):
    t = core.timeline(duration)
    rise = np.clip(t / 1.2, 0, 1)
    hz = 90 + 260 * rise ** 1.5
    motor = whirr(rng, duration, hz, 6, 3, (300, 6000), 0.5)
    level = core.curve([(0, 0), (0.5, 1), (0.7, 0.6), (1, 0)], duration)
    track = motor * level * 0.6
    hum_ = core.sine(110.0, duration) * 0.15 * np.clip((t - 1.0) / 0.3, 0, 1) * core.curve([(0, 1), (0.8, 1), (1, 0)], duration)
    track += hum_
    core.place(track, _beep(1320, 0.08), 1.25, 0.25)
    core.place(track, _beep(1760, 0.12), 1.4, 0.25)
    core.place(track, _clunk(rng, 0.5, 200, 0.5), 1.2, 0.4)
    return core.reverb(track * intensity, 0.8, 0.18, rng, tone=5000, tail=True)


@sound(PACK, "Robot powering down with a falling whine", ("robot", "power", "stop"),
       use_when=("a robot shuts down or dies", "a machine losing power"))
def robot_power_down(rng, duration=2.5, intensity=0.75):
    t = core.timeline(duration)
    fall = np.clip(t / 1.8, 0, 1)
    hz = 360 * (1 - fall) ** 1.6 + 30
    motor = whirr(rng, duration, hz, 6, 3, (200, 6000), 0.6)
    level = core.curve([(0, 0), (0.02, 1), (0.5, 0.7), (0.75, 0.15), (0.8, 0), (1, 0)], duration)
    track = motor * level * 0.6
    core.place(track, _beep(880, 0.15) * core.decay(0.15, 0.1, 0.002), 0.02, 0.25)
    core.place(track, _clunk(rng, 0.6, 150, 0.7), 1.95, 0.5)
    return core.reverb(track * intensity, 0.8, 0.18, rng, tone=5000, tail=True)


@sound(PACK, "Robotic scanner sweeping with a buzzing beam", ("robot", "scanner", "scifi"),
       use_when=("a robot scans a person or object", "a security or medical scan"))
def robot_scan(rng, duration=2.4, intensity=0.6):
    t = core.timeline(duration)
    sweep = 0.5 - 0.5 * np.cos(2 * np.pi * t / (duration * 0.45))
    tone = core.sine(220.0, duration) + core.sine(331.0, duration) * 0.5
    buzz = core.bandpass(tone + core.white(rng, duration) * 0.5, 500, 6000)
    beam = core.sweep_band(buzz, 900 + 2600 * sweep, 0.6)
    level = core.curve([(0, 0), (0.05, 1), (0.88, 1), (1, 0)], duration)
    track = beam * level * 0.6 + core.sine(55.0, duration) * level * 0.1
    core.place(track, _beep(1500, 0.06), duration * 0.9, 0.2)
    return core.reverb(track * intensity, 0.6, 0.15, rng, tone=6000, tail=True)


@sound(PACK, "Robot computing with a run of short electronic beeps", ("robot", "beep", "computer"),
       use_when=("a robot thinks or replies", "a console processing data"))
def robot_chatter(rng, duration=1.6, intensity=0.6):
    scale = np.array([660, 740, 880, 990, 1175, 1320, 1480])
    track = core.blank(duration)
    at = 0.02
    while at < duration * 0.8:
        seconds = float(rng.choice([0.04, 0.06, 0.09]))
        core.place(track, _beep(float(rng.choice(scale)), seconds, 0.0), at, rng.uniform(0.6, 1.0))
        at += seconds + float(rng.choice([0.015, 0.03, 0.06]))
    whirr_ = core.bandpass(core.white(rng, duration), 2000, 6000) * 0.02
    return core.reverb((track + whirr_) * intensity, 0.3, 0.1, rng, tone=6000, tail=True)


# ---------------------------------------------------------------- footsteps and bodies
def _step(rng, weight):
    """A foot on a metal deck: a short contact burst rung through the floor plate, a thud and a heel click."""
    t = core.timeline(0.6)
    contact = core.lowpass(core.white(rng, 0.6), 2500) * np.exp(-t / 0.004) * np.minimum(t / 0.0005, 1)
    floor = core.resonate(contact, [(hz * (2.0 - weight), q * 1.3, a) for hz, q, a in PLATE])
    thud = core.sine(90 * (1 + np.exp(-t / 0.015)), 0.6) * core.decay(0.6, 0.04 + 0.1 * weight, 0.002) * weight
    step = core.edges(floor * 0.5 + contact * 0.5 + thud, 0.0, 0.02)
    return core.place(step, tick(rng, 2400), 0.07, 0.4)


@sound(PACK, "Small robot footsteps on a metal floor", ("robot", "footsteps", "metal"),
       use_when=("a small robot walking", "an android crossing a ship deck"))
def robot_steps(rng, duration=2.4, intensity=0.7, weight=0.1, pace=0.5, servo=0.0):
    """A few steps; `weight` turns light taps into heavy stomps, `servo` adds joint whine between steps.

    A heavy foot also booms through the deck, shakes grit loose and vents its hydraulics.
    """
    track = core.blank(duration)
    t = core.timeline(0.6)
    boom = core.lowpass(core.sine(45 * (1 + 0.5 * np.exp(-t / 0.03)), 0.6) * core.decay(0.6, 0.18, 0.003), 200)
    heavy = weight ** 2
    at = 0.02
    while at < max(duration - 0.6, 0.03):  # a short render still gets one step
        core.place(track, _step(rng, weight) + boom * heavy, at, rng.uniform(0.8, 1.0))
        if servo:
            move = core.timeline(pace * 0.6)
            env = np.sin(np.pi * move / move[-1]) ** 2
            motor = whirr(rng, len(move) / core.SR, 300 * (1.5 - weight), 6, 3, (500, 6000), 0.4) * env
            core.place(track, motor, at + pace * 0.25, servo)
        if heavy > 0.1:
            grit = events(rng, 0.4, 40.0, lambda g: grain(g, 0.01, 1500, 6000, 0.002), lambda g: g.uniform(0, 1))
            core.place(track, grit * core.decay(0.4, 0.1), at + 0.02, 0.5 * heavy)
            core.place(track, grain(rng, 0.5, 2000, 7000, 0.15), at + 0.08, 0.3 * heavy)
        at += pace * rng.uniform(0.95, 1.05)
    return core.reverb(track * intensity, 0.8 + weight, 0.2, rng, tone=4000, tail=True)


variant(PACK, "robot_walk_heavy", robot_steps, "Heavy robot footsteps", ("robot", "footsteps", "heavy", "giant"),
        use_when=("a mech or big robot walking", "an armoured machine approaching"),
        duration=4.0, weight=1.0, pace=1.0, servo=0.5)


@sound(PACK, "Industrial robot arm moving and locking into place", ("robot", "arm", "factory", "servo"),
       use_when=("a robotic arm on an assembly line", "a lab or warehouse robot at work"))
def robot_arm(rng, duration=2.5, intensity=0.7):
    t = core.timeline(duration)
    move = np.clip((t - 0.05) / 0.15, 0, 1) * np.clip((1.7 - t) / 0.15, 0, 1)
    speed = 1 + 0.15 * np.sin(np.pi * np.clip((t - 0.05) / 1.65, 0, 1))
    motor = whirr(rng, duration, 180 * speed, 8, 3, (300, 6000), 0.6) * move
    gearbox = core.bandpass(core.pink(rng, duration), 200, 1500) * move * 0.3
    track = motor * 0.5 + gearbox
    core.place(track, _clunk(rng, 0.6, 220, 0.6), 1.72, 0.6)
    core.place(track, core.bandpass(core.white(rng, 0.4), 3000, 8000) * core.decay(0.4, 0.08, 0.005), 1.78, 0.2)
    return core.reverb(track * intensity, 0.9, 0.2, rng, tone=4500, tail=True)


@sound(PACK, "Robot taking damage with sparks and crunching metal", ("robot", "damage", "impact", "electric"),
       use_when=("a robot is hit in a fight", "a machine is wrecked"))
def robot_damage(rng, duration=1.8, intensity=0.85):
    t = core.timeline(duration)
    hit = core.modal([(hz * rng.uniform(0.95, 1.05), 0.15 / (1 + i * 0.4), 1 / (1 + i * 0.3))
                      for i, hz in enumerate((210, 330, 470, 720, 1050, 1600))], duration)
    crunch = core.bandpass(core.white(rng, duration), 400, 6000) * np.exp(-t / 0.06) * np.minimum(t / 0.001, 1)
    thud = core.sine(70 * (1 + np.exp(-t / 0.02)), duration) * core.decay(duration, 0.1, 0.002)
    sparks = events(rng, duration, 120.0, lambda g: grain(g, 0.004, 3000, 10000, 0.001), lambda g: g.uniform(0.1, 1.0))
    sparks *= np.clip((t - 0.05) / 0.02, 0, 1) * np.exp(-t / 0.4)
    stutter = whirr(rng, duration, 260 * (1 - 0.5 * np.clip(t / 0.8, 0, 1)), 6, 3, (400, 5000), 0.4)
    stutter *= (np.sin(2 * np.pi * 14 * t) > 0) * np.clip((t - 0.15) / 0.02, 0, 1) * np.exp(-t / 0.35)
    x = core.saturate(hit * 0.5 + crunch * 1.2 + thud * 0.8, 1.6) + sparks * 0.6 + core.lowpass(stutter, 4000) * 0.3
    return core.reverb(x * intensity, 0.8, 0.2, rng, tone=4500, tail=True)


@sound(PACK, "Robot malfunctioning with stuttering glitchy whirs", ("robot", "glitch", "malfunction"),
       use_when=("a broken or hacked robot", "a machine failing in a comic or tense beat"))
def robot_glitch(rng, duration=2.0, intensity=0.7):
    track = core.blank(duration)
    at = 0.02
    while at < duration * 0.8:
        length = float(rng.choice([0.03, 0.05, 0.08, 0.15]))
        hz = float(rng.choice([90, 180, 240, 360, 480]))
        env = core.edges(np.ones(core.samples(length)), 0.003, 0.006)
        core.place(track, whirr(rng, length, hz, 6, 4, (300, 7000), 0.6) * env, at, rng.uniform(0.4, 1.0))
        if rng.uniform() < 0.3:
            core.place(track, _beep(float(rng.choice([440, 523, 1046])), 0.05), at, 0.3)
        at += length + float(rng.choice([0.0, 0.02, 0.05, 0.1]))
    return core.reverb(track * intensity, 0.5, 0.12, rng, tone=5000, tail=True)


# ---------------------------------------------------------------- loops
@sound(PACK, "Robot idling with a soft motor hum and faint ticks", ("robot", "idle", "hum"), loopable=True,
       use_when=("a robot standing by", "a quiet lab with a machine waiting"))
def robot_idle(rng, duration=8.0, intensity=0.5):
    fan = whirr(rng, duration, lock(160.0, duration), 4, 2, (300, 4000), 0.4) * 0.15
    tone = hum(lock(80.0, duration), duration, ((1, 1), (2, 0.4), (3, 0.3))) * 0.1
    ticks = core.scatter(rng, duration, 1.5, lambda g: core.modal([(g.uniform(2500, 4000), 0.01, 1.0)], 0.04),
                         lambda g: g.uniform(0.05, 0.2))
    blips = core.scatter(rng, duration, 0.25, lambda g: _beep(float(g.choice([1320, 1760, 1980])), 0.05),
                         lambda g: g.uniform(0.03, 0.08))
    return core.reverb((fan + tone + ticks + blips) * (0.5 + intensity), 0.6, 0.15, rng, tone=5000)


@sound(PACK, "Robotic assembly line with whirring arms and pneumatic hisses", ("robot", "factory", "ambience"),
       loopable=True, use_when=("an automated factory", "a car plant or futuristic production line"))
def assembly_line(rng, duration=10.0, intensity=0.6):
    def arm(g):
        length = float(g.uniform(0.4, 1.0))
        env = core.curve([(0, 0), (0.15, 1), (0.85, 1), (1, 0)], length)
        move = whirr(g, length, float(g.uniform(150, 320)), 7, 3, (300, 6000), 0.4) * env
        out = core.place(core.blank(length + 0.6), move, 0.0, 0.6)
        return core.place(out, _clunk(g, 0.5, float(g.uniform(180, 260)), 0.5), length - 0.005, 0.5)

    def side(g):
        arms = core.scatter(g, duration, 1.2, arm, lambda h: h.uniform(0.3, 0.8))
        hisses = core.scatter(g, duration, 0.5, lambda h: grain(h, 0.5, 2500, 8000, 0.12), lambda h: h.uniform(0.2, 0.5))
        return arms + hisses * 0.6

    bed = core.lowpass(core.brown(rng, duration), 150) * 0.4 + hum(lock(100.0, duration), duration, ((1, 1), (2, 0.5))) * 0.04
    conveyor = events(rng, duration, 25.0, lambda g: grain(g, 0.02, 600, 3000, 0.004), lambda g: g.uniform(0.05, 0.2), regular=0.7)
    return core.reverb(core.stereo(bed + conveyor) + core.spread(rng, side) * (0.5 + intensity), 1.8, 0.4, rng, tone=3500)


@sound(PACK, "Robot walking on a metal floor", ("robot", "footsteps", "metal"), loopable=True,
       use_when=("a robot patrolling a corridor", "a mechanical pet walking around"))
def robot_walk_loop(rng, duration=8.0, intensity=0.6):
    """Steady steps with a faint joint whir as each leg swings."""
    rate = lock(2.0, duration)
    track = core.blank(duration)
    swing = core.timeline(0.3)
    lift = np.sin(np.pi * swing / swing[-1])
    for i in range(int(duration * rate) + 1):
        core.place(track, _step(rng, 0.1), i / rate + 0.01, rng.uniform(0.8, 1.0))
        core.place(track, whirr(rng, 0.3, 420 * (1 + 0.2 * lift), 6, 3, (500, 6000), 0.4) * lift ** 2, i / rate + 0.15, 0.15)
    return core.reverb(track * (0.5 + intensity), 0.8, 0.2, rng, tone=4000)
