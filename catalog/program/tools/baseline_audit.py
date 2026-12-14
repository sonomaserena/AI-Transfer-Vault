#!/usr/bin/env python3
"""Read-only baseline audit of A Common Place (M0).

Measures the repository at a Git revision against the catalog that describes it.
It reads Git objects and catalog JSON only. It never executes, installs or fetches
anything, and it writes nothing unless --out is given.

Usage:
    python3 catalog/program/tools/baseline_audit.py            # summary to stdout
    python3 catalog/program/tools/baseline_audit.py --out FILE  # full JSON report
    python3 catalog/program/tools/baseline_audit.py --rev <commit>

Output is deterministic for a given revision: lists are sorted and no timestamps
are written, so rerunning without source changes yields identical bytes.
"""
import argparse
import json
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

# Directories that hold catalog or automation, never acquired source.
NON_SOURCE_PREFIXES = ("catalog/", ".github/")
NON_SOURCE_FILES = {"README.md", "AGENTS.md", "CLAUDE.md"}
# Agent-instruction filenames that some platforms load automatically.
AGENT_INSTRUCTION_NAMES = {
    "AGENTS.md", "CLAUDE.md", "GEMINI.md", ".cursorrules", ".windsurfrules",
    "copilot-instructions.md", "llms.txt",
}
ONBOARDING_PATH = ["AGENTS.md", "catalog/START.md", "catalog/index/manifest.json"]


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def tree(rev):
    """Return {path: size} for every blob at rev."""
    out = git("ls-tree", "-r", "-l", "-z", rev)
    files = {}
    for rec in filter(None, out.split(b"\0")):
        meta, path = rec.split(b"\t", 1)
        parts = meta.split()
        if parts[1] != b"blob":
            continue
        size = int(parts[3]) if parts[3] != b"-" else 0
        files[path.decode("utf-8", "surrogateescape")] = size
    return files


def show_json(rev, path):
    return json.loads(git("show", f"{rev}:{path}").decode("utf-8"))


def acquisition_units(paths):
    """Group tracked source files into resource units at a meaningful level.

    A unit is a root archive, a top-level directory under extracted/, an
    owner/repo snapshot under reverse-engineering/upstream/ or
    extracted/phonesthetic/, or a loose provenance file. This mirrors how the
    repository actually acquires material; it is not a semantic judgement.
    """
    units = defaultdict(lambda: {"files": 0, "bytes": 0})
    for p, size in paths.items():
        parts = p.split("/")
        if p.startswith(NON_SOURCE_PREFIXES) or p in NON_SOURCE_FILES:
            continue
        if len(parts) == 1:
            key = p
        elif parts[0] == "extracted" and len(parts) >= 4 and parts[1] == "phonesthetic":
            key = "/".join(parts[:4])
        elif parts[0] == "extracted" and len(parts) == 2:
            key = p  # loose provenance file
        elif parts[0] == "extracted":
            key = "/".join(parts[:2])
        elif parts[0] == "reverse-engineering" and len(parts) >= 4 and parts[1] == "upstream":
            key = "/".join(parts[:4])
        else:
            key = p if len(parts) == 2 else "/".join(parts[:2])
        units[key]["files"] += 1
        units[key]["bytes"] += size
    return dict(units)


