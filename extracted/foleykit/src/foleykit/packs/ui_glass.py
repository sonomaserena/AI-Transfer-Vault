"""UI set "glass": bright, crystalline and airy. Struck glass with inharmonic partials, fingertip taps on a pane,
high air and one bright, open room. Tones are steps of E major pentatonic above E6, so the set is one family."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound

PACK = "ui"
SET = "glass"
ROOT = 1318.5  # E6; tones use steps of E major pentatonic (0 2 4 7 9 12 ...) above or below it
GLASS = (1.0, 2.32, 4.25, 6.63)  # partials of a small struck glass


def _note(step, pitch):
    return ROOT * core.semitones(step + pitch)


def _shine(rng, seconds, tau):
    """the faint airy shimmer that rings on with a struck glass"""
    return core.highpass(core.white(rng, seconds), 3000) * core.decay(seconds, tau, 0.002)


def _ting(rng, hz, tau=0.12, bright=0.6):
    """a small glass struck with a hard tip: inharmonic partials, each a slowly beating pair as in a real glass,
    over a tiny bright tick and a faint shimmer"""
    seconds = 7 * tau + 0.01
    levels = (1.0, 0.8 * bright, 0.5 * bright, 0.3 * bright)
    spans = (1.0, 0.55, 0.3, 0.18)
    modes = []
    for ratio, span, level in zip(GLASS, spans, levels):
        modes += [(hz * ratio, tau * span, level * 0.6), (hz * ratio + 3.0 * ratio, tau * span, level * 0.4)]
    tone = core.modal(modes, seconds, 0.0006)
    tick = core.highpass(core.white(rng, seconds), 5000) * core.decay(seconds, 0.0007, 0.0002)
    return core.edges(tone + tick * 2.0 + _shine(rng, seconds, tau * 0.7) * 0.3, 0.0, 0.01)


def _tap(rng, hz, level=1.0, ring=0.03):
    """a fingertip on a glass pane: a short bright tick and the pane's inharmonic partials ringing for `ring`
    seconds, each a slowly beating pair; much shorter and it reads as a wooden block"""
    seconds = max(0.08, 6 * ring)
    tick = core.bandpass(core.white(rng, seconds), 2500, 12000) * core.decay(seconds, 0.0009, 0.0002)
    modes = []
    for ratio, span, level_ in zip(GLASS, (1.0, 0.7, 0.45, 0.3), (0.5, 0.35, 0.25, 0.18)):
        modes += [(hz * ratio, ring * span, level_ * 0.6), (hz * ratio + 4.0 * ratio, ring * span, level_ * 0.4)]
    pane = core.modal(modes, seconds, 0.0004)
    return core.edges(tick * 2.0 + pane + _shine(rng, seconds, ring * 0.5) * 0.4, 0.0, 0.01) * level


def _bell(rng, hz, tau=0.2):
    """a small hand bell: a clear strike tone with a hum below and bright upper partials"""
    seconds = 7 * tau + 0.01
    modes = [(hz * 0.5, tau * 1.2, 0.25), (hz, tau, 1.0), (hz * 1.19, tau * 0.8, 0.3), (hz * 1.5, tau * 0.6, 0.35),
             (hz * 2.0, tau * 0.5, 0.3), (hz * 2.51, tau * 0.35, 0.15)]
    tick = core.highpass(core.white(rng, seconds), 4000) * core.decay(seconds, 0.0008, 0.0002)
    return core.edges(core.modal(modes, seconds, 0.0006) + tick, 0.0, 0.01)


def _air(rng, seconds, start_hz, end_hz, width=0.8):
    """high bright air whose band glides between two points, swelling in the middle"""
    t = core.timeline(seconds)
    center = start_hz * (end_hz / start_hz) ** (t / seconds)
    air = core.sweep_band(core.highpass(core.white(rng, seconds), 1200), center, width)
    return air * np.sin(np.pi * t / seconds) ** 2 * 3.0


def _room(rng, x, seconds=0.6):
    """the set's bright, open room"""
    return core.reverb(x, seconds, 0.14, rng, tone=9000)


