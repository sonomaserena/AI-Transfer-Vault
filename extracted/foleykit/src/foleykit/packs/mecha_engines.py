"""Engines and vehicles: idles, cabins, rotors, starts and pass-bys."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound, variant
from .mecha_kit import buzz, cycles, doppler, engine, events, grain, hum, lock, pulse_shape, whirr

PACK = "mecha"


# ---------------------------------------------------------------- idles (loops)
@sound(PACK, "Car engine idling", ("engine", "car", "vehicle"), loopable=True,
       use_when=("a parked car with the engine running", "a getaway car waiting at the curb"))
def car_idle(rng, duration=8.0, intensity=0.6, rate=26.0, rough=0.18, width=0.22, tone=700.0, grit=0.35, bright=1.0):
    """A four-cylinder petrol idle by default; slower, rougher settings make a single cylinder, `bright` a small engine."""
    bright = max(bright, 0.05)
    hz = lock(rate, duration)
    body = ((hz * 3.1, 3, 1.0), (hz * 7.3, 4, 0.5), (1100 * bright, 3, 0.25))
    x = engine(rng, duration, hz, rough=rough, width=width, body=body, tone=tone, grit=grit,
               grit_band=(500 * bright, 3000 * bright), wobble=0.15)
    valves = core.bandpass(core.white(rng, duration), 2500, 6000) * (0.4 + 0.6 * core.drift(rng, duration, 6))
    exhaust = core.lowpass(core.brown(rng, duration), 180)
    x = x + valves * 0.05 * intensity + exhaust * 0.25 / bright
    return core.reverb(x, 0.35, 0.08, rng, tone=2500)


variant(PACK, "motorbike_idle", car_idle, "Small motorcycle engine idling with an uneven putter",
        ("engine", "motorcycle", "vehicle"), use_when=("a motorbike waiting at a light", "a rider about to set off"),
        loopable=True, rate=11.0, rough=0.45, width=0.12, tone=1400.0, grit=0.7, bright=0.6)
variant(PACK, "lawn_mower", car_idle, "Lawn mower engine running", ("engine", "garden", "household"),
        use_when=("a suburban garden on a weekend", "a neighbour mowing in the background"),
        loopable=True, rate=48.0, rough=0.3, width=0.3, tone=2600.0, grit=1.0, bright=2.2)


@sound(PACK, "Car interior at highway speed with road and wind noise", ("vehicle", "car", "ambience"), loopable=True,
       use_when=("a road trip or a scene inside a moving car", "a calm drive at night"))
def car_interior(rng, duration=10.0, intensity=0.6):
    """The cabin keeps the low road boom and muffles the rest; road joints thump twice, front axle then rear."""
    def side(g):
        road = core.bandpass(core.pink(g, duration), 70, 700) * (0.85 + 0.15 * core.drift(g, duration, 0.4))
        tyre = core.bandpass(core.pink(g, duration), 500, 1300) * 0.25 * (0.8 + 0.2 * core.drift(g, duration, 0.3))
        rumble = core.lowpass(core.brown(g, duration), 60) * (0.8 + 0.2 * core.drift(g, duration, 1.5))
        wind = core.bandpass(core.pink(g, duration), 1000, 3500) * (0.6 + 0.4 * core.drift(g, duration, 0.25)) * 0.12
        return core.lowpass(road * 0.7 + tyre, 1500) + rumble * 1.4 + wind * intensity

    def joint(g):
        one = core.lowpass(grain(g, 0.12, 30, 160, 0.03), 160) + core.fit(grain(g, 0.06, 400, 3000, 0.008), core.samples(0.12)) * 0.15
        return core.place(core.place(core.blank(0.3), one, 0.0), one * 0.8, 0.105)

    hz = lock(83.0, duration)
    drone = hum(hz, duration, ((0.5, 0.6), (1, 1), (2, 0.35), (3, 0.12))) * 0.08
    bumps = events(rng, duration, 0.45, joint, lambda h: h.uniform(0.4, 0.9))
    return core.spread(rng, side) + core.stereo(drone + bumps * 0.9)


@sound(PACK, "Propeller airplane flying overhead with a steady drone", ("engine", "aircraft", "drone"), loopable=True,
       use_when=("a small plane over a field or coast", "a wartime or vintage aviation scene"))
def propeller_drone(rng, duration=10.0, intensity=0.6):
    """Two engines a little out of step: the drone beats slowly."""
    a = lock(92.0, duration)
    b = lock(93.4, duration)
    tone = buzz(a, duration, 1300) + buzz(b, duration, 1300) * 0.8
    tone = core.resonate(tone, ((a * 2, 3, 1.0), (a * 5, 3, 0.6), (650, 2, 0.5))) + tone * 0.4
    air = core.bandpass(core.pink(rng, duration), 150, 2500)
    sway = 0.75 + 0.25 * core.drift(rng, duration, 0.15)
    x = (tone * 0.5 + air * 0.6 * intensity) * sway
    return core.reverb(x, 2.0, 0.35, rng, tone=1800)


@sound(PACK, "Helicopter rotor thumping while hovering overhead", ("aircraft", "rotor", "vehicle"), loopable=True,
       use_when=("a rescue or police helicopter overhead", "a military or news scene"))
def helicopter(rng, duration=8.0, intensity=0.7):
    blade = lock(9.6, duration)
    blades, frac = cycles(rng, duration, blade, 0.04)
    chop = pulse_shape(frac, 0.12) ** 2 * rng.uniform(0.6, 1.0, int(blades.max()) + 2)[blades]
    slap = core.bandpass(core.pink(rng, duration), 60, 900) * chop
    thump = core.lowpass(chop - chop.mean(), 160)
    tail = buzz(lock(58.0, duration), duration, 600) * 0.08
    turbine = core.bandpass(core.white(rng, duration), 3000, 5000) * 0.06 + core.sine(lock(3200.0, duration, quarter=True), duration) * 0.006
    wash = core.lowpass(core.pink(rng, duration), 500) * 0.3
    x = slap * 2.2 * intensity + thump * 1.2 + tail + turbine + wash
    return core.reverb(core.saturate(x, 1.4), 1.6, 0.3, rng, tone=2000)


@sound(PACK, "Outboard boat motor running on water", ("engine", "boat", "water"), loopable=True,
       use_when=("a small boat crossing a lake or harbour", "a fishing trip or river chase"))
def boat_motor(rng, duration=10.0, intensity=0.6):
    hz = lock(46.0, duration)
    body = ((hz * 2.5, 3, 1.0), (hz * 6, 4, 0.5), (1500, 3, 0.3))
    motor = engine(rng, duration, hz, rough=0.2, width=0.3, body=body, tone=1800, grit=0.8, wobble=0.3)

    def water(g):
        wash = core.bandpass(core.pink(g, duration), 300, 3000) * (0.5 + 0.5 * core.drift(g, duration, 1.5))
        slaps = events(g, duration, 2.5, lambda h: grain(h, 0.15, 200, 1200, 0.05), lambda h: h.uniform(0.2, 0.7))
        return wash * 0.5 + slaps * 0.6

    return core.reverb(core.stereo(motor * 0.55 * (0.6 + intensity * 0.6)) + core.spread(rng, water), 0.8, 0.12, rng)


@sound(PACK, "Airplane cabin noise during a flight", ("aircraft", "ambience", "drone"), loopable=True,
       use_when=("a scene on a plane", "a travel montage or sleep background"))
def airplane_cabin(rng, duration=10.0, intensity=0.5):
    def side(g):
        roar = core.lowpass(core.pink(g, duration), 520)
        hiss = core.bandpass(core.white(g, duration), 1500, 6000) * 0.04
        return roar + hiss * (0.5 + intensity)

    hz = lock(118.0, duration)
    tone = hum(hz, duration, ((1, 1), (2, 0.3))) * 0.03
    return core.spread(rng, side) + core.stereo(tone)


@sound(PACK, "Small quadcopter drone buzzing while hovering", ("aircraft", "drone", "motor"), loopable=True,
       use_when=("a camera drone in the sky", "a surveillance or delivery drone"))
def quadcopter(rng, duration=8.0, intensity=0.6):
    rotors = [lock(f, duration) for f in (182.0, 187.0, 194.0, 199.0)]
    x = sum(buzz(f, duration, 3500) * (0.8 + 0.2 * core.drift(rng, duration, 0.8)) for f in rotors)
    x = core.resonate(x, ((rotors[0] * 2, 4, 1.0), (rotors[0] * 4, 4, 0.6), (2400, 2, 0.4))) + x * 0.3
    air = core.bandpass(core.white(rng, duration), 500, 6000) * 0.4 * intensity
    return core.reverb(x * 0.4 + air, 0.6, 0.15, rng, tone=5000)


def _link(g):
    hz = g.uniform(700, 1100)
    return core.modal([(hz, 0.03, 1.0), (hz * 1.7, 0.02, 0.6), (hz * 2.9, 0.012, 0.4)], 0.1) + grain(g, 0.1, 300, 2000, 0.01)


@sound(PACK, "Heavy tracked vehicle rolling with clanking treads", ("engine", "vehicle", "metal", "heavy"), loopable=True,
       use_when=("a tank or bulldozer moving", "a war or construction scene"))
def tracked_vehicle(rng, duration=8.0, intensity=0.7):
    hz = lock(30.0, duration)
    motor = engine(rng, duration, hz, rough=0.3, width=0.2, body=((70, 3, 1.0), (190, 4, 0.6)), tone=500, grit=0.3)
    links = events(rng, duration, 11.0, _link, lambda g: g.uniform(0.3, 1.0), regular=0.8)
    squeal = core.bandpass(core.white(rng, duration), 1800, 2600) * core.drift(rng, duration, 0.6) ** 3 * 0.15
    rumble = core.lowpass(core.brown(rng, duration), 90)
    x = motor * 0.6 + links * 0.35 * intensity + squeal + rumble * 0.6
    return core.reverb(core.saturate(x, 1.3), 1.0, 0.18, rng, tone=2500)


# ---------------------------------------------------------------- one-shots
@sound(PACK, "A car engine starting", ("engine", "car", "start"),
       use_when=("a character starts a car", "the start of a road trip or chase"))
def car_start(rng, duration=5.0, intensity=0.8):
    """The starter motor cranks against compression, then the exhaust catches, flares and settles to idle."""
    t = core.timeline(duration)
    crank_end = 0.9
    _, frac = cycles(rng, duration, 5.0, 0.05)
    stroke = np.sin(np.pi * frac) ** 2
    starter = whirr(rng, duration, 160 * (1 - 0.25 * stroke), 8, 4, (300, 6000), 0.6) * (0.6 + 0.4 * stroke)
    starter *= np.clip((crank_end + 0.05 - t) / 0.05, 0, 1) * np.minimum(t / 0.05, 1)
    rate = np.interp(t, [0, crank_end, crank_end + 0.3, crank_end + 1.0, duration], [6, 9, 55, 26, 25])
    _, firing = cycles(rng, duration, rate)
    pulses = pulse_shape(firing, 0.3)
    exhaust = core.lowpass(core.pink(rng, duration), 1200) * (0.2 + pulses) + core.lowpass(pulses - pulses.mean(), 300) * 0.5
    exhaust = core.resonate(exhaust, ((110, 3, 1.0), (260, 3, 0.6))) * 0.5 + exhaust
    on = np.clip((t - crank_end + 0.05) / 0.08, 0, 1) * core.curve([(0, 1), (0.85, 1), (1, 0)], duration)
    x = starter * 0.5 + exhaust * on * 1.5 * intensity
    return core.reverb(x, 0.4, 0.1, rng, tone=2500, tail=True)


@sound(PACK, "A car driving past", ("vehicle", "car", "pass"),
       use_when=("traffic passing on a street", "a car rushing by the camera"))
def car_pass(rng, duration=5.0, intensity=0.7, rate=38.0, speed=22.0, size=1.0, tyres=0.8):
    """Engine and tyre roar on a straight road, closest at the middle; size scales the engine and the distance.

    The engine is its firing rate with half orders and harmonics, the exhaust noise breathing with each firing.
    """
    size = max(size, 0.1)
    span = duration + 0.5
    p = core.phase(rate / size, span)
    motor = sum(np.sin(2 * np.pi * p * h + h) * a for h, a in ((0.5, 0.4), (1, 1.0), (1.5, 0.3), (2, 0.6), (3, 0.4), (4, 0.3), (6, 0.15), (8, 0.08)))
    motor = core.saturate(motor * (0.8 + 0.4 * core.drift(rng, span, 25)), 2.0)
    motor = motor + core.bandpass(core.white(rng, span), 300, 3000) * (0.5 + 0.5 * np.cos(2 * np.pi * p)) ** 3 * 0.5
    road = core.bandpass(core.pink(rng, span), 200 / size, 2500) * tyres
    x = doppler(motor * 0.3 + road, duration, speed, 4.0 * size, duration * 0.5, dull=1800.0)
    fade = core.curve([(0, 0), (0.1, 1), (0.85, 1), (1, 0)], duration)
    return core.reverb(x * fade[:, None] * intensity, 0.8, 0.12, rng, tone=3000)


@sound(PACK, "Motorcycle revving twice", ("engine", "motorcycle", "vehicle"),
       use_when=("a biker revving before a race", "a tough character arrives"))
def motorbike_rev(rng, duration=4.0, intensity=0.8):
    t = core.timeline(duration)
    rate = np.interp(t, [0, 0.4, 0.75, 1.3, 1.7, 2.1, 2.7, 3.2, duration], [14, 14, 75, 30, 18, 80, 35, 16, 15])
    x = engine(rng, duration, rate, rough=0.35, width=0.16, body=((140, 3, 1.0), (380, 4, 0.6), (1600, 3, 0.3)),
               tone=1600, grit=0.9, wobble=0.0, drive=2.4)
    x = x * core.curve([(0, 0), (0.02, 1), (0.85, 0.9), (1, 0)], duration) * (0.6 + 0.4 * intensity)
    return core.reverb(x, 0.8, 0.12, rng, tone=3000, tail=True)


@sound(PACK, "Jet plane flying overhead and fading away", ("aircraft", "jet", "pass"),
       use_when=("a fighter or airliner passes over", "an airport or air show scene"))
def jet_flyby(rng, duration=8.0, intensity=0.8):
    """Roar and turbine whine passing 90 m up. The echo off the ground arrives later by an amount that shrinks
    as the jet goes, sweeping a comb through the roar: the flanging of a real flyby."""
    span = duration + 1.0
    roar = core.lowpass(core.pink(rng, span), 2500) + core.lowpass(core.brown(rng, span), 200) * 0.8
    whine = core.bandpass(core.white(rng, span), 2600, 4200) * 0.25 + core.sine(3400, span) * 0.02
    height, ear = 90.0, 1.7
    direct = doppler(roar + whine, duration, 120.0, height - ear, duration * 0.38, dull=2500.0)
    echo = np.concatenate([np.zeros(core.samples(2 * ear / 343.0)), core.lowpass(roar + whine, 2500)])  # grass soaks up the highs
    x = direct + doppler(echo, duration, 120.0, height + ear, duration * 0.38, dull=2500.0) * 0.8
    rumble = core.lowpass(core.brown(rng, duration), 120) * core.bump(duration, 0.45, 0.18)
    shape = core.curve([(0, 0), (0.1, 0.5), (0.4, 1), (0.8, 0.5), (1, 0)], duration)
    x = (x + core.stereo(rumble) * 0.8) * shape[:, None] * intensity
    return core.reverb(x, 2.5, 0.3, rng, tone=2000, tail=True)


@sound(PACK, "Engine shutting off and sputtering to a stop", ("engine", "stop", "vehicle"),
       use_when=("a car is parked and switched off", "a machine runs out of fuel"))
def engine_shutdown(rng, duration=3.0, intensity=0.7):
    t = core.timeline(duration)
    rate = np.interp(t, [0, 0.3, 1.2, 1.8, duration], [26, 24, 9, 4, 3])
    x = engine(rng, duration, rate, rough=0.5, width=0.2, body=((90, 3, 1.0), (210, 4, 0.5), (1100, 3, 0.25)),
               tone=800, grit=0.4, wobble=0.0)
    x = x * core.curve([(0, 0), (0.01, 1), (0.4, 0.9), (0.62, 0.35), (0.75, 0), (1, 0)], duration)
    shudder = core.lowpass(core.sine(38, 0.5) * core.decay(0.5, 0.1, 0.01), 200)
    core.place(x, shudder, 1.6, 0.8 * intensity)
    tick = core.modal([(2400, 0.01, 1.0), (3700, 0.006, 0.5)], 0.05)
    core.place(x, tick, 2.3, 0.08)
    return core.reverb(x, 0.6, 0.12, rng, tone=2500, tail=True)


@sound(PACK, "Truck air brake releasing a sharp hiss", ("vehicle", "air", "truck"),
       use_when=("a bus or lorry stops", "a big vehicle parks at a depot"))
def air_brake(rng, duration=1.5, intensity=0.8):
    """The valve snaps open with a chuff, then a jet of air falls in pitch and fades as the line empties."""
    t = core.timeline(duration)
    u = t / duration
    level = np.minimum(t / 0.006, 1) * (0.45 + 0.55 * np.exp(-t / 0.1)) * core.curve([(0, 1), (0.35, 0.85), (0.8, 0.12), (1, 0)], duration)
    jet = core.sweep_band(core.white(rng, duration), 5200 * (1 - 0.35 * u), 1.1) * (0.8 + 0.2 * core.drift(rng, duration, 40))
    whistle = core.sweep_band(core.white(rng, duration), 2900 * (1 - 0.2 * u), 0.06) * 3.0
    pipe = core.bandpass(core.pink(rng, duration), 250, 1400) * 0.35
    chuff = core.lowpass(core.white(rng, duration), 400) * np.exp(-t / 0.03) * np.minimum(t / 0.002, 1)
    clack = core.modal([(620, 0.04, 1.0), (1450, 0.025, 0.5), (2900, 0.012, 0.3)], duration) * 0.15
    thump = core.sine(70, duration) * core.decay(duration, 0.05, 0.003) * 0.5
    x = (jet + whistle * 0.25 + pipe) * level * 2.0 * intensity + chuff * 1.6 + clack + thump
    return core.reverb(x, 1.0, 0.22, rng, tone=4000, tail=True)
