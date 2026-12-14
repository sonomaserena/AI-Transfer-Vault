#!/usr/bin/env python3
"""
Aman house-style checker.

Measures a draft against style targets distilled from the 50 highest-ranked
articles on aman.com/stories (47,784 words, crawled 2026-08-13) and reports
every place the draft falls outside the measured range.

Usage:
    python3 aman_style_check.py draft.md                 # long-form editorial (default)
    python3 aman_style_check.py draft.md --mode card     # card / short-form copy
    python3 aman_style_check.py draft.md --json          # machine-readable output
    python3 aman_style_check.py draft.md --verbose       # list every flagged sentence

Exit code is 0 when nothing is FAIL, 1 otherwise, so it can gate a pipeline.
"""

import argparse
import json
import os
import re
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

# --- words the corpus does not use. Counts in the 47,784-word corpus are in
# --- banned_words.json; anything at zero or near-zero is a hard stop here.
BANNED_PATH = os.path.join(HERE, "banned_words.json")
TARGETS_PATH = os.path.join(HERE, "style_targets.json")

SENT_SPLIT = re.compile(r'(?<=[.!?])\s+(?=[A-Z"‘“])')
WORD = re.compile(r"[A-Za-z’']+")
BE = {"is", "are", "was", "were", "be", "been", "being", "am"}
FRONTERS = set(
    """in at from with across on by through over under beyond within beneath above
    along amid amidst among between during after before beside near towards toward
    into onto around throughout against inside outside past since until upon
    as when while where whether though although if because once unless whereas""".split()
)


def load_json(path, default):
    try:
        with open(path, encoding="utf-8") as fh:
            return json.load(fh)
    except (OSError, ValueError):
        return default


def read_draft(path, mode="longform"):
    """Return (raw_text, prose_paragraphs).

    In card mode the label and title lines of a card are dropped before measuring.
    The corpus targets were calibrated on card *bodies* only, so counting a
    two-word label such as "Sonalu" as a sentence would compare against the wrong
    distribution.
    """
    with open(path, encoding="utf-8") as fh:
        raw = fh.read()
    # strip markdown chrome so prose is measured, not formatting
    raw = re.sub(r"```.*?```", " ", raw, flags=re.S)
    raw = re.sub(r"^\s*(#{1,6})\s+.*$", " ", raw, flags=re.M)   # headings
    raw = re.sub(r"^\s*[-*+]\s+", "", raw, flags=re.M)          # bullets
    raw = re.sub(r"^\s*>\s?", "", raw, flags=re.M)              # quotes
    raw = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", raw)        # links/images
    raw = re.sub(r"[*_`]", "", raw)
    paras = [p.strip() for p in re.split(r"\n\s*\n", raw) if len(p.strip()) > 1]
    if mode == "card":
        paras = [p for p in paras if len(p.split()) > 6]
    return raw, paras


def sentences(text):
    text = re.sub(r"\s+", " ", text).strip()
    return [s.strip() for s in SENT_SPLIT.split(text) if len(s.strip()) > 1]


def measure(paras):
    sents = [s for p in paras for s in sentences(p)]
    body = " ".join(sents)
    words = WORD.findall(body)
    n = max(1, len(words))
    lens = [len(WORD.findall(s)) for s in sents] or [0]
    starts = [s.split()[0].lower().strip("“\"‘,.") for s in sents if s.split()]
    consecutive = sum(1 for i in range(1, len(starts)) if starts[i] == starts[i - 1])
    fronted = sum(1 for s in starts if s in FRONTERS)

    return {
        "n_sentences": len(sents),
        "n_words": len(words),
        "n_paragraphs": len(paras),
        "sentences": sents,
        "lengths": lens,
        "sent_mean": round(st.mean(lens), 1),
        "sent_median": st.median(lens),
        "sent_sd": round(st.pstdev(lens), 1) if len(lens) > 1 else 0.0,
        "p90": sorted(lens)[int(0.9 * (len(lens) - 1))] if lens else 0,
        "pct_le5": round(100 * sum(1 for x in lens if x <= 5) / len(lens), 1),
        "pct_le8": round(100 * sum(1 for x in lens if x <= 8) / len(lens), 1),
        "pct_ge30": round(100 * sum(1 for x in lens if x >= 30) / len(lens), 1),
        "pct_ge40": round(100 * sum(1 for x in lens if x >= 40) / len(lens), 1),
        "fronted_pct": round(100 * fronted / max(1, len(starts)), 1),
        "consecutive_opener_pct": round(100 * consecutive / max(1, len(starts)), 1),
        "ly_per1000": round(1000 * sum(1 for w in words if w.lower().endswith("ly") and len(w) > 4) / n, 1),
        "passive_per1000": round(
            1000 * len(re.findall(r"\b(?:is|are|was|were|be|been|being)\s+(?:\w+ly\s+)?\w+(?:ed|en)\b", body, re.I)) / n, 1),
        "be_per1000": round(1000 * sum(1 for w in words if w.lower() in BE) / n, 1),
        "dash_per1000": round(1000 * (body.count("—") + body.count("–")) / n, 2),
        "em_dash_count": body.count("—"),
        "en_dash_count": body.count("–"),
        "semicolon_per1000": round(1000 * body.count(";") / n, 2),
        "excl_per1000": round(1000 * body.count("!") / n, 2),
        "excl_count": body.count("!"),
        "quest_count": body.count("?"),
        "quest_per1000": round(1000 * body.count("?") / n, 2),
        "ttr": round(len(set(w.lower() for w in words)) / n, 3),
        "para_words_mean": round(len(words) / max(1, len(paras)), 1),
        "starts": starts,
    }