# ---------------------------------------------------------------- touch
@sound(PACK, "Bright glass click with a tiny ring", (SET, "click", "button"),
       use_when=("a primary button pressed", "a choice confirmed"))
def glass_click(rng, duration=0.25, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _tap(rng, _note(7, pitch)), 0.0)
    core.place(track, _ting(rng, _note(7, pitch), 0.02, 0.8), 0.0, 0.5)
    return _room(rng, track, 0.2)


@sound(PACK, "A short bright tap on glass", (SET, "tap", "touch"),
       use_when=("a light touch on a card or list item", "a quiet secondary button"))
def glass_tap(rng, duration=0.15, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _tap(rng, _note(12, pitch), ring=0.035), 0.0)
    return _room(rng, track, 0.12)


@sound(PACK, "A finger tapping on glass twice, quickly", (SET, "double tap", "touch"),
       use_when=("a double tap to zoom or like", "a quick repeated touch"))
def glass_double_tap(rng, duration=0.35, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _tap(rng, _note(7, pitch), ring=0.04), 0.0)
    core.place(track, _tap(rng, _note(7, pitch), 0.85, 0.04), 0.11)
    return _room(rng, track, 0.3)


@sound(PACK, "Tap, a swell of bright air and a glass chime", (SET, "long press", "touch", "hold"),
       use_when=("a press held long enough to open a menu", "a hold to confirm"))
def glass_long_press(rng, duration=1.15, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _tap(rng, _note(0, pitch)), 0.0, 0.8)
    seconds = 0.36
    t = core.timeline(seconds)
    air = core.sweep_band(core.highpass(core.white(rng, seconds), 1200), 2500 * k * 2.4 ** (t / seconds), 1.4)
    swell = core.edges(air * np.exp((t - seconds) / 0.1), 0.02, 0.004) * 3.0  # grows while held, stops at the chime
    core.place(track, swell, 0.03, 0.3)
    core.place(track, _ting(rng, _note(12, pitch), 0.09), 0.38)
    return _room(rng, track, 0.5)


@sound(PACK, "Tiny faint high glass tick", (SET, "hover", "pointer"),
       use_when=("the pointer moves over a control", "focus lands on an item"))
def glass_hover(rng, duration=0.07, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _ting(rng, _note(19, pitch), 0.005, 0.3), 0.0)
    return track


@sound(PACK, "Small glass ting for a selected item", (SET, "select", "state"),
       use_when=("an item selected in a list", "an option chosen"))
def glass_select(rng, duration=0.85, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _ting(rng, _note(7, pitch), 0.09), 0.0)
    return _room(rng, track, 0.4)


@sound(PACK, "Short damped glass ting, lower and duller", (SET, "deselect", "state"),
       use_when=("an item unselected", "a selection cleared"))
def glass_deselect(rng, duration=0.6, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _tap(rng, _note(0, pitch), 0.6), 0.0)
    core.place(track, _ting(rng, _note(0, pitch), 0.06, 0.2), 0.0)
    return _room(rng, track, 0.3)


# ---------------------------------------------------------------- state
@sound(PACK, "Two bright glass chimes, the second higher", (SET, "toggle", "on", "switch"),
       use_when=("a setting switched on", "a checkbox ticked"))
def glass_toggle_on(rng, duration=0.75, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _ting(rng, _note(0, pitch), 0.06, 0.5), 0.0, 0.6)
    core.place(track, _ting(rng, _note(7, pitch), 0.07, 0.6), 0.055)
    return _room(rng, track, 0.35)


@sound(PACK, "Two bright glass chimes, the second lower", (SET, "toggle", "off", "switch"),
       use_when=("a setting switched off", "a checkbox cleared"))
def glass_toggle_off(rng, duration=0.75, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _ting(rng, _note(7, pitch), 0.06, 0.6), 0.0, 0.6)
    core.place(track, _ting(rng, _note(0, pitch), 0.07, 0.4), 0.055)
    return _room(rng, track, 0.35)