def covered_by(unit, collections):
    hits = []
    for c in collections:
        cp = c["path"].rstrip("/")
        if unit == cp or unit.startswith(cp + "/") or cp.startswith(unit + "/"):
            hits.append(c["id"])
    return sorted(hits)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--rev", default="HEAD")
    ap.add_argument("--out")
    args = ap.parse_args()

    rev = git("rev-parse", args.rev).decode().strip()
    files = tree(rev)
    registry = show_json(rev, "catalog/registry.json")
    manifest = show_json(rev, "catalog/index/manifest.json")
    intents = show_json(rev, "catalog/index/intents.json")
    rels = show_json(rev, "catalog/index/relationships.json")

    collections = registry["collections"]
    skills = registry["skills"]
    coll_ids = {c["id"] for c in collections}
    skill_ids = {f"skill:{s['collection']}:{s['path']}" for s in skills}
    known_ids = {f"collection:{i}" for i in coll_ids} | skill_ids

    # --- Repository baseline ---------------------------------------------
    source = {p: s for p, s in files.items()
              if not (p.startswith(NON_SOURCE_PREFIXES) or p in NON_SOURCE_FILES)}
    units = acquisition_units(files)
    archives = sorted(p for p in files if p.lower().endswith(".zip"))
    archive_rows = []
    extracted_from = {}
    for a in archives:
        stem_dir = "extracted/" + str(Path(a).parent / Path(a).stem).lstrip("./")
        derived = sorted({"/".join(p.split("/")[:len(stem_dir.split("/"))])
                          for p in files if p.startswith(stem_dir + "--")})
        archive_rows.append({"archive": a, "extracted_to": derived,
                             "inside_acquired_snapshot": "/" in a})
        for d in derived:
            extracted_from[d] = a
    unit_rows = []
    for u in sorted(units):
        if u.lower().endswith(".zip") and "/" not in u:
            kind = "original-archive"
            target = next((r["extracted_to"] for r in archive_rows if r["archive"] == u), [])
            hits = sorted({h for t in target for h in covered_by(t, collections)})
        elif u.count("/") == 1 and u.split("/")[0] in ("extracted", "reverse-engineering") \
                and (u.endswith(".tsv") or u.endswith(".md")):
            kind, hits = "provenance-record", []
        elif u == "extracted/reverse-engineering":
            kind, hits = "derived-extraction-of-upstream-fixture", covered_by(u, collections)
        else:
            kind, hits = "source-snapshot", covered_by(u, collections)
        unit_rows.append({"unit": u, "kind": kind, **units[u], "collections": hits,
                          "covered": bool(hits)})

    # --- Registry integrity ------------------------------------------------
    missing_paths = []
    for c in collections:
        for key in ("path", "entrypoint"):
            p = c[key]
            exists = p in files or any(f.startswith(p.rstrip("/") + "/") for f in files)
            if not exists:
                missing_paths.append({"record": f"collection:{c['id']}", "field": key, "path": p})
    for s in skills:
        if s["path"] not in files:
            missing_paths.append({"record": f"skill:{s['collection']}:{s['path']}",
                                  "field": "path", "path": s["path"]})
    skill_md = sorted(p for p in files if p == "SKILL.md" or p.endswith("/SKILL.md"))
    indexed_skill_paths = [s["path"] for s in skills]
    dup_paths = sorted(p for p, n in Counter(indexed_skill_paths).items() if n > 1)
    unindexed_skill_md = sorted(set(skill_md) - set(indexed_skill_paths))
    unindexed_by_unit = Counter()
    for p in unindexed_skill_md:
        for u in units:
            if p == u or p.startswith(u + "/"):
                unindexed_by_unit[u] += 1
                break

    kinds = Counter(s["kind"] for s in skills)
    basis = Counter(s["basis"] for s in skills)
    generic_desc = [s for s in skills if s["description"].startswith("See source")]
    path_only_candidates = [s["path"] for s in skills
                            if s["basis"] == "path only" and s["kind"] == "candidate"]
    tag_strings = Counter(s["tags"] for s in skills)
    specialist_only = sum(1 for s in skills if s["tags"].strip() == "specialist")
    records_with_id_field = sum(1 for s in skills if "id" in s)
    coll_fields = sorted({k for c in collections for k in c})
    coll_missing_license = sorted(c["id"] for c in collections if "license" not in c)

    # --- Shards ------------------------------------------------------------
    shard_issues = []
    reg_by_coll = Counter(s["collection"] for s in skills)
    for entry in manifest["collections"]:
        sp = entry["record"]
        if sp not in files:
            shard_issues.append({"shard": sp, "issue": "missing file"})
            continue
        shard = show_json(rev, sp)
        cid = shard["collection"]["id"]
        n = len(shard.get("skills", []))
        if n != reg_by_coll.get(cid, 0):
            shard_issues.append({"shard": sp, "issue": f"skills {n} != registry {reg_by_coll.get(cid, 0)}"})
        if entry.get("skill_records", n) != n:
            shard_issues.append({"shard": sp, "issue": f"manifest count {entry['skill_records']} != shard {n}"})
        for s in shard.get("skills", []):
            if s["path"] not in files:
                shard_issues.append({"shard": sp, "issue": "missing skill path " + s["path"]})
    for entry in manifest["topics"]:
        if entry["path"] not in files:
            shard_issues.append({"shard": entry["path"], "issue": "missing file"})
            continue
        topic = show_json(rev, entry["path"])
        n = len(topic.get("skills", []))
        if n != entry.get("count", n):
            shard_issues.append({"shard": entry["path"], "issue": f"manifest count {entry['count']} != shard {n}"})
        for s in topic.get("skills", []):
            if s["id"] not in skill_ids:
                shard_issues.append({"shard": entry["path"], "issue": "unknown skill id " + s["id"]})

    # --- Relationships and intents -----------------------------------------
    node_ids = {n["id"] for n in rels["nodes"]}
    bad_nodes = sorted(i for i in node_ids if i not in known_ids)
    bad_node_paths = sorted(n["id"] for n in rels["nodes"]
                            if n.get("path") and n["path"] not in files
                            and not any(f.startswith(n["path"].rstrip("/") + "/") for f in files))
    edge_ids = set()
    bad_edges = []
    edge_types = Counter()
    edge_status = Counter()
    for e in rels["edges"]:
        edge_ids.add(e["id"])
        edge_types[e.get("type", "?")] += 1
        edge_status[e.get("status", e.get("verification", "unrecorded"))] += 1
        for end in ("from", "to", "source", "target"):
            if end in e and e[end] not in node_ids:
                bad_edges.append({"edge": e["id"], "end": end, "value": e[end]})
    bad_routes = []
    for r in intents["routes"]:
        for sp in r.get("starting_points", []):
            if sp not in known_ids:
                bad_routes.append({"route": r["id"], "starting_point": sp})
        for rid in r.get("relationships", []):
            if rid not in edge_ids:
                bad_routes.append({"route": r["id"], "relationship": rid})
    routed = {sp for r in intents["routes"] for sp in r.get("starting_points", [])}
    # A collection is reachable when a route names it or names one of its skills.
    routed_collections = sorted({i.split(":")[1] for i in routed})

    # --- Onboarding and agent-instruction surface ---------------------------
    onboarding = {p: files.get(p) for p in ONBOARDING_PATH}
    upstream_instructions = sorted(
        p for p in source if p.rsplit("/", 1)[-1] in AGENT_INSTRUCTION_NAMES)

    # --- Freshness ----------------------------------------------------------
    baseline = manifest["audited_source_commit"]
    try:
        changed = [p.decode("utf-8", "surrogateescape") for p in
                   git("diff", "--no-renames", "--name-only", "-z", baseline, rev).split(b"\0") if p]
        for audit in manifest.get("supplemental_audits", []):
            prefix = audit["path"] + "/"
            changed = [p for p in changed if not p.startswith(prefix)]
            changed += [p.decode("utf-8", "surrogateescape") for p in
                        git("diff", "--no-renames", "--name-only", "-z", audit["commit"], rev, "--", prefix).split(b"\0") if p]
        freshness_available = True
    except subprocess.CalledProcessError:
        # Shallow clones lack the audited commit; report rather than fail.
        changed, freshness_available = [], False
    changed_source = sorted(p for p in changed if not (p.startswith(NON_SOURCE_PREFIXES) or p in NON_SOURCE_FILES))
    changed_by_unit = Counter()
    for p in changed_source:
        changed_by_unit[next((u for u in units if p == u or p.startswith(u + "/")), p)] += 1

    report = {
        "revision": rev,
        "repository": {
            "tracked_blobs": len(files),
            "tracked_bytes": sum(files.values()),
            "source_blobs": len(source),
            "source_bytes": sum(source.values()),
            "catalog_blobs": sum(1 for p in files if p.startswith("catalog/")),
            "acquisition_units": unit_rows,
            "acquisition_units_total": len(unit_rows),
            "acquisition_units_uncovered": [r["unit"] for r in unit_rows
                                            if not r["covered"] and r["kind"] != "provenance-record"],
            "unit_kinds": dict(sorted(Counter(r["kind"] for r in unit_rows).items())),
            "archives": archive_rows,
        },
        "registry": {
            "collections": len(collections),
            "collection_fields": coll_fields,
            "collections_without_license_field": coll_missing_license,
            "skill_records": len(skills),
            "skill_records_with_id_field": records_with_id_field,
            "skill_kinds": dict(sorted(kinds.items())),
            "description_basis": dict(sorted(basis.items())),
            "generic_descriptions": len(generic_desc),
            "path_only_candidates": len(path_only_candidates),
            "specialist_only_tag": specialist_only,
            "tag_strings": dict(sorted(tag_strings.items())),
            "duplicate_skill_paths": dup_paths,
            "missing_indexed_paths": missing_paths,
            "skill_md_files": len(skill_md),
            "unindexed_skill_md": len(unindexed_skill_md),
            "unindexed_skill_md_by_unit": dict(sorted(unindexed_by_unit.items())),
        },
        "manifest_claims": {
            "audited_source_commit": baseline,
            "coverage": manifest.get("coverage"),
        },
        "shards": {"issues": shard_issues,
                   "collection_shards": len(manifest["collections"]),
                   "topic_shards": len(manifest["topics"])},
        "relationships": {
            "nodes": len(node_ids), "edges": len(rels["edges"]),
            "edge_types": dict(sorted(edge_types.items())),
            "edge_status": dict(sorted(edge_status.items())),
            "nodes_not_in_registry": bad_nodes,
            "nodes_with_missing_path": bad_node_paths,
            "dangling_edges": bad_edges,
        },
        "intents": {
            "routes": len(intents["routes"]),
            "invalid_references": bad_routes,
            "collections_reachable_from_routes": routed_collections,
            "collections_unreachable_from_routes": sorted(coll_ids - set(routed_collections)),
        },
        "onboarding": {
            "path_bytes": onboarding,
            "total_bytes": sum(v or 0 for v in onboarding.values()),
            "upstream_agent_instruction_files": upstream_instructions,
        },
        "freshness": {
            "available": freshness_available,
            "changed_source_files_since_audit": len(changed_source),
            "changed_source_by_unit": dict(sorted(changed_by_unit.items())),
            "note": "check_index.py prints every one of these paths; this report counts them by unit.",
        },
    }

    if args.out:
        Path(args.out).write_text(json.dumps(report, indent=1, sort_keys=False, ensure_ascii=False) + "\n", encoding="utf-8")
    r, g = report["repository"], report["registry"]
    print(json.dumps({
        "revision": rev,
        "tracked_blobs": r["tracked_blobs"],
        "acquisition_units": r["acquisition_units_total"],
        "uncovered_units": r["acquisition_units_uncovered"],
        "skill_md_files": g["skill_md_files"],
        "unindexed_skill_md": g["unindexed_skill_md"],
        "missing_indexed_paths": len(g["missing_indexed_paths"]),
        "dangling_relationships": len(report["relationships"]["dangling_edges"]),
        "invalid_route_refs": len(report["intents"]["invalid_references"]),
        "shard_issues": len(report["shards"]["issues"]),
        "changed_source_since_audit": report["freshness"]["changed_source_files_since_audit"],
        "onboarding_bytes": report["onboarding"]["total_bytes"],
    }, indent=1))


if __name__ == "__main__":
    sys.exit(main())
