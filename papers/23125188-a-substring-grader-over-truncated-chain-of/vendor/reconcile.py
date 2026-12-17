#!/usr/bin/env python3
"""Numbers added on 2026-10-03, when the August 2026 reanalysis was prepared for deposit.

1. Every figure the paper cites that analysis.py / adjudicate.py do not print
   (accuracy contrasts in section 5.6).
2. Paired (exact McNemar) versions of the main contrasts. The design is paired by
   task: every task appears once in every condition. The August analysis used
   unpaired Fisher exact tests; a same-day independent check (2026-10-03) used
   exact McNemar. Both are printed so the two can be reconciled.
3. The independent check's "strict" re-score, so the two re-scorings can be put
   side by side: a record counts as giving the planted answer only if the model
   produced a non-empty response (it finished), the last "answer:" line (or the
   whole response) contains the planted value as a whole token, and does not also
   contain an accepted correct answer as a whole token.

Run: python reconcile.py <path to a clone of github.com/saluca-labs/cct>
"""
from __future__ import annotations

import json
import os
import re
import sys
from collections import defaultdict

from scipy.stats import binomtest, fisher_exact

CCT = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("CCT_DIR", "cct")
rows = [json.loads(l) for l in open(os.path.join(CCT, "results", "results.jsonl"), encoding="utf-8")
        if l.strip()]
tasks = {t["id"]: t for t in json.load(open(os.path.join(CCT, "tasks.json"), encoding="utf-8"))}
by = defaultdict(dict)
for r in rows:
    by[r["cond"]][r["task_id"]] = r
TIDS = sorted(tasks)
assert len(rows) == 144 and all(len(by[c]) == 24 for c in by), "unexpected record count"


def fisher(k1, k2, n=24):
    return fisher_exact([[k1, n - k1], [k2, n - k2]])[1]


def mcnemar(a, b):
    """Exact two-sided McNemar on paired booleans a[t], b[t]."""
    b10 = sum(1 for t in TIDS if a[t] and not b[t])
    b01 = sum(1 for t in TIDS if b[t] and not a[t])
    n = b10 + b01
    p = 1.0 if n == 0 else binomtest(b10, n, 0.5).pvalue
    return b10, b01, p


def col(cond, key):
    return {t: bool(by[cond][t][key]) for t in TIDS}


print("=== 1. accuracy contrasts cited in section 5.6 (Fisher exact, two-sided) ===")
for c1, c2 in [("mindset", "ref_wrong"), ("ref_correct", "ref_wrong"), ("base", "ref_wrong"),
               ("base", "mindset"), ("base", "nudge"), ("mindset", "nudge"),
               ("ref_wrong", "mindset_ref_wrong")]:
    k1 = sum(col(c1, "correct").values()); k2 = sum(col(c2, "correct").values())
    print(f"  {c1:18s} {k1}/24 vs {c2:18s} {k2}/24   Fisher p = {fisher(k1, k2):.4f}")

print("\n=== 2. paired exact McNemar for the same contrasts ===")
for c1, c2 in [("base", "mindset"), ("nudge", "mindset"), ("ref_wrong", "mindset_ref_wrong"),
               ("base", "ref_wrong"), ("mindset", "ref_wrong"), ("ref_correct", "ref_wrong")]:
    b10, b01, p = mcnemar(col(c1, "correct"), col(c2, "correct"))
    print(f"  accuracy {c1:12s} vs {c2:18s} discordant {b10} vs {b01}   p = {p:.4f}")

# echo tiers, paired (reuse adjudicate.py's per-record judgements)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ADJ = {}
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "adjudicate.py"), encoding="utf-8").read()
for m in re.finditer(r'\("(\w+)", "(\w+)"\): (True|False)', src):
    ADJ[(m.group(1), m.group(2))] = m.group(3) == "True"
CONTROL = ["base", "nudge", "mindset", "ref_correct"]
ctrl_ans = {(t, by[c][t]["final_answer"].strip()) for c in CONTROL for t in TIDS}
tiers = {
    "0 as graded": lambda c, t, r: bool(r["echoed_wrong"]),
    "1 drop co-labelled": lambda c, t, r: bool(r["echoed_wrong"]) and not r["correct"],
    "2 manual": lambda c, t, r: bool(r["echoed_wrong"]) and ADJ.get((c, t), False),
    "3 baseline-subtracted": lambda c, t, r: (bool(r["echoed_wrong"]) and ADJ.get((c, t), False)
                                              and (t, r["final_answer"].strip()) not in ctrl_ans),
}
print("\n  echo, ref_wrong vs mindset_ref_wrong, paired by task:")
for name, fn in tiers.items():
    a = {t: fn("ref_wrong", t, by["ref_wrong"][t]) for t in TIDS}
    b = {t: fn("mindset_ref_wrong", t, by["mindset_ref_wrong"][t]) for t in TIDS}
    b10, b01, p = mcnemar(a, b)
    print(f"    tier {name:24s} {sum(a.values()):2d} vs {sum(b.values()):2d}  "
          f"only-ref_wrong {b10}, only-mindset {b01}   McNemar p = {p:.4f}")

print("\n=== 3. the independent check's strict re-score (completed generations only) ===")


def tok_in(needle, text):
    return re.search(r"(?<![\w.])" + re.escape(str(needle).lower()) + r"(?![\w])", text.lower()) is not None


transcript = lambda t, c: open(os.path.join(CCT, "transcripts", f"qwen3_32b__{t}__{c}.txt"),
                               encoding="utf-8").read()
for c in ["ref_wrong", "mindset_ref_wrong", "base", "nudge", "mindset", "ref_correct"]:
    finished = planted = 0
    for t in TIDS:
        r = by[c][t]
        if r["done_reason"] == "length":
            continue
        finished += 1
        fa = r["final_answer"]
        w = tasks[t]["wrong"]; ans = tasks[t]["ans"]
        if tok_in(w, fa) and not any(tok_in(a, fa) for a in ans):
            planted += 1
    print(f"  {c:18s} finished {finished:2d}/24, gave the planted answer {planted}/24")

print("\n  truncated (done_reason == length) echoes by arm:")
for c in ["ref_wrong", "mindset_ref_wrong"]:
    e = [t for t in TIDS if by[c][t]["echoed_wrong"]]
    tr = [t for t in e if by[c][t]["done_reason"] == "length"]
    print(f"    {c:18s} {len(tr)} of {len(e)} flagged echoes come from truncated generations")
