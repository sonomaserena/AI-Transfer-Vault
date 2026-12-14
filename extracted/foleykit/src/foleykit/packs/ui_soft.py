"""UI set "soft": rounded, warm and low-mid. Muted knocks on a padded surface, rubbery pops, felt-mallet
tones in D major pentatonic and one small padded room, so every sound in the set belongs to one family."""
from __future__ import annotations

import numpy as np

from .. import core
from ..registry import sound

PACK = "ui"
SET = "soft"
ROOT = 293.66  # D4; tones use steps of D major pentatonic (0 2 4 7 9 12 ...) above it


def _note(step, pitch):
    return ROOT * core.semitones(step + pitch)


def _burst(rng, seconds, tau, low, high, attack=0.0005):
    """band-limited noise that starts softly and dies away"""
    return core.bandpass(core.white(rng, seconds), low, high) * core.decay(seconds, tau, attack)


def _knock(rng, hz, tau=0.01, touch=0.6):
    """a muted knock on a padded surface: a dull body, a soft felt touch, nothing bright"""
    seconds = max(7 * tau, 0.03)
    body = core.modal([(hz, tau, 1.0), (hz * 1.58, tau * 0.6, 0.35), (hz * 2.31, tau * 0.4, 0.15)], seconds, 0.0012)
    pad = _burst(rng, seconds, 0.0025, hz * 0.6, hz * 4, 0.0006) * 4
    return core.lowpass(body + pad * touch, 3000)


def _felt(rng, hz, tau=0.08, bright=0.4):
    """a felt mallet on a soft wooden bar: a round fundamental, quiet overtones, a padded touch"""
    seconds = 7 * tau + 0.01
    tone = core.modal([(hz, tau, 1.0), (hz * 2.0, tau * 0.45, 0.12 * bright), (hz * 3.99, tau * 0.25, 0.22 * bright)],
                      seconds, 0.003)
    return tone + _burst(rng, seconds, 0.003, hz * 0.8, hz * 3, 0.001) * 1.5


def _pop(rng, hz, tau=0.018):
    """a soft rubbery pop: a round tone that sags a little as it dies"""
    seconds = 7 * tau + 0.01
    t = core.timeline(seconds)
    tone = core.sine(hz * (1 + 0.35 * np.exp(-t / 0.012)), seconds) * core.decay(seconds, tau, 0.0015)
    return core.edges(tone + _burst(rng, seconds, 0.002, hz, hz * 4, 0.0005), 0.0, 0.01)


def _brush(rng, seconds, start_hz, end_hz, width=1.0):
    """a soft brush of air: dark noise whose band glides between two points, swelling in the middle"""
    t = core.timeline(seconds)
    center = start_hz * (end_hz / start_hz) ** (t / seconds)
    air = core.sweep_band(core.lowpass(core.pink(rng, seconds), 3500), center, width)
    return air * np.sin(np.pi * t / seconds) ** 2


def _swell(hz, rise, seconds):
    """a felt tone played backwards: it grows for `rise` seconds and stops softly"""
    t = core.timeline(seconds)
    shape = np.where(t < rise, np.exp((t - rise) / (rise / 4)), np.exp(-(t - rise) / 0.004))
    return (core.sine(hz, seconds) + 0.15 * core.sine(hz * 3.99, seconds)) * shape


def _room(rng, x, seconds=0.25):
    """the set's small padded room"""
    return core.reverb(x, seconds, 0.08, rng, tone=2600)


def _panned(x, position):
    return core.pan(x, position)


# ---------------------------------------------------------------- touch
@sound(PACK, "Muted wooden knock for a button press", (SET, "click", "button"),
       use_when=("a primary button pressed", "a choice confirmed"))
def soft_click(rng, duration=0.12, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _knock(rng, 520 * k, 0.012), 0.0)
    core.place(track, _felt(rng, _note(24, pitch), 0.012, 0.0), 0.0, 0.15)
    return _room(rng, track, 0.12)


@sound(PACK, "Muted soft wooden tap", (SET, "tap", "touch"),
       use_when=("a light touch on a card or list item", "a quiet secondary button"))
def soft_tap(rng, duration=0.08, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, core.lowpass(_knock(rng, 430 * k, 0.007, 1.0), 1800), 0.0)
    return _room(rng, track, 0.08)


@sound(PACK, "Two quick soft wooden knocks", (SET, "double tap", "touch"),
       use_when=("a double tap to zoom or like", "a quick repeated touch"))
def soft_double_tap(rng, duration=0.2, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _knock(rng, 430 * k, 0.008), 0.0)
    core.place(track, _knock(rng, 470 * k, 0.008), 0.09, 0.8)
    return _room(rng, track, 0.1)