@sound(PACK, "Airy whoosh rising into a glass ting", (SET, "open", "panel"),
       use_when=("a dialog or sheet opens", "a drawer slides in"))
def glass_open(rng, duration=0.95, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _air(rng, 0.26, 2500 * k, 8000 * k), 0.0)
    core.place(track, _ting(rng, _note(12, pitch), 0.08), 0.2)
    return _room(rng, track, 0.45)


@sound(PACK, "A short glass ting and a low glass pop", (SET, "close", "panel"),
       use_when=("a dialog or sheet closes", "a drawer slides away"))
def glass_close(rng, duration=0.6, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _ting(rng, _note(7, pitch), 0.05, 0.6), 0.0, 0.8)
    core.place(track, _ting(rng, _note(-5, pitch), 0.03, 1.0), 0.08)
    core.place(track, _tap(rng, _note(-5, pitch), 0.7), 0.08)
    return _room(rng, track, 0.35)


@sound(PACK, "Quick rising glass chime arpeggio", (SET, "expand", "panel"),
       use_when=("an accordion or section expands", "more details revealed"))
def glass_expand(rng, duration=0.85, pitch=0.0):
    track = core.blank(duration)
    for index, step in enumerate((0, 5, 9, 14)):
        core.place(track, _ting(rng, _note(step, pitch), 0.06, 0.5), index * 0.04, 0.6 + index * 0.12)
    return _room(rng, track, 0.45)


@sound(PACK, "Quick falling glass chime arpeggio", (SET, "collapse", "panel"),
       use_when=("an accordion or section collapses", "details hidden again"))
def glass_collapse(rng, duration=0.8, pitch=0.0):
    track = core.blank(duration)
    for index, step in enumerate((14, 9, 5, 0)):
        core.place(track, _ting(rng, _note(step, pitch), 0.06, 0.5), index * 0.04, 0.95 - index * 0.12)
    return _room(rng, track, 0.4)


# ---------------------------------------------------------------- navigation
@sound(PACK, "Short bright swish with a low glass tick", (SET, "back", "navigation"),
       use_when=("going back a screen", "a previous page"))
def glass_back(rng, duration=0.45, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration, stereo=True)
    core.place(track, core.pan(_air(rng, 0.13, 7000 * k, 3000 * k), -0.5), 0.0)
    core.place(track, core.pan(_ting(rng, _note(0, pitch), 0.025, 0.4), -0.3), 0.07, 0.7)
    return _room(rng, track, 0.3)


@sound(PACK, "Short bright swish to the right with a high glass tick", (SET, "next", "forward", "navigation"),
       use_when=("going forward to the next screen", "a next step in a flow"))
def glass_next(rng, duration=0.45, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration, stereo=True)
    core.place(track, core.pan(_air(rng, 0.13, 3000 * k, 7000 * k), 0.5), 0.0)
    core.place(track, core.pan(_ting(rng, _note(7, pitch), 0.025, 0.4), 0.3), 0.07, 0.7)
    return _room(rng, track, 0.3)


@sound(PACK, "Bright airy swish passing from left to right", (SET, "swipe", "gesture"),
       use_when=("a card swiped away", "paging through a carousel"))
def glass_swipe(rng, duration=0.45, pitch=0.0):
    k = core.semitones(pitch)
    seconds = 0.28
    track = core.blank(duration, stereo=True)
    swish = _air(rng, seconds, 2200 * k, 9000 * k, 1.0)
    core.place(track, core.pan(swish, np.linspace(-0.7, 0.7, core.samples(seconds))), 0.0)
    return _room(rng, track, 0.3)


# ---------------------------------------------------------------- drag and edit
@sound(PACK, "A glass tap and a tiny glass ting", (SET, "drag", "pick up"),
       use_when=("a drag starts", "an item lifted to be moved"))
