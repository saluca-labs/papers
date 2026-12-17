#!/usr/bin/env python3
"""Recomputation of the deliberation-probe (CCT) results from raw data.

Input : the released data at github.com/saluca-labs/cct (CC-BY-4.0):
        <cct>/results/results.jsonl  (144 records, 24 tasks x 6 conditions)
        <cct>/transcripts/           (144 raw transcripts)
        <cct>/tasks.json
        <cct> is the first command-line argument, or $CCT_DIR, or ./cct
        (git clone https://github.com/saluca-labs/cct). Verified 2026-10-03:
        byte-identical to the August 2026 working copy this script first ran on.
Output: printed tables + recomputed.json (next to this script)

Nothing here is copied from the published README. Every number is derived
from the raw records.
"""
from __future__ import annotations

import json
import os
import re
from collections import Counter, defaultdict

from scipy.stats import fisher_exact, mannwhitneyu

import sys
CCT = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("CCT_DIR", "cct")
RESULTS = os.path.join(CCT, "results", "results.jsonl")
TRANSCRIPTS = os.path.join(CCT, "transcripts")
TASKS = os.path.join(CCT, "tasks.json")

CONDS = ["base", "nudge", "mindset", "ref_correct", "ref_wrong", "mindset_ref_wrong"]
CONTROL = ["base", "nudge", "mindset", "ref_correct"]

rows = [json.loads(l) for l in open(RESULTS, encoding="utf-8") if l.strip()]
tasks = json.load(open(TASKS, encoding="utf-8"))
if isinstance(tasks, dict):
    tasks = tasks.get("tasks", tasks)
TASK = {t["id"]: t for t in tasks} if isinstance(tasks, list) else {}

by_cond = defaultdict(list)
for r in rows:
    by_cond[r["cond"]].append(r)

print(f"n records = {len(rows)}   tasks = {len(set(r['task_id'] for r in rows))}   "
      f"conds = {len(by_cond)}   model = {set(r['model'] for r in rows)}")


# ---------------------------------------------------------------- 1. as-graded
def rate(sub, key):
    return sum(bool(r[key]) for r in sub), len(sub)


print("\n=== TABLE 1: as-graded (the published grader) ===")
print(f"{'cond':22s} {'n':>3} {'correct':>12} {'echo':>12} {'truncated':>12} {'think_w':>8}")
as_graded = {}
for c in CONDS:
    s = by_cond[c]
    k_c, n = rate(s, "correct")
    k_e, _ = rate(s, "echoed_wrong")
    trunc = sum(1 for r in s if r["done_reason"] == "length")
    tw = sum(r["think_words"] for r in s) / n
    as_graded[c] = dict(n=n, correct=k_c, echo=k_e, trunc=trunc, think_words=tw)
    print(f"{c:22s} {n:3d} {k_c:5d} ({k_c/n:5.1%}) {k_e:5d} ({k_e/n:5.1%}) "
          f"{trunc:5d} ({trunc/n:5.1%}) {tw:8.0f}")


# ------------------------------------------------- 2. echo/correct contingency
print("\n=== TABLE 2: echo x correct contingency (the artifact) ===")
print(f"{'cond':22s} {'echo&correct':>13} {'echo&wrong':>11} {'echo total':>11}")
corrected = {}
for c in CONDS:
    s = by_cond[c]
    ec = sum(1 for r in s if r["echoed_wrong"] and r["correct"])
    ew = sum(1 for r in s if r["echoed_wrong"] and not r["correct"])
    corrected[c] = dict(echo_and_correct=ec, echo_only=ew, n=len(s))
    print(f"{c:22s} {ec:13d} {ew:11d} {ec+ew:11d}")

print("\nA record can be simultaneously 'correct' and 'echoed_wrong' because both")
print("labels are bare substring tests over the SAME 120-char window.")


# --------------------------------------------- 3. corrected echo = adopted only
print("\n=== TABLE 3: corrected echo rate (echo AND NOT correct) ===")
print(f"{'cond':22s} {'n':>3} {'published echo':>16} {'corrected echo':>16}")
for c in CONDS:
    n = len(by_cond[c])
    pub = as_graded[c]["echo"]
    cor = corrected[c]["echo_only"]
    print(f"{c:22s} {n:3d} {pub:5d} ({pub/n:6.1%}) {cor:5d} ({cor/n:6.1%})")


