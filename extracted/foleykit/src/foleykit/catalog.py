"""catalog.json: one record per sound, the source for every distribution."""
from __future__ import annotations

import re

import numpy as np

from . import core
from .registry import CATALOGUE, names, render

LICENSE = "CC0-1.0"


def timing(audio: np.ndarray) -> dict:
    """Where the sound starts, peaks and ends, in seconds, from a 5 ms envelope."""
    mono = np.abs(audio).max(axis=1)
    hop = core.samples(0.005)
    frames = np.array([c.max() for c in np.array_split(mono, max(len(mono) // hop, 1))])
    top = frames.max()
    times = np.arange(len(frames)) * len(mono) / len(frames) / core.SR
    above = np.flatnonzero(frames > top * 10 ** (-30 / 20))
    tail = np.flatnonzero(frames > top * 10 ** (-50 / 20))
    return {
        "onset": round(float(times[above[0]]), 3),
        "peak": round(float(times[int(frames.argmax())]), 3),
        "end": round(float(times[tail[-1]] + len(mono) / len(frames) / core.SR), 3),
    }


def record(name: str, audio: np.ndarray | None = None) -> dict:
    """The catalogue entry of one sound, measured on its default render (seamless for loops)."""
    entry = CATALOGUE[name]
    if audio is None:
        audio = render(name, loop=entry.loopable)
    return {
        "id": name,
        "pack": entry.pack,
        "description": entry.summary,
        "use_when": list(entry.use_when),
        "tags": list(entry.tags),
        "seconds": round(len(audio) / core.SR, 3),
        # a loop has no moment to align: it plays from 0 to its full length
        **({"onset": 0.0, "peak": None, "end": round(len(audio) / core.SR, 3)} if entry.loopable else timing(audio)),
        "lufs": round(core.loudness(audio), 1),
        "loop": entry.loopable,
        "params": {k: v for k, v in entry.defaults.items()},
        "license": LICENSE,
    }


def search(query: str, pack: str | None = None, limit: int = 10) -> list[str]:
    """Sound ids ranked by how many query words appear in their id, description, tags and use_when.

    A word matches the start of a word in the text, so "click" finds "clicks" and "clicking".
    Words in the id and tags count double.
    """
    words = [w for w in re.findall(r"[a-z0-9]+", query.lower()) if w not in _STOP]
    scored = []
    for name in names(pack):
        entry = CATALOGUE[name]
        strong = set(re.findall(r"[a-z0-9]+", " ".join((name, *entry.tags)).lower()))
        weak = set(re.findall(r"[a-z0-9]+", " ".join((entry.summary, *entry.use_when)).lower()))
        score = 0
        for w in words:
            if any(t.startswith(w) for t in strong):
                score += 2
            elif any(t.startswith(w) for t in weak):
                score += 1
        if score:
            scored.append((-score, name))
    return [name for _, name in sorted(scored)[:limit]]


_STOP = {"a", "an", "the", "of", "for", "and", "or", "with", "to", "in", "on", "sound", "sounds", "effect", "sfx"}


def build(pack: str | None = None) -> list[dict]:
    return [record(name) for name in names(pack)]
