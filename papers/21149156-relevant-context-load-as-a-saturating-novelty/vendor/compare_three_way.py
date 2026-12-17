#!/usr/bin/env python3
"""Three-way comparison: published harness vs slim harness vs NO harness.

published   = `claude -p`, Claude Code harness as of 2026-07-02 (~26.5k token wrapper)
slim        = `claude -p`, harness after Anthropic's 2026-07-24 system-prompt reduction
wrapperfree = raw Messages API, no system prompt, no tools  <- the gemma2-comparable condition

Drift metric is the PUBLISHED one from analyze_isolation.py, unchanged: per domain, the
`plain` centroid is built from that file's own plain rows, and drift is mean cosine distance
from it. `plain` drift is therefore within-condition scatter, and lift = content/plain - 1.

DOMAIN MATCHING IS LOAD-BEARING. Fable 5 refuses the science domain wrapper-free (bio
classifier, 19/20), so its wrapper-free data covers product+strategy only. Comparing that
against 3-domain published/slim numbers would confound "removed the wrapper" with "dropped a
domain". Every model is therefore compared ONLY across domains present in all three of its
configurations, and published/slim are recomputed on that restricted set.

Usage: python code\\compare_three_way.py
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import numpy as np
import requests

ROOT = Path(__file__).resolve().parents[1]
EMBED = "http://localhost:11434/api/embed"
rng = np.random.default_rng(7)

# model -> (published file, slim file, wrapperfree file)
SETS = {
    "haiku-4-5": ("data/ideas_claude_cli_haiku_isolation.jsonl",
                  "data/erratum_2026-07/ideas_slimharness_claude-haiku-4-5_isolation.jsonl",
                  "data/arm_c_wrapperfree/ideas_wrapperfree_isolation_claude-haiku-4-5.jsonl"),
    "opus-4-8":  ("data/ideas_claude_cli_opus_isolation.jsonl",
                  "data/erratum_2026-07/ideas_slimharness_claude-opus-4-8_isolation.jsonl",
                  "data/arm_c_wrapperfree/ideas_wrapperfree_isolation_claude-opus-4-8.jsonl"),
    "fable-5":   ("data/ideas_claude_cli_claude-fable-5_isolation.jsonl",
                  "data/erratum_2026-07/ideas_slimharness_claude-fable-5_isolation.jsonl",
                  "data/arm_c_wrapperfree/ideas_wrapperfree_isolation_claude-fable-5.jsonl"),
    "opus-5":    (None,
                  "data/erratum_2026-07/ideas_slimharness_claude-opus-5_isolation.jsonl",
                  "data/arm_c_wrapperfree/ideas_wrapperfree_isolation_claude-opus-5.jsonl"),
}
# the only genuinely wrapper-free arm in the PUBLISHED data: a local model, no vendor prompt
GEMMA = "data/ideas_ollama_gemma2-9b_isolation.jsonl"


def embed(texts):
    r = requests.post(EMBED, json={"model": "nomic-embed-text", "input": texts}, timeout=600)
    r.raise_for_status()
    return np.array(r.json()["embeddings"], dtype=float)


def cos(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))


def load(path, domains=None):
    """-> (rows, set_of_domains). Keeps only plain/content rows with a non-empty idea."""
    p = ROOT / path
    if not p.exists():
        return [], set()
    rows = [json.loads(l) for l in p.open(encoding="utf-8") if l.strip()]
    rows = [r for r in rows
            if (r.get("idea") or "").strip() and r.get("condition") in ("plain", "content")]
    if domains is not None:
        rows = [r for r in rows if r["domain"] in domains]
    return rows, {r["domain"] for r in rows}


def drifts(rows):
    for r, e in zip(rows, embed([r["idea"] for r in rows])):
        r["_e"] = e
    by_dom = defaultdict(list)
    for r in rows:
        by_dom[r["domain"]].append(r)
    cent = {}
    for d, rs in by_dom.items():
        p = [x["_e"] for x in rs if x["condition"] == "plain"]
        cent[d] = np.mean(p, axis=0) if p else None
    out = defaultdict(list)
    for r in rows:
        c = cent[r["domain"]]
        if c is not None:
            out[r["condition"]].append(1.0 - cos(r["_e"], c))
    return np.array(out["plain"]), np.array(out["content"])


def boot(pl, ct, n=20000):
    if len(pl) < 2 or len(ct) < 2:
        return float("nan"), float("nan")
    L = [(rng.choice(ct, len(ct)).mean() / rng.choice(pl, len(pl)).mean() - 1) * 100
         for _ in range(n)]
    return np.percentile(L, [2.5, 97.5])


def main():
    # gemma2 reference: the published data's only no-wrapper arm
    grows, _ = load(GEMMA)
    gp, gc = drifts(grows)
    print("=" * 96)
    print("THREE-WAY: published harness  vs  slim harness  vs  NO harness (raw API)")
    print("=" * 96)
    print(f"\nreference  gemma2:9b (local, never wrapped, {len(gp)}+{len(gc)} rows): "
          f"plain={gp.mean():.3f}  content={gc.mean():.3f}  lift={(gc.mean()/gp.mean()-1)*100:+.1f}%\n")
    print(f"{'model':11s} {'config':12s} {'dom':>3} {'n/cell':>6} {'plain':>6} {'content':>7} "
          f"{'lift%':>7} {'95% CI':>19}")
    print("-" * 96)

    MIN_PER_CELL = 5
    for name, (pub, slim, wf) in SETS.items():
        # Domains present wrapper-free decide the comparison set, but a domain needs enough
        # rows in BOTH cells to be usable. Fable's science survives 1/20 calls, and a
        # plain-centroid built from a single row is noise, not a baseline.
        wf_rows, _ = load(wf)
        cnt = defaultdict(lambda: defaultdict(int))
        for r in wf_rows:
            cnt[r["domain"]][r["condition"]] += 1
        wf_doms = {d for d, c in cnt.items()
                   if c["plain"] >= MIN_PER_CELL and c["content"] >= MIN_PER_CELL}
        dropped = {d: dict(c) for d, c in cnt.items() if d not in wf_doms}
        if dropped:
            print(f"  [{name}] domain(s) dropped for too few wrapper-free rows "
                  f"(min {MIN_PER_CELL}/cell): {dropped}")
        if not wf_doms:
            continue
        for cfg, path in (("published", pub), ("slim", slim), ("wrapperfree", wf)):
            if not path:
                print(f"{name:11s} {cfg:12s}   -   (no published arm)")
                continue
            rows, _ = load(path, domains=wf_doms)
            if not rows:
                print(f"{name:11s} {cfg:12s}   -   (missing)")
                continue
            pl, ct = drifts(rows)
            if len(pl) < 2 or len(ct) < 2:
                print(f"{name:11s} {cfg:12s} {len(wf_doms):3d} {len(pl):6d}  (too few rows)")
                continue
            lift = (ct.mean() / pl.mean() - 1) * 100
            lo, hi = boot(pl, ct)
            print(f"{name:11s} {cfg:12s} {len(wf_doms):3d} {len(pl):6d} {pl.mean():6.3f} "
                  f"{ct.mean():7.3f} {lift:+7.1f} [{lo:+7.1f},{hi:+7.1f}]")
        print()

    print("=" * 96)
    print("READING IT")
    print("=" * 96)
    print("""
The paper (SS3.1, SS49) reads LOW `plain` drift on the Claude models as a capability gradient:
stronger models give more consistent canonical answers unprompted (Fable 0.063 vs gemma2 0.110).

But every Claude row was wrapped in ~26,500 tokens of vendor prompt and gemma2 in none, so that
gradient was never wrapper-matched. If `plain` drift RISES as the wrapper is removed
(published -> slim -> wrapperfree) and converges on gemma2's, the gradient was substantially an
artifact of the measurement apparatus rather than a property of the models.

Note `dom` per row: Fable is compared on 2 domains (science refuses wrapper-free), the rest on 3.
Published/slim are recomputed on the SAME restricted set, so the contrast is the harness only.
""")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
