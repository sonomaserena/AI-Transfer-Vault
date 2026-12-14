#!/usr/bin/env python3
"""Deterministic retrieval baseline for A Common Place (benchmark ACP-RB-1).

Reads catalog files at a Git revision and scores three retrieval arms against the
frozen query set. Standard library only; no network, no model calls, no writes
unless --out is given. Same revision in, same bytes out.

Arms
  A  catalog-lexical  BM25 over registry.json collection and skill records.
  B  intent-routes    Token overlap with intents.json routes; emits their
                      starting points, then their relationship endpoints.
  C  documented-path  B first, then A, deduplicated. This approximates the
                      progressive route START.md tells agents to follow.

Metrics: recall@10, precision@5, R-precision (distinct gold found within the
top |gold| results; added after the first run because precision@5 cannot exceed
|gold|/5 when a query has one or two right answers) and reciprocal rank.

These arms measure how findable resources are from the catalog's own words.
They are a floor and a regression alarm, not a measure of what a capable agent
achieves; the agent protocol in EVALUATION.md covers that.

Usage:
    python3 catalog/program/benchmarks/run_baseline.py [--rev REV] [--out FILE]
    python3 catalog/program/benchmarks/run_baseline.py --score-run runs/<file>.json
"""
import argparse
import json
import math
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
QUERIES = "catalog/program/benchmarks/queries.json"
STOP = set("""a an and are as at be by can could do does for from have help how i in is it
its me my of on or our so that the their them these this to use using we what when where which
who will with would you your into than then they there via""".split())


def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def show(rev, path):
    return git("show", f"{rev}:{path}")


def stem(t):
    for suf in ("ations", "ation", "ings", "ing", "ers", "er", "ies", "es", "ed", "s"):
        if len(t) > len(suf) + 3 and t.endswith(suf):
            return t[: -len(suf)] + ("y" if suf == "ies" else "")
    return t


def tokens(text):
    return [stem(t) for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOP and len(t) > 1]


def satisfies(result_path, gold_path):
    return result_path == gold_path or result_path.startswith(gold_path.rstrip("/") + "/")


class BM25:
    def __init__(self, docs, k1=1.2, b=0.75):
        self.docs = docs
        self.k1, self.b = k1, b
        self.tf = [Counter(d["tokens"]) for d in docs]
        self.len = [len(d["tokens"]) for d in docs]
        self.avg = sum(self.len) / max(1, len(self.len))
        df = Counter(t for tf in self.tf for t in tf)
        n = len(docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}

    def rank(self, query):
        q = tokens(query)
        scored = []
        for i, tf in enumerate(self.tf):
            s = 0.0
            for t in q:
                if t in tf:
                    f = tf[t]
                    s += self.idf[t] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.len[i] / self.avg))
            if s > 0:
                scored.append((-round(s, 9), self.docs[i]["id"], self.docs[i]))
        scored.sort(key=lambda x: (x[0], x[1]))
        return [d for _, _, d in scored]


def build(rev):
    reg = json.loads(show(rev, "catalog/registry.json"))
    intents = json.loads(show(rev, "catalog/index/intents.json"))
    rels = json.loads(show(rev, "catalog/index/relationships.json"))
    docs, by_id = [], {}
    for c in reg["collections"]:
        text = " ".join([c["id"], c["title"], " ".join(c["tags"]), c["capability"], c["proposed_use"], c.get("first_step", ""), c.get("availability", "")])
        d = {"id": f"collection:{c['id']}", "path": c["path"], "tokens": tokens(text)}
        docs.append(d)
        by_id[d["id"]] = d
    for s in reg["skills"]:
        text = " ".join([s["name"], s["name"].replace("-", " "), s["tags"], s["description"]])
        d = {"id": f"skill:{s['collection']}:{s['path']}", "path": s["path"], "tokens": tokens(text)}
        docs.append(d)
        by_id[d["id"]] = d
    cataloged = [c["path"] for c in reg["collections"] if c["path"] != "reverse-engineering"] + [s["path"] for s in reg["skills"]]
    sizes = {p: len(show(rev, p)) for p in ("catalog/registry.json", "catalog/index/intents.json",
                                             "catalog/index/relationships.json", "catalog/START.md")}
    return docs, by_id, intents, rels, sizes, cataloged


def arm_routes(query, intents, rels, by_id):
    q = set(tokens(query))
    edges = {e["id"]: e for e in rels["edges"]}
    scored = []
    for r in intents["routes"]:
        rt = set(tokens(r["intent"] + " " + " ".join(r.get("queries", []))))
        overlap = len(q & rt)
        if overlap:
            scored.append((-overlap, r["id"], r))
    scored.sort(key=lambda x: (x[0], x[1]))
    out, seen = [], set()
    for _, _, r in scored:
        ids = list(r.get("starting_points", []))
        for rid in r.get("relationships", []):
            e = edges.get(rid)
            if e:
                ids += [e["from"], e["to"]]
        for i in ids:
            if i in by_id and i not in seen:
                seen.add(i)
                out.append(by_id[i])
    return out, [r["id"] for _, _, r in scored]


def score(ranked, gold):
    paths = [d["path"] for d in ranked]
    if not gold:
        return None
    hit10 = {g for g in gold if any(satisfies(p, g) for p in paths[:10])}
    rel5 = sum(1 for p in paths[:5] if any(satisfies(p, g) for g in gold))
    k = len(gold)
    r_prec = len({g for g in gold if any(satisfies(p, g) for p in paths[:k])}) / k
    rr = 0.0
    for i, p in enumerate(paths, 1):
        if any(satisfies(p, g) for g in gold):
            rr = 1.0 / i
            break
    return {"recall@10": round(len(hit10) / len(gold), 4),
            "precision@5": round(rel5 / 5, 4),
            "r_precision": round(r_prec, 4),
            "rr": round(rr, 4),
            "returned": len(paths),
            "top5": paths[:5]}


