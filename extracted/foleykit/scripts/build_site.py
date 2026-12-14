"""Build every distribution from the catalogue into site/ (served as the web site).

    site/index.html       listening page
    site/catalog.json     one record per sound: description, use_when, timing, loudness
    site/audio/*.mp3      one preview per sound (loops are seamless)
    site/r/*.json         shadcn registry: `npx shadcn add <SITE>/r/ui-click.json`
    site/skill.zip        agent skill: SKILL.md + catalog.json

Needs ffmpeg and Node (npx). Set FOLEYKIT_SITE to the public URL the site is served from.
Run: python scripts/build_site.py [--only ui.click ui.pop]   (--only: a quick partial build)
"""
from __future__ import annotations

import argparse
import base64
import html
import json
import os
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

import numpy as np

import foleykit
from foleykit import CATALOGUE, names, render, save
from foleykit.catalog import record
from foleykit.registry import packs

ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = ROOT / "scripts" / "templates"
OUT = ROOT / "site"
BUILD = ROOT / "build" / "registry"
PROJECT = "foleykit"
SITE = os.environ.get("FOLEYKIT_SITE", "http://localhost:8000").rstrip("/")
REPO = os.environ.get("FOLEYKIT_REPO", "https://github.com/rudqlsdla/foleykit")
INLINE_SECONDS = 3.0  # shorter sounds are embedded in the code; longer ones are fetched from the site
TITLES = {"ui": "Interface", "nature": "Nature and ambience", "mecha": "Machines, metal and sci-fi",
          "trailer": "Film and trailer"}
UI_SETS = ("soft", "glass", "mechanical")


def item_name(sound_id: str) -> str:
    return sound_id.replace(".", "-").replace("_", "-")


def camel(sound_id: str) -> str:
    words = re.split(r"[._]", sound_id)
    return words[0] + "".join(w.capitalize() for w in words[1:])


def mp3(audio: np.ndarray, target: Path) -> Path:
    with tempfile.TemporaryDirectory() as folder:
        wav = save(audio, Path(folder) / "x.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", wav, "-b:a", "128k", target], check=True)
    return target


def peaks(audio: np.ndarray, points: int = 120) -> list[float]:
    mono = np.abs(audio).max(axis=1)
    return [round(float(c.max()), 3) for c in np.array_split(mono, points)]


# ------------------------------------------------------------------ shadcn registry
def registry(records: list[dict]) -> None:
    if BUILD.exists():
        shutil.rmtree(BUILD)
    lib = BUILD / "registry" / PROJECT / "lib"
    (lib / "sounds").mkdir(parents=True)
    (BUILD / "registry" / PROJECT / "hooks").mkdir(parents=True)
    shutil.copy(TEMPLATES / "player.ts", lib / f"{PROJECT}-player.ts")
    shutil.copy(TEMPLATES / "use-sound.ts", BUILD / "registry" / PROJECT / "hooks" / "use-sound.ts")
    player = f"{SITE}/r/{PROJECT}-player.json"
    items = [
        {"name": f"{PROJECT}-player", "type": "registry:lib", "title": "Sound player",
         "description": "Plays foleykit sounds with the Web Audio API. No dependencies.",
         "files": [{"path": f"registry/{PROJECT}/lib/{PROJECT}-player.ts", "type": "registry:lib"}]},
        {"name": "use-sound", "type": "registry:hook", "title": "useSound",
         "description": "React hook: preload a foleykit sound and play or stop it.",
         "registryDependencies": [player],
         "files": [{"path": f"registry/{PROJECT}/hooks/use-sound.ts", "type": "registry:hook"}]},
    ]
    for r in records:
        name = item_name(r["id"])
        sound = {k: r[k] for k in ("id", "seconds", "loop", "onset", "peak", "end", "lufs")}
        if r["src_inline"]:
            sound["src"] = r["src_inline"]
        else:
            sound["src"] = f"{SITE}/{r['audio']}"
        body = ",\n".join(f"  {k}: {json.dumps(sound[k])}" for k in ("id", "src", "seconds", "loop", "onset", "peak", "end", "lufs"))
        code = (f'import type {{ Sound }} from "@/registry/{PROJECT}/lib/{PROJECT}-player"\n\n'
                f"/** {r['description']}. CC0. */\nexport const {camel(r['id'])}: Sound = {{\n{body},\n}}\n")
        (lib / "sounds" / f"{name}.ts").write_text(code, encoding="utf8")
        items.append({"name": name, "type": "registry:lib", "title": r["id"], "description": r["description"],
                      "registryDependencies": [player], "categories": [r["pack"], *r["tags"]],
                      "files": [{"path": f"registry/{PROJECT}/lib/sounds/{name}.ts", "type": "registry:lib"}]})
    groups = {pack: [r for r in records if r["pack"] == pack] for pack in sorted({r["pack"] for r in records})}
    groups.update({f"ui-{s}": [r for r in records if r["pack"] == "ui" and s in r["tags"]] for s in UI_SETS})
    for group, members in groups.items():
        if members:
            items.append({"name": f"{group}-all", "type": "registry:lib", "title": f"All {group} sounds",
                          "description": f"Every sound in {group} ({len(members)}).",
                          "registryDependencies": [f"{SITE}/r/{item_name(r['id'])}.json" for r in members]})
    manifest = {"$schema": "https://ui.shadcn.com/schema/registry.json", "name": PROJECT, "homepage": SITE, "items": items}
    (BUILD / "registry.json").write_text(json.dumps(manifest, indent=1), encoding="utf8")
    subprocess.run(["npx", "-y", "shadcn@3.5.0", "build", "registry.json", "-o", str(OUT / "r")], cwd=BUILD, check=True,
                   stdout=subprocess.DEVNULL)


