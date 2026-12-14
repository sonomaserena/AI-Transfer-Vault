"""Shared parts for the mecha modules: engine pulses, smooth grains, loop-safe rates. Registers no sound."""
from __future__ import annotations

import numpy as np

from .. import core
from ..core import SR
from ..registry import LOOP_OVERLAP

PACK = "mecha"


def lock(hz: float, duration: float, quarter: bool = False) -> float:
    """Round a steady rate so it fits a whole number of times into the loop.

    render(loop=True) asks a recipe for `duration + LOOP_OVERLAP` seconds and folds
    the end over the start. A rhythm locked to the folded length meets itself in
    step there. A pure tone is better offset by a quarter cycle (`quarter`): the
    equal-power crossfade of a tone and its own quadrature keeps a constant level,
    where a tone meeting itself in phase would swell by 3 dB.
    """
    period = duration - LOOP_OVERLAP if duration > 2 * LOOP_OVERLAP else duration
    if quarter:
        return (max(round(hz * period - 0.25), 0) + 0.25) / period
    return max(round(hz * period), 1) / period


def grain(rng, seconds: float, low: float, high: float, tau: float | None = None) -> np.ndarray:
    """A short band of noise with a soft (not single-sample) onset."""
    tau = tau or seconds * 0.3
    return core.bandpass(core.white(rng, seconds), low, high) * core.decay(seconds, tau, min(0.0015, seconds * 0.2))


def cycles(rng, duration: float, rate, wobble: float = 0.0, wobble_rate: float = 2.0):
    """Cycle index and position in the cycle (0..1) for a pulse train at `rate`.

    `wobble` lets the timing breathe by up to that many cycles, without the
    rate creeping away from where it was locked.
    """
    p = core.phase(rate, duration)
    if wobble:
        p = p + wobble * (core.drift(rng, duration, wobble_rate) - 0.5)
        p = p - p[0]
    k = np.floor(p).astype(int)
    return k, p - k


def pulse_shape(frac: np.ndarray, width: float) -> np.ndarray:
    """Alpha-shaped pulse per cycle: starts at zero, peaks at `width`, and is pulled to zero before the next cycle."""
    u = frac / width
    return u * np.exp(1 - u) * (1 - frac ** 6)


def engine(rng, duration, rate, rough=0.25, width=0.18, body=((180, 4, 1.0), (420, 5, 0.6)), tone=900.0,
           grit=0.4, grit_band=(500, 3000), wobble=0.12, drive=1.8):
    """Combustion engine: one soft pulse per firing, uneven from cycle to cycle, rung through an exhaust body."""
    k, frac = cycles(rng, duration, rate, wobble)
    amps = 1 - rough * rng.uniform(size=int(k.max()) + 2)
    shape = pulse_shape(frac, width) * amps[k]
    thump = core.lowpass(shape - shape.mean(), tone)
    noise = core.bandpass(core.white(rng, duration), *grit_band) * shape ** 2
    x = core.resonate(thump, body) + thump * 0.5 + noise * grit * 6
    x = x / (np.abs(x).max() + 1e-9)
    return core.saturate(x, drive)


def doppler(source: np.ndarray, duration: float, speed: float, distance: float, at: float, shift: bool = True,
            dull: float = 900.0):
    """Move `source` past a listener on a straight line, closest at `at` seconds.

    Returns stereo: delay (pitch shift), 1/r level, air absorption (towards a low-pass at `dull` Hz far away)
    and a pan from left to right. `source` must be at least as long as `duration`.
    """
    n = core.samples(duration)
    t = np.arange(n) / SR
    along = speed * (t - at)
    r = np.sqrt(distance ** 2 + along ** 2)
    delay = (r / 343.0) if shift else 0.0
    read = np.clip((t - delay + distance / 343.0) * SR, 0, len(source) - 1)
    moved = np.interp(read, np.arange(len(source)), source)
    near = distance / r
    far = core.lowpass(moved, dull)
    voice = (moved * near + far * (1 - near)) * near
    side = np.clip(along / (distance * 3), -1, 1)
    return core.pan(voice, side)


def hum(f0: float, duration: float, partials=((1, 1.0), (2, 0.5), (3, 0.25), (4, 0.12))) -> np.ndarray:
    """A steady harmonic hum; every partial is quarter-locked (see lock) so the hum loops without a swell."""
    return sum(core.sine(lock(f0 * h, duration, quarter=True), duration, 0.7 * h) * a for h, a in partials)


def events(rng, duration: float, rate: float, make, gain=None, regular: float = 0.0) -> np.ndarray:
    """Like core.scatter, but `regular` (0..1) pulls the gaps towards an even beat."""
    track = core.blank(duration)
    at = float(rng.uniform(0, 1 / rate))
    while at < duration:
        core.place(track, make(rng), at, gain(rng) if gain else 1.0)
        gap = (1 - regular) * float(rng.exponential(1 / rate)) + regular / rate * float(rng.uniform(0.9, 1.1))
        at += gap
    return track


def whirr(rng, duration: float, hz, teeth: float = 8.0, sharp: float = 4.0, band=(400.0, 7000.0), tonal: float = 0.3):
    """Electric motor: noise chopped by the commutator at `hz`, plus a gear whine `teeth` times faster.

    Chopped noise reads as a motor, where a bare saw wave reads as a synthesizer.
    """
    p = core.phase(hz, duration)
    chop = (0.5 + 0.5 * np.cos(2 * np.pi * p)) ** sharp
    noise = core.bandpass(core.white(rng, duration), *band) * (0.25 + chop)
    gear = np.sin(2 * np.pi * p * teeth) * (0.6 + 0.4 * chop)
    return noise + gear * tonal * 0.3


def tick(rng, hz: float, ring: float = 0.004, seconds: float = 0.06) -> np.ndarray:
    """A hard mechanical click: a noise snap around `hz` with a very short metallic ring."""
    t = core.timeline(seconds)
    snap = core.bandpass(core.white(rng, seconds), hz * 0.5, hz * 2) * np.exp(-t / 0.002) * np.minimum(t / 0.0003, 1)
    return snap + core.modal([(hz, ring, 0.5), (hz * 1.53, ring * 0.7, 0.3)], seconds)


def buzz(f0: float, duration: float, top: float, slope: float = 1.0) -> np.ndarray:
    """A sawtooth-like tone built partial by partial up to `top` Hz, each partial quarter-locked (see lock).

    A plain saw locked to the loop meets itself in phase at the fold and swells by 3 dB there.
    """
    return sum(core.sine(lock(f0 * h, duration, quarter=True), duration) / h ** slope
               for h in range(1, max(int(top / f0), 1) + 1)) * 0.6
