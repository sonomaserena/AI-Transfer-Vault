"""Workshop, factory and household machines."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound, variant
from .mecha_kit import buzz, cycles, engine, events, grain, hum, lock, pulse_shape, tick, whirr

PACK = "mecha"


def _press_hit(g):
    t = core.timeline(1.2)
    thud = core.sine(55 * (1 + 0.6 * np.exp(-t / 0.02)), 1.2) * core.decay(1.2, 0.12, 0.003)
    ring = core.modal([(260, 0.3, 1.0), (395, 0.25, 0.7), (610, 0.2, 0.5), (980, 0.12, 0.3)], 1.2)
    return thud + ring * 0.35 + grain(g, 1.2, 300, 3000, 0.02) * 0.6


# ---------------------------------------------------------------- loops
@sound(PACK, "A noisy factory with machines running", ("factory", "ambience", "industrial"),
       loopable=True, use_when=("a factory or warehouse interior", "an industrial or dystopian setting"))
def factory_floor(rng, duration=10.0, intensity=0.6):
    mains = hum(lock(100.0, duration), duration, ((1, 1), (2, 0.5), (3, 0.3), (5, 0.15))) * 0.05
    machines = sum(core.lowpass(whirr(rng, duration, lock(hz, duration), 6, 2, (200, 5000), 0.2), 2500) * g
                   for hz, g in ((47.0, 0.5), (73.0, 0.35), (151.0, 0.2)))
    rumble = core.lowpass(core.brown(rng, duration), 150)
    hiss = core.bandpass(core.pink(rng, duration), 1500, 6000) * 0.08

    def side(g):
        clanks = core.scatter(g, duration, 1.5 + 2 * intensity, lambda h: tick(h, float(h.uniform(600, 2000)), 0.02, 0.3) + grain(h, 0.3, 200, 3000, 0.03),
                              lambda h: h.uniform(0.1, 0.5))
        thumps = core.scatter(g, duration, 0.25, _press_hit, lambda h: h.uniform(0.1, 0.3))
        hisses = core.scatter(g, duration, 0.15, lambda h: grain(h, 0.9, 2000, 7000, 0.3), lambda h: h.uniform(0.1, 0.3))
        return clanks * 0.5 + thumps * 0.5 + hisses

    bed = core.stereo(mains + machines * 0.4 + rumble * 0.6 + hiss)
    return core.reverb(bed + core.spread(rng, side), 2.5, 0.6, rng, tone=2500)


def _roller(g):
    return grain(g, 0.02, 600, 3000, 0.004)


@sound(PACK, "Conveyor belt rattling and rolling", ("factory", "conveyor", "industrial"), loopable=True,
       use_when=("a packing line or airport baggage belt", "a factory production scene"))
def conveyor_belt(rng, duration=8.0, intensity=0.6):
    rattle = events(rng, duration, 38.0, _roller, lambda g: g.uniform(0.2, 1.0), regular=0.6)
    seam = lock(1.4, duration)
    _, frac = cycles(rng, duration, seam)
    bump = core.lowpass(pulse_shape(frac, 0.04) ** 2, 300) * core.bandpass(core.pink(rng, duration), 80, 900)
    motor = hum(lock(120.0, duration), duration, ((1, 1), (2, 0.4), (3, 0.2))) * 0.08
    rumble = core.bandpass(core.brown(rng, duration), 40, 400)
    x = rattle * 0.5 * (0.6 + intensity) + bump * 1.2 + motor + rumble * 0.6
    return core.reverb(x, 1.2, 0.25, rng, tone=3000)


@sound(PACK, "Industrial press stamping metal in a steady rhythm", ("factory", "press", "industrial", "rhythm"),
       loopable=True, use_when=("a heavy manufacturing line", "a relentless, mechanical mood"))
def press_line(rng, duration=9.6, intensity=0.7, tempo=0.83):
    beat = lock(tempo, duration)
    hiss_shape = core.decay(0.6, 0.15, 0.04)
    track = core.blank(duration)
    period = 1 / beat
    for i in range(int(duration * beat) + 1):
        at = i * period + 0.05
        core.place(track, _press_hit(rng), at, rng.uniform(0.85, 1.0))
        core.place(track, core.bandpass(core.white(rng, 0.6), 2000, 7000) * hiss_shape, at + period * 0.55, 0.3 * intensity)
    motor = hum(lock(50.0, duration), duration, ((1, 1), (2, 0.6), (3, 0.3))) * 0.05
    return core.reverb(track + motor, 1.8, 0.35, rng, tone=2500)


@sound(PACK, "Portable generator running", ("engine", "generator", "power"), loopable=True,
       use_when=("a campsite or construction site at night", "a blackout or survival scene"))
def generator(rng, duration=8.0, intensity=0.6):
    hz = lock(30.0, duration)
    motor = engine(rng, duration, hz, rough=0.12, width=0.25, body=((hz * 4, 3, 1.0), (hz * 9, 4, 0.5), (1400, 3, 0.3)),
                   tone=1500, grit=0.5, wobble=0.05)
    whine = hum(lock(120.0, duration), duration, ((1, 1), (2, 0.5), (3, 0.3), (4, 0.2))) * 0.12
    fan = core.bandpass(core.pink(rng, duration), 500, 4000) * 0.2
    x = motor * 0.6 + whine + fan * (0.5 + intensity)
    return core.reverb(x, 0.9, 0.15, rng, tone=3000)


@sound(PACK, "Air compressor motor chugging and hissing", ("compressor", "air", "workshop"), loopable=True,
       use_when=("a garage or workshop", "a tyre being pumped or a spray gun in use"))
def air_compressor(rng, duration=8.0, intensity=0.6):
    hz = lock(16.0, duration)
    pump = engine(rng, duration, hz, rough=0.1, width=0.35, body=((hz * 6, 3, 1.0), (240, 4, 0.6), (900, 3, 0.4)),
                  tone=1200, grit=0.6, wobble=0.03, drive=1.4)
    motor = hum(lock(60.0, duration), duration, ((1, 1), (2, 0.6), (3, 0.4), (4, 0.3), (6, 0.15))) * 0.12
    leak = core.bandpass(core.white(rng, duration), 3000, 9000) * (0.5 + 0.5 * core.drift(rng, duration, 0.5)) * 0.08
    x = pump * 0.6 + motor + leak * (0.5 + intensity)
    return core.reverb(x, 1.0, 0.2, rng, tone=3000)


@sound(PACK, "Electric fan humming on a low setting", ("fan", "household", "room tone"), loopable=True,
       use_when=("a hot summer room", "a quiet bedroom or office at night"))
def desk_fan(rng, duration=10.0, intensity=0.5, speed=14.0, air=0.6, motor=0.05):
    speed = max(speed, 3.0)  # slower, the wind band 1600/speed .. speed*250 turns inside out
    blades = lock(speed * 3, duration)
    _, frac = cycles(rng, duration, blades)
    sweep = 0.65 + 0.35 * np.sin(np.pi * frac) ** 2

    def side(g):
        wind = core.bandpass(core.pink(g, duration), 1600 / speed, speed * 250)
        return wind * (0.85 + 0.15 * core.drift(g, duration, 0.3))

    whirr = hum(lock(speed * 7, duration), duration, ((1, 1), (2, 0.4), (3, 0.15)))
    rattle = core.bandpass(core.white(rng, duration), 1500, 4000) * sweep ** 6 * 0.03
    x = core.spread(rng, side) * (sweep * air)[:, None] + core.stereo(whirr * motor + rattle)
    return x * (0.5 + intensity)


variant(PACK, "box_fan", desk_fan, "Big box fan blowing loudly on high speed", ("fan", "household", "air"),
        use_when=("a stuffy apartment in a heatwave", "white noise for sleeping"), loopable=True,
        speed=26.0, air=1.4, motor=0.02)


@sound(PACK, "Air conditioner unit humming", ("air conditioner", "household", "room tone"), loopable=True,
       use_when=("an office or hotel room", "a summer apartment interior"))
def air_conditioner(rng, duration=10.0, intensity=0.5):
    compressor = hum(lock(50.0, duration), duration, ((1, 0.6), (2, 1.0), (3, 0.3), (4, 0.4), (6, 0.15))) * 0.18
    fan = core.lowpass(core.pink(rng, duration), 1200) * 0.9
    vent = core.bandpass(core.pink(rng, duration), 2000, 6000) * 0.05
    rattle = core.bandpass(core.white(rng, duration), 400, 1500) * core.drift(rng, duration, 0.4) ** 4 * 0.05
    x = core.stereo(compressor + fan * (0.5 + intensity) + vent + rattle)
    return core.reverb(x, 0.6, 0.1, rng, tone=3000)


@sound(PACK, "Refrigerator humming in a quiet kitchen", ("fridge", "household", "room tone", "hum"), loopable=True,
       use_when=("a kitchen late at night", "a quiet, lonely apartment"))
def fridge_hum(rng, duration=10.0, intensity=0.5):
    root = lock(50.0, duration)
    buzz = hum(root, duration, ((1, 0.4), (2, 1.0), (3, 0.25), (4, 0.5), (6, 0.2), (8, 0.1)))
    buzz = buzz * (0.9 + 0.1 * core.drift(rng, duration, 0.2))
    room = core.lowpass(core.pink(rng, duration), 900) * 0.12
    gurgle = core.bandpass(core.pink(rng, duration), 300, 900) * core.drift(rng, duration, 1.2) ** 6 * 0.08
    return core.reverb(buzz * 0.25 * (0.5 + intensity) + room + gurgle, 0.5, 0.15, rng, tone=2500)


@sound(PACK, "Washing machine spinning fast", ("washing machine", "household", "appliance"), loopable=True,
       use_when=("a laundry room or apartment", "a mundane domestic background"))
def washing_machine(rng, duration=8.0, intensity=0.6):
    drum = lock(13.3, duration)
    _, frac = cycles(rng, duration, drum)
    wobble = 0.7 + 0.3 * np.sin(2 * np.pi * frac)
    rumble = core.lowpass(core.brown(rng, duration), 120) * wobble
    whine = buzz(lock(drum * 44, duration), duration, 2500) * 0.08
    whoosh = core.bandpass(core.pink(rng, duration), 300, 3000) * (0.6 + 0.4 * np.sin(2 * np.pi * frac + 1)) * 0.4
    rattle = events(rng, duration, 6.0, lambda g: grain(g, 0.03, 900, 3500, 0.006), lambda g: g.uniform(0.05, 0.3))
    x = rumble * 1.2 + whine + whoosh * (0.5 + intensity) + rattle
    return core.reverb(x, 0.7, 0.15, rng, tone=3000)


@sound(PACK, "A vacuum cleaner running", ("vacuum cleaner", "household", "appliance"), loopable=True,
       use_when=("someone cleaning the house", "a domestic chore or comedy scene"))
def vacuum_cleaner(rng, duration=8.0, intensity=0.6):
    fan = lock(520.0, duration)
    whine = buzz(fan, duration, 5000) * 0.12 + core.sine(lock(fan * 2.003, duration, quarter=True), duration) * 0.05
    roar = core.bandpass(core.pink(rng, duration), 250, 7000)
    suck = core.bandpass(core.white(rng, duration), 1500, 5000) * (0.7 + 0.3 * core.drift(rng, duration, 0.7)) * 0.3
    x = whine + roar * 0.6 + suck * (0.5 + intensity)
    return core.reverb(x, 0.5, 0.1, rng, tone=4000)


@sound(PACK, "A computer fan hum", ("fan", "computer", "room tone"), loopable=True,
       use_when=("a desk with a running PC", "a quiet office or study at night"))
def computer_fan(rng, duration=10.0, intensity=0.5):
    blade = lock(140.0, duration)
    tone = hum(blade, duration, ((1, 1), (2, 0.35), (3, 0.12))) * 0.12
    air = core.bandpass(core.pink(rng, duration), 150, 3500)
    bearing = core.sine(lock(1830.0, duration, quarter=True), duration) * 0.004
    return core.stereo(tone + air * (0.4 + 0.4 * intensity) + bearing)


@sound(PACK, "Sewing machine stitching at a steady speed", ("sewing machine", "household", "rhythm"), loopable=True,
       use_when=("a tailor or craft workshop", "a cosy making-things montage"))
def sewing_machine(rng, duration=8.0, intensity=0.6):
    rate = lock(11.0, duration)
    _, frac = cycles(rng, duration, rate, 0.02)
    needle = core.bandpass(core.pink(rng, duration), 1200, 6000) * pulse_shape(frac, 0.08) ** 3
    shuttle = core.bandpass(core.pink(rng, duration), 400, 1800) * pulse_shape((frac + 0.5) % 1.0, 0.1) ** 3 * 0.6
    motor = whirr(rng, duration, lock(rate * 9, duration), 5, 3, (300, 4000), 0.3) * 0.15
    x = (needle + shuttle) * (0.6 + intensity) + motor
    return core.reverb(x, 0.4, 0.1, rng, tone=4000)


@sound(PACK, "Kitchen blender running", ("blender", "household", "kitchen"), loopable=True,
       use_when=("a smoothie being made", "a busy morning kitchen"))
def blender(rng, duration=8.0, intensity=0.7):
    speed = 1 + 0.06 * (core.drift(rng, duration, 2.5) - 0.5)
    motor = whirr(rng, duration, 360 * speed, 6, 3, (500, 9000), 0.6)
    whine = core.lowpass(core.saw(360 * speed, duration), 4000) * 0.15
    slosh = core.bandpass(core.pink(rng, duration), 200, 2000) * (0.4 + 0.6 * core.drift(rng, duration, 8.0) ** 2)
    return core.reverb(motor * 0.5 + whine + slosh * intensity * 0.7, 0.4, 0.1, rng, tone=4000)


# ---------------------------------------------------------------- tools (one-shots)
@sound(PACK, "A power drill whirring", ("tool", "drill", "workshop"),
       use_when=("someone assembling or repairing", "a home improvement or workshop scene"))
def power_drill(rng, duration=2.6, intensity=0.8, load=0.0, clutch=0.0):
    """The trigger: a quick spin-up, a steady run and a spin-down. `load` bogs the motor, `clutch` ends in ratchet slips."""
    t = core.timeline(duration)
    run_end = duration * (0.72 if not clutch else 0.62)
    speed = np.interp(t, [0, 0.12, run_end, run_end + 0.35, duration], [0.8, 1.0, 1.0, 0.75, 0.7])
    if load:
        speed = speed * (1 - load * np.clip((t - duration * 0.25) / (duration * 0.35), 0, 1))
    if clutch:
        # the screw is home: the clutch lets go and grabs again, and the motor surges between the grabs
        slipping = (t > run_end) & (t < duration - 0.3)
        _, grab = cycles(rng, duration, 18.0, 0.1)
        speed = core.lowpass(np.where(slipping, 0.85 + 0.12 * grab, speed), 200)
        level = core.curve([(0, 0), (0.01, 1), (1 - 0.3 / duration, 1), (1 - 0.25 / duration, 0), (1, 0)], duration)
    else:
        level = core.curve([(0, 0), (0.01, 1), (run_end / duration, 1), ((run_end + 0.3) / duration, 0), (1, 0)], duration)
    x = whirr(rng, duration, 330 * speed, 9, 4, (800, 9000), 0.3)
    x = core.resonate(x, ((660, 4, 1.0), (2400, 3, 0.6))) * 0.3 + x
    x = x * level
    if load:
        # the bit bites: the board around the screw rumbles
        bite = np.clip((t - duration * 0.2) / 0.2, 0, 1) * np.clip((run_end - t) / 0.03, 0, 1)
        board = core.resonate(core.bandpass(core.pink(rng, duration), 200, 3000), ((260, 6, 1.0), (640, 8, 0.6), (1400, 8, 0.4)))
        x += board * 0.3 * load * bite
    if clutch:
        slips = core.blank(duration)
        at = run_end + 0.02
        while at < duration - 0.3:
            hz = 900 * rng.uniform(0.95, 1.05)
            click = core.modal([(hz, 0.012, 1), (hz * 2.3, 0.008, 0.6), (hz * 3.9, 0.005, 0.3)], 0.04)
            core.place(slips, click + grain(rng, 0.04, 500, 4000, 0.004) * 0.5, at, rng.uniform(0.6, 1.0))
            at += rng.uniform(0.93, 1.07) / 18.0
        x = x + slips * clutch * 1.2
    return core.reverb(x * intensity, 0.4, 0.1, rng, tone=4000, tail=True)


variant(PACK, "screw_driving", power_drill, "An electric screwdriver driving a screw",
        ("tool", "drill", "screw", "workshop"), use_when=("furniture assembly", "a DIY repair close-up"),
        duration=2.4, load=0.35, clutch=1.0)


@sound(PACK, "Angle grinder cutting metal with a high screech", ("tool", "grinder", "metal", "workshop"),
       use_when=("a metal workshop or welding bay", "a heist cutting through a lock"))
def angle_grinder(rng, duration=4.0, intensity=0.8):
    t = core.timeline(duration)
    speed = np.interp(t, [0, 0.2, 0.8, 1.0, 3.0, 3.2, duration], [0.85, 1.0, 1.0, 0.92, 0.92, 1.0, 0.85])
    motor = whirr(rng, duration, 170 * speed, 20, 3, (800, 10000), 0.5)
    cut = np.clip((t - 0.8) / 0.1, 0, 1) * np.clip((3.0 - t) / 0.1, 0, 1)
    screech = core.bandpass(core.white(rng, duration), 2500, 10000) * (0.6 + 0.4 * core.drift(rng, duration, 8)) * cut
    shriek = core.resonate(screech, ((4200, 30, 1.0), (6100, 30, 0.5)))
    level = core.curve([(0, 0), (0.01, 1), (0.85, 1), (1, 0)], duration)
    x = (motor * 0.5 + (screech + shriek) * 0.5 * intensity) * level
    return core.reverb(x, 0.6, 0.12, rng, tone=5000, tail=True)


@sound(PACK, "A circular saw cutting wood", ("tool", "saw", "wood", "workshop"),
       use_when=("a carpentry or construction scene", "a renovation montage"))
def circular_saw(rng, duration=4.0, intensity=0.8):
    """Spin-up, a cut that drags the blade down as the feed pushes, then free spin and run-down.

    The blade sings at its tooth rate (24 teeth); in the cut the teeth shred noise that rings the board's low
    modes and the blade's own high ones, and throw chips.
    """
    t = core.timeline(duration)
    cut = np.clip((t - 0.95) / 0.12, 0, 1) * np.clip((2.8 - t) / 0.1, 0, 1)
    feed = core.drift(rng, duration, 5)
    speed = np.interp(t, [0, 0.35, 2.9, 3.6, duration], [0.75, 1.0, 1.0, 0.8, 0.75])
    speed = speed * (1 - 0.16 * core.lowpass(cut, 8) * (0.8 + 0.4 * feed))
    motor = whirr(rng, duration, 230 * speed, 12, 3, (500, 9000), 0.5)
    teeth = core.phase(80 * 24 * speed, duration)
    blade = sum(np.sin(2 * np.pi * teeth * h + h) / h ** 1.2 for h in (1, 2, 3, 4)) * (0.15 + 0.5 * cut) * 0.15
    grind = core.bandpass(core.white(rng, duration), 600, 9000) * cut * (0.6 + 0.4 * feed)
    board = core.resonate(grind, ((180, 6, 1.0), (430, 8, 0.7), (920, 8, 0.5))) * 0.8
    ring = core.resonate(grind, ((2700, 40, 1.0), (4100, 40, 0.6), (5600, 40, 0.4))) * 0.3
    chips = events(rng, duration, 300.0, lambda g: grain(g, 0.005, 1500, 8000, 0.001), lambda g: g.uniform(0, 1) ** 2) * cut
    level = core.curve([(0, 0), (0.01, 1), (0.8, 1), (1, 0)], duration)
    x = (motor * 0.5 + blade + (grind * 0.4 + board + ring + chips * 1.2) * intensity) * level
    return core.reverb(x, 0.6, 0.12, rng, tone=5000, tail=True)


@sound(PACK, "Hand saw cutting wood back and forth", ("tool", "saw", "wood", "workshop"),
       use_when=("a carpenter at work", "a slow, handmade craft scene"))
def hand_saw(rng, duration=4.0, intensity=0.7):
    k, frac = cycles(rng, duration, 2.4, 0.05)
    stroke = np.sin(np.pi * frac) ** 1.5
    push = (k % 2 == 0)
    _, ff = cycles(rng, duration, 90 * (0.6 + 0.4 * stroke), 0.3)
    teeth = core.bandpass(core.white(rng, duration), 1200, 6000) * stroke * np.where(push, 1.0, 0.55) * (0.3 + pulse_shape(ff, 0.3))
    body = core.bandpass(core.pink(rng, duration), 300, 1200) * stroke * 0.3
    level = core.curve([(0, 0), (0.02, 1), (0.92, 1), (1, 0)], duration)
    return core.reverb((teeth + body) * level * intensity, 0.4, 0.1, rng, tone=5000, tail=True)


@sound(PACK, "A hammer hitting a nail into wood", ("tool", "hammer", "workshop", "impact"),
       use_when=("building or fixing something", "a carpentry close-up"))
def hammer_nail(rng, duration=2.4, intensity=0.8):
    track = core.blank(duration)
    tt = core.timeline(0.5)
    for i, at in enumerate((0.05, 0.62, 1.15, 1.62)):
        hz = 3000 + 300 * i + rng.uniform(-60, 60)
        ping = core.modal([(hz, 0.012 * (1 + i * 0.5), 1.0), (hz * 2.3, 0.007, 0.5)], 0.5)
        thud = core.lowpass(core.sine(150 * (1 + 0.5 * np.exp(-tt / 0.01)), 0.5), 800) * core.decay(0.5, 0.04, 0.001)
        wood = core.modal([(420 + 40 * i, 0.03, 1.0), (980, 0.02, 0.6), (1700, 0.012, 0.4)], 0.5)
        crack = grain(rng, 0.5, 600, 6000, 0.006)
        core.place(track, ping * 0.4 + thud * 0.7 + wood * 0.5 + crack * 1.2, at, rng.uniform(0.85, 1.0))
    return core.reverb(track * intensity, 0.5, 0.12, rng, tone=4000, tail=True)


@sound(PACK, "A chainsaw revving", ("tool", "chainsaw", "engine"),
       use_when=("a lumberjack or tree felling", "a horror scene"))
def chainsaw(rng, duration=4.0, intensity=0.8):
    t = core.timeline(duration)
    rate = np.interp(t, [0, 0.5, 0.8, 1.5, 1.8, 2.6, 3.0, duration], [45, 45, 140, 140, 60, 150, 70, 50])
    x = engine(rng, duration, rate, rough=0.25, width=0.25, body=((420, 3, 1.0), (1100, 4, 0.6), (2600, 3, 0.3)),
               tone=3500, grit=1.2, grit_band=(1000, 6000), wobble=0.0, drive=2.6)
    chain = core.bandpass(core.white(rng, duration), 3000, 9000) * np.clip((rate - 60) / 80, 0, 1) * 0.2
    x = (x * 0.6 + chain) * core.curve([(0, 0), (0.02, 1), (0.88, 1), (1, 0)], duration) * intensity
    return core.reverb(x, 0.6, 0.1, rng, tone=4000, tail=True)


@sound(PACK, "A printer printing a page", ("printer", "office", "machine"),
       use_when=("an office scene", "a document or ticket being printed"))
def printer(rng, duration=4.0, intensity=0.6):
    _, frac = cycles(rng, duration, 1.6)
    moving = np.clip(np.sin(np.pi * frac) * 3, 0, 1)
    head = whirr(rng, duration, 140 + 60 * np.sin(np.pi * frac), 4, 6, (500, 6000), 0.6) * moving
    feed = whirr(rng, duration, 90.0, 3, 4, (300, 3000), 0.3) * np.clip(np.cos(np.pi * frac) ** 2 * 3 - 2, 0, 1)
    level = core.curve([(0, 0), (0.03, 1), (0.85, 1), (0.95, 0), (1, 0)], duration)
    x = (head * 0.6 + feed * 0.5) * level * (0.5 + intensity)
    return core.reverb(x, 0.4, 0.1, rng, tone=4000, tail=True)


@sound(PACK, "Heavy industrial press stamping metal once", ("factory", "press", "impact", "metal"),
       use_when=("a part is stamped on a production line", "a heavy mechanical punctuation hit"))
def press_stamp(rng, duration=2.5, intensity=0.85):
    u = np.linspace(0, 1, core.samples(duration))
    hiss = core.bandpass(core.white(rng, duration), 1500, 6000) * np.exp(-((u - 0.12) / 0.07) ** 2) * 0.4
    track = hiss.copy()
    core.place(track, _press_hit(rng) * intensity, 0.4)
    core.place(track, core.bandpass(core.white(rng, 0.8), 2000, 7000) * core.decay(0.8, 0.2, 0.05), 0.95, 0.35)
    return core.reverb(track, 1.4, 0.3, rng, tone=3000, tail=True)
