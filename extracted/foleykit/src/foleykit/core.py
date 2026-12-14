"""Synthesis primitives.

Every sound in foleykit is computed from noise and oscillators. Nothing here
loads a sample. Mono signals are 1-D arrays, stereo signals have shape (n, 2).
"""
from __future__ import annotations

from typing import Callable, Iterable, Sequence

import numpy as np
from scipy import signal as sg

SR = 44100
Array = np.ndarray


# ---------------------------------------------------------------- time
def samples(seconds: float) -> int:
    return max(int(round(seconds * SR)), 1)


def timeline(seconds: float) -> Array:
    return np.arange(samples(seconds)) / SR


def semitones(amount: float) -> float:
    return 2.0 ** (amount / 12.0)


# ---------------------------------------------------------------- noise
def white(rng: np.random.Generator, seconds: float) -> Array:
    return rng.normal(size=samples(seconds)) * 0.3


def colored(rng: np.random.Generator, seconds: float, exponent: float) -> Array:
    """Noise whose power falls as 1/f^exponent: 1 is pink, 2 is brown."""
    n = samples(seconds)
    spectrum = np.fft.rfft(rng.normal(size=n))
    freqs = np.fft.rfftfreq(n, 1 / SR)
    spectrum *= 1 / np.maximum(freqs, 20.0) ** (exponent / 2)
    out = np.fft.irfft(spectrum, n)
    return out / (np.abs(out).max() + 1e-12)


def pink(rng: np.random.Generator, seconds: float) -> Array:
    return colored(rng, seconds, 1.0)


def brown(rng: np.random.Generator, seconds: float) -> Array:
    return colored(rng, seconds, 2.0)


def drift(rng: np.random.Generator, seconds: float, rate: float) -> Array:
    """A smooth random curve between 0 and 1, moving `rate` times per second."""
    n = samples(seconds)
    points = max(int(seconds * rate) + 4, 4)
    values = rng.uniform(size=points)
    x = np.linspace(0, points - 1, n)
    index = np.minimum(x.astype(int), points - 2)
    fraction = x - index
    fraction = fraction * fraction * (3 - 2 * fraction)
    return values[index] * (1 - fraction) + values[index + 1] * fraction


# ---------------------------------------------------------------- filters
def _hz(value: float) -> float:
    return float(np.clip(value, 5.0, SR / 2 - 50.0)) / (SR / 2)


def lowpass(x: Array, hz: float, order: int = 2) -> Array:
    return sg.sosfilt(sg.butter(order, _hz(hz), "low", output="sos"), x, axis=0)


def highpass(x: Array, hz: float, order: int = 2) -> Array:
    return sg.sosfilt(sg.butter(order, _hz(hz), "high", output="sos"), x, axis=0)


def bandpass(x: Array, low: float, high: float, order: int = 2) -> Array:
    return sg.sosfilt(sg.butter(order, [_hz(low), _hz(high)], "band", output="sos"), x, axis=0)


