"""UI set "mechanical": crisp physical switches with no musical tones. Every sound is built from one plastic switch
housing (its contact edge, brief body resonances and a dull thump), small metal springs and parts, and one small
desk-sized room, so the set sounds like a single device."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound

PACK = "ui"
SET = "mechanical"
HOUSING = 2300.0  # Hz: main resonance of the plastic switch housing the whole set shares
METAL = (1.0, 1.47, 2.09, 2.56, 3.37)  # inharmonic partials of a small stamped metal part


def _hit(rng, seconds, tau, attack=0.00015):
    return core.white(rng, seconds) * core.decay(seconds, tau, attack)


def _contact(rng, hz, hard=1.0, body=0.5):
    """one switch contact: a sharp plastic edge, the housing ringing for a moment, a dull thump under it"""
    seconds = 0.045
    edge = core.bandpass(_hit(rng, seconds, 0.0005), 3500, 9000)
    ring = core.resonate(_hit(rng, seconds, 0.0012), [(hz, 18, 1.0), (hz * 1.71, 22, 0.6), (hz * 2.63, 25, 0.4)])
    thump = core.lowpass(_hit(rng, seconds, 0.0015, 0.0004), 800)
    return core.edges(edge * 1.2 * hard + ring * 1.2 + thump * body, 0.0, 0.006)


def _metal(rng, hz, tau=0.015):
    """a small stamped metal part or spring flicked: a short inharmonic ring, too brief to read as a note"""
    seconds = 7 * tau + 0.01
    ring = core.modal([(hz * r, tau * (1.0 - 0.12 * i), 1.0 / (1 + i)) for i, r in enumerate(METAL)], seconds, 0.0003)
    grit = core.highpass(_hit(rng, seconds, 0.001), 4000)
    buzz = core.bandpass(core.white(rng, seconds), hz * 0.8, hz * 4) * core.decay(seconds, tau * 0.8, 0.0005)
    return core.edges(ring * 0.5 + grit + buzz, 0.0, 0.006)


def _clank(rng, hz, q=90):
    """a small steel part striking steel: the strike rings through many narrow inharmonic peaks, so it reads as
    metal rather than as a note"""
    seconds = 0.12
    peaks = [(hz * r, q, 1.0 / (1 + 0.3 * i)) for i, r in enumerate(METAL + (4.11, 5.03, 6.2))]
    ring = core.resonate(_hit(rng, seconds, 0.002, 0.0002), peaks)
    return core.edges(ring + core.highpass(_hit(rng, seconds, 0.0006), 3000) * 0.5, 0.0, 0.008)


def _thud(rng, hz, tau=0.015):
    """the table under a dropped part: a low damped body and a muffled thump, nothing bright"""
    seconds = 7 * tau + 0.01
    body = core.modal([(hz, tau, 1.0), (hz * 1.6, tau * 0.6, 0.5), (hz * 2.7, tau * 0.35, 0.3)], seconds, 0.0008)
    thump = core.lowpass(_hit(rng, seconds, 0.004, 0.0005), 600)
    return core.edges(body + thump * 1.5, 0.0, 0.006)


def _scrape(rng, seconds, start_hz, end_hz, grain=400.0):
    """plastic sliding on plastic: band-limited friction with a fine stick-slip grain"""
    t = core.timeline(seconds)
    center = start_hz * (end_hz / start_hz) ** (t / seconds)
    friction = core.sweep_band(core.white(rng, seconds), center, 0.9)
    stick = 0.6 + 0.4 * core.drift(rng, seconds, grain)
    return friction * stick * np.sin(np.pi * t / seconds) ** 2 * 3.0


def _room(rng, x, seconds=0.08):
    """the set's small desk-sized room"""
    return core.reverb(x, seconds, 0.06, rng, tone=6000)


def _hz(pitch, ratio=1.0):
    return HOUSING * ratio * core.semitones(pitch)


# ---------------------------------------------------------------- touch
@sound(PACK, "Crisp plastic switch click", (SET, "click", "button"),
       use_when=("a primary button pressed", "a choice confirmed"))
