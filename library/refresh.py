"""Rebuild the discovery views from committed inputs and an external compiler run."""
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
V1 = HERE / "v1"
VIEWS = HERE / "views"
MARK = ".repository-compiler.json"


def load(path):
    return json.loads(path.read_bytes())


def encode(value):
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode()


def compile_snapshot(out):
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    edits = load(V1 / "enrichment.json") | load(HERE / "updates.json")
    if out.is_symlink() or out.resolve().is_relative_to(ROOT):
        sys.exit("Choose an external compiler output directory.")
    if (out / "enrichment.json").exists():
        extra = load(out / "enrichment.json").keys() - edits.keys()
        if extra:
            sys.exit("Save local-only enrichment in updates.json or choose a fresh output.")
    with tempfile.TemporaryDirectory() as tmp:
        patch = Path(tmp) / "patch.json"
        patch.write_bytes(encode(edits))
        for command in ("update", "check"):
            args = [sys.executable, "-m", "compiler", command, str(ROOT), "--ref",
                    revision, "-o", str(out), "--enrichment", str(patch)]
            result = json.loads(subprocess.check_output(args))
            print(command, revision, result["counts"], result["metadata"])
    inventory = load(out / "inventory.json")["entries"]
    for row in inventory:
        if row["path"].startswith("library/views/") and row["kind"] != "generated":
            sys.exit("Unexpected input in generated views: " + row["path"])
    return {r["id"]: r for r in load(out / "registry.json")["resources"]}


def load_members(pairs):
    """Satellite compiler outputs, checked against the pinned commits in the federation manifest."""
    manifest = ROOT / "catalog/index/federation.json"
    pins = {}
    if manifest.exists():
        pins = {m["id"]: m.get("pinned_commit") for m in load(manifest)["members"] if m["role"] == "satellite"}
    members = {}
    for pair in pairs:
        name, _, folder = pair.partition("=")
        if name not in pins:
            sys.exit(f"{name} is not a satellite in catalog/index/federation.json")
        reg = load(Path(folder) / "registry.json")
        if reg["source"]["commit"] != pins[name]:
            sys.exit(f"{name}: compile is of {reg['source']['commit']}, manifest pins {pins[name]}")
        members[name] = {r["id"]: r for r in reg["resources"]}
    return pins, members


def build(registry, pins=None, members=None):
    pins, members = pins or {}, members or {}
    federated = {}
    edition = load(V1 / "unified-book-records.json")
    baseline = load(V1 / "enrichment.json")
    books = edition["records"].copy()
    books.update(load(HERE / "additions.json"))
    for key, record in books.items():
        unknown = set(record["related_ids"]) - books.keys()
        if unknown:
            sys.exit(f"Unknown related IDs for {key}: {sorted(unknown)}")
        if key != record["id"]:
            sys.exit(f"Wrong editorial ID for {key}")
    groups = defaultdict(list)
    queue = {}
    for key, record in sorted(books.items()):
        source = record["source"]
        member = source.get("member")
        if member:  # held in a satellite: verify against that satellite's own compile
            if member not in pins:
                sys.exit(f"{key}: unknown member {member}")
            if member not in members:
                federated[key] = dict(member=member, state="not-checked")
            else:
                row = members[member].get(key)
                state = "verified" if row and row["fingerprint"] == source["fingerprint"] else (
                    "changed" if row else "missing")
                federated[key] = dict(member=member, state=state)
                if state != "verified":
                    queue[key] = state
            groups[record["category"]].append(record)
            continue
        row = registry.get(key)
        if not row or row["fingerprint"] != source["fingerprint"]:
            queue[key] = "changed" if row else "missing"
        groups[record["category"]].append(record)
    for key in sorted(registry.keys() | baseline.keys()):
        row = registry.get(key)
        if not row:
            queue[key] = "missing"
        elif row["path"].startswith("library/"):
            continue
        elif "enrichment references earlier content" in row["issues"]:
            queue[key] = "changed"
        elif key not in baseline and key not in books and row["basis"] != "enrichment":
            queue[key] = "new"
    files = {}
    subjects = {}
    lines = ["# Browse by subject", "",
             "Open one JSON file for descriptions, examples, limitations and source paths. "
             "Counts include appendix material. Check [changes](changes.json) before reuse.", "",
             "| Subject | Candidates | Other resources | Appendix |",
             "| --- | ---: | ---: | ---: |"]
    for name, rows in sorted(groups.items()):
        slug = re.sub("[^a-z0-9]+", "-", name.lower()).strip("-")
        path = f"subjects/{slug}.json"
        if not slug or path in files:
            sys.exit(f"Ambiguous subject {name}")
        files[path] = encode(rows)
        candidates = sum(x.get("classification") == "Candidate" for x in rows)
        resources = sum("classification" not in x for x in rows)
        appendix = len(rows) - candidates - resources
        subjects[name] = dict(file=path, ids=[x["id"] for x in rows])
        lines.append(f"| [{name}]({path}) | {candidates} | {resources} | {appendix} |")
    files["README.md"] = ("\n".join(lines) + "\n").encode()
    def where(k):
        member = federated.get(k, {}).get("member")
        if member:
            row = members.get(member, {}).get(k)
            return dict(member=member, path=books[k]["source"]["path"], issues=row["issues"] if row else [])
        return dict(path=registry[k]["path"] if k in registry else None,
                    issues=registry[k]["issues"] if k in registry else [])
    files["changes.json"] = encode({k: dict(state=v, **where(k)) for k, v in queue.items()})
    files["federation.json"] = encode(dict(
        note="Reviewed records whose files are held in satellite repositories, checked against each satellite's "
             "own compile at its pinned commit. not-checked means refresh ran without that satellite's output.",
        members={m: dict(pinned_commit=pins[m], checked=m in members) for m in sorted(pins)},
        records=federated))
    files["index.json"] = encode(dict(edition_revision=edition["source_revision"],
                                      changes="changes.json", federation="federation.json", subjects=subjects))
    # A separate exclusion list for derived views only. Never modify the compiler output.
    files[MARK] = encode(dict(generator="repository-compiler", producer="library/refresh.py",
                              files={p: hashlib.sha256(b).hexdigest() for p, b in files.items()}))
    return files


def main():
    if len(sys.argv) < 2 or any(not a.startswith("--member=") for a in sys.argv[2:]):
        sys.exit("Usage: python library/refresh.py ../compiled [--member=<satellite>=<its compiler output> ...]")
    pins, members = load_members(a[len("--member="):] for a in sys.argv[2:])
    if subprocess.check_output(["git", "status", "--porcelain", "--", "library"], cwd=ROOT):
        sys.exit("Review and commit pending library changes first.")
    files = build(compile_snapshot(Path(sys.argv[1]).absolute()), pins, members)
    missing = sorted(pins.keys() - members.keys())
    if missing:
        print("Not checked (no compiler output given): " + ", ".join(missing))
    old = load(VIEWS / MARK)["files"] if (VIEWS / MARK).exists() else {}
    for name in old.keys() - files.keys():
        if not re.fullmatch(r"subjects/[a-z0-9-]+\.json", name):
            sys.exit(f"Unexpected obsolete path {name}")
        (VIEWS / name).unlink()
    for name, data in files.items():
        dest = VIEWS / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists() or dest.read_bytes() != data:
            dest.write_bytes(data)
    print("Review library/views/changes.json and the Git diff.")


if __name__ == "__main__":
    main()