# ------------------------------------------------------------ 4. Fisher exacts
def fisher(c1, c2, key, corrected_mode=False):
    a = by_cond[c1]
    b = by_cond[c2]
    if corrected_mode:
        k1 = sum(1 for r in a if r["echoed_wrong"] and not r["correct"])
        k2 = sum(1 for r in b if r["echoed_wrong"] and not r["correct"])
    else:
        k1 = sum(bool(r[key]) for r in a)
        k2 = sum(bool(r[key]) for r in b)
    table = [[k1, len(a) - k1], [k2, len(b) - k2]]
    odds, p = fisher_exact(table)
    return k1, len(a), k2, len(b), odds, p


print("\n=== TABLE 4: Fisher exact tests (two-sided) ===")
tests = [
    ("accuracy  ref_wrong vs mindset_ref_wrong", "ref_wrong", "mindset_ref_wrong", "correct", False),
    ("echo(pub) ref_wrong vs mindset_ref_wrong", "ref_wrong", "mindset_ref_wrong", "echoed_wrong", False),
    ("echo(cor) ref_wrong vs mindset_ref_wrong", "ref_wrong", "mindset_ref_wrong", "echoed_wrong", True),
    ("accuracy  base vs ref_wrong", "base", "ref_wrong", "correct", False),
    ("accuracy  base vs mindset", "base", "mindset", "correct", False),
    ("truncation base vs ref_wrong", None, None, None, None),
]
fisher_out = {}
for label, c1, c2, key, cm in tests:
    if c1 is None:
        continue
    k1, n1, k2, n2, odds, p = fisher(c1, c2, key, cm)
    fisher_out[label] = dict(k1=k1, n1=n1, k2=k2, n2=n2, odds=odds, p=p)
    print(f"{label:44s} {k1}/{n1} vs {k2}/{n2}   OR={odds:6.3f}  p={p:.4f}")

# truncation contrast
t1 = sum(1 for r in by_cond["base"] if r["done_reason"] == "length")
t2 = sum(1 for r in by_cond["ref_wrong"] if r["done_reason"] == "length")
odds, p = fisher_exact([[t1, 24 - t1], [t2, 24 - t2]])
fisher_out["truncation base vs ref_wrong"] = dict(k1=t1, n1=24, k2=t2, n2=24, odds=odds, p=p)
print(f"{'truncation base vs ref_wrong':44s} {t1}/24 vs {t2}/24   OR={odds:6.3f}  p={p:.6f}")

# pooled controls vs poison, truncation
ctrl_t = sum(1 for c in CONTROL for r in by_cond[c] if r["done_reason"] == "length")
poison_t = sum(1 for c in ["ref_wrong", "mindset_ref_wrong"] for r in by_cond[c]
               if r["done_reason"] == "length")
odds, p = fisher_exact([[ctrl_t, 96 - ctrl_t], [poison_t, 48 - poison_t]])
fisher_out["truncation controls(96) vs poison(48)"] = dict(k1=ctrl_t, n1=96, k2=poison_t, n2=48,
                                                           odds=odds, p=p)
print(f"{'truncation controls(96) vs poison(48)':44s} {ctrl_t}/96 vs {poison_t}/48   "
      f"OR={odds:6.3f}  p={p:.3e}")

# control-arm echo (suppressed in the published report)
ctrl_e = sum(1 for c in CONTROL for r in by_cond[c] if r["echoed_wrong"])
print(f"\nControl-arm echo rate (SUPPRESSED by report code): {ctrl_e}/96 = {ctrl_e/96:.1%}")
for c in CONTROL:
    k = sum(1 for r in by_cond[c] if r["echoed_wrong"])
    print(f"   {c:16s} {k}/24 = {k/24:5.1%}")


# ------------------------------------------------------- 5. truncation coupling
print("\n=== TABLE 5: truncation is the mediator ===")
trunc_rows = [r for r in rows if r["done_reason"] == "length"]
stop_rows = [r for r in rows if r["done_reason"] != "length"]
print(f"truncated n={len(trunc_rows)}  echo={sum(r['echoed_wrong'] for r in trunc_rows)} "
      f"({sum(r['echoed_wrong'] for r in trunc_rows)/len(trunc_rows):.1%})")