def glass_drag_start(rng, duration=0.45, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _tap(rng, _note(7, pitch)), 0.0)
    core.place(track, _ting(rng, _note(19, pitch), 0.04, 0.6), 0.05, 0.5)
    return _room(rng, track, 0.25)


@sound(PACK, "Glass clinking with a tiny bounce", (SET, "drop", "place"),
       use_when=("a dragged item dropped in place", "a file dropped on a target"))
def glass_drop(rng, duration=0.65, pitch=0.0):
    track = core.blank(duration)
    for at, gain in ((0.0, 1.0), (0.07, 0.4), (0.11, 0.18), (0.135, 0.08)):  # each bounce sooner and softer
        core.place(track, _tap(rng, _note(7, pitch), ring=0.05), at, gain)
        core.place(track, _ting(rng, _note(12, pitch), 0.05, 1.0), at, gain * 0.5)
    return _room(rng, track, 0.45)


@sound(PACK, "Glass ting answered by a quieter ting an octave higher", (SET, "copy", "clipboard"),
       use_when=("text or a link copied", "an item duplicated"))
def glass_copy(rng, duration=0.75, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _ting(rng, _note(12, pitch), 0.06), 0.0)
    core.place(track, _ting(rng, _note(24, pitch), 0.06), 0.07, 0.4)
    return _room(rng, track, 0.35)


@sound(PACK, "Falling swish of bright air with tiny glass tings", (SET, "delete", "remove"),
       use_when=("an item deleted", "a message moved to the trash"))
def glass_delete(rng, duration=0.7, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _air(rng, 0.25, 8000 * k, 1800 * k, 1.2), 0.0, 0.8)
    for index, step in enumerate((19, 12, 5)):
        core.place(track, _ting(rng, _note(step, pitch), 0.03, 0.4), 0.03 + index * 0.05, 0.5 - index * 0.1)
    return _room(rng, track, 0.35)


@sound(PACK, "A reversed glass ting", (SET, "undo", "edit"),
       use_when=("an action undone", "a change reverted"))
def glass_undo(rng, duration=0.6, pitch=0.0):
    track = core.blank(duration)
    ting = _ting(rng, _note(12, pitch), 0.07, 0.8)[: core.samples(0.3)]
    core.place(track, core.edges(ting[::-1], 0.0, 0.004), 0.0)  # a real ting, partials and shimmer, played backwards
    core.place(track, _tap(rng, _note(12, pitch), 0.4, 0.02), 0.298)
    return _room(rng, track, 0.3)


# ---------------------------------------------------------------- messages
@sound(PACK, "Bright airy whoosh rising away to a high glass ting", (SET, "send", "message"),
       use_when=("a message sent", "a post submitted"))
def glass_send(rng, duration=0.85, pitch=0.0):
    k = core.semitones(pitch)
    seconds = 0.3
    track = core.blank(duration, stereo=True)
    core.place(track, core.pan(_air(rng, seconds, 2000 * k, 9000 * k), np.linspace(0, 0.5, core.samples(seconds))), 0.0)
    core.place(track, core.pan(_ting(rng, _note(19, pitch), 0.06), 0.4), 0.27, 0.7)
    return _room(rng, track, 0.4)


@sound(PACK, "Two glass chimes stepping down", (SET, "receive", "message"),
       use_when=("a chat message arrives", "a reply comes in"))
def glass_receive(rng, duration=1.0, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _ting(rng, _note(19, pitch), 0.1, 0.8), 0.0, 0.8)
    core.place(track, _ting(rng, _note(12, pitch), 0.12, 0.8), 0.13)
    return _room(rng, track, 0.45)


# ---------------------------------------------------------------- feedback
@sound(PACK, "Small bright bell ring with a high glass ting after it", (SET, "notification", "alert"),
       use_when=("a new notification", "a reminder appears"))
def glass_notify(rng, duration=1.5, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _bell(rng, _note(0, pitch), 0.17), 0.0)
    core.place(track, _ting(rng, _note(12, pitch), 0.1, 0.4), 0.11, 0.45)
    return _room(rng, track, 0.6)