def score_run(path, bench):
    """Score an agent-arm answer file by the same rules as the lexical arms."""
    run = json.loads(Path(path).read_text(encoding="utf-8"))
    if run.get("benchmark") != bench["benchmark"]:
        raise SystemExit("Run is for a different benchmark version.")
    rows = []
    for q in bench["queries"]:
        ans = run["answers"].get(q["id"])
        if ans is None:
            rows.append({"id": q["id"], "category": q["category"], "status": "missing"})
            continue
        ranked = [{"path": p} for p in ans.get("ranked_paths", [])]
        row = {"id": q["id"], "category": q["category"],
               "unsupported_claims": ans.get("unsupported_claims"),
               "bytes_read": ans.get("bytes_read")}
        if q["gold"]:
            row.update(score(ranked, q["gold"]))
        else:
            row["gap_handled"] = bool(ans.get("said_no_match"))
        rows.append(row)
    scored = [r for r in rows if "recall@10" in r]
    gaps = [r for r in rows if "gap_handled" in r]
    summary = {m: round(sum(r[m] for r in scored) / len(scored), 4) for m in ("recall@10", "precision@5", "r_precision", "rr")} if scored else {}
    summary["queries_scored"] = len(scored)
    summary["missing"] = sum(1 for r in rows if r.get("status") == "missing")
    summary["gap_queries_handled"] = f"{sum(r['gap_handled'] for r in gaps)}/{len(gaps)}"
    claims = [r["unsupported_claims"] for r in rows if isinstance(r.get("unsupported_claims"), int)]
    summary["unsupported_claims_total"] = sum(claims) if claims else None
    return {"run": str(path), "environment": run.get("environment"),
            "catalog_revision": run.get("catalog_revision"), "summary": summary, "per_query": rows}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rev", default="HEAD")
    ap.add_argument("--out")
    ap.add_argument("--score-run", help="Score an agent-arm answer file instead of running the lexical arms.")
    args = ap.parse_args()
    bench = json.loads((ROOT / QUERIES).read_text(encoding="utf-8"))
    if args.score_run:
        result = score_run(args.score_run, bench)
        text = json.dumps(result, indent=1, ensure_ascii=False) + "\n"
        if args.out:
            Path(args.out).write_text(text, encoding="utf-8")
        print(json.dumps(result["summary"], indent=1))
        return
    rev = git("rev-parse", args.rev).decode().strip()
    docs, by_id, intents, rels, sizes, cataloged = build(rev)
    bm25 = BM25(docs)

    rows, agg = [], {}
    for q in bench["queries"]:
        a = bm25.rank(q["query"])
        b, routes = arm_routes(q["query"], intents, rels, by_id)
        seen, c = set(), []
        for d in b + a:
            if d["id"] not in seen:
                seen.add(d["id"])
                c.append(d)
        in_cat = [g for g in q["gold"] if any(satisfies(c, g) or satisfies(g, c) for c in cataloged)]
        row = {"id": q["id"], "category": q["category"], "query": q["query"], "routes_matched": routes,
               "gold_cataloged": f"{len(in_cat)}/{len(q['gold'])}"}
        for name, ranked in (("A", a), ("B", b), ("C", c)):
            row[name] = score(ranked, q["gold"])
        rows.append(row)

    def summarise(selector):
        out = {}
        for arm in "ABC":
            vals = [r[arm] for r in rows if selector(r) and r[arm] is not None]
            if not vals:
                continue
            out[arm] = {m: round(sum(v[m] for v in vals) / len(vals), 4) for m in ("recall@10", "precision@5", "r_precision", "rr")}
            out[arm]["queries"] = len(vals)
            out[arm]["zero_recall"] = sum(1 for v in vals if v["recall@10"] == 0)
        return out

    cats = sorted({q["category"] for q in bench["queries"] if q["category"] != "gap"})
    agg = {"all_scored": summarise(lambda r: r["category"] != "gap"),
           "gold_fully_cataloged": summarise(lambda r: r["category"] != "gap" and r["gold_cataloged"].split("/")[0] == r["gold_cataloged"].split("/")[1]),
           "gold_partly_or_not_cataloged": summarise(lambda r: r["category"] != "gap" and r["gold_cataloged"].split("/")[0] != r["gold_cataloged"].split("/")[1])}
    for cat in cats:
        agg[cat] = summarise(lambda r, cat=cat: r["category"] == cat)
    report = {
        "benchmark": bench["benchmark"],
        "catalog_revision": rev,
        "method": "deterministic lexical baseline; see EVALUATION.md",
        "context_bytes": {
            "A_loads": sizes["catalog/registry.json"],
            "B_loads": sizes["catalog/index/intents.json"] + sizes["catalog/index/relationships.json"],
            "C_loads": sum(sizes.values()),
            "note": "Bytes an agent must read to run the arm by hand; roughly bytes/4 tokens for English and JSON. Estimate, not a token count.",
        },
        "aggregate": agg,
        "per_query": rows,
    }
    text = json.dumps(report, indent=1, ensure_ascii=False) + "\n"
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
    print(json.dumps({"revision": rev, "aggregate": agg, "context_bytes": report["context_bytes"]}, indent=1))


if __name__ == "__main__":
    sys.exit(main())
