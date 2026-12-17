#!/usr/bin/env python3
"""v2 figures. Left as a SEPARATE script so v1's make_figures.py still reproduces v1 exactly.

fig1_v2_three_way.png  - content/plain lift per model in all three harness configurations,
                         with bootstrap CIs, against the never-wrapped gemma2 reference.
fig3_v2_frontier.png   - wrapper-free dose-response on the MEASURED token axis, with the
                         published (wrapped) fable curve for contrast.

Usage: python code\\make_figures_v2.py
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import requests

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)
EMBED = "http://localhost:11434/api/embed"
rng = np.random.default_rng(7)


def emb(t):
    r = requests.post(EMBED, json={"model": "nomic-embed-text", "input": t}, timeout=600)
    r.raise_for_status()
    return np.array(r.json()["embeddings"], float)


def cos(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))


def rows_of(path, conds, domains=None):
    p = ROOT / path
    if not p.exists():
        return []
    rs = [json.loads(l) for l in p.open(encoding="utf-8") if l.strip()]
    rs = [r for r in rs if (r.get("idea") or "").strip() and r.get("condition") in conds]
    if domains:
        rs = [r for r in rs if r["domain"] in domains]
    return rs


def drift_by(rows, key, baseline_val):
    """Embed, build per-domain centroid at baseline_val of `key`, return {val: [drifts]}."""
    for r, e in zip(rows, emb([r["idea"] for r in rows])):
        r["_e"] = e
    bd = defaultdict(list)
    for r in rows:
        bd[r["domain"]].append(r)
    cent = {}
    for d, rs in bd.items():
        base = [x["_e"] for x in rs if x[key] == baseline_val]
        cent[d] = np.mean(base, axis=0) if base else None
    out = defaultdict(list)
    for r in rows:
        c = cent[r["domain"]]
        if c is not None:
            out[r[key]].append(1.0 - cos(r["_e"], c))
    return out


def boot_lift(pl, ct, n=20000):
    L = [(rng.choice(ct, len(ct)).mean() / rng.choice(pl, len(pl)).mean() - 1) * 100
         for _ in range(n)]
    return np.percentile(L, [2.5, 97.5])


# ---------------------------------------------------------------- figure 1 (v2)
SETS = {
    "haiku-4-5": ("data/ideas_claude_cli_haiku_isolation.jsonl",
                  "data/erratum_2026-07/ideas_slimharness_claude-haiku-4-5_isolation.jsonl",
                  "data/arm_c_wrapperfree/ideas_wrapperfree_isolation_claude-haiku-4-5.jsonl", None),
    "opus-4-8":  ("data/ideas_claude_cli_opus_isolation.jsonl",
                  "data/erratum_2026-07/ideas_slimharness_claude-opus-4-8_isolation.jsonl",
                  "data/arm_c_wrapperfree/ideas_wrapperfree_isolation_claude-opus-4-8.jsonl", None),
    "fable-5":   ("data/ideas_claude_cli_claude-fable-5_isolation.jsonl",
                  "data/erratum_2026-07/ideas_slimharness_claude-fable-5_isolation.jsonl",
                  "data/arm_c_wrapperfree/ideas_wrapperfree_isolation_claude-fable-5.jsonl",
                  {"product", "strategy"}),          # science refuses wrapper-free
    "opus-5":    (None,
                  "data/erratum_2026-07/ideas_slimharness_claude-opus-5_isolation.jsonl",
                  "data/arm_c_wrapperfree/ideas_wrapperfree_isolation_claude-opus-5.jsonl", None),
}
CFG = [("published", "#c0553b"), ("slim", "#b0b7c3"), ("wrapper-free", "#2f7ec4")]

lifts, errs = defaultdict(dict), defaultdict(dict)
for name, (pub, slim, wf, doms) in SETS.items():
    for (cfg, _), path in zip(CFG, (pub, slim, wf)):
        if not path:
            continue
        rs = rows_of(path, ("plain", "content"), doms)
        if not rs:
            continue
        d = drift_by(rs, "condition", "plain")
        pl, ct = np.array(d["plain"]), np.array(d["content"])
        if len(pl) < 2 or len(ct) < 2:
            continue
        lifts[name][cfg] = (ct.mean() / pl.mean() - 1) * 100
        lo, hi = boot_lift(pl, ct)
        errs[name][cfg] = (lifts[name][cfg] - lo, hi - lifts[name][cfg])

g = rows_of("data/ideas_ollama_gemma2-9b_isolation.jsonl", ("plain", "content"))
gd = drift_by(g, "condition", "plain")
g_lift = (np.array(gd["content"]).mean() / np.array(gd["plain"]).mean() - 1) * 100

models = list(SETS)
x = np.arange(len(models))
w = 0.26
fig, ax = plt.subplots(figsize=(9.5, 4.6))
for j, (cfg, col) in enumerate(CFG):
    vals = [lifts[m].get(cfg, np.nan) for m in models]
    lo = [errs[m].get(cfg, (0, 0))[0] for m in models]
    hi = [errs[m].get(cfg, (0, 0))[1] for m in models]
    ax.bar(x + (j - 1) * w, vals, w, label=cfg, color=col,
           yerr=[lo, hi], capsize=3, error_kw={"lw": 1, "ecolor": "#444"})
# Reference goes in the LEGEND, not as an annotation: at four model groups there is no
# empty region on the axes that does not collide with a bar or an error whisker.
gline = ax.axhline(g_lift, ls="--", lw=1.4, color="#2a7", zorder=0,
                   label=f"gemma2:9b, never wrapped ({g_lift:+.0f}%)")
ax.set_xticks(x)
ax.set_xticklabels(models)
ax.set_ylabel("content vs plain lift (%)")
ax.set_title("The effect holds in every configuration; its magnitude does not\n"
             "(95% bootstrap CI; fable-5 on 2 domains, science refused wrapper-free)",
             fontsize=10)
ax.legend(frameon=False, fontsize=8.5, ncol=4, loc="upper center",
          bbox_to_anchor=(0.5, 1.02))
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIG / "fig1_v2_three_way.png", dpi=160)
plt.close(fig)
print("wrote fig1_v2_three_way.png")

# ---------------------------------------------------------------- figure 3 (v2)
CURVES = [
    ("opus-5, wrapper-free", "data/arm_c_wrapperfree/ideas_wrapperfree_frontier_claude-opus-5.jsonl",
     None, "#2f7ec4", "o-"),
    ("fable-5, wrapper-free", "data/arm_c_wrapperfree/ideas_wrapperfree_frontier_claude-fable-5.jsonl",
     {"product", "strategy"}, "#1a9e6a", "s-"),
    ("fable-5, published (~26.5k wrapper)", "data/ideas_frontier_claude-fable-5.jsonl",
     None, "#c0553b", "^--"),
]
fig, ax = plt.subplots(figsize=(8.4, 4.6))
for label, path, doms, col, style in CURVES:
    rs = [r for r in (json.loads(l) for l in (ROOT / path).open(encoding="utf-8") if l.strip())
          if (r.get("idea") or "").strip() and (not doms or r["domain"] in doms)]
    if not rs:
        continue
    d = drift_by(rs, "load_target", 0)
    tok = defaultdict(list)
    for r in rs:
        tok[r["load_target"]].append(r.get("input_tokens") or 0)
    xs = [np.mean(tok[L]) for L in sorted(d)]
    ys = [np.mean(d[L]) for L in sorted(d)]
    se = [np.std(d[L], ddof=1) / np.sqrt(len(d[L])) for L in sorted(d)]
    # The first segment spans an UNSAMPLED gap (baseline -> first load point). Drawing it
    # solid would imply a gradual ramp through values we never measured, which is precisely
    # the over-claim the threshold wording avoids. Dotted = interpolation, not data.
    ax.errorbar(xs[:2], ys[:2], yerr=se[:2], fmt=style[0], color=col, capsize=3, lw=0, ms=5)
    ax.plot(xs[:2], ys[:2], ls=":", lw=1.4, color=col, alpha=0.75)
    ax.errorbar(xs[1:], ys[1:], yerr=se[1:], fmt=style, color=col, capsize=3, lw=1.6, ms=5,
                label=label)
ax.axvspan(56, 441, color="#f0c419", alpha=0.16, zorder=0)
ax.annotate("no samples in this band:\nfull effect already reached by the\nfirst load point (441 measured tokens),\nso the threshold is an UPPER BOUND\n(dotted = interpolation, not data)",
            (60, 0.196), fontsize=7.6, color="#7a6000", va="top")
ax.set_xscale("log")
ax.set_xlabel("MEASURED input tokens (usage.input_tokens; v1 used a chars/4 estimate, 19-47% low)")
ax.set_ylabel("off-mainstream drift from the load-0 centroid")
ax.set_title("Saturating switch replicates wrapper-free, from a genuine 56-token baseline",
             fontsize=10)
ax.legend(frameon=False, fontsize=8.5, loc="lower right")
ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.savefig(FIG / "fig3_v2_frontier.png", dpi=160)
plt.close(fig)
print("wrote fig3_v2_frontier.png")
