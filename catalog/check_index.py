#!/usr/bin/env python3
"""Read-only check for new/changed source files since the discovery audit.

Add --members ../ to also check satellite skill records against sibling clones at their pinned commits.
"""
import argparse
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

# Library network: skill records for files held in satellite repositories (catalog/FEDERATION.md).
# Checked against sibling clones at each pinned commit when --members is given; otherwise not-checked.
ap = argparse.ArgumentParser()
ap.add_argument("--members", type=Path, help="folder holding satellite clones named by member ID")
args = ap.parse_args()
federation = {}
fed_missing, fed_new = [], []
fed_path = ROOT / "catalog/index/federation.json"
if fed_path.exists():
    fed = json.loads(fed_path.read_text(encoding="utf-8"))
    for m in fed["members"]:
        if m["role"] != "satellite":
            continue
        idx = json.loads((ROOT / m["member_index"]).read_text(encoding="utf-8"))
        paths = set()
        for h in idx["holdings"]:
            for key in ("shard", "variants_shard"):
                if h["skills"].get(key):
                    shard = json.loads((ROOT / h["skills"][key]).read_text(encoding="utf-8"))
                    paths.update(s["path"] for s in shard["skills"])
        clone = args.members / m["id"] if args.members else None
        if not clone or not (clone / ".git").exists():
            federation[m["id"]] = {"pinned_commit": m["pinned_commit"], "skill_records": len(paths), "status": "not-checked"}
            continue
        try:
            listing = subprocess.check_output(["git", "-C", str(clone), "ls-tree", "-r", "--name-only", "-z", m["pinned_commit"]])
        except subprocess.CalledProcessError:
            federation[m["id"]] = {"pinned_commit": m["pinned_commit"], "status": "failed", "reason": "pinned commit not in clone"}
            fed_missing.append(m["id"] + ":" + m["pinned_commit"])
            continue
        files = {p.decode("utf-8", "surrogateescape") for p in listing.split(b"\0") if p}
        owned = tuple(m["owned_paths"])
        gone = sorted(paths - files)
        extra = sorted(p for p in files if p.startswith(owned) and p.endswith("/SKILL.md") and p not in paths)
        fed_missing += [m["id"] + ":" + p for p in gone]
        fed_new += [m["id"] + ":" + p for p in extra]
        federation[m["id"]] = {"pinned_commit": m["pinned_commit"], "skill_records": len(paths), "status": "verified" if not (gone or extra) else "failed",
                               "missing_indexed_paths": len(gone), "unindexed_skill_paths": len(extra)}
needs = bool(source_changes or new or missing or fed_missing or fed_new)
print(json.dumps({"audited_commit": baseline, "source_changes": source_changes, "unindexed_skill_paths": new, "missing_indexed_paths": missing,
                  "federation": federation, "missing_federated_paths": fed_missing, "unindexed_federated_skill_paths": fed_new,
                  "needs_review": needs}, indent=2))
raise SystemExit(1 if needs else 0)