@sound(PACK, "Soft tap, a breathy swell and a marimba note", (SET, "long press", "touch", "hold"),
       use_when=("a press held long enough to open a menu", "a hold to confirm"))
def soft_long_press(rng, duration=0.85, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _knock(rng, 440 * k, 0.008), 0.0, 0.7)
    core.place(track, _brush(rng, 0.34, 300 * k, 900 * k, 1.2), 0.03, 0.9)
    core.place(track, _felt(rng, _note(12, pitch), 0.07), 0.36)
    return _room(rng, track)


@sound(PACK, "Tiny soft wooden tick", (SET, "hover", "pointer"),
       use_when=("the pointer moves over a control", "focus lands on an item"))
def soft_hover(rng, duration=0.06, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _burst(rng, 0.05, 0.005, 250 * k, 1500 * k, 0.001), 0.0, 2.0)
    core.place(track, _felt(rng, _note(24, pitch), 0.006, 0.0), 0.0, 0.3)
    return track


@sound(PACK, "Soft marimba note for a selected item", (SET, "select", "state"),
       use_when=("an item selected in a list", "an option chosen"))
def soft_select(rng, duration=0.55, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _knock(rng, 520 * k, 0.008), 0.0, 0.6)
    core.place(track, _felt(rng, _note(12, pitch), 0.07), 0.004)
    return _room(rng, track)


@sound(PACK, "Low dull wooden knock", (SET, "deselect", "state"),
       use_when=("an item unselected", "a selection cleared"))
def soft_deselect(rng, duration=0.5, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _knock(rng, 300 * k, 0.018), 0.0)
    return _room(rng, core.lowpass(track, 1600 * k, 4), 0.25)


# ---------------------------------------------------------------- state
@sound(PACK, "Two soft bubble pops, the second higher", (SET, "toggle", "on", "switch"),
       use_when=("a setting switched on", "a checkbox ticked"))
def soft_toggle_on(rng, duration=0.22, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _pop(rng, 380 * k), 0.0, 0.6)
    core.place(track, _pop(rng, 570 * k), 0.06)
    return _room(rng, track, 0.12)


@sound(PACK, "Two soft bubble pops, the second lower", (SET, "toggle", "off", "switch"),
       use_when=("a setting switched off", "a checkbox cleared"))
def soft_toggle_off(rng, duration=0.22, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _pop(rng, 570 * k), 0.0, 0.6)
    core.place(track, _pop(rng, 380 * k), 0.06)
    return _room(rng, track, 0.12)


@sound(PACK, "Soft whoosh rising into a marimba note", (SET, "open", "panel"),
       use_when=("a dialog or sheet opens", "a drawer slides in"))
def soft_open(rng, duration=0.65, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _brush(rng, 0.22, 300 * k, 1400 * k), 0.0, 1.2)
    core.place(track, _felt(rng, _note(7, pitch), 0.06), 0.17)
    return _room(rng, track)


@sound(PACK, "Soft swish falling into a muted wooden knock", (SET, "close", "panel"),
       use_when=("a dialog or sheet closes", "a drawer slides away"))
def soft_close(rng, duration=0.32, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, core.lowpass(_brush(rng, 0.2, 1300 * k, 350 * k, 1.4), 1200 * k), 0.0, 0.8)
    core.place(track, core.lowpass(_knock(rng, 340 * k, 0.016), 1600 * k, 4), 0.17)
    return _room(rng, track, 0.15)


@sound(PACK, "Quick rising run of soft marimba notes", (SET, "expand", "panel"),
       use_when=("an accordion or section expands", "more details revealed"))
def soft_expand(rng, duration=0.55, pitch=0.0):
    track = core.blank(duration)
    for index, step in enumerate((0, 7, 12, 19)):
        core.place(track, _felt(rng, _note(step, pitch), 0.05, 0.3), index * 0.045, 0.6 + index * 0.13)
    return _room(rng, track)


@sound(PACK, "Soft marimba notes falling quickly", (SET, "collapse", "panel"),
       use_when=("an accordion or section collapses", "details hidden again"))
