"""Render every sound as 24-bit WAV and pack them for a GitHub release (not stored in git).

    dist/foleykit-sounds-<version>.zip
        <pack>/<name>.wav   default render; loops are seamless
        catalog.json
        LICENSE-SOUNDS.md

Run: python scripts/build_release.py
"""
from __future__ import annotations

import json
import zipfile
from pathlib import Path

import foleykit
from foleykit import CATALOGUE, names, render, save
from foleykit.catalog import record

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    folder = ROOT / "dist" / f"foleykit-sounds-{foleykit.__version__}"
    records = []
    for name in names():
        entry = CATALOGUE[name]
        audio = render(name, loop=entry.loopable)
        save(audio, folder / entry.pack / f"{entry.name}.wav")
        records.append(record(name, audio) | {"file": f"{entry.pack}/{entry.name}.wav"})
        print(name, flush=True)
    (folder / "catalog.json").write_text(json.dumps({"version": foleykit.__version__, "sounds": records}, indent=1) + "\n",
                                         encoding="utf8")
    (folder / "LICENSE-SOUNDS.md").write_text((ROOT / "LICENSE-SOUNDS.md").read_text(encoding="utf8"), encoding="utf8")
    target = folder.parent / f"{folder.name}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for file in sorted(folder.rglob("*")):
            if file.is_file():
                archive.write(file, file.relative_to(folder.parent))
    print(f"{target.relative_to(ROOT)}: {len(records)} sounds, {target.stat().st_size / 1e6:.0f} MB")


if __name__ == "__main__":
    main()