# ------------------------------------------------------------------ agent skill
def skill(records: list[dict]) -> None:
    folder = ROOT / "build" / "skill" / f"{PROJECT}-sounds"
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    rows, index = ["# Catalogue", "", "s = length in seconds, peak = seconds to the loudest moment."], []
    for pack in sorted({r["pack"] for r in records}):
        members = [r for r in records if r["pack"] == pack]
        tags = {}
        for r in members:
            for t in r["tags"]:
                tags[t] = tags.get(t, 0) + 1
        common = ", ".join(t for t, _ in sorted(tags.items(), key=lambda kv: -kv[1])[:12])
        index.append(f"- `{pack}` ({len(members)}, {sum(r['loop'] for r in members)} loops): {common}")
        rows.append(f"\n## {pack}\n\n| id | sounds like | use when | s | peak | loop |\n|---|---|---|---|---|---|")
        for r in members:
            rows.append(f"| `{r['id']}` | {r['description']} | {'; '.join(r['use_when'])} | {r['seconds']} | "
                        f"{'' if r['peak'] is None else r['peak']} | {'yes' if r['loop'] else ''} |")
    text = (TEMPLATES / "SKILL.md").read_text(encoding="utf8")
    text = text.replace("__COUNT__", str(len(records))).replace("__REPO__", REPO).replace("__SITE__", SITE)
    text = text.replace("__INDEX__", "\n".join(index))
    (folder / "SKILL.md").write_text(text, encoding="utf8")
    (folder / "catalog.md").write_text("\n".join(rows) + "\n", encoding="utf8")
    (folder / "catalog.json").write_text((OUT / "catalog.json").read_text(encoding="utf8"), encoding="utf8")
    with zipfile.ZipFile(OUT / "skill.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for file in folder.iterdir():
            archive.write(file, f"{PROJECT}-sounds/{file.name}")


# ------------------------------------------------------------------ listening page
def page(records: list[dict]) -> None:
    sections = []
    for pack in packs():
        cards = []
        for r in (r for r in records if r["pack"] == pack):
            tags = "".join(f"<li>{html.escape(t)}</li>" for t in r["tags"] + (["loop"] if r["loop"] else []))
            command = f"npx shadcn add {SITE}/r/{item_name(r['id'])}.json"
            search = html.escape(" ".join([r["id"], r["description"], *r["tags"], *r["use_when"]]).lower())
            cards.append(
                f'<article class="sound" data-src="{html.escape(r["audio"])}" data-peaks="{json.dumps(r["peaks"])}" '
                f'data-search="{search}">\n'
                f'  <button class="play" type="button" aria-label="Play {html.escape(r["id"])}">&#9654;</button>\n'
                f'  <div class="info"><h3>{html.escape(r["id"])}</h3><p>{html.escape(r["description"])}</p>'
                f'<ul>{tags}</ul></div>\n'
                f'  <canvas width="360" height="56" aria-hidden="true"></canvas>\n'
                f'  <code>{html.escape(command)}</code>\n</article>')
        sections.append(f'<section id="{pack}"><h2>{TITLES.get(pack, pack)} '
                        f'<span>{len(cards)}</span></h2>\n' + "\n".join(cards) + "\n</section>")
    nav = "".join(f'<a href="#{p}">{TITLES.get(p, p)}</a>' for p in packs())
    out = (TEMPLATES / "index.html").read_text(encoding="utf8")
    out = out.replace("__SECTIONS__", "\n".join(sections)).replace("__COUNT__", str(len(records)))
    out = out.replace("__NAV__", nav).replace("__SITE__", SITE).replace("__REPO__", REPO)
    (OUT / "index.html").write_text(out, encoding="utf8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", nargs="*", help="sound ids, for a quick partial build")
    args = parser.parse_args()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "audio").mkdir(parents=True)
    records = []
    for name in args.only or names():
        entry = CATALOGUE[name]
        audio = render(name, loop=entry.loopable)
        r = record(name, audio)
        target = mp3(audio, OUT / "audio" / f"{name}.mp3")
        r["audio"] = f"audio/{target.name}"
        r["peaks"] = peaks(audio)
        inline = not r["loop"] and r["seconds"] <= INLINE_SECONDS
        r["src_inline"] = "data:audio/mpeg;base64," + base64.b64encode(target.read_bytes()).decode() if inline else None
        records.append(r)
        print(f"{name:34} {r['seconds']:6.2f} s {r['lufs']:6.1f} LUFS", flush=True)
    public = [{k: v for k, v in r.items() if k not in ("peaks", "src_inline")} for r in records]
    (OUT / "catalog.json").write_text(json.dumps({"version": foleykit.__version__, "site": SITE, "sounds": public},
                                                 indent=1) + "\n", encoding="utf8")
    page(records)
    skill(public)
    registry(records)
    size = sum(f.stat().st_size for f in OUT.rglob("*") if f.is_file())
    print(f"site/: {len(records)} sounds, {size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
