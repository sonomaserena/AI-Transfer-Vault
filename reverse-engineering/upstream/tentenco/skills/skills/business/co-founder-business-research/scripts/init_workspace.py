#!/usr/bin/env python3
"""Create empty business-research registers without overwriting a workspace."""

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path


def currency_code(value):
    value = value.upper()
    if not re.fullmatch(r"[A-Z]{3}", value):
        raise argparse.ArgumentTypeError("currency must be a three-letter code")
    return value


def workspace_files(name, business_type, locale, currency):
    created_at = datetime.now(timezone.utc).isoformat()
    project = {
        "schema_version": 1,
        "name": name,
        "business_type": business_type,
        "locale": locale,
        "currency": currency,
        "created_at": created_at,
        "stage": "research",
        "market": {"initial": None, "expansion_sequence": None, "status": "open"},
        "budget": {"confirmed_total": None, "proposed_allocations": []},
        "authorizations": [],
        "validation_criteria": [],
    }
    records = {
        "project": project,
        "sources": [],
        "claims": [],
        "offers": [],
        "assets": [],
        "experiments": [],
        "tasks": [],
        "decisions": [],
        "financial": {"schema_version": 1, "currency": currency, "scenarios": []},
        "state": {
            "schema_version": 1,
            "revision": 0,
            "notes": "",
            "task_overrides": {},
            "financial_overrides": {},
        },
        "metrics": {"schema_version": 1, "source_status": "not_connected", "periods": []},
    }
    if business_type in {"physical", "hybrid"}:
        records["suppliers"] = []
    files = {
        f"data/{key}.json": json.dumps(value, ensure_ascii=False, indent=2) + "\n"
        for key, value in records.items()
    }
    assets = Path(__file__).resolve().parents[1] / "assets"
    files["research/business-brief.md"] = (assets / "business-brief.md").read_text(encoding="utf-8")
    files["HANDOFF.md"] = (assets / "handoff.md").read_text(encoding="utf-8")
    files["README.md"] = (
        f"# {name}\n\n"
        "Business research workspace initialized with empty registers.\n\n"
        "Start with `research/business-brief.md`, record actual sources and decisions, "
        "then build the Dashboard from the evidence. No market, budget, customer, supplier, "
        "revenue, authorization, or completed task is implied by these files.\n\n"
        "Canonical records live in `data/`; user state is separate from research. "
        "Keep evidence in `research/evidence/`, source code in `src/`, and generated "
        "deliverables in `deliverables/`. Update `HANDOFF.md` when work changes.\n\n"
        "The initializer does not install a frontend framework or overwrite existing work. "
        "Add opening, build, and verification commands here after implementing them.\n"
    )
    return files


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="new or empty project directory")
    parser.add_argument("--name", required=True, help="working project name")
    parser.add_argument("--business-type", choices=["physical", "software", "service", "hybrid", "undecided"], default="undecided")
    parser.add_argument("--locale", default="en", help="output language preference, e.g. zh-TW")
    parser.add_argument("--currency", type=currency_code, help="omit while the currency is unknown")
    parser.add_argument("--dry-run", action="store_true", help="list planned files without writing")
    args = parser.parse_args(argv)
    name = args.name.strip()
    if not name or any(c in name for c in "\r\n"):
        parser.error("name must be a nonempty single line")
    destination = args.destination.expanduser()
    if destination.is_symlink():
        parser.error("destination must not be a symbolic link")
    if destination.exists() and (not destination.is_dir() or any(destination.iterdir())):
        parser.error("destination is not empty; update the existing project instead")
    try:
        files = workspace_files(name, args.business_type, args.locale, args.currency)
        folders = ["research/evidence", "operations", "marketing", "src", "deliverables"]
        if args.business_type in {"physical", "hybrid"}:
            folders += ["brand", "sourcing"]
        result = {"destination": str(destination.absolute()), "files": sorted(files), "folders": folders, "dry_run": args.dry_run}
        if not args.dry_run:
            destination.mkdir(parents=True, exist_ok=True)
            for folder in folders:
                (destination / folder).mkdir(parents=True, exist_ok=True)
            for relative, content in files.items():
                path = destination / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                # Exclusive creation protects files even if another process added one.
                with path.open("x", encoding="utf-8") as output:
                    output.write(content)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except OSError as error:
        print(f"Initialization stopped: {error}. Existing files were not overwritten.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
