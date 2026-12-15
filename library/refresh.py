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


def build(registry):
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
        row = registry.get(key)
        source = record["source"]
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
    files["changes.json"] = encode({
        k: dict(state=v, path=registry[k]["path"] if k in registry else None,
                issues=registry[k]["issues"] if k in registry else [])
        for k, v in queue.items()})
    files["index.json"] = encode(dict(edition_revision=edition["source_revision"],
                                      changes="changes.json", subjects=subjects))
    # A separate exclusion list for derived views only. Never modify the compiler output.
    files[MARK] = encode(dict(generator="repository-compiler", producer="library/refresh.py",
                              files={p: hashlib.sha256(b).hexdigest() for p, b in files.items()}))
    return files


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python library/refresh.py ../compiled")
    if subprocess.check_output(["git", "status", "--porcelain", "--", "library"], cwd=ROOT):
        sys.exit("Review and commit pending library changes first.")
    files = build(compile_snapshot(Path(sys.argv[1]).absolute()))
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
