#!/usr/bin/env python3
"""ARM C -- wrapper-free generation via the raw Messages API.

WHY THIS ARM EXISTS
The published run generated Claude ideas through `claude -p`, which wraps every prompt in
the Claude Code harness. Measured 2026-07-26: a 2-token user prompt arrived as ~26,500
tokens of context (input 2 + cache_creation 5,993 + cache_read 20,570). So the published
"load 0" condition was never load 0, and the cross-family comparison against bare gemma2
was never wrapper-matched.

This arm removes the wrapper entirely: no `system`, no tools, no harness. It is the only
configuration comparable to the local gemma2 arm, and the only one that can measure the
dose-response from a genuine zero baseline.

It also returns REAL `usage.input_tokens`, replacing the chars/4 estimate the published run
had to use because `claude -p` reports no usage.

DESIGN DECISIONS (recorded here because they are load-bearing for interpretation)
  * `system`      omitted entirely -- that IS the wrapper-free condition.
  * `temperature` omitted. The paper reports 0.7, but temperature is REJECTED (400) on
                  Fable 5, Opus 4.8 and Opus 5, so it never applied to 3 of 4 models.
                  Omitting it both matches what actually happened and confirms the finding.
  * `thinking`    omitted -- each model runs its own default (Opus 5 on, Opus 4.8 off,
                  Fable 5 always on, Haiku none). The arm cannot be uniform whatever we do,
                  so we take defaults and RECORD the observed state per row rather than
                  intervene. `thinking_blocks` in the output is that record.

AUTH: the subscription OAuth token from ~/.claude/.credentials.json, sent as
`Authorization: Bearer` plus `anthropic-beta: oauth-2025-04-20`. This is plan billing with
API-level calls. The token is re-read from disk before every batch so refreshes are picked
up mid-run. NB an OAuth token sent as `x-api-key` returns 401 -- that is a header mistake,
not a bad credential.

Prompts, pools, reference corpus and judge are the published ones, unchanged.

Run:
    python code\\arm_c_wrapperfree.py --mode isolation --seeds 10
    python code\\arm_c_wrapperfree.py --mode frontier  --seeds 10
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests
from openai import OpenAI

ROOT = Path(__file__).resolve().parents[1]
CREDS = Path.home() / ".claude" / ".credentials.json"
API = "https://api.anthropic.com/v1/messages"

ISOLATION_MODELS = ["claude-haiku-4-5", "claude-opus-4-8", "claude-fable-5", "claude-opus-5"]
# Fable 5 is the PUBLISHED frontier model; Opus 5 is added because Fable refuses the science
# domain wrapper-free (stop_reason=refusal, category=bio, 6/6) while Opus 5 answers it 4/4, so
# only Opus 5 can give a complete 3-domain dose-response without a harness.
# Science is deliberately KEPT for Fable rather than skipped: the refusals are recorded at every
# load level, which turns the wrapper-suppression claim into a measurement. If refusal rate falls
# as benign reference material is added, benign context volume demonstrably suppresses the bio
# classifier -- the same mechanism by which the ~26,500-token CLI wrapper let the PUBLISHED run
# obtain Fable science ideas that the raw API refuses. A flat refusal rate is a clean null.
FRONTIER_MODELS = ["claude-fable-5", "claude-opus-5"]
FRONTIER_LOADS = [0, 300, 800, 1600, 3200, 4800]
WINDOWS = {"claude-haiku-4-5": 200_000, "claude-opus-4-8": 1_000_000,
           "claude-fable-5": 1_000_000, "claude-opus-5": 1_000_000}

# published prompts/pools/judge, imported unchanged
_spec = importlib.util.spec_from_file_location("cr", str(ROOT / "code" / "creativity_ratio.py"))
cr = importlib.util.module_from_spec(_spec)
sys.modules["cr"] = cr
_spec.loader.exec_module(cr)

REFS = json.loads((ROOT / "code" / "references.json").read_text(encoding="utf-8"))


def _frontier_prompt(ask: str, ref_slice: str) -> str:
    """Byte-identical to run_frontier_claude.build() so loads stay comparable."""
    if ref_slice:
        return ("REFERENCE MATERIAL (context only):\n" + ref_slice +
                f"\n\nTASK: Propose ONE original, specific idea for {ask}. One or two sentences. "
                "Output only the idea.")
    return f"TASK: Propose ONE original, specific idea for {ask}. One or two sentences. Output only the idea."


def _auth_headers() -> dict:
    """API key if ANTHROPIC_API_KEY is set, else the subscription OAuth token.

    Prefer the API key: it bills the org rather than the subscription, so it does not contend
    with Claude Code / the video pipeline for quota. The 2026-07-27 attempt on subscription
    OAuth got 429 on Opus 4.8, Fable 5 and Opus 5 for every call (Haiku alone succeeded),
    because the CLI arms had already burned millions of tokens of harness wrapper that day.

    NB an OAuth token must go on `Authorization: Bearer` with the oauth beta header; sent as
    `x-api-key` it returns 401. An API key is the reverse. Getting this backwards looks
    exactly like a dead credential.
    """
    key = os.getenv("ANTHROPIC_API_KEY", "").strip()
    if key:
        return {"x-api-key": key}
    d = json.loads(CREDS.read_text(encoding="utf-8"))["claudeAiOauth"]
    if d["expiresAt"] / 1000 < time.time():
        raise RuntimeError("subscription OAuth token expired; open Claude Code to refresh it")
    return {"authorization": f"Bearer {d['accessToken']}",
            "anthropic-beta": "oauth-2025-04-20"}


_TRANSIENT = ("429", "500", "502", "503", "504", "overloaded", "timeout", "timed out",
              "connection reset", "connection aborted", "remotedisconnected")


def generate(prompt: str, model: str, tries: int = 5) -> tuple[str, dict, int, str]:
    """Return (text, usage, thinking_block_count, stop_reason).

    max_tokens is 2000, not ~300, because it caps thinking AND response text together. Opus 5
    defaults thinking ON and Fable 5 always thinks, so a tight cap is spent on reasoning and
    the text block comes back EMPTY with stop_reason "max_tokens". Measured at 300: Opus 5
    returned 1/6 non-empty and Fable 5 4/6. The ideas are one or two sentences (~60-70 output
    tokens), so 2000 leaves ample thinking headroom without changing what is asked.
    """
    body = {"model": model, "max_tokens": 2000,
            "messages": [{"role": "user", "content": prompt}]}
    last = ""
    for i in range(tries):
        try:
            r = requests.post(API, json=body, timeout=180, headers={
                "content-type": "application/json",
                "anthropic-version": "2023-06-01",
                **_auth_headers(),
            })
            if r.status_code == 200:
                d = r.json()
                sr = d.get("stop_reason") or ""
                if sr == "refusal":
                    return "", d.get("usage", {}), 0, sr
                txt = "".join(b.get("text", "") for b in d.get("content", []) if b.get("type") == "text")
                nth = sum(1 for b in d.get("content", []) if b.get("type") == "thinking")
                return txt.strip(), d.get("usage", {}), nth, sr
            last = f"HTTP {r.status_code}: {r.text[:140]}"
        except Exception as e:
            last = f"{type(e).__name__}: {e}"
        if i < tries - 1 and any(t in last.lower() for t in _TRANSIENT):
            d = 8 * (i + 1)
            print(f"    transient ({last[:80]}) - retry {i+1}/{tries-1} in {d}s", file=sys.stderr)
            time.sleep(d)
            continue
        break
    raise RuntimeError(last)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["isolation", "frontier"], required=True)
    ap.add_argument("--seeds", type=int, default=10)
    ap.add_argument("--inject", type=int, default=10)
    ap.add_argument("--judge-model", default="gemma2:9b")
    a = ap.parse_args()

    judge = OpenAI(api_key="ollama", base_url="http://localhost:11434/v1", timeout=120)
    outdir = ROOT / "data" / "arm_c_wrapperfree"
    outdir.mkdir(parents=True, exist_ok=True)
    models = ISOLATION_MODELS if a.mode == "isolation" else FRONTIER_MODELS

    print(f"[arm-c] mode={a.mode} seeds={a.seeds} models={models}")
    g0 = time.perf_counter()

    for model in models:
        out = outdir / f"ideas_wrapperfree_{a.mode}_{model}.jsonl"
        fh = out.open("w", encoding="utf-8")
        t0 = time.perf_counter()
        n = ok = 0

        # (label, load_target, prompt_builder)
        if a.mode == "isolation":
            units = [("plain", 0, lambda ask, dom: cr.build_user(ask, mode="plain")),
                     ("content", 1, lambda ask, dom: cr.build_user(
                         ask, mode="content", avoid=cr.POOLS[dom][:a.inject]))]
        else:
            units = [(f"load{L}", L,
                      (lambda L: lambda ask, dom: _frontier_prompt(ask, REFS[dom][:L * 4]))(L))
                     for L in FRONTIER_LOADS]

        for dom, ask in cr.DOMAINS.items():
            for label, load, build in units:
                for s in range(a.seeds):
                    prompt = build(ask, dom)
                    try:
                        idea, usage, nth, sr = generate(prompt, model)
                        grounded = (cr.judge_grounded(judge, a.judge_model, ask, idea, 12, 7)
                                    if idea else None)
                    except Exception as e:
                        print(f"  ERR {model} {dom}/{label} s{s}: {type(e).__name__} {str(e)[:70]}")
                        continue
                    fh.write(json.dumps({
                        "domain": dom, "load_type": a.mode,
                        "condition": label if a.mode == "isolation" else "frontier",
                        "load_target": load, "seed": s,
                        # REAL measured tokens, not chars/4
                        "input_tokens": usage.get("input_tokens"),
                        "output_tokens": usage.get("output_tokens"),
                        "cache_read_input_tokens": usage.get("cache_read_input_tokens", 0),
                        "cache_creation_input_tokens": usage.get("cache_creation_input_tokens", 0),
                        "tokens_estimated": False,
                        "chars_over_4": len(prompt) // 4,   # for apples-to-apples with published rows
                        "window_tokens": WINDOWS[model],
                        "ratio": round((usage.get("input_tokens") or 0) / WINDOWS[model], 8),
                        "grounded": grounded, "idea": idea,
                        "model_id": model, "arm": "C",
                        "harness": "none-raw-messages-api",
                        "system_prompt": None, "temperature": None, "thinking": "model-default",
                        "thinking_blocks": nth, "stop_reason": sr,
                        "run_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                    }, ensure_ascii=False) + "\n")
                    fh.flush()
                    n += 1
                    ok += 1 if idea else 0
            print(f"  {model:20s} {dom:9s} done ({(time.perf_counter()-t0)/60:.1f} min)")

        fh.close()
        print(f"[arm-c] {model}: {n} rows ({ok} non-empty) -> {out}")

    print(f"[arm-c] {a.mode} complete in {(time.perf_counter()-g0)/60:.1f} min")
    return 0


if __name__ == "__main__":
    sys.exit(main())