def check_range(name, value, lo, hi, unit=""):
    if value < lo:
        return ("WARN", name, f"{value}{unit} is below the corpus range {lo}–{hi}{unit}")
    if value > hi:
        return ("WARN", name, f"{value}{unit} is above the corpus range {lo}–{hi}{unit}")
    return ("PASS", name, f"{value}{unit} (corpus {lo}–{hi}{unit})")


def run(path, mode, verbose):
    targets = load_json(TARGETS_PATH, {})
    banned = load_json(BANNED_PATH, {"hard": [], "soft": []})
    if mode not in targets:
        print(f"unknown mode {mode!r}; expected one of {[k for k in targets if k in ('longform', 'card')]}")
        return 2
    T = targets[mode]
    raw, paras = read_draft(path, mode)
    if not paras:
        print("no prose found in draft")
        return 2
    m = measure(paras)
    findings = []

    sl = T["sentence_len"]
    findings.append(check_range("sentence length mean", m["sent_mean"], *sl["mean"], unit="w"))
    findings.append(check_range("sentence length median", m["sent_median"], *sl["median"], unit="w"))
    if m["sent_sd"] < sl["sd_min"]:
        findings.append(("FAIL", "rhythm variance",
                         f"sentence-length SD {m['sent_sd']} is under {sl['sd_min']}. "
                         "The prose is metronomic; Aman alternates long sentences with very short ones."))
    else:
        findings.append(("PASS", "rhythm variance", f"SD {m['sent_sd']} (min {sl['sd_min']})"))
    if m["p90"] > sl["p90_max"]:
        findings.append(("WARN", "longest sentences", f"90th percentile is {m['p90']}w (max {sl['p90_max']}w)"))

    for k, label in [("pct_le5", "share of sentences ≤5 words"),
                     ("pct_le8", "share of sentences ≤8 words"),
                     ("pct_ge30", "share of sentences ≥30 words"),
                     ("pct_ge40", "share of sentences ≥40 words")]:
        findings.append(check_range(label, m[k], *T["bands"][k], unit="%"))

    findings.append(check_range("fronted-adverbial openings", m["fronted_pct"], *T["fronted_adverbial_pct"], unit="%"))
    for k, label in [("ly_adverbs", "-ly adverbs"), ("passive", "passive constructions"),
                     ("dashes", "parenthetical dashes"), ("semicolon", "semicolons")]:
        key = {"ly_adverbs": "ly_per1000", "passive": "passive_per1000",
               "dashes": "dash_per1000", "semicolon": "semicolon_per1000"}[k]
        findings.append(check_range(label, m[key], *T["per_1000w"][k], unit="/1000w"))

    if m["em_dash_count"] > m["en_dash_count"] and m["em_dash_count"] > 1:
        findings.append(("WARN", "dash style",
                         f"{m['em_dash_count']} em dashes (—) vs {m['en_dash_count']} en dashes (–). "
                         "Aman sets parenthetical dashes as a spaced en dash: 86 vs 7 in the corpus."))

    # Exclamations and questions are absolute in commercial copy but permitted, rarely, as a
    # narrator's interior voice or a reported sound inside first-person narrative. The corpus
    # has 4 exclamations and 7 questions in 26,296 words of prose, and zero of either in 21,561
    # words of card copy.
    sev = "FAIL" if mode == "card" else "WARN"
    if m["excl_per1000"] > T["max_exclamations_per_1000w"]:
        findings.append((sev, "exclamation marks",
                         f"{m['excl_count']} found ({m['excl_per1000']}/1000w). Permitted only as a reported sound or "
                         "narrator's exclamation inside first-person narrative — never in brand or card copy."))
    if m["quest_per1000"] > T["max_questions_per_1000w"]:
        findings.append((sev, "questions",
                         f"{m['quest_count']} found ({m['quest_per1000']}/1000w). Permitted only as the narrator's own "
                         "reflection. Aman never asks the reader a selling question."))
    reader_q = [s for s in m["sentences"]
                if s.rstrip().endswith("?") and re.search(r"\b(you|your|ever wondered|imagine)\b", s, re.I)]
    if reader_q and mode != "longform":
        findings.append(("FAIL", "reader-addressed question", f'e.g. "{reader_q[0][:110]}"'))
    if m["consecutive_opener_pct"] > T["max_consecutive_same_opener_pct"]:
        findings.append(("WARN", "repeated sentence openers",
                         f"{m['consecutive_opener_pct']}% of sentences start with the same word as the one before "
                         f"(corpus 4.3%)"))
    if m["ttr"] < T["type_token_ratio_min"]:
        findings.append(("WARN", "lexical variety", f"type-token ratio {m['ttr']} below {T['type_token_ratio_min']}"))

    pw = T.get("paragraph_words") or T.get("body_words")
    if pw:
        findings.append(check_range("words per paragraph", m["para_words_mean"], *pw, unit="w"))
    if mode == "longform" and "article_words" in T:
        findings.append(check_range("total length", m["n_words"], *T["article_words"], unit="w"))

    low = raw.lower()
    hits_hard = [(w, len(re.findall(r"\b" + re.escape(w) + r"\w*", low))) for w in banned.get("hard", [])]
    hits_hard = [(w, c) for w, c in hits_hard if c]
    hits_soft = [(w, len(re.findall(r"\b" + re.escape(w) + r"\w*", low))) for w in banned.get("soft", [])]
    hits_soft = [(w, c) for w, c in hits_soft if c]
    if hits_hard:
        findings.append(("FAIL", "off-voice vocabulary",
                         ", ".join(f"{w} ×{c}" for w, c in sorted(hits_hard, key=lambda x: -x[1]))))
    if hits_soft:
        findings.append(("WARN", "vocabulary to justify",
                         ", ".join(f"{w} ×{c}" for w, c in sorted(hits_soft, key=lambda x: -x[1]))))

    order = {"FAIL": 0, "WARN": 1, "PASS": 2}
    findings.sort(key=lambda f: order[f[0]])
    fails = sum(1 for f in findings if f[0] == "FAIL")
    warns = sum(1 for f in findings if f[0] == "WARN")

    if getattr(run, "_json", False):
        print(json.dumps({"file": path, "mode": mode,
                          "metrics": {k: v for k, v in m.items() if k not in ("sentences", "starts", "lengths")},
                          "findings": [{"level": a, "check": b, "detail": c} for a, b, c in findings],
                          "fails": fails, "warns": warns}, indent=1))
        return 1 if fails else 0

    print(f"\nAman style check — {os.path.basename(path)}  [{mode}]")
    print(f"{m['n_words']} words, {m['n_sentences']} sentences, {m['n_paragraphs']} paragraphs\n")
    for level, name, detail in findings:
        mark = {"FAIL": "✗", "WARN": "!", "PASS": "✓"}[level]
        if level == "PASS" and not verbose:
            continue
        print(f"  {mark} {level:4s} {name}: {detail}")
    if not verbose:
        print(f"\n  ({sum(1 for f in findings if f[0] == 'PASS')} checks passed — rerun with --verbose to list them)")

    if verbose:
        long_s = [(len(WORD.findall(s)), s) for s in m["sentences"] if len(WORD.findall(s)) >= 40]
        if long_s:
            print("\n  Sentences of 40+ words (corpus keeps these to ~5%):")
            for n_w, s in sorted(long_s, reverse=True)[:8]:
                print(f"    [{n_w}w] {s[:150]}{'...' if len(s) > 150 else ''}")
        short_s = [s for s in m["sentences"] if len(WORD.findall(s)) <= 5]
        if mode == "card":
            print(f"\n  Very short sentences ({len(short_s)}): card copy is smooth by design; "
                  "the corpus median is 0%.")
        else:
            print(f"\n  Short sentences carrying the rhythm ({len(short_s)}): "
                  + ("; ".join(f'"{s}"' for s in short_s[:10])
                     if short_s else "none — the percussion is missing, add some"))

    print(f"\n  {fails} fail, {warns} warn\n")
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description="Check a draft against distilled Aman house style.")
    ap.add_argument("file")
    ap.add_argument("--mode", default="longform", choices=["longform", "card"])
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--verbose", "-v", action="store_true")
    a = ap.parse_args()
    run._json = a.json
    sys.exit(run(a.file, a.mode, a.verbose))


if __name__ == "__main__":
    main()
