"""Game and app interface: short, clean, friendly."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound

PACK = "ui"


def _mallet(hz, seconds=0.5, bright=0.5):
    return core.modal([(hz, 0.17, 1), (hz * 3.93, 0.05, 0.42 * bright), (hz * 9.2, 0.018, 0.2 * bright)], seconds, 0.0008)


def _chime(hz, seconds=0.9, bright=0.6):
    return core.modal([(hz, 0.32, 1), (hz * 2.76, 0.16, 0.5 * bright), (hz * 5.4, 0.07, 0.3 * bright)], seconds, 0.001)


@sound(PACK, "Crisp button click", ("button", "short"),
       use_when=("a primary button pressed", "a key or control confirmed"))
def click(rng, duration=0.06, pitch=0.0):
    t = core.timeline(duration)
    k = core.semitones(pitch)
    snap = core.highpass(core.white(rng, duration), 1600) * np.exp(-t / 0.0016)
    return snap * 1.4 + core.modal([(2300 * k, 0.004, 0.9), (4100 * k, 0.002, 0.5)], duration)


@sound(PACK, "Soft muted knock for a light tap", ("button", "short", "soft"),
       use_when=("a light touch on a card or list item", "a quiet secondary button"))
def tap_soft(rng, duration=0.05, pitch=0.0):
    t = core.timeline(duration)
    k = core.semitones(pitch)
    knock = core.modal([(620 * k, 0.006, 1), (1240 * k, 0.003, 0.3)], duration, 0.002)
    touch = core.lowpass(core.white(rng, duration), 2000) * np.exp(-t / 0.0015)
    return knock + touch * 0.3


def _snap(rng, hz, seconds=0.03):
    """A small plastic switch: a sharp contact, a very short tick and a dull body."""
    t = core.timeline(seconds)
    contact = core.highpass(core.white(rng, seconds), 3000) * np.exp(-t / 0.0006)
    tick = core.bandpass(core.white(rng, seconds), hz * 0.7, hz * 1.4) * np.exp(-t / 0.002)
    body = core.lowpass(core.white(rng, seconds), 900) * np.exp(-t / 0.003)
    return contact * 1.4 + tick * 0.9 + body * 0.5


@sound(PACK, "Toggle switch clicking over; higher when turned on", ("button", "state"),
       use_when=("a setting switched on or off", "a checkbox ticked"))
def toggle(rng, duration=0.2, on=True):
    track = core.blank(duration)
    first, second = (2600, 3800) if on else (3800, 2600)
    core.place(track, _snap(rng, first), 0.0, 0.45)
    core.place(track, _snap(rng, second), 0.05, 1.0)
    return core.reverb(track, 0.15, 0.12, rng, tone=3500)


@sound(PACK, "Bubble-like pop", ("button", "playful"),
       use_when=("a bubble or badge appears", "a playful button press"))
def pop(rng, duration=0.11, pitch=0.0):
    t = core.timeline(duration)
    frequency = core.semitones(pitch) * (240 + 820 * (1 - np.exp(-t / 0.018)))
    return core.sine(frequency, duration) * core.decay(duration, 0.024, 0.002)


@sound(PACK, "Tiny high tick for moving through a menu", ("navigation", "short"),
       use_when=("focus moves between menu items", "scrolling a picker one step"))
def menu_move(rng, duration=0.05, pitch=0.0):
    t = core.timeline(duration)
    k = core.semitones(pitch)
    noise = core.highpass(core.white(rng, duration), 600)
    tick = core.sweep_band(noise, 6500 * k * 2 ** (-t / 0.02), 0.5) * np.exp(-t / 0.004)
    ping = core.sine(9000 * k, duration) * np.exp(-t / 0.002)
    return tick + ping * 0.25


@sound(PACK, "Bright rising confirmation", ("feedback", "positive"),
       use_when=("a task completed", "a payment or form succeeded"))
def success(rng, duration=0.7, pitch=0.0):
    root = 587.3 * core.semitones(pitch)
    track = core.blank(duration)
    for index, step in enumerate((0, 4, 9)):
        core.place(track, _mallet(root * core.semitones(step), 0.5), index * 0.075, 0.8 + index * 0.1)
    core.place(track, _chime(root * 2, 0.5, 0.4), 0.15, 0.3)
    return core.reverb(track, 0.45, 0.14, rng)


@sound(PACK, "Low error buzz: two notes falling", ("feedback", "negative"),
       use_when=("a form fails to submit", "a wrong password", "an action that is not allowed"))
def error(rng, duration=0.42, pitch=0.0):
    root = 207.7 * core.semitones(pitch)
    track = core.blank(duration)
    for index, hz in enumerate((root, root * core.semitones(-3))):
        buzz = sum(core.sine(hz * h, 0.17) / h for h in range(1, 21))  # a sawtooth without its edge
        note = core.lowpass(buzz, 2500) * 0.5 + core.sine(hz / 2, 0.17) * 0.4
        core.place(track, core.edges(note, 0.012, 0.06), index * 0.15)
    return core.reverb(track, 0.25, 0.08, rng, tone=2500)


@sound(PACK, "Two-tone notification chime, like a small doorbell", ("feedback", "alert"),
       use_when=("a new message arrives", "a reminder pops up"))
def notify(rng, duration=1.0, pitch=0.0):
    root = 830.6 * core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _chime(root, 0.8), 0.0, 0.8)
    core.place(track, _chime(root * core.semitones(5), 0.8), 0.13, 1.0)
    return core.reverb(track, 0.6, 0.14, rng)


@sound(PACK, "Coin pickup sound with a metallic shimmer", ("reward", "game"),
       use_when=("collecting a coin or point", "earning credit"))
def coin(rng, duration=0.75, pitch=0.0):
    root = 2093.0 * core.semitones(pitch)
    track = core.blank(duration)
    for at, hz, level in ((0.0, root, 0.7), (0.07, root * core.semitones(4), 1.0)):
        modes = [(hz, 0.13, 1), (hz * 1.51, 0.09, 0.5), (hz * 2.41, 0.05, 0.3), (hz * 3.3, 0.03, 0.2)]
        core.place(track, core.modal(modes, 0.6, 0.0005), at, level)
    return core.reverb(track, 0.4, 0.12, rng, tone=9000)


@sound(PACK, "Video game level-up jingle: a climbing run and a final chord", ("reward", "game"),
       use_when=("a level or rank reached", "an achievement unlocked"))
def level_up(rng, duration=1.5, pitch=0.0):
    root = 523.3 * core.semitones(pitch)
    track = core.blank(duration)
    for index, step in enumerate((0, 2, 4, 7, 9, 12)):
        core.place(track, _mallet(root * core.semitones(step), 0.4, 0.7), index * 0.07, 0.65 + index * 0.05)
    for step in (0, 7, 12, 16):
        core.place(track, _chime(root * core.semitones(step), 0.95, 0.5), 0.44, 0.45)
    return core.reverb(track, 0.8, 0.18, rng)
