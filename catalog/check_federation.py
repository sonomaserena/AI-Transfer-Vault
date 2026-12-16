#!/usr/bin/env python3
"""Read-only check of the library network described in catalog/index/federation.json.

    python3 catalog/check_federation.py                      # hub records only
    python3 catalog/check_federation.py --members ../        # also check sibling satellite clones
    python3 catalog/check_federation.py --members ../ --compiled ../sat-compiled

--members   folder holding clones named after each satellite (they must contain the pinned commit)
--compiled  folder holding external Repository Compiler outputs named after each satellite

Every check ends verified, failed or not-checked. Exit status is 1 only if a check failed.
Reads Git objects and JSON; never runs anything from a source.
"""
import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "catalog/index"
results = []


def record(name, status, detail=""):
    results.append(dict(check=name, status=status, detail=detail))


def check(name, ok, detail=""):
    record(name, "verified" if ok else "failed", "" if ok else detail)


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True)


def tree(repo, commit):
    out = git(repo, "ls-tree", "-r", "-t", "-z", commit)
    if out.returncode:
        return None
    rows = {}
    for row in out.stdout.split(b"\0"):
        if row:
            meta, name = row.split(b"\t", 1)
            mode, kind, oid = meta.split()
            rows[name.decode("utf-8", "surrogateescape")] = (kind.decode(), oid.decode())
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--members", type=Path)
    ap.add_argument("--compiled", type=Path)
    ap.add_argument("--quiet", action="store_true", help="print only the summary and failures")
    a = ap.parse_args()

    man = load(INDEX / "federation.json")
    schema = load(INDEX / "federation.schema.json")
    try:
        import jsonschema
        errors = sorted(e.message for e in jsonschema.Draft202012Validator(schema).iter_errors(man))
        check("manifest matches its JSON Schema", not errors, "; ".join(errors[:5]))
    except ImportError:
        record("manifest matches its JSON Schema", "not-checked", "jsonschema is not installed")

    members = {m["id"]: m for m in man["members"]}
    check("member IDs are unique", len(members) == len(man["members"]))
    check("hub is a member", man["hub"] in members and members[man["hub"]]["role"] == "hub")
    sats = {k: m for k, m in members.items() if m["role"] == "satellite"}
    owned = [(p, k) for k, m in sats.items() for p in m["owned_paths"]]
    overlaps = [(p, k, q, j) for p, k in owned for q, j in owned if (p, k) != (q, j) and q.startswith(p)]
    check("satellite owned_paths do not overlap", not overlaps, str(overlaps[:3]))

    hub_tree = tree(ROOT, "HEAD") or {}
    inside = sorted(p for p in hub_tree if any(p.startswith(o) for o, _ in owned))
    check("hub holds no file under a satellite's owned_paths", not inside, str(inside[:5]))

    # --- hub-side records ---------------------------------------------------
    registry = load(ROOT / "catalog/registry.json")
    legacy_in_sats = [s["path"] for s in registry["skills"] if any(s["path"].startswith(o) for o, _ in owned)]
    check("legacy registry lists no satellite paths", not legacy_in_sats, str(legacy_in_sats[:3]))

    fids, records = set(), []
    for sid, m in sats.items():
        pin = m["pinned_commit"]
        check(f"{sid}: url_patterns use the pinned commit",
              all(pin in v and "{path}" in v for v in m["url_patterns"].values()))
        idx_path = ROOT / m["member_index"]
        if not idx_path.exists():
            record(f"{sid}: member index exists", "failed", m["member_index"])
            continue
        idx = load(idx_path)
        check(f"{sid}: member index is pinned to the manifest's commit", idx["pinned_commit"] == pin)
        check(f"{sid}: member index visibility matches manifest", idx["visibility"] == m["visibility"])
        n = 0
        for h in idx["holdings"]:
            for key in ("shard", "variants_shard"):
                shard = h["skills"].get(key)
                if not shard:
                    continue
                s = load(ROOT / shard)
                check(f"{sid}: {shard} is pinned to the manifest's commit", s["pinned_commit"] == pin)
                for r in s["skills"]:
                    n += 1
                    records.append((sid, r))
                    fids.add(r["fid"])
                    ok = (r["repository"] == sid and r["fid"] == f"{sid}:{r['id']}"
                          and r["url"] == m["url_patterns"]["blob"].replace("{path}", r["path"])
                          and r["resource"].startswith(sid + ":res-")
                          and any(r["path"].startswith(o) for o in m["owned_paths"]))
                    if not ok:
                        check(f"{sid}: record {r['fid']} is consistent", False, "member, fid, url or path mismatch")
            for loc in h["locations"].values():
                if isinstance(loc, dict) and loc.get("member") not in members:
                    check(f"{sid}: {h['fid']} names a known member", False, str(loc.get("member")))
        check(f"{sid}: member index counts its records", n == idx["skill_records"], f"{n} != {idx['skill_records']}")
    check("federated skill IDs are unique", len(fids) == len(records), f"{len(fids)} != {len(records)}")

    hub_manifest = load(INDEX / "manifest.json")
    fed = hub_manifest.get("federation", {})
    check("hub manifest counts federated skill records", fed.get("federated_skill_records") == len(records))
    for tag, t in fed.get("topics", {}).items():
        topic = load(ROOT / t["path"])
        bad = [e["fid"] for e in topic["skills"] if e["fid"] not in fids]
        check(f"federated topic {tag} points at known records", not bad and topic["count"] == len(topic["skills"]),
              str(bad[:3]))

    for c in registry["collections"]:
        if c.get("held_in"):
            shard = load(INDEX / "collections" / f"{c['id']}.json")
            check(f"collection {c['id']}: hub skill list is empty and members are known",
                  shard["skills"] == [] and set(c["held_in"]) <= sats.keys())

    intents = load(INDEX / "intents.json")["routes"]
    for r in intents:
        for f in r.get("federated_starting_points", []):
            check(f"{r['id']}: federated starting point resolves", f in fids or (ROOT / f).exists(), f)

    additions = load(ROOT / "library/additions.json")
    for key, rec in additions.items():
        src = rec["source"]
        mid = src.get("member")
        if not mid:
            continue
        m = sats.get(mid)
        ok = (m and src["repository"].endswith("/" + mid) and src["revision"] == m["pinned_commit"]
              and src["fid"] == f"{mid}:{key}" and key == rec["id"]
              and src["url"] == m["url_patterns"]["blob"].replace("{path}", src["path"])
              and any(src["path"].startswith(o) for o in m["owned_paths"]))
        check(f"addition {key}: points at {mid} at its pinned commit", bool(ok))

    affiliate_indexes = {}
    for mid, m in members.items():
        if m["role"] != "affiliate":
            continue
        if m["status"] == "planned" or not m.get("operational"):
            check(f"{mid}: planned affiliate is not operational",
                  m["status"] != "planned" or m.get("operational") is False)
            routed = [p for p in [x.get("member_index") for x in members.values()] if p and mid in p]
            routed += [r["fid"] for _, r in records if r["repository"] == mid]
            routed += [k for k, x in additions.items() if x["source"].get("member") == mid]
            check(f"{mid}: nothing routes to it", not routed, str(routed[:3]))
            continue
        # An active affiliate keeps its own catalog; the hub holds a pinned routing copy.
        pin = m.get("pinned_commit", "")
        check(f"{mid}: active affiliate has a pin, descriptor, member index and URL patterns",
              bool(pin) and all(m.get(k) for k in ("descriptor", "member_index", "url_patterns")))
        check(f"{mid}: url_patterns use the pinned commit",
              all(pin in v and "{path}" in v for v in m.get("url_patterns", {}).values()))
        idx_path = ROOT / m.get("member_index", "")
        if not idx_path.is_file():
            record(f"{mid}: member index exists", "failed", m.get("member_index", ""))
            continue
        idx = load(idx_path)
        affiliate_indexes[mid] = idx
        check(f"{mid}: member index is pinned to the manifest's commit", idx["pinned_commit"] == pin)
        check(f"{mid}: member index visibility matches manifest", idx["visibility"] == m["visibility"])
        hfids = [h["fid"] for h in idx["holdings"]]
        check(f"{mid}: holding IDs are qualified and unique",
              len(set(hfids)) == len(hfids) and all(f.startswith(mid + ":") for f in hfids))
        check(f"{mid}: member index counts its holdings", idx.get("holding_count") == len(hfids))
        bad = [h["fid"] for h in idx["holdings"] for loc in h["locations"].values()
               if loc.get("member") != mid or loc.get("ref") != pin
               or loc.get("url") not in (m["url_patterns"]["blob"].replace("{path}", loc["path"]),
                                         m["url_patterns"]["tree"].replace("{path}", loc["path"]))]
        check(f"{mid}: every location points at the affiliate at its pinned commit", not bad, str(bad[:3]))
        claimed = [r["fid"] for _, r in records if r["repository"] == mid]
        claimed += [k for k, x in additions.items() if x["source"].get("member") == mid]
        check(f"{mid}: no hub skill record or addition claims the affiliate's files", not claimed, str(claimed[:3]))

    # --- satellite-side checks ----------------------------------------------
    ledger_rows = {}
    ledger = ROOT / "extracted/AGENT-ENGINEERING.PROVENANCE.tsv"
    if ledger.exists():
        ledger_rows = {r["id"]: r for r in csv.DictReader(ledger.open(encoding="utf-8"), delimiter="\t")}
    for sid, m in sats.items():
        name = f"{sid}: files at pinned commit"
        clone = a.members / sid if a.members else None
        if not clone or not (clone / ".git").exists():
            record(name, "not-checked", "no local clone; pass --members")
            continue
        rows = tree(clone, m["pinned_commit"])
        if rows is None:
            record(name, "failed", "pinned commit is not in the clone")
            continue
        mine = [r for s, r in records if s == sid]
        missing = [r["path"] for r in mine if rows.get(r["path"], ("",))[0] != "blob"]
        check(f"{sid}: every skill record's file exists at the pinned commit", not missing, str(missing[:3]))
        # Registers whose JSON ledger the satellite keeps itself (such as execution-research), read at the pin.
        own_rows = {}
        desc = git(clone, "show", f"{m['pinned_commit']}:{m.get('descriptor', 'satellite.json')}")
        for reg in (json.loads(desc.stdout).get("registers", []) if not desc.returncode else []):
            if reg.get("ledger", "").endswith(".json"):
                out = git(clone, "show", f"{m['pinned_commit']}:{reg['ledger']}")
                for row in (json.loads(out.stdout).get("records", []) if not out.returncode else []):
                    if row.get("subset_tree"):
                        own_rows[row["id"]] = {"imported_tree": row["subset_tree"]}
        for h in m["holdings"]:
            got = rows.get(h["path"].rstrip("/"), ("", ""))
            want = (ledger_rows.get(h["register_id"]) or own_rows.get(h["register_id"], {})).get("imported_tree")
            check(f"{sid}: {h['register_id']} manifest tree matches the ledger", h["tree"] == want,
                  f"{h['tree']} != {want}")
            check(f"{sid}: {h['register_id']} snapshot tree matches the ledger", got[0] == "tree" and got[1] == want,
                  f"{got[1]} != {want}")
            lib = h.get("compiled_library")
            if lib:
                check(f"{sid}: {h['register_id']} library exists", rows.get(lib.rstrip("/") + "/START.md", ("",))[0] == "blob")
        for key, rec in additions.items():
            if rec["source"].get("member") == sid:
                check(f"{sid}: addition {key} file exists", rows.get(rec["source"]["path"], ("",))[0] == "blob")
        comp = a.compiled / sid if a.compiled else None
        if not comp or not (comp / "registry.json").exists():
            record(f"{sid}: fingerprints against the satellite's own compile", "not-checked", "pass --compiled")
            continue
        reg = load(comp / "registry.json")
        check(f"{sid}: compile is of the pinned commit", reg["source"]["commit"] == m["pinned_commit"],
              reg["source"]["commit"])
        res = {r["id"]: r for r in reg["resources"]}
        for key, rec in additions.items():
            if rec["source"].get("member") == sid:
                row = res.get(key)
                check(f"{sid}: addition {key} fingerprint matches the satellite compile",
                      bool(row) and row["fingerprint"] == rec["source"]["fingerprint"])
        inv = {e["path"]: e.get("resource_id") for e in load(comp / "inventory.json")["entries"]}
        wrong = [r["fid"] for r in mine if f"{sid}:{inv.get(r['path'])}" != r["resource"]]
        check(f"{sid}: every skill record names its satellite resource", not wrong, str(wrong[:3]))

    for mid, idx in affiliate_indexes.items():
        name = f"{mid}: files at pinned commit"
        clone = a.members / mid if a.members else None
        if clone and not (clone / ".git").exists():
            # Affiliates keep their own repository names, which may differ in case from the member ID.
            found = [p for p in a.members.iterdir() if p.name.lower() == mid and (p / ".git").exists()]
            clone = found[0] if found else None
        if not clone:
            record(name, "not-checked", "no local clone; pass --members")
            continue
        rows = tree(clone, idx["pinned_commit"])
        if rows is None:
            record(name, "failed", "pinned commit is not in the clone")
            continue
        check(f"{mid}: descriptor exists at the pinned commit",
              rows.get(members[mid]["descriptor"], ("",))[0] == "blob")
        missing = [f"{h['fid']} {loc['path']}" for h in idx["holdings"] for loc in h["locations"].values()
                   if rows.get(loc["path"].rstrip("/"), ("",))[0] not in ("blob", "tree")]
        check(f"{mid}: every holding location exists at the pinned commit", not missing, str(missing[:3]))

    summary = {s: sum(r["status"] == s for r in results) for s in ("verified", "failed", "not-checked")}
    shown = [r for r in results if not a.quiet or r["status"] != "verified"]
    print(json.dumps(dict(summary=summary, federated_skill_records=len(records), results=shown), indent=2))
    return 1 if summary["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
