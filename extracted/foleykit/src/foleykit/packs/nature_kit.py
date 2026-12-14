"""Building blocks shared by the nature_* modules. This module registers no sounds.

Dense textures (rain, gravel, sand, rustling leaves) are made of thousands of
tiny events. Placing them one by one is slow, so `pepper` scatters Poisson
clicks and lets each click ring one of a handful of short kernels.
"""
from __future__ import annotations

import numpy as np
from scipy import signal as sg

from .. import core


def log_uniform(rng, low, high, size=None):
    return np.exp(rng.uniform(np.log(low), np.log(high), size))


def impulses(rng, seconds, rate, low=0.2, high=1.0, density=None):
    """Poisson clicks, at most `rate` per second, gains spread log-uniformly between low and high.

    `density` (0..1, as long as the track) thins the clicks over time.
    """
    n = core.samples(seconds)
    count = int(rng.poisson(rate * seconds))
    at = rng.integers(0, n, count)
    gain = log_uniform(rng, low, high, count)
    if density is not None:
        keep = rng.uniform(size=count) < np.broadcast_to(density, (n,))[at]
        at, gain = at[keep], gain[keep]
    out = np.zeros(n)
    np.add.at(out, at, gain)
    return out


def pepper(rng, seconds, rate, kernels, low=0.2, high=1.0, density=None):
    """Many short events: Poisson clicks shared among `kernels`, each click ringing one of them."""
    n = core.samples(seconds)
    out = np.zeros(n)
    for kernel in kernels:
        out += sg.oaconvolve(impulses(rng, seconds, rate / len(kernels), low, high, density), kernel)[:n]
    return out


def _norm(x):
    return x / (np.abs(x).max() + 1e-12)


def ticks(rng, count, low, high, shortest=0.001, longest=0.004, width=1.5):
    """Short noise clicks, each band-passed `width` octaves around a centre between low and high Hz.

    The envelope comes after the filter, so a click does not ring on as a tone.
    """
    out = []
    for _ in range(count):
        seconds = float(rng.uniform(shortest, longest))
        hz = float(log_uniform(rng, low, high))
        noise = core.bandpass(core.white(rng, seconds + 0.02), hz / 2 ** (width / 2), hz * 2 ** (width / 2))[-core.samples(seconds):]
        envelope = core.decay(seconds, seconds * 0.3, min(0.0006, seconds * 0.3))
        out.append(_norm(core.edges(noise * envelope, 0.0, seconds * 0.4)))
    return out


def bubbles(rng, count, low, high, shortest=0.012, longest=0.04, rise=0.6):
    """Water bubbles: a sine whose pitch rises as it dies away (kept under 45 ms, as real ones are)."""
    out = []
    for _ in range(count):
        seconds = float(rng.uniform(shortest, min(longest, 0.045)))
        t = core.timeline(seconds)
        hz = float(log_uniform(rng, low, high)) * (1 + rise * t / seconds)
        out.append(core.edges(core.sine(hz, seconds) * core.decay(seconds, seconds * 0.3, 0.001), 0.0005, seconds * 0.3))
    return out


def pings(rng, count, low, high, tau=0.03, ratios=(1.0, 2.76, 5.4)):
    """Struck thin metal or glass: inharmonic partials."""
    out = []
    for _ in range(count):
        hz = float(log_uniform(rng, low, high))
        modes = [(hz * r * rng.uniform(0.98, 1.02), tau / (1 + 0.5 * i), 1 / (1 + i)) for i, r in enumerate(ratios)]
        out.append(_norm(core.modal(modes, tau * 7)))
    return out


def thuds(rng, count, low, high, tau=0.02):
    """Soft low knocks: a damped low mode under a little noise."""
    out = []
    for _ in range(count):
        hz = float(log_uniform(rng, low, high))
        body = core.modal([(hz, tau, 1.0), (hz * 1.7, tau * 0.5, 0.4)], tau * 7, attack=0.0015)
        click = core.lowpass(core.white(rng, tau * 7) * core.decay(tau * 7, 0.002, 0.001), hz * 4)
        out.append(_norm(body + click * 0.5))
    return out


def bursts(rng, count, low, high, shortest=0.02, longest=0.08, attack=0.003):
    """Longer noise splashes or slaps, band-passed between low and high Hz."""
    out = []
    for _ in range(count):
        seconds = float(rng.uniform(shortest, longest))
        hz = float(log_uniform(rng, low, high))
        burst = core.white(rng, seconds * 4) * core.decay(seconds * 4, seconds, attack)
        out.append(_norm(core.edges(core.bandpass(burst, hz / 2, hz * 2), 0.0, seconds)))
    return out


def layer(a, b, gain=1.0):
    """a + gain * b, padding the shorter one."""
    n = max(len(a), len(b))
    return core.fit(a, n) + gain * core.fit(b, n)


def hump(seconds, center=0.5, width=0.2):
    """core.bump faded to zero at both ends, so a short event never starts or stops on a step."""
    return core.edges(core.bump(seconds, center, width), seconds * 0.15, seconds * 0.15)


