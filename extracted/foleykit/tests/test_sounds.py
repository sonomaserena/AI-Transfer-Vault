"""Checks every recipe can be measured for. A person still has to listen to them."""
import numpy as np
import pytest

import foleykit
from foleykit import CATALOGUE, SR, names, render

ALL = names()
LOOPS = [n for n in ALL if CATALOGUE[n].loopable]
TARGETS = {"ui": 100, "nature": 100, "mecha": 100, "trailer": 10}
# recipes tuned to sound the same on every seed (change `pitch` instead)
TUNED = {"toggle", "notify", "success", "level_up", "coin", "pop", "sub_drop", "force_hum"}


def spectral_centroid(audio):
    mono = audio.mean(axis=1)
    power = np.abs(np.fft.rfft(mono)) ** 2
    freqs = np.fft.rfftfreq(len(mono), 1 / SR)
    return float((freqs * power).sum() / power.sum())


@pytest.fixture(scope="module")
def rendered():
    return {name: render(name) for name in ALL}


def profile(audio):
    """Spectrum in 24 log bands (dB re total), loudness over 20 time slices (dB re max), length."""
    mono = audio.mean(axis=1)
    power = np.abs(np.fft.rfft(mono)) ** 2
    freqs = np.fft.rfftfreq(len(mono), 1 / SR)
    edges = np.geomspace(50, 16000, 25)
    bands = np.array([power[(freqs >= lo) & (freqs < hi)].sum() for lo, hi in zip(edges[:-1], edges[1:])]) + 1e-12
    envelope = np.array([np.sqrt((c ** 2).mean()) for c in np.array_split(mono, 20)]) + 1e-9
    return (10 * np.log10(bands / bands.sum()),
            np.maximum(20 * np.log10(envelope / envelope.max()), -60), len(mono) / SR)


def distinct(a, b):
    """Different enough to be a separate sound, not another take: a seed changes these by < 1 dB."""
    (band_a, env_a, len_a), (band_b, env_b, len_b) = profile(a), profile(b)
    return (np.abs(band_a - band_b).mean() >= 4.0 or np.abs(env_a - env_b).mean() >= 2.0
            or max(len_a, len_b) / min(len_a, len_b) >= 1.3)


def test_catalogue_size():
    for pack, target in TARGETS.items():
        assert len(names(pack)) >= target, f"{pack}: {len(names(pack))} of {target}"


@pytest.mark.parametrize("name", ALL)
def test_metadata(name):
    entry = CATALOGUE[name]
    assert entry.summary and entry.summary[0].isupper() and not entry.summary.endswith(".")
    assert entry.tags and entry.use_when
    assert all(u and u == u.strip() for u in entry.use_when)


RECIPES = sorted({CATALOGUE[n].recipe.__module__ + "." + CATALOGUE[n].recipe.__name__ for n in ALL})


@pytest.mark.parametrize("recipe", RECIPES)
def test_variants_are_distinct(rendered, recipe):
    """Sounds made by one recipe must differ by more than a new seed would."""
    group = [n for n in ALL if CATALOGUE[n].recipe.__module__ + "." + CATALOGUE[n].recipe.__name__ == recipe]
    for i, a in enumerate(group):
        for b in group[i + 1:]:
            assert distinct(rendered[a], rendered[b]), f"{a} and {b} sound like takes of one sound"


@pytest.mark.parametrize("name", ALL)
def test_signal_is_healthy(rendered, name):
    audio = rendered[name]
    assert audio.ndim == 2 and audio.shape[1] == 2
    assert np.isfinite(audio).all()
    assert np.abs(audio).max() <= 0.9
    assert foleykit.core.true_peak(audio) <= 10 ** (-0.9 / 20)
    assert np.sqrt((audio ** 2).mean()) > 0.001


@pytest.mark.parametrize("name", ALL)
def test_ends_without_a_click(rendered, name):
    assert np.abs(rendered[name][-8:]).max() < 0.02


@pytest.mark.parametrize("name", ALL)
def test_seed_is_repeatable(rendered, name):
    assert np.array_equal(rendered[name], render(name))


@pytest.mark.parametrize("name", [n for n in ALL if CATALOGUE[n].recipe.__name__ not in TUNED])
def test_seeds_differ(name, rendered):
    other = render(name, seed=1)
    size = min(len(other), len(rendered[name]))
    assert not np.array_equal(rendered[name][:size], other[:size])


@pytest.mark.parametrize("name", LOOPS)
def test_loop_has_no_seam(name):
    audio = render(name, loop=True)
    expected = CATALOGUE[name].defaults["duration"]
    assert abs(len(audio) / SR - expected) < 0.01
    steps = np.abs(np.diff(audio, axis=0))
    seam = np.abs(audio[0] - audio[-1]).max()
    assert seam <= np.quantile(steps, 0.9999)


@pytest.mark.parametrize(
    "name,low,high",
    [
        ("trailer.sub_drop", 0, 160),
        ("mecha.force_hum", 0, 500),
        ("nature.thunder", 0, 500),
        ("ui.coin", 1200, 8000),
        ("mecha.sonar_ping", 700, 2000),
        ("nature.crickets", 1000, 6000),
    ],
)
def test_energy_sits_where_it_should(rendered, name, low, high):
    assert low <= spectral_centroid(rendered[name]) <= high


def test_duration_parameter():
    assert abs(len(render("trailer.whoosh", duration=2.0)) / SR - 2.0) < 0.3


def test_bad_names_are_reported():
    with pytest.raises(KeyError):
        render("nope.nothing")
    with pytest.raises(TypeError):
        render("trailer.whoosh", colour=1)
    with pytest.raises(ValueError):
        render("ui.click", loop=True)


def test_save_writes_a_readable_file(tmp_path):
    import soundfile

    path = foleykit.save(render("ui.click"), tmp_path / "click.wav")
    audio, rate = soundfile.read(path)
    assert rate == SR and audio.shape[1] == 2