def mech_click(rng, duration=0.08, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch)), 0.0)
    return _room(rng, track)


@sound(PACK, "Light dull plastic key tap", (SET, "tap", "touch"),
       use_when=("a light touch on a card or list item", "a quiet secondary button"))
def mech_tap(rng, duration=0.07, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 0.6), 0.35, 0.8), 0.0)
    return _room(rng, track)


@sound(PACK, "Two quick crisp plastic clicks", (SET, "double tap", "touch"),
       use_when=("a double tap to zoom or like", "a quick repeated touch"))
def mech_double_tap(rng, duration=0.16, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch)), 0.0)
    core.place(track, _contact(rng, _hz(pitch, 1.05)), 0.075, 0.85)
    return _room(rng, track)


@sound(PACK, "Two plastic clicks far apart, the second deeper", (SET, "long press", "touch", "hold"),
       use_when=("a press held long enough to open a menu", "a hold to confirm"))
def mech_long_press(rng, duration=0.55, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch), 0.7), 0.0)
    core.place(track, _scrape(rng, 0.28, 600 * k, 1100 * k, 120), 0.05, 0.08)
    core.place(track, _contact(rng, _hz(pitch, 0.6), 0.9, 1.6), 0.38)
    return _room(rng, track)


@sound(PACK, "Faint tiny mechanical tick", (SET, "hover", "pointer"),
       use_when=("the pointer moves over a control", "focus lands on an item"))
def mech_hover(rng, duration=0.035, pitch=0.0):
    track = core.blank(duration)
    core.place(track, core.highpass(_contact(rng, _hz(pitch, 1.6), 0.4, 0.0), 2500), 0.0)
    return track


@sound(PACK, "Firm switch click with a short metallic spring ring", (SET, "select", "state"),
       use_when=("an item selected in a list", "an option chosen"))
def mech_select(rng, duration=0.14, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch), 1.1), 0.0)
    core.place(track, _metal(rng, _hz(pitch, 1.8), 0.018), 0.003, 0.35)
    return _room(rng, track)


@sound(PACK, "Light plastic release click with a small rattle", (SET, "deselect", "state"),
       use_when=("an item unselected", "a selection cleared"))
def mech_deselect(rng, duration=0.1, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 0.8), 0.5, 0.3), 0.0)
    core.place(track, _contact(rng, _hz(pitch, 1.2), 0.3, 0.0), 0.022, 0.3)
    return _room(rng, track)


# ---------------------------------------------------------------- state
@sound(PACK, "Rocker switch flicked on: a light tick then a high firm snap", (SET, "toggle", "on", "switch"),
       use_when=("a setting switched on", "a checkbox ticked"))
def mech_toggle_on(rng, duration=0.13, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 0.8), 0.4), 0.0, 0.35)
    core.place(track, _contact(rng, _hz(pitch, 1.15), 1.2), 0.045)
    return _room(rng, track)


@sound(PACK, "Rocker switch flicked off: a light tick then a low firm snap", (SET, "toggle", "off", "switch"),
       use_when=("a setting switched off", "a checkbox cleared"))
def mech_toggle_off(rng, duration=0.13, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 1.15), 0.4), 0.0, 0.35)
    core.place(track, _contact(rng, _hz(pitch, 0.7), 1.2, 0.9), 0.045)
    return _room(rng, track)


@sound(PACK, "A plastic latch clicking open with a short scrape", (SET, "open", "panel"),
       use_when=("a dialog or sheet opens", "a drawer slides in"))
def mech_open(rng, duration=0.26, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 1.1)), 0.0)
    core.place(track, _scrape(rng, 0.11, 800 * k, 1500 * k), 0.02, 0.35)
    core.place(track, _contact(rng, _hz(pitch, 0.9), 0.5), 0.13, 0.5)
    return _room(rng, track)


@sound(PACK, "A plastic case snapping shut", (SET, "close", "panel"),
       use_when=("a dialog or sheet closes", "a drawer slides away"))
