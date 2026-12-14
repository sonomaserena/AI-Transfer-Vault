"""Command line: list the catalogue, render one sound, or export everything."""
from __future__ import annotations

import argparse
import ast
import json
from pathlib import Path

from . import CATALOGUE, __version__, names, render, save
from .registry import packs


def _value(text: str):
    try:
        return ast.literal_eval(text)
    except (ValueError, SyntaxError):
        return text


def _line(name: str) -> str:
    entry = CATALOGUE[name]
    return f"{name:32}{entry.summary}" + (" [loop]" if entry.loopable else "")


def _list(args) -> None:
    for name in names(args.pack):
        if args.tag is None or args.tag in CATALOGUE[name].tags:
            print(_line(name))


def _find(args) -> None:
    from .catalog import search

    found = search(" ".join(args.words), args.pack, args.limit)
    if not found:
        raise SystemExit("no sound matches; try fewer or other words, or `foleykit list`")
    for name in found:
        print(_line(name))
        print(f"{'':32}use when: {'; '.join(CATALOGUE[name].use_when)}")


def _render(args) -> None:
    params = dict(item.split("=", 1) for item in args.set)
    params = {key: _value(value) for key, value in params.items()}
    for offset in range(args.variations):
        seed = args.seed + offset
        audio = render(args.name, seed=seed, loop=args.loop, **params)
        target = Path(args.out or f"{args.name}.wav")
        if args.variations > 1:
            target = target.with_name(f"{target.stem}_{seed}{target.suffix}")
        print(save(audio, target))


def _export(args) -> None:
    for name in names(args.pack):
        entry = CATALOGUE[name]
        for seed in range(args.variations):
            folder = Path(args.out) / entry.pack
            print(save(render(name, seed=seed), folder / f"{entry.name}_{seed}.wav"))


def _catalog(args) -> None:
    from .catalog import build

    records = build(args.pack)
    text = json.dumps({"version": __version__, "sounds": records}, indent=1, ensure_ascii=False)
    if args.out:
        Path(args.out).write_text(text + "\n", encoding="utf8")
        print(f"{args.out}: {len(records)} sounds")
    else:
        print(text)


def main() -> None:
    parser = argparse.ArgumentParser(prog="foleykit", description="Sound effects written as code.")
    commands = parser.add_subparsers(dest="command", required=True)

    listing = commands.add_parser("list", help="show available sounds")
    listing.add_argument("--pack", choices=packs())
    listing.add_argument("--tag", help="only sounds with this tag, e.g. glass, loop, robot")
    listing.set_defaults(run=_list)

    find = commands.add_parser("find", help="search descriptions, tags and use cases")
    find.add_argument("words", nargs="+")
    find.add_argument("--pack", choices=packs())
    find.add_argument("--limit", type=int, default=8)
    find.set_defaults(run=_find)

    one = commands.add_parser("render", help="render one sound to a file")
    one.add_argument("name")
    one.add_argument("--seed", type=int, default=0)
    one.add_argument("--variations", type=int, default=1)
    one.add_argument("--loop", action="store_true", help="make a seamless loop")
    one.add_argument("--set", action="append", default=[], metavar="KEY=VALUE", help="override a parameter")
    one.add_argument("--out")
    one.set_defaults(run=_render)

    everything = commands.add_parser("export", help="render the whole catalogue")
    everything.add_argument("--pack", choices=packs())
    everything.add_argument("--variations", type=int, default=1)
    everything.add_argument("--out", default="sounds")
    everything.set_defaults(run=_export)

    catalog = commands.add_parser("catalog", help="write catalog.json: description, timing and loudness of every sound")
    catalog.add_argument("--pack", choices=packs())
    catalog.add_argument("--out")
    catalog.set_defaults(run=_catalog)

    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
