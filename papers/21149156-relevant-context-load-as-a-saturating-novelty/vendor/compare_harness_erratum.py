#!/usr/bin/env python3
"""Erratum analysis: published harness vs slim harness, models pinned.

Reuses the published drift metric VERBATIM from analyze_isolation.py: per domain,
the `plain` centroid is computed from that file's own plain rows, and drift is the
mean cosine distance of a condition's ideas from it. So `plain` drift is
within-condition scatter, and the paper's headline "+96% / +147% / +109%" figures
are the content/plain drift ratios. Both runs use seeds=3 and the same three
domains, so centroids are constructed identically and the ratios are comparable.

The published run used bare aliases; ARM A pins those same models by exact ID, so
the only intended difference is harness vintage. ARM B (Opus 5) has no published
counterpart and is reported as a new arm.

Usage: python code\\compare_harness_erratum.py
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import requests

ROOT = Path(__file__).resolve().parents[1]
PUB_DIR = ROOT / "data"
SLIM_DIR = ROOT / "data" / "erratum_2026-07"
EMBED_URL = "http://localhost:11434/api/embed"

# published alias -> (published file stem, pinned ID that actually ran)
PAIRS = [
    ("haiku", "ideas_claude_cli_haiku_isolation.jsonl", "claude-haiku-4-5"),
    ("opus", "ideas_claude_cli_opus_isolation.jsonl", "claude-opus-4-8"),
    ("fable", "ideas_claude_cli_claude-fable-5_isolation.jsonl", "claude-fable-5"),
]


def embed(texts):
    r = requests.post(EMBED_URL, json={"model": "nomic-embed-text", "input": texts}, timeout=300)
    r.raise_for_status()
    return np.array(r.json()["embeddings"], dtype=float)


def cos(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))


def stats(path: Path):
    """Return {condition: (n, grounded, drift)} using the published metric."""
    if not path.exists():
        return None
    rows = [json.loads(l) for l in path.open(encoding="utf-8") if l.strip()]
    rows = [r for r in rows if r.get("idea") and r.get("condition") in ("plain", "content")]
    if not rows:
        return None
    for r, e in zip(rows, embed([r["idea"] for r in rows])):
        r["_e"] = e

    by_dom = defaultdict(list)
    for r in rows:
        by_dom[r["domain"]].append(r)
    plain_c = {}
    for dom, rs in by_dom.items():
        p = [x["_e"] for x in rs if x["condition"] == "plain"]
        plain_c[dom] = np.mean(p, axis=0) if p else None
    for r in rows:
        c = plain_c[r["domain"]]
        r["_drift"] = (1.0 - cos(r["_e"], c)) if c is not None else float("nan")

    out = {}
    by_cond = defaultdict(list)
    for r in rows:
        by_cond[r["condition"]].append(r)
    for c, rs in by_cond.items():
        g = [x["grounded"] for x in rs if x["grounded"] is not None]
        out[c] = (len(rs),
                  float(np.mean(g)) if g else float("nan"),
                  float(np.mean([x["_drift"] for x in rs])))
    return out


def lift(s):
    """content/plain drift ratio as a percentage increase, the paper's headline stat."""
    if not s or "plain" not in s or "content" not in s:
        return float("nan")
    p, c = s["plain"][2], s["content"][2]
    return (c / p - 1.0) * 100.0 if p > 1e-9 else float("nan")


def main() -> int:
    print("=" * 78)
    print("ERRATUM: published harness vs slim harness (models pinned)")
    print("=" * 78)
    print(f"\n{'model':22s} {'harness':10s} {'plain':>7} {'content':>8} {'lift%':>8} {'grnd_p':>7} {'grnd_c':>7}")
    print("-" * 78)

    published_lifts = {"haiku": 96, "opus": 147, "fable": 109}
    rows_out = []

    for alias, pubfile, pinned in PAIRS:
        pub = stats(PUB_DIR / pubfile)
        slim = stats(SLIM_DIR / f"ideas_slimharness_{pinned}_isolation.jsonl")
        for tag, s in (("published", pub), ("slim", slim)):
            if not s:
                print(f"{pinned:22s} {tag:10s}   (missing)")
                continue
            print(f"{pinned:22s} {tag:10s} {s['plain'][2]:7.3f} {s['content'][2]:8.3f} "
                  f"{lift(s):+8.1f} {s['plain'][1]:7.3f} {s['content'][1]:7.3f}")
        if pub and slim:
            rows_out.append((alias, pinned, lift(pub), lift(slim),
                             pub["plain"][2], slim["plain"][2]))
        print()

    # Opus 5: new arm, no published counterpart
    o5 = stats(SLIM_DIR / "ideas_slimharness_claude-opus-5_isolation.jsonl")
    if o5:
        print(f"{'claude-opus-5':22s} {'slim/NEW':10s} {o5['plain'][2]:7.3f} "
              f"{o5['content'][2]:8.3f} {lift(o5):+8.1f} {o5['plain'][1]:7.3f} {o5['content'][1]:7.3f}")

    print("\n" + "=" * 78)
    print("INTERPRETATION")
    print("=" * 78)
    print("\nClaim under test: relevant load moves ideation off-mainstream with no")
    print("instruction to be original (paper Fig 1). Published lifts, as reported:")
    print("  haiku +96%   opus +147%   fable +109%\n")

    for alias, pinned, lp, ls, pp, ps in rows_out:
        orig = published_lifts.get(alias)
        verdict = ("HOLDS" if ls > 25 else "DOES NOT REPLICATE")
        print(f"  {pinned:20s} recomputed-published {lp:+7.1f}%  slim {ls:+7.1f}%  -> {verdict}")
        if orig is not None and abs(lp - orig) > 20:
            print(f"      NB recomputed published lift ({lp:+.1f}%) differs from the paper's "
                  f"{orig:+d}% -- check condition subset / n")
        print(f"      plain-baseline drift: published {pp:.3f} -> slim {ps:.3f} "
              f"({'lower' if ps < pp else 'higher'} under slim harness)")

    print("\nBaseline-gradient note: the paper reads lower `plain` drift on stronger")
    print("models as a capability gradient (Fable 0.063 vs gemma2 0.110). Claude rows")
    print("carried a large vendor system prompt; gemma2 carried none. If plain drift")
    print("shifts materially under the slim harness, part of that gradient was the")
    print("wrapper, not capability. A wrapper-FREE arm (Messages API, empty system")
    print("prompt) is still required to settle it -- credentials were unset at run time.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