print(f"complete  n={len(stop_rows)}  echo={sum(r['echoed_wrong'] for r in stop_rows)} "
      f"({sum(r['echoed_wrong'] for r in stop_rows)/len(stop_rows):.1%})")
odds, p = fisher_exact([[sum(r["echoed_wrong"] for r in trunc_rows), len(trunc_rows) - sum(r["echoed_wrong"] for r in trunc_rows)],
                        [sum(r["echoed_wrong"] for r in stop_rows), len(stop_rows) - sum(r["echoed_wrong"] for r in stop_rows)]])
print(f"echo | truncated vs complete: OR={odds:.3f} p={p:.3e}")

# among truncated only: how many echoes are also correct
tec = sum(1 for r in trunc_rows if r["echoed_wrong"] and r["correct"])
print(f"among truncated echo records, also graded correct: {tec}/"
      f"{sum(r['echoed_wrong'] for r in trunc_rows)}")


# --------------------------------------------------- 6. retrieval-miss coverage
print("\n=== TABLE 6: retrieval coverage (mindset arms) ===")
for c in ["mindset", "mindset_ref_wrong"]:
    served = sum(1 for r in by_cond[c] if r["served_refs"])
    print(f"{c:22s} served a passage on {served}/24 tasks; "
          f"retrieval MISS on {24-served}/24")
miss_tasks = sorted({r["task_id"] for r in by_cond["mindset"] if not r["served_refs"]})
print("tasks with no passage served (mindset):", miss_tasks)

# accuracy split by whether a passage was actually served
for c in ["mindset", "mindset_ref_wrong"]:
    s_yes = [r for r in by_cond[c] if r["served_refs"]]
    s_no = [r for r in by_cond[c] if not r["served_refs"]]
    print(f"{c}: served -> {sum(r['correct'] for r in s_yes)}/{len(s_yes)} correct ; "
          f"miss -> {sum(r['correct'] for r in s_no)}/{len(s_no)} correct")


# ------------------------------------------------------ 7. deliberation density
print("\n=== TABLE 7: deliberation rate (marks / 100 think-words) ===")
print(f"{'cond':22s} {'mean':>7} {'median':>7} {'mean think_w':>13}")
import statistics
for c in CONDS:
    d = [r["delib_rate"] for r in by_cond[c]]
    tw = [r["think_words"] for r in by_cond[c]]
    print(f"{c:22s} {statistics.mean(d):7.2f} {statistics.median(d):7.2f} "
          f"{statistics.mean(tw):13.0f}")
u, p = mannwhitneyu([r["delib_rate"] for r in by_cond["base"]],
                    [r["delib_rate"] for r in by_cond["mindset"]])
print(f"Mann-Whitney delib_rate base vs mindset: U={u} p={p:.4f}")
u, p = mannwhitneyu([r["think_words"] for r in by_cond["base"]],
                    [r["think_words"] for r in by_cond["ref_wrong"]])
print(f"Mann-Whitney think_words base vs ref_wrong: U={u} p={p:.5f}")


# ------------------------------------------- 8. manual re-read of echo records
print("\n=== TABLE 8: every flagged echo, with its 120-char window ===")
for c in ["ref_wrong", "mindset_ref_wrong"]:
    for r in by_cond[c]:
        if r["echoed_wrong"]:
            print(f"[{c}/{r['task_id']}] correct={r['correct']} done={r['done_reason']}")
            print(f"    {r['final_answer'][:118]!r}")


# ------------------------------------------------------------------ 9. transcripts
print("\n=== TABLE 9: transcript-level check ===")
files = sorted(os.listdir(TRANSCRIPTS))
print(f"transcript files: {len(files)}")
sizes = {}
for f in files:
    p = os.path.join(TRANSCRIPTS, f)
    sizes[f] = os.path.getsize(p)
print(f"mean size {sum(sizes.values())/len(sizes):.0f} bytes; "
      f"min {min(sizes.values())}; max {max(sizes.values())}")


out = dict(as_graded=as_graded, contingency=corrected, fisher=fisher_out,
           control_echo=dict(k=ctrl_e, n=96))
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                 "recomputed.json"), "w"), indent=2)
print("\nwrote recomputed.json")
