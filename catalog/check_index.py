#!/usr/bin/env python3
"""Read-only check for new/changed source files since the discovery audit."""
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])

manifest = json.loads((ROOT / "catalog/index/manifest.json").read_text(encoding="utf-8"))
registry = json.loads((ROOT / "catalog/registry.json").read_text(encoding="utf-8"))
baseline = manifest["audited_source_commit"]

def is_source(path):
    return not (path.startswith(("catalog/", ".github/", "library/")) or path in {"README.md", "AGENTS.md", "CLAUDE.md"})

try:
    changes = [p.decode("utf-8", "surrogateescape") for p in git("diff", "--no-renames", "--name-only", "-z", baseline, "HEAD").split(b"\0") if p]
    # A collection review advances only its own directory's baseline.
    for audit in manifest.get("supplemental_audits", []):
        prefix = audit["path"] + "/"
        changes = [p for p in changes if not p.startswith(prefix)]
        delta = git("diff", "--no-renames", "--name-only", "-z", audit["commit"], "HEAD", "--", prefix)
        changes.extend(p.decode("utf-8", "surrogateescape") for p in delta.split(b"\0") if p)
    tracked = {p.decode("utf-8", "surrogateescape") for p in git("ls-tree", "-r", "--name-only", "-z", "HEAD").split(b"\0") if p}
except subprocess.CalledProcessError:
    raise SystemExit("Cannot compare source snapshots; fetch the audited commit or use a full checkout.")
source_changes = sorted(p for p in changes if is_source(p))
indexed = {s["path"] for s in registry["skills"]}
entrypoints = {c["entrypoint"] for c in registry["collections"]}
actual = {p for p in tracked if p.endswith("/SKILL.md") or p == "SKILL.md"}
missing = sorted((indexed | entrypoints) - tracked)
new = sorted(actual - indexed)
print(json.dumps({"audited_commit": baseline, "source_changes": source_changes, "unindexed_skill_paths": new, "missing_indexed_paths": missing, "needs_review": bool(source_changes or new or missing)}, indent=2))
raise SystemExit(1 if source_changes or new or missing else 0)