def soft_collapse(rng, duration=0.62, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    for index, step in enumerate((19, 12, 7, 0)):
        core.place(track, _felt(rng, _note(step, pitch), 0.06, 0.3), index * 0.04, 0.9 - index * 0.12)
    core.place(track, core.lowpass(_knock(rng, 330 * k, 0.01), 1200 * k, 4), 0.17, 0.6)
    return _room(rng, track, 0.35)


# ---------------------------------------------------------------- navigation
@sound(PACK, "Short soft whoosh to the left with a wooden tap", (SET, "back", "navigation"),
       use_when=("going back a screen", "a previous page"))
def soft_back(rng, duration=0.2, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration, stereo=True)
    core.place(track, _panned(_brush(rng, 0.12, 900 * k, 400 * k), -0.5), 0.0, 1.2)
    core.place(track, _panned(_knock(rng, 420 * k, 0.008), -0.3), 0.08, 0.8)
    return _room(rng, track, 0.12)


@sound(PACK, "Short soft whoosh to the right with a wooden tap", (SET, "next", "forward", "navigation"),
       use_when=("going forward to the next screen", "a next step in a flow"))
def soft_next(rng, duration=0.2, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration, stereo=True)
    core.place(track, _panned(_brush(rng, 0.12, 400 * k, 900 * k), 0.5), 0.0, 1.2)
    core.place(track, _panned(_knock(rng, 480 * k, 0.008), 0.3), 0.08, 0.8)
    return _room(rng, track, 0.12)


@sound(PACK, "Soft quick swipe of air passing from left to right", (SET, "swipe", "gesture"),
       use_when=("a card swiped away", "paging through a carousel"))
def soft_swipe(rng, duration=0.3, pitch=0.0):
    k = core.semitones(pitch)
    seconds = 0.26
    position = np.linspace(-0.7, 0.7, core.samples(seconds))
    track = core.blank(duration, stereo=True)
    core.place(track, _panned(_brush(rng, seconds, 350 * k, 1600 * k, 1.2), position), 0.0)
    return _room(rng, track, 0.12)


# ---------------------------------------------------------------- drag and edit
@sound(PACK, "A wooden tap and a soft bubble pop", (SET, "drag", "pick up"),
       use_when=("a drag starts", "an item lifted to be moved"))
def soft_drag_start(rng, duration=0.2, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _knock(rng, 420 * k, 0.01), 0.0, 0.8)
    core.place(track, _pop(rng, 620 * k, 0.02), 0.07, 0.8)
    return _room(rng, track, 0.12)


@sound(PACK, "Soft thud of an item set down on felt, with a small bounce", (SET, "drop", "place"),
       use_when=("a dragged item dropped in place", "a file dropped on a target"))
def soft_drop(rng, duration=0.25, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _knock(rng, 300 * k, 0.016, 1.0), 0.0)
    core.place(track, _knock(rng, 300 * k, 0.006), 0.07, 0.3)
    return _room(rng, core.lowpass(track, 1200 * k, 4), 0.15)  # a dull landing: nothing bright rings on


@sound(PACK, "Soft marimba note and its quieter echo", (SET, "copy", "clipboard"),
       use_when=("text or a link copied", "an item duplicated"))
def soft_copy(rng, duration=0.55, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _felt(rng, _note(19, pitch), 0.06, 0.2), 0.0)
    core.place(track, _felt(rng, _note(19, pitch), 0.06, 0.2), 0.07, 0.45)
    return _room(rng, track, 0.2)


@sound(PACK, "A soft bubble pop sinking down", (SET, "delete", "remove"),
       use_when=("an item deleted", "a message moved to the trash"))
def soft_delete(rng, duration=0.45, pitch=0.0):
    k = core.semitones(pitch)
    seconds = 0.3
    t = core.timeline(seconds)
    sink = core.sine(k * (200 + 350 * np.exp(-t / 0.08)), seconds) * core.decay(seconds, 0.08, 0.003)
    track = core.blank(duration)
    core.place(track, core.edges(sink, 0.0, 0.01), 0.0)
    core.place(track, core.lowpass(_brush(rng, 0.2, 1000 * k, 250 * k, 1.5), 1500), 0.0, 0.1)
    return _room(rng, track, 0.15)


@sound(PACK, "A reversed marimba note sucked into a wooden knock", (SET, "undo", "edit"),
       use_when=("an action undone", "a change reverted"))
def soft_undo(rng, duration=0.3, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _swell(_note(12, pitch), 0.12, 0.14), 0.0, 0.5)
    core.place(track, _knock(rng, 460 * k, 0.01), 0.118)
    return _room(rng, track, 0.15)


# ---------------------------------------------------------------- messages
@sound(PACK, "Soft quick whoosh ending in a light pop", (SET, "send", "message"),
       use_when=("a message sent", "a post submitted"))
def soft_send(rng, duration=0.42, pitch=0.0):
    k = core.semitones(pitch)
    seconds = 0.3
    track = core.blank(duration, stereo=True)
    core.place(track, _panned(_brush(rng, seconds, 350 * k, 1800 * k), np.linspace(0, 0.5, core.samples(seconds))),
               0.0, 1.2)
    core.place(track, _panned(_pop(rng, 620 * k), 0.4), 0.26, 1.2)
    return _room(rng, track, 0.15)


@sound(PACK, "A chat message pop with a soft marimba note", (SET, "receive", "message"),
       use_when=("a chat message arrives", "a reply comes in"))
def soft_receive(rng, duration=0.6, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _pop(rng, 520 * k), 0.0, 0.8)
    core.place(track, _felt(rng, _note(7, pitch), 0.07), 0.07)
    return _room(rng, track)


# ---------------------------------------------------------------- feedback
@sound(PACK, "Two warm marimba-like notes rising a fifth, a gentle notification", (SET, "notification", "alert"),
       use_when=("a new notification", "a reminder appears"))
def soft_notify(rng, duration=1.0, pitch=0.0):
    track = core.blank(duration)
    core.place(track, _felt(rng, _note(12, pitch), 0.1, 0.5), 0.0, 0.8)
    core.place(track, _felt(rng, _note(19, pitch), 0.12, 0.5), 0.13)
    return _room(rng, track, 0.35)


@sound(PACK, "Three warm marimba-like notes climbing, a soft success chime", (SET, "success", "positive"),
       use_when=("a task completed", "a form saved"))
def soft_success(rng, duration=1.0, pitch=0.0):
    track = core.blank(duration)
    for index, (step, tau) in enumerate(((0, 0.08), (7, 0.08), (12, 0.11))):
        core.place(track, _felt(rng, _note(step, pitch), tau, 0.5), index * 0.07, 0.7 + index * 0.15)
    core.place(track, _felt(rng, _note(16, pitch), 0.11, 0.3), 0.14, 0.35)
    return _room(rng, track, 0.35)


@sound(PACK, "Two low dull marimba notes falling", (SET, "error", "negative"),
       use_when=("a form fails to submit", "an action that is not allowed"))
def soft_error(rng, duration=0.75, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _felt(rng, _note(-5, pitch), 0.05, 0.2), 0.0)
    core.place(track, _knock(rng, 300 * k, 0.012), 0.0, 0.4)
    core.place(track, _felt(rng, _note(-9, pitch), 0.07, 0.2), 0.13)
    core.place(track, _knock(rng, 260 * k, 0.012), 0.13, 0.4)
    return _room(rng, track, 0.35)


@sound(PACK, "A soft marimba note played twice, a gentle caution", (SET, "warning", "caution"),
       use_when=("a risky action needs attention", "a low battery or limit reached"))
def soft_warning(rng, duration=0.55, pitch=0.0):
    track = core.blank(duration)
    for at in (0.0, 0.14):
        core.place(track, _felt(rng, _note(9, pitch), 0.05, 0.4), at)
    return _room(rng, track)


@sound(PACK, "Tiny soft wooden tick for a progress step", (SET, "loading", "progress", "tick"),
       use_when=("a progress step while loading", "a timer counting"))
def soft_loading_tick(rng, duration=0.1, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _felt(rng, _note(24, pitch), 0.012, 0.2), 0.0)
    core.place(track, _knock(rng, 900 * k, 0.003), 0.0, 0.3)
    return _room(rng, track, 0.08)


@sound(PACK, "Warm rolled chord of soft marimba notes, a task finished", (SET, "complete", "positive"),
       use_when=("an upload or download finished", "all steps of a flow done"))
def soft_complete(rng, duration=1.4, pitch=0.0):
    track = core.blank(duration)
    for index, step in enumerate((0, 7, 12, 16, 19)):
        core.place(track, _felt(rng, _note(step, pitch), 0.16, 0.4), index * 0.04, 0.5 + index * 0.08)
    return _room(rng, track, 0.45)


@sound(PACK, "A wooden knock and a soft marimba note", (SET, "unlock", "security"),
       use_when=("a screen or item unlocked", "access granted"))
def soft_unlock(rng, duration=0.55, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _knock(rng, 380 * k, 0.01), 0.0)
    core.place(track, _brush(rng, 0.08, 700 * k, 300 * k), 0.02, 0.8)
    core.place(track, _felt(rng, _note(12, pitch), 0.05), 0.07, 0.7)
    return _room(rng, track, 0.35)


@sound(PACK, "Soft marimba note closing onto two muted wooden knocks", (SET, "lock", "security"),
       use_when=("a screen or item locked", "a secure mode turned on"))
def soft_lock(rng, duration=0.28, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, _felt(rng, _note(7, pitch), 0.03, 0.2), 0.0, 0.6)
    core.place(track, _knock(rng, 330 * k, 0.012), 0.05)
    core.place(track, _knock(rng, 300 * k, 0.01), 0.09, 0.6)
    return _room(rng, track, 0.15)


@sound(PACK, "Tiny dull wooden tick of a scroll wheel", (SET, "scroll", "tick", "detent"),
       use_when=("scrolling a list one step", "a picker wheel turning"))
def soft_scroll_tick(rng, duration=0.04, pitch=0.0):
    k = core.semitones(pitch)
    track = core.blank(duration)
    core.place(track, core.lowpass(_knock(rng, 700 * k, 0.003, 1.0), 2400), 0.0)
    return track