def mech_close(rng, duration=0.2, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _scrape(rng, 0.08, 1400 * k, 800 * k), 0.0, 0.35)
    core.place(track, _contact(rng, _hz(pitch, 0.7), 1.3, 1.2), 0.075)
    core.place(track, _contact(rng, _hz(pitch, 1.3), 0.3, 0.0), 0.098, 0.2)
    return _room(rng, track)


@sound(PACK, "Four ratchet clicks stepping outward, each a little higher", (SET, "expand", "panel"),
       use_when=("an accordion or section expands", "more details revealed"))
def mech_expand(rng, duration=0.26, pitch=0.0):
    track = core.blank(duration)
    for at, ratio, gain in ((0.0, 0.8, 0.55), (0.05, 0.95, 0.7), (0.105, 1.1, 0.85), (0.165, 1.3, 1.0)):
        core.place(track, _contact(rng, _hz(pitch, ratio), 0.9), at, gain)
    return _room(rng, track)


@sound(PACK, "Four plastic clicks falling in pitch", (SET, "collapse", "panel"),
       use_when=("an accordion or section collapses", "details hidden again"))
def mech_collapse(rng, duration=0.22, pitch=0.0):
    track = core.blank(duration)
    for at, ratio, gain in ((0.0, 1.3, 0.6), (0.045, 1.1, 0.6), (0.085, 0.95, 0.6)):
        core.place(track, _contact(rng, _hz(pitch, ratio), 0.9), at, gain)
    core.place(track, _contact(rng, _hz(pitch, 0.7), 1.3, 1.0), 0.13)
    return _room(rng, track)


# ---------------------------------------------------------------- navigation
@sound(PACK, "Two quick low plastic clicks", (SET, "back", "navigation"),
       use_when=("going back a screen", "a previous page"))
def mech_back(rng, duration=0.11, pitch=0.0):
    track = core.blank(duration, stereo=True)
    core.place(track, core.pan(_contact(rng, _hz(pitch, 0.85)), -0.4), 0.0)
    core.place(track, core.pan(_contact(rng, _hz(pitch, 0.7), 0.8, 0.8), -0.4), 0.032, 0.6)
    return _room(rng, track)


@sound(PACK, "Lever pushed right, a high clack-click", (SET, "next", "forward", "navigation"),
       use_when=("going forward to the next screen", "a next step in a flow"))
def mech_next(rng, duration=0.11, pitch=0.0):
    track = core.blank(duration, stereo=True)
    core.place(track, core.pan(_contact(rng, _hz(pitch, 1.0), 0.8), 0.4), 0.0, 0.6)
    core.place(track, core.pan(_contact(rng, _hz(pitch, 1.2)), 0.4), 0.032)
    return _room(rng, track)


@sound(PACK, "Quick plastic slide across a surface from left to right", (SET, "swipe", "gesture"),
       use_when=("a card swiped away", "paging through a carousel"))
def mech_swipe(rng, duration=0.26, pitch=0.0):
    k = core.semitones(pitch)
    seconds = 0.18
    track = core.blank(duration, stereo=True)
    slide = _scrape(rng, seconds, 1400 * k, 3600 * k, 600)
    core.place(track, core.pan(slide, np.linspace(-0.6, 0.6, core.samples(seconds))), 0.0)
    core.place(track, core.pan(_contact(rng, _hz(pitch, 1.1), 0.5, 0.2), 0.6), 0.17, 0.4)
    return _room(rng, track)


# ---------------------------------------------------------------- drag and edit
@sound(PACK, "Plastic clip unclipping with a short scrape", (SET, "drag", "pick up"),
       use_when=("a drag starts", "an item lifted to be moved"))
def mech_drag_start(rng, duration=0.13, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 1.1), 0.8, 0.2), 0.0, 0.7)
    core.place(track, _scrape(rng, 0.06, 2000 * k, 3400 * k), 0.012, 0.5)
    return _room(rng, track)


@sound(PACK, "A plastic object falling on a table with a small bounce", (SET, "drop", "place"),
       use_when=("a dragged item dropped in place", "a file dropped on a target"))