def buzz(hz, seconds, depth=1.6):
    """A smooth buzzy tone (a sine bent by its own phase): many partials, no hard edges to click."""
    angle = 2 * np.pi * core.phase(hz, seconds)
    return np.sin(angle + depth * np.sin(angle))


def crinkle(rng, seconds, density, low=1000, high=7000):
    """Dry leaves or foliage moving: a dense crinkly grain over a fluttering hiss, following `density` (0..1)."""
    grain = pepper(rng, seconds, 12000, ticks(rng, 10, low, high, 0.002, 0.006, 1.2), 0.02, 0.3, density)
    hiss = bed(rng, seconds, low, high) * density * gusts(rng, seconds, 25.0, 0.2, 2.0)
    return grain * 0.08 + hiss * 0.3


def chatter(rng, seconds, rate):
    """A fast 0..1 flicker, mostly low with brief peaks: textures that come in small wet or gritty clumps, not a steady hiss."""
    return core.drift(rng, seconds, rate) ** 3


def gusts(rng, seconds, rate, floor=0.0, power=1.0):
    """A slow 0..1 strength curve that never drops below `floor`."""
    return floor + (1 - floor) * core.drift(rng, seconds, rate) ** power


def air(rng, seconds, center, octaves=1.1, colour=1.6):
    """Wind-like noise band whose centre (Hz, constant or a curve) can move."""
    return core.sweep_band(core.colored(rng, seconds, colour), center, octaves)


def bed(rng, seconds, low, high, colour=1.0):
    """Steady band of noise between low and high Hz."""
    return core.bandpass(core.colored(rng, seconds, colour), low, high)


def swells(rng, seconds, spacing=(5.5, 9.0), rise=2.0, fall=2.3, strength=(0.6, 1.0)):
    """Wave envelope: each wave builds for `rise` seconds and dies away; also returns the crest times."""
    t = core.timeline(seconds)
    out = np.zeros_like(t)
    crests = []
    at = float(rng.uniform(-spacing[1], 0.0))
    while at < seconds:
        up = np.clip((t - at) / rise, 0, 1) ** 2
        down = np.exp(-np.clip(t - at - rise, 0, None) / fall)
        out = np.maximum(out, up * down * rng.uniform(*strength))
        crests.append(at + rise)
        at += float(rng.uniform(*spacing))
    return out, crests


def receding(x, fall=0.4):
    """0..1 curve that is high where `x` is falling: the backwash after each wave."""
    slope = -np.gradient(core.lowpass(x, 3.0)) * core.SR
    return np.clip(slope / (np.abs(slope).max() + 1e-12), 0, 1) ** fall


def rolls(rng, seconds, count, start, end, width=(0.4, 1.4), strength=(0.4, 1.0)):
    """Rumble envelope: overlapping soft bumps, as thunder rolls."""
    t = core.timeline(seconds)
    out = np.zeros_like(t)
    for at in np.sort(rng.uniform(start, end, count)):
        w = rng.uniform(*width)
        out += rng.uniform(*strength) * np.exp(-0.5 * ((t - at - w) / w) ** 2)
    return out


def shape(points, seconds):
    """Envelope through (seconds, value) pairs; it holds the last value to the end."""
    xs, ys = zip(*points)
    return np.interp(core.timeline(seconds), xs, ys)


def settle(x, seconds, floor=-66.0):
    """Fade the last `seconds` to silence so a one-shot never stops on a cut tail.

    A faint noise floor (`floor` dB below the peak) keeps decays from turning
    into stretches of digital silence once written to 24-bit.
    """
    noise = core.lowpass(np.random.default_rng(len(x)).normal(size=x.shape) * 0.3, 3000)
    x = x + noise * np.abs(x).max() * 10 ** (floor / 20) / (np.abs(noise).max() + 1e-12)
    n = min(core.samples(seconds), len(x))
    gain = np.ones(len(x))
    gain[-n:] = np.cos(np.linspace(0, np.pi / 2, n)) ** 2
    return x * (gain if x.ndim == 1 else gain[:, None])


def walk(rng, seconds, count, step, pace=0.55, start=0.08):
    """`count` footsteps, `pace` seconds apart with a little human unevenness."""
    track = core.blank(seconds)
    at = start
    for _ in range(count):
        core.place(track, step(rng), at, rng.uniform(0.75, 1.0))
        at += pace * rng.uniform(0.9, 1.1)
    return track


def train(rng, seconds, rate, jitter=0.02):
    """Regular pulse train at `rate` Hz with a little timing jitter (insect wings, frog throats)."""
    n = core.samples(seconds)
    period = 1.0 / rate
    times = np.cumsum(period * (1 + jitter * rng.standard_normal(int(seconds * rate) + 2)))
    times = times[times < seconds]
    out = np.zeros(n)
    out[np.minimum((times * core.SR).astype(int), n - 1)] = 1.0
    return out