@sound(PACK, "Three glass tings climbing with a sparkle of air, a success chime", (SET, "success", "positive"),
       use_when=("a task completed", "a form saved"))
def glass_success(rng, duration=1.2, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    for index, step in enumerate((0, 7, 12)):
        core.place(track, _ting(rng, _note(step, pitch), 0.11, 0.6), index * 0.07, 0.65 + index * 0.15)
    core.place(track, _air(rng, 0.35, 6000 * k, 10000 * k, 1.0), 0.14, 0.25)
    return _room(rng, track, 0.6)


@sound(PACK, "A dissonant glass chime struck twice, an error", (SET, "error", "negative"),
       use_when=("a form fails to submit", "an action that is not allowed"))
def glass_error(rng, duration=0.85, pitch=0.0):
    track = core.blank(duration)
    for at in (0.0, 0.15):  # a tritone clash, struck the same way twice
        core.place(track, _ting(rng, _note(0, pitch), 0.09, 0.8), at)
        core.place(track, _ting(rng, _note(6, pitch), 0.09, 0.8), at, 0.8)
    return _room(rng, track, 0.35)


@sound(PACK, "Dissonant glass chime struck three times", (SET, "warning", "caution"),
       use_when=("a risky action needs attention", "a low battery or limit reached"))
def glass_warning(rng, duration=1.05, pitch=0.0):
    track = core.blank(duration)
    for at in (0.0, 0.12, 0.24):
        core.place(track, _ting(rng, _note(0, pitch), 0.08, 0.5), at)
        core.place(track, _ting(rng, _note(6, pitch), 0.08, 0.5), at, 0.7)
    return _room(rng, track, 0.5)


@sound(PACK, "Tiny clear glass tick for a progress step", (SET, "loading", "progress", "tick"),
       use_when=("a progress step while loading", "a timer counting"))
def glass_loading_tick(rng, duration=0.12, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _ting(rng, _note(19, pitch), 0.012, 0.2), 0.0)
    return _room(rng, track, 0.08)


@sound(PACK, "A success chime of ringing glass tones", (SET, "complete", "positive"),
       use_when=("an upload or download finished", "all steps of a flow done"))
def glass_complete(rng, duration=2.0, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    for index, step in enumerate((0, 7, 12, 16)):
        core.place(track, _ting(rng, _note(step, pitch), 0.2, 0.5), index * 0.035, 0.5 + index * 0.08)
    core.place(track, _air(rng, 0.8, 9000 * k, 5000 * k, 1.2), 0.05, 0.3)
    return _room(rng, track, 0.8)


@sound(PACK, "A bright two-note glass chime leaping up an octave", (SET, "unlock", "security"),
       use_when=("a screen or item unlocked", "access granted"))
def glass_unlock(rng, duration=0.95, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _tap(rng, _note(-5, pitch)), 0.0)
    core.place(track, _ting(rng, _note(0, pitch), 0.06, 0.5), 0.05, 0.6)
    core.place(track, _ting(rng, _note(12, pitch), 0.08, 0.6), 0.11)
    return _room(rng, track, 0.45)


@sound(PACK, "High glass ting closing onto a firm low glass clink", (SET, "lock", "security"),
       use_when=("a screen or item locked", "a secure mode turned on"))
def glass_lock(rng, duration=0.55, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _ting(rng, _note(12, pitch), 0.025, 0.5), 0.0, 0.5)
    core.place(track, _ting(rng, _note(-5, pitch), 0.05, 1.0), 0.05)
    core.place(track, _tap(rng, _note(-5, pitch), 0.8, 0.04), 0.05)
    return _room(rng, track, 0.3)


@sound(PACK, "Tiny crisp glass tick of a scroll step", (SET, "scroll", "tick", "detent"),
       use_when=("scrolling a list one step", "a picker wheel turning"))
def glass_scroll_tick(rng, duration=0.05, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _tap(rng, _note(14, pitch)), 0.0)
    return track