def mech_drop(rng, duration=0.2, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    for at, gain in ((0.0, 1.0), (0.075, 0.3), (0.12, 0.1)):
        core.place(track, _contact(rng, _hz(pitch, 0.8), 1.0, 0.3), at, gain)
        core.place(track, _thud(rng, 260 * k), at, gain * 1.2)
    return _room(rng, track, 0.12)


@sound(PACK, "A soft key press and a crisp click", (SET, "copy", "clipboard"),
       use_when=("text or a link copied", "an item duplicated"))
def mech_copy(rng, duration=0.13, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 0.45), 0.3, 1.6), 0.0, 0.4)
    core.place(track, _contact(rng, _hz(pitch, 1.1), 1.1), 0.05)
    return _room(rng, track, 0.05)


@sound(PACK, "Metal latch dropping with a dull clunk", (SET, "delete", "remove"),
       use_when=("an item deleted", "a message moved to the trash"))
def mech_delete(rng, duration=0.22, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _clank(rng, 2900 * k), 0.0, 0.5)
    core.place(track, _contact(rng, _hz(pitch, 0.4), 0.5, 1.8), 0.07)
    core.place(track, _clank(rng, 1300 * k, 50), 0.07, 0.4)
    return _room(rng, track)


@sound(PACK, "Fast ratchet clicks falling in pitch", (SET, "undo", "edit"),
       use_when=("an action undone", "a change reverted"))
def mech_undo(rng, duration=0.2, pitch=0.0):
    track = core.blank(duration)
    times = np.cumsum([0.0, 0.021, 0.024, 0.019, 0.026, 0.022])
    for index, at in enumerate(times):
        core.place(track, _contact(rng, _hz(pitch, 1.4 - index * 0.12), 0.8), at, 0.6)
    core.place(track, _contact(rng, _hz(pitch, 0.7), 1.1, 0.9), times[-1] + 0.03)
    return _room(rng, track)


# ---------------------------------------------------------------- messages
@sound(PACK, "Spring-loaded lever firing with a short metallic twang and a click", (SET, "send", "message"),
       use_when=("a message sent", "a post submitted"))
def mech_send(rng, duration=0.36, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 0.9), 0.6), 0.0, 0.5)
    core.place(track, _contact(rng, _hz(pitch, 1.2), 1.2), 0.06)
    core.place(track, _clank(rng, 1700 * k, 200), 0.062, 0.6)
    return _room(rng, track)


@sound(PACK, "A small plastic flap clacking shut", (SET, "receive", "message"),
       use_when=("a chat message arrives", "a reply comes in"))
def mech_receive(rng, duration=0.17, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 1.3), 0.5, 0.0), 0.0, 0.3)
    core.place(track, _contact(rng, _hz(pitch, 0.75), 1.1, 1.0), 0.045)
    core.place(track, _contact(rng, _hz(pitch, 0.8), 0.6, 0.5), 0.09, 0.3)
    return _room(rng, track)


# ---------------------------------------------------------------- feedback
@sound(PACK, "A ratchet clicking quickly and settling", (SET, "notification", "alert"),
       use_when=("a new notification", "a board or counter updates"))
def mech_notify(rng, duration=0.42, pitch=0.0):
    track = core.blank(duration)
    gaps = (0.028, 0.03, 0.031, 0.034, 0.037, 0.041, 0.047, 0.055)
    at = 0.0
    for index, gap in enumerate(gaps):
        ratio = 1.0 + 0.08 * rng.uniform(-1, 1)
        core.place(track, _contact(rng, _hz(pitch, ratio), 0.8, 0.3), at, 0.55 + 0.05 * index)
        at += gap
    core.place(track, _contact(rng, _hz(pitch, 0.9), 1.1, 0.6), at)
    return _room(rng, track)


@sound(PACK, "Two-part latch click and chunk", (SET, "success", "positive"),
       use_when=("a task completed", "a form saved"))
