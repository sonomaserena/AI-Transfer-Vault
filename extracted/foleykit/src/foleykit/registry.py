"""The catalogue: every sound is a recipe registered under `pack.name`."""
from __future__ import annotations

import inspect
import zlib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

import numpy as np
import soundfile

from . import core


@dataclass(frozen=True)
class Sound:
    name: str
    pack: str
    summary: str
    recipe: Callable
    tags: tuple[str, ...] = ()
    loopable: bool = False
    defaults: dict = field(default_factory=dict)
    use_when: tuple[str, ...] = ()
    preset: dict = field(default_factory=dict)

    @property
    def id(self) -> str:
        return f"{self.pack}.{self.name}"


CATALOGUE: dict[str, Sound] = {}
LOOP_OVERLAP = 1.5
TARGET_LUFS = -16.0


def _add(entry: Sound) -> None:
    if entry.id in CATALOGUE:
        raise ValueError(f"{entry.id} is registered twice")
    CATALOGUE[entry.id] = entry


def sound(pack: str, summary: str, tags: tuple[str, ...] = (), loopable: bool = False, use_when: tuple[str, ...] = ()):
    """Register a recipe. The first argument of a recipe is always the random generator."""

    def register(recipe: Callable) -> Callable:
        parameters = list(inspect.signature(recipe).parameters.values())[1:]
        defaults = {p.name: p.default for p in parameters}
        _add(Sound(recipe.__name__, pack, summary, recipe, tags, loopable, defaults, use_when))
        return recipe

    return register


def variant(pack: str, name: str, recipe: Callable, summary: str, tags: tuple[str, ...] = (),
            use_when: tuple[str, ...] = (), loopable: bool = False, **preset):
    """Register a second sound made by the same recipe with other settings.

    Use it only when the settings make a sound people hear as different, not
    for another seed of the same thing.
    """
    parameters = list(inspect.signature(recipe).parameters.values())[1:]
    defaults = {p.name: p.default for p in parameters}
    unknown = set(preset) - set(defaults)
    if unknown:
        raise TypeError(f"{pack}.{name}: {recipe.__name__} has no parameter {sorted(unknown)}")
    defaults.update(preset)
    _add(Sound(name, pack, summary, recipe, tags, loopable, defaults, use_when, dict(preset)))


def names(pack: str | None = None) -> list[str]:
    return sorted(k for k, v in CATALOGUE.items() if pack is None or v.pack == pack)


def packs() -> list[str]:
    return sorted({v.pack for v in CATALOGUE.values()})


def render(name: str, seed: int = 0, loop: bool = False, peak_db: float = -1.0, lufs: float | None = TARGET_LUFS,
           **params) -> np.ndarray:
    """Synthesise a sound. The same name, seed and parameters give identical audio.

    Every sound is set to `lufs` (momentary maximum) unless that would push its
    true peak above `peak_db`. Pass lufs=None to normalise by peak only.
    """
    if name not in CATALOGUE:
        raise KeyError(f"unknown sound {name!r}; see foleykit.names()")
    entry = CATALOGUE[name]
    unknown = set(params) - set(entry.defaults)
    if unknown:
        raise TypeError(f"{name} has no parameter {sorted(unknown)}; it takes {sorted(entry.defaults)}")
    if loop and not entry.loopable:
        raise ValueError(f"{name} is a one-shot and cannot loop")
    params = {**entry.preset, **params}
    rng = np.random.default_rng([seed, zlib.crc32(name.encode())])
    if loop:
        duration = params.get("duration", entry.defaults["duration"])
        params["duration"] = duration + LOOP_OVERLAP
        audio = core.loop(core.stereo(entry.recipe(rng, **params)), LOOP_OVERLAP)
        return core.finish(audio, peak_db, seamless=True, lufs=lufs)
    return core.finish(entry.recipe(rng, **params), peak_db, lufs=lufs)


def save(audio: np.ndarray, path: str | Path) -> Path:
    """Write 24-bit audio. The file type follows the extension (.wav, .flac, .ogg)."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    subtype = "PCM_24" if path.suffix.lower() in {".wav", ".flac"} else None
    soundfile.write(path, audio, core.SR, subtype=subtype)
    return path
