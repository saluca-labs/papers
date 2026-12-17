# Erratum and revision note — v2 (2026-07-27)

**Applies to:** *Relevant Context-Load as a Saturating Novelty Knob in Language Models: A Cross-Family Study*, v1, 2 July 2026, Zenodo `10.5281/zenodo.21149157`.

**Summary in one line:** all three headline findings survive; one interpretive claim is retracted; the measurement apparatus turns out to be a variable we did not control, and that is the substantive addition.

---

## 0. Why there is a v2

v1 generated all Claude ideas through `claude -p`, the vendor CLI. On 2026-07-26 we measured what that actually sends: a 2-token user prompt arrives at the model as **~26,565 tokens** of context (`input_tokens` 2 + `cache_creation_input_tokens` 5,993 + `cache_read_input_tokens` 20,570). The condition v1 labelled "load 0" was never load 0, and the cross-family comparison against a bare local model was never wrapper-matched.

Anthropic also reduced that wrapper substantially on 2026-07-24, which made the apparatus itself a moving part between v1's run and any replication.

v2 re-runs the study in three configurations and reports all three:

| arm | configuration | n/cell |
|---|---|---|
| **published** | `claude -p`, harness as of 2026-07-02 (~26.5k wrapper) | 9 |
| **slim** | `claude -p`, harness after the 2026-07-24 reduction | 30 |
| **wrapper-free** | raw Messages API: no system prompt, no tools | 20–30 |

`gemma2:9b` was always local and never wrapped, so it is the reference point throughout.

---

## 1. What holds

**1.1 Relevant load moves ideation off-mainstream with no instruction to be original.** Confirmed in every configuration and on every model. Every bootstrap CI on the content/plain lift excludes zero; the lowest lower bound across all arms is +3%.

**1.2 The effect is a saturating switch, not a tunable dial.** Confirmed wrapper-free on two models, from a genuine 56-token baseline:

```
                opus-5 (3 domains, n=30)   fable-5 (2 domains, n=20)
  56 tok                     0.102                      0.074
 441 tok                     0.145  <- full effect      0.187  <- full effect
1056 tok                     0.153                      0.188
2024 tok                     0.141                      0.197
3950 tok                     0.130                      0.187
5697 tok                     0.137                      0.167
```

This is the correction that matters most and it runs in the paper's favour: we feared the saturation result was an artifact of measuring on top of 26.5k tokens. It is not. The curve has the same shape measured from 56 tokens.

**1.3 Claude baselines are more canonical than the local model's.** v1 read low `plain` drift on the Claude models as a capability gradient. Wrapper-matched, that holds and strengthens: every Claude model's wrapper-free `plain` drift (0.064–0.093) sits below `gemma2`'s 0.110.

---

## 2. What is corrected

**2.1 The saturation threshold is an upper bound, not a point estimate.** v1 reports "~300 tokens". Both wrapper-free models reach full effect at the first load point, and the design has no sample between 56 and 441 measured tokens. **Corrected: the threshold is ≤441 measured tokens; this design cannot resolve it more finely.**

**2.2 The load axis was nominal, not measured.** v1's `input_tokens` is `len(prompt)//4`, because `claude -p` reports no usage. Measured against nominal:

| nominal | 0 | 300 | 800 | 1600 | 3200 | 4800 |
|---|---|---|---|---|---|---|
| measured | 56 | 441 | 1056 | 2024 | 3950 | 5697 |

The estimate is 19–47% low on the frontier axis (it is accurate to 3–7% on the short isolation prompts). Every x-axis value in Figure 3 shifts accordingly. v2 reports measured `usage.input_tokens`.

**2.3 The context-window figure was wrong.** v1 states a 200K window for the frontier model and derives "0.15% of the window" and "a 50× difference". Fable 5's window is **1M** (Haiku 4.5 is 200K), and `--window 200000` was hardcoded in both `run_claude_cli.py:65` and `run_frontier_claude.py:72`, so every `ratio` field in the released logs uses the wrong denominator. Corrected, saturation is **~0.04% of the window** and the scale gap is **250×**. This strengthens 1.2: filling the window buys even less than we claimed.

**2.4 Temperature 0.7 did not apply to three of four models.** v1 Methods reports "Temperature 0.7". `claude -p` exposes no temperature control, and the parameter is **rejected with a 400** on Fable 5, Opus 4.8 and Opus 5. 0.7 was real for `gemma2` only; the three Claude models ran at vendor default. v2 omits it everywhere and states so.

**2.5 Model identifiers were unpinned aliases.** v1 passed bare `haiku` / `opus` / `claude-fable-5`. `opus` resolved to **Opus 4.8** at run time and resolves to **Opus 5** today, so the released code silently generates from a different model than the paper describes. v2 pins exact IDs and records `model_id` per row.

**2.6 Cross-model ordering was never resolvable.** v1's abstract presents "+49% to +147%" across four models as if it characterised cross-family variation. At n=9 the per-model CIs overlap heavily (e.g. Fable +109% [+51, +197]). The *existence* and *direction* of the effect are robust; the *ranking* was not established. v2 reports CIs on every lift.

**2.7 One interpretive claim is retracted.** v1 §3.1 reads the baseline gradient as "stronger models give more consistent unprompted answers". The Claude-versus-local gap holds (1.3), but the **ordering inside the Claude family does not**: wrapper-free, the lowest `plain` drift belongs to **Haiku 4.5 (0.064)**, the weakest model tested, with Fable 5 at 0.085. That sentence is withdrawn.

---

## 3. What is new