def mech_success(rng, duration=0.22, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 1.1)), 0.0, 0.7)
    core.place(track, _contact(rng, _hz(pitch, 0.55), 1.3, 1.6), 0.07)
    core.place(track, _metal(rng, 2600 * k, 0.018), 0.071, 0.25)
    return _room(rng, track)


@sound(PACK, "A rattling plastic switch", (SET, "error", "negative"),
       use_when=("a form fails to submit", "an action that is not allowed"))
def mech_error(rng, duration=0.32, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 0.9), 1.0, 0.8), 0.0)
    at = 0.026
    for index in range(9):
        core.place(track, _contact(rng, _hz(pitch, 0.85 + 0.1 * rng.uniform()), 0.6, 0.6), at, 0.5 * 0.85 ** index)
        at += 0.026 + 0.008 * rng.uniform()
    return _room(rng, track)


@sound(PACK, "Three quick sharp plastic clicks", (SET, "warning", "caution"),
       use_when=("a risky action needs attention", "a low battery or limit reached"))
def mech_warning(rng, duration=0.3, pitch=0.0):
    track = core.blank(duration)
    for at in (0.0, 0.09, 0.18):
        core.place(track, _contact(rng, _hz(pitch, 1.25), 1.3, 0.4), at)
    return _room(rng, track, 0.15)


@sound(PACK, "A single mechanical tick with a tiny metal ring", (SET, "loading", "progress", "tick"),
       use_when=("a progress step while loading", "a timer counting"))
def mech_loading_tick(rng, duration=0.08, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 1.5), 0.5, 0.2), 0.0)
    core.place(track, _metal(rng, 5200 * k, 0.006), 0.0, 0.4)
    return _room(rng, track)


@sound(PACK, "Ratchet run of clicks locking into a heavy latch", (SET, "complete", "positive"),
       use_when=("an upload or download finished", "all steps of a flow done"))
def mech_complete(rng, duration=0.42, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    times = (0.0, 0.04, 0.078, 0.113, 0.145)
    for index, at in enumerate(times):
        core.place(track, _contact(rng, _hz(pitch, 0.9 + 0.06 * index), 0.8), at, 0.45 + 0.08 * index)
    core.place(track, _contact(rng, _hz(pitch, 0.5), 1.4, 1.8), 0.21)
    core.place(track, _metal(rng, 2400 * k, 0.025), 0.212, 0.3)
    return _room(rng, track, 0.12)


@sound(PACK, "Three plastic clicks, the last one heavier", (SET, "unlock", "security"),
       use_when=("a screen or item unlocked", "access granted"))
def mech_unlock(rng, duration=0.36, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _contact(rng, _hz(pitch, 1.2), 0.5, 0.2), 0.0, 0.5)
    core.place(track, _contact(rng, _hz(pitch, 1.3), 0.5, 0.2), 0.055, 0.55)
    core.place(track, _contact(rng, _hz(pitch, 0.75), 1.1, 1.0), 0.13)
    core.place(track, _metal(rng, 1800 * k, 0.02), 0.132, 0.2)
    return _room(rng, track)


@sound(PACK, "Metal bolt sliding shut with a heavy clack", (SET, "lock", "security"),
       use_when=("a screen or item locked", "a secure mode turned on"))
def mech_lock(rng, duration=0.24, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _scrape(rng, 0.08, 1200 * k, 2200 * k, 300), 0.0, 0.45)
    core.place(track, _metal(rng, 2200 * k, 0.016), 0.075, 0.5)
    core.place(track, _contact(rng, _hz(pitch, 0.6), 1.3, 1.4), 0.075)
    return _room(rng, track)


@sound(PACK, "Tiny dull tick of a scroll wheel notch", (SET, "scroll", "tick", "detent"),
       use_when=("scrolling a list one step", "a picker wheel turning"))
def mech_scroll_tick(rng, duration=0.035, pitch=0.0):
    track = core.blank(duration)
    core.place(track, core.lowpass(_contact(rng, _hz(pitch, 0.9), 0.3, 0.6), 4000), 0.0)
    return track