def sweep_band(x: Array, center, octaves=1.0) -> Array:
    """Band-pass whose centre moves over time.

    `center` is in Hz and `octaves` is the width. Either may be a constant or
    an array as long as `x`. The filter works on the short-time spectrum, which
    stays stable however fast the band moves.
    """
    n = len(x)
    size = 1024
    x = fit(x, max(n, size))  # very short sounds are padded to one analysis frame
    f, times, spectrum = sg.stft(x, SR, nperseg=size, noverlap=size * 3 // 4)
    position = np.arange(n) / SR
    c = np.interp(times, position, np.broadcast_to(center, (n,)))
    w = np.interp(times, position, np.broadcast_to(octaves, (n,)))
    distance = np.log2((f[:, None] + 1.0) / c[None, :])
    spectrum = spectrum * np.exp(-0.5 * (distance / w[None, :]) ** 2)
    _, out = sg.istft(spectrum, SR, nperseg=size, noverlap=size * 3 // 4)
    return fit(out, n)


def fit(x: Array, n: int) -> Array:
    if len(x) >= n:
        return x[:n]
    pad = [(0, n - len(x))] + [(0, 0)] * (x.ndim - 1)
    return np.pad(x, pad)


# ---------------------------------------------------------------- envelopes
def curve(points: Sequence[tuple[float, float]], seconds: float) -> Array:
    """Straight segments through (fraction of duration, value) pairs."""
    xs, ys = zip(*points)
    return np.interp(np.linspace(0, 1, samples(seconds)), xs, ys)


def decay(seconds: float, tau: float, attack: float = 0.001) -> Array:
    t = timeline(seconds)
    return np.exp(-t / tau) * np.minimum(t / max(attack, 1e-5), 1.0)


def bump(seconds: float, center: float = 0.5, width: float = 0.2) -> Array:
    u = np.linspace(0, 1, samples(seconds))
    return np.exp(-0.5 * ((u - center) / width) ** 2)


def edges(x: Array, attack: float = 0.005, release: float = 0.01) -> Array:
    """Fade both ends so nothing starts or stops with a click."""
    n = len(x)
    a = min(samples(attack), n // 2)
    r = min(samples(release), n // 2)
    gain = np.ones(n)
    if a:
        gain[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if r:
        gain[-r:] = np.cos(np.linspace(0, np.pi / 2, r)) ** 2
    return x * (gain if x.ndim == 1 else gain[:, None])


# ---------------------------------------------------------------- oscillators
def phase(freq, seconds: float) -> Array:
    n = samples(seconds)
    return np.cumsum(np.broadcast_to(freq, (n,))) / SR


def sine(freq, seconds: float, offset: float = 0.0) -> Array:
    return np.sin(2 * np.pi * phase(freq, seconds) + offset)


def _blep(t: Array, dt: Array) -> Array:
    out = np.zeros_like(t)
    low = t < dt
    high = t > 1 - dt
    a = t[low] / dt[low]
    out[low] = a + a - a * a - 1
    b = (t[high] - 1) / dt[high]
    out[high] = b * b + b + b + 1
    return out


def saw(freq, seconds: float) -> Array:
    """Band-limited sawtooth, so high notes do not fold back as harshness."""
    n = samples(seconds)
    dt = np.broadcast_to(freq, (n,)) / SR
    t = phase(freq, seconds) % 1.0
    return 2 * t - 1 - _blep(t, dt)


def square(freq, seconds: float) -> Array:
    n = samples(seconds)
    dt = np.broadcast_to(freq, (n,)) / SR
    t = phase(freq, seconds) % 1.0
    return np.where(t < 0.5, 1.0, -1.0) + _blep(t, dt) - _blep((t + 0.5) % 1.0, dt)


def modal(modes: Iterable[tuple[float, float, float]], seconds: float, attack: float = 0.0004) -> Array:
    """Struck object: decaying sine partials given as (hz, tau, amplitude)."""
    t = timeline(seconds)
    out = np.zeros_like(t)
    for hz, tau, amp in modes:
        if hz < SR / 2:
            out += amp * np.sin(2 * np.pi * hz * t) * np.exp(-t / tau)
    return edges(out * np.minimum(t / attack, 1.0), 0.0, 0.015)


def resonate(x: Array, modes: Iterable[tuple[float, float, float]]) -> Array:
    """Excite a body: the signal rings through peaks given as (hz, q, amplitude)."""
    out = np.zeros_like(x)
    for hz, q, amp in modes:
        b, a = sg.iirpeak(_hz(hz), q)
        out += sg.lfilter(b, a, x, axis=0) * amp
    return out


def saturate(x: Array, drive: float = 2.0) -> Array:
    return np.tanh(x * drive) / np.tanh(drive)


# ---------------------------------------------------------------- arranging
def blank(seconds: float, stereo: bool = False) -> Array:
    n = samples(seconds)
    return np.zeros((n, 2)) if stereo else np.zeros(n)


def place(track: Array, sound: Array, at: float, gain: float = 1.0) -> Array:
    """Mix `sound` into `track` at `at` seconds, cutting whatever overruns."""
    start = int(at * SR)
    if start >= len(track) or start < 0:
        return track
    length = min(len(sound), len(track) - start)
    if track.ndim == 2 and sound.ndim == 1:
        track[start:start + length] += sound[:length, None] * gain
    else:
        track[start:start + length] += sound[:length] * gain
    return track


def scatter(
    rng: np.random.Generator,
    seconds: float,
    rate: float,
    make: Callable[[np.random.Generator], Array],
    gain: Callable[[np.random.Generator], float] | None = None,
) -> Array:
    """Poisson-timed events: `rate` per second, each one drawn by `make`."""
    track = blank(seconds)
    t = float(rng.exponential(1 / rate))
    while t < seconds:
        place(track, make(rng), t, gain(rng) if gain else 1.0)
        t += float(rng.exponential(1 / rate))
    return track


# ---------------------------------------------------------------- space
def pan(x: Array, position=0.0) -> Array:
    """Equal-power pan. `position` runs from -1 (left) to 1 (right)."""
    angle = (np.asarray(position) + 1) * np.pi / 4
    return np.stack([x * np.cos(angle), x * np.sin(angle)], axis=1)


def stereo(x: Array) -> Array:
    return x if x.ndim == 2 else np.stack([x, x], axis=1) * np.sqrt(0.5)


def spread(rng: np.random.Generator, make: Callable[[np.random.Generator], Array]) -> Array:
    """Two independent draws of the same recipe, one for each ear."""
    return np.stack([make(rng), make(rng)], axis=1) * np.sqrt(0.5)


def reverb(
    x: Array,
    seconds: float,
    wet: float,
    rng: np.random.Generator,
    tone: float = 4500.0,
    tail: bool = False,
) -> Array:
    """Convolve with a decaying noise burst, separately for each ear."""
    source = stereo(x)
    n = samples(seconds)
    envelope = np.exp(-np.arange(n) / (seconds * SR / 6.9))
    out = np.zeros((len(source) + (n if tail else 0), 2))
    for channel in range(2):
        impulse = lowpass(rng.normal(size=n) * envelope, tone)
        impulse /= np.sqrt((impulse ** 2).sum()) + 1e-12
        wet_signal = sg.fftconvolve(source[:, channel], impulse)[: len(out)]
        out[:, channel] = fit(source[:, channel], len(out)) + wet * fit(wet_signal, len(out))
    return out


# ---------------------------------------------------------------- finishing
def loop(x: Array, overlap: float) -> Array:
    """Fold the end over the start with an equal-power crossfade.

    The result is `overlap` seconds shorter and repeats without a seam.
    """
    n = samples(overlap)
    head, body, tail = x[:n], x[n:-n], x[-n:]
    shape = (-1,) if x.ndim == 1 else (-1, 1)
    # Unrelated textures (rain) need an equal-power fade, periodic ones (an engine) an equal-gain fade,
    # or the join swells or dips. Measure how alike the two ends are and keep the power constant.
    alike = float(np.clip((tail * head).sum() / (np.sqrt((tail ** 2).sum() * (head ** 2).sum()) + 1e-12), 0.0, 1.0))
    rise = np.linspace(0, 1, n)
    fall = 1 - rise
    level = np.sqrt(rise ** 2 + fall ** 2 + 2 * rise * fall * alike)
    return np.concatenate([tail * (fall / level).reshape(shape) + head * (rise / level).reshape(shape), body])


def _biquad(kind: str, hz: float, gain_db: float, q: float):
    """Audio EQ cookbook filters, as used by ITU-R BS.1770 K-weighting."""
    a = 10 ** (gain_db / 40)
    w = 2 * np.pi * hz / SR
    alpha = np.sin(w) / (2 * q)
    cos = np.cos(w)
    if kind == "shelf":
        root = 2 * np.sqrt(a) * alpha
        b = [a * ((a + 1) + (a - 1) * cos + root), -2 * a * ((a - 1) + (a + 1) * cos), a * ((a + 1) + (a - 1) * cos - root)]
        den = [(a + 1) - (a - 1) * cos + root, 2 * ((a - 1) - (a + 1) * cos), (a + 1) - (a - 1) * cos - root]
    else:
        b = [(1 + cos) / 2, -(1 + cos), (1 + cos) / 2]
        den = [1 + alpha, -2 * cos, 1 - alpha]
    return np.array(b) / den[0], np.array(den) / den[0]


def loudness(x: Array) -> float:
    """Momentary loudness maximum in LUFS (BS.1770, 400 ms windows).

    Integrated loudness cannot be measured on a 60 ms click, so every sound,
    long or short, is compared by its loudest 400 ms.
    """
    out = stereo(x)
    window = samples(0.4)
    if len(out) < window:
        out = fit(out, window)
    for kind, hz, gain, q in (("shelf", 1681.97, 4.0, 0.7072), ("pass", 38.135, 0.0, 0.5003)):
        b, a = _biquad(kind, hz, gain, q)
        out = sg.lfilter(b, a, out, axis=0)
    power = np.cumsum(np.concatenate([np.zeros((1, 2)), out ** 2]), axis=0)
    hop = samples(0.1)
    starts = np.arange(0, len(out) - window + 1, hop)
    blocks = (power[starts + window] - power[starts]).sum(axis=1) / window
    return float(-0.691 + 10 * np.log10(blocks.max() + 1e-20))


def true_peak(x: Array) -> float:
    """Peak of the signal between samples, found by 4x oversampling."""
    return float(np.abs(sg.resample_poly(x, 4, 1, axis=0)).max())


def finish(x: Array, peak_db: float = -1.0, seamless: bool = False, lufs: float | None = None) -> Array:
    """Stereo, DC free, click free, and set to a common loudness.

    With `lufs`, the sound is brought to that momentary loudness unless its
    true peak would pass `peak_db`; the peak limit wins. Without it, the true
    peak is set to `peak_db`.
    """
    out = stereo(x)
    if seamless:
        # filter a repeat of the loop, so the filter has settled at the join
        out = highpass(np.concatenate([out, out]), 22.0)[len(out):]
    else:
        out = edges(highpass(out, 22.0), 0.0008, 0.012)
    peak = true_peak(out)
    if peak > 1e-9:
        ceiling = 10 ** (peak_db / 20) / peak
        gain = ceiling if lufs is None else min(ceiling, 10 ** ((lufs - loudness(out)) / 20))
        out = out * gain
    return out.astype(np.float32)