**3.1 The harness is a measurement variable, and an intermediate wrapper is the worst case.** Domain-matched three-way comparison (published and slim recomputed on the same domain set as wrapper-free):

| model | plain drift | | | content/plain lift | | |
|---|---|---|---|---|---|---|
| | pub | slim | free | pub | slim | free |
| haiku-4-5 | 0.107 | 0.122 | 0.064 | +96.1 | +27.5 | +95.2 |
| opus-4-8 | 0.072 | 0.113 | 0.093 | +147.3 | +55.2 | +67.4 |
| fable-5 (2 dom) | 0.067 | 0.089 | 0.085 | +102.1 | +32.1 | +87.6 |
| opus-5 | — | 0.101 | 0.080 | — | +82.8 | +67.2 |
| gemma2 (never wrapped) | | 0.110 | | | +49.0 | |

Published and wrapper-free broadly agree (Haiku +96.1 vs +95.2). The **slim harness is the outlier**, compressing the lift on every model and carrying the highest `plain` drift in every case.

We have no mechanism for why an *intermediate* wrapper would maximise baseline variance while both a very large one and none at all produce tighter baselines. We report it as a reproducible observation at n=20–30 and an open question, not as an explained effect.

**3.2 The wrapper suppresses a safety refusal.** Wrapper-free, Fable 5 refuses the sleep-science domain with `stop_reason: refusal`, `stop_details.category: "bio"` — 19/20 in isolation and **60/60 across every frontier load level**. Opus 5 and Opus 4.8 answer the same prompt without incident. Yet v1 obtained Fable science ideas for both Figure 1 and all 54 frontier samples, through the CLI.

So the vendor wrapper changed *whether an answer was produced at all*, not merely its content. This is a reproducibility constraint worth stating plainly: **that portion of v1's Fable data is only obtainable in a wrapped configuration**, and anyone re-running the released code against the raw API will get refusals where the paper reports ideas.

**3.3 Benign context volume does not explain the suppression (null result).** We tested whether adding benign reference material suppresses the classifier. It does not: refusal was 10/10 at every load from 56 to 5,697 tokens. Volume is ruled out; the plausible remaining explanation is the **system role** itself, which this design cannot test.

**3.4 Thinking defaults are not uniform across the family**, which matters for any cross-model generation study. Observed thinking blocks per 60 wrapper-free calls: Haiku 4.5 **0**, Opus 4.8 **0**, Opus 5 **60**, Fable 5 **41/41** of non-refused calls. v2 takes each model's default and records the observed state per row rather than intervening.

A practical trap follows: `max_tokens` caps thinking **plus** response text. At `max_tokens: 300` Opus 5 returned **1 of 6** non-empty responses, the budget having gone to reasoning. Raised to 2000, 6/6. A tight `max_tokens` on a thinking-by-default model silently yields empty output, not an error.

---

## 4. Scope limits carried forward

**The blinded human rating does not transfer.** It covered v1's 54 Fable frontier ideas, generated wrapped. The wrapper-free arms are different ideas. The groundedness load-invariance claim therefore remains scoped to **v1's wrapper-inclusive set**, unchanged and un-reinterpreted. v2 adds no human rating.

**The published arm is permanently n=9.** The 2026-07-02 harness no longer exists, so those intervals cannot be tightened, ever. Published-versus-slim contrasts are asymmetric (n=9 vs n=30) and the evidence is the consistent direction across models, not any single comparison.

**"Harness vintage" bundles more than the prompt reduction.** Twenty-five days of serving-stack change sit inside that variable. We do not attribute the slim-harness shift specifically to the system-prompt cut.

**Fable 5 is compared on two domains**, science being unobtainable wrapper-free. Published and slim were recomputed on the same two domains so the contrast is the harness alone.

---

## 5. Released-code fixes

- `subprocess.run(..., text=True)` with no `encoding` decodes CLI output with the interpreter's default codec. On a cp1252-default Python it dies in the reader thread on the first non-ASCII generation and then hangs. v1's data is clean (it ran under a UTF-8-default interpreter) but the released code is not portable. Fixed with `encoding="utf-8", errors="replace"`.
- `--window` hardcoded to 200000 in both runners (see 2.3).
- Model aliases replaced with pinned IDs (see 2.5).
- New: `arm_c_wrapperfree.py` (raw Messages API arm), `rerun_erratum.py` (slim-harness arm), `compare_three_way.py`, `compare_harness_erratum.py`.

**Provenance for the new arms:** Claude Code CLI **2.1.219**; config-isolated (`CLAUDE_CONFIG_DIR` with credentials only, empty settings, scratch cwd) which strips our hooks, MCP and project config but *not* the vendor's own system prompt; judge and embeddings unchanged throughout (`gemma2:9b` at temperature 0 seed 7, `nomic-embed-text`).

---

## 6. Bottom line

The paper's three findings stand. Relevant context is a reliable one-shot nudge off the conventional answer; the effect saturates almost immediately and then does nothing; and the threshold is absolute rather than a fraction of the window — more absolute than v1 claimed, at ~0.04% of a 1M window.

What v1 got wrong was not the physics but the instrument. It reported effect magnitudes to three significant figures from n=9, on an axis that undercounted tokens by up to 47%, against a window figure that was 5× off, through an apparatus that contributed ~26,500 tokens of unmeasured context and, in at least one domain, determined whether the model answered at all.

The generalisable lesson is the one we would want another lab to take: **when you measure a model through a harness, you are measuring the harness too.** Report its version, its token cost, and ideally a wrapper-free arm alongside.

— Saluca Labs
