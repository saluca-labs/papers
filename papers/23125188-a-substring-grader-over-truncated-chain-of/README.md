# A Substring Grader Over Truncated Chain-of-Thought Inverts a Pre-Registered Finding: A Null Result and a Post-Mortem

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23125188.svg)](https://doi.org/10.5281/zenodo.23125188)

> [!IMPORTANT]
> **Corrected.** The latest version (v1.0) carries a correction notice from the author, quoted under [Corrections and version notes](#corrections-and-version-notes). This work has 1 version; cite the concept DOI to always reach the corrected text.

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** preprint  
**Latest version:** v1.0, published 2026-10-03  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.23125188 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.23125188](https://doi.org/10.5281/zenodo.23125188). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**A null result and the post-mortem behind a correction.** This paper recomputes, from the released records, the inference-time probe in *Curated Context, Not Weight Surgery* (concept DOI [10.5281/zenodo.21247053](https://doi.org/10.5281/zenodo.21247053)). It is the internal re-analysis of 10 August 2026 that the corrected version of that paper (v0.3, [10.5281/zenodo.23124700](https://doi.org/10.5281/zenodo.23124700)) refers to, written up in full. The data are public at [github.com/saluca-labs/cct](https://github.com/saluca-labs/cct).

We pre-registered (in a dated plan written before the run, released with the data) a probe testing whether a curated reasoning “mindset”, served as retrieved context, protects a language model against a poisoned reference answer: 6 conditions × 24 tasks on qwen3:32b, 144 generations. The original reading was that a poisoned reference was echoed 45.8% of the time and that the mindset cut this to 33.3%. That finding is an artifact, and correcting it removes the effect. Three defects compound. (i) The “correct” and “echoed” labels are both substring tests over the same 120-character window, so 8 of the 11 flagged echoes on the poison arm are records the same grader also marked correct, in which the model explicitly rejects the poison. (ii) The 1,200-token generation cap truncated 20 of 24 poison-arm generations against 3 of 24 at baseline, so the grader read the tail of an unfinished reasoning trace instead of an answer. (iii) The report code hid a 7.3% false-positive echo rate on the control arms, including a task whose planted wrong answer (“1”) is a substring of its correct answer (“12”).

Under four progressively stricter adjudications the protective effect is −12.5, +12.5, +4.2 and +4.2 points. Only the published tier has the protective sign, and nothing is significant at any tier (Fisher p = 0.56, 0.46, 1.00, 1.00; paired exact McNemar p = 0.45, 0.38, 1.00, 1.00). Because most poison-arm generations never produced an answer, the run cannot say whether the poison was adopted at all. The transferable lesson is narrow and concrete: a string grader that falls back to unstructured chain-of-thought measures reasoning *about* answers, and it fails most on exactly the arm where reasoning is longest. The paper closes with eight inexpensive harness recommendations and a revision note listing what changed from the August draft.

Deposited with the recomputation scripts (analysis.py, adjudicate.py, reconcile.py), which take a clone of the data repository as their argument, and the per-record adjudication. Cite the original paper by its concept DOI, which resolves to the corrected latest version.

## Corrections and version notes

**Version v1.0, 2026-10-03, [10.5281/zenodo.23125189](https://doi.org/10.5281/zenodo.23125189) (latest):**

> AI transparency: an agentic LLM system (Saluca Labs) ran the recomputation, drafted the manuscript and prepared this deposit under human direction; the Tier 2 adjudication judgements are recorded per record in adjudicate.py so they can be contested. The human author is accountable for all claims. No claim should be treated as established solely because an AI produced it. Reanalysis of the data released with 'Curated Context, Not Weight Surgery' (concept DOI 10.5281/zenodo.21247053); written August 2026, deposited with the v0.3 correction of that paper (10.5281/zenodo.23124700).
>
> **v0.3 (2026-10-03). Correction.** An internal re-analysis of the released per-generation records ([github.com/saluca-labs/cct](https://github.com/saluca-labs/cct)) on 10 August 2026 found that the poisoned-reference results reported in v0.1 and v0.2 do not measure what the paper says they measure. The full re-analysis behind this correction, with the failure chain, a four-tier sensitivity analysis and the recomputation scripts, is published separately as *A Substring Grader Over Truncated Chain-of-Thought Inverts a Pre-Registered Finding: A Null Result and a Post-Mortem* ([10.5281/zenodo.23125189](https://doi.org/10.5281/zenodo.23125189)). Publishing this correction took until now because the lab is small and it was queued behind other work. 20 of the 24 poisoned-reference generations and 14 of the 24 mindset-plus-poison generations reached the 1,200-token generation limit before producing a final answer. For those, the scorer read the last 120 characters of the reasoning trace and counted an “echo” whenever the planted wrong answer appeared there as a substring, including traces where the model was explicitly rejecting it. We therefore withdraw the claims that a poisoned reference is echoed as the final answer 46% of the time, that the mindset cuts this to 33%, that three poisoned trials flip back to the correct answer, and that the mindset demonstrably blunts the poisoned reference. The 4% echo reported for the correct-reference condition is the same substring artifact (the planted answer “1” matches the correct answer “12”) and is also withdrawn. What the records do support: a confident wrong reference made the model fail to finish within the limit in 20 of 24 runs, against 1 to 3 of 24 for the other conditions, and the mindset reduced that to 14 of 24. The accuracy results are unchanged (base 79%, nudge 79%, mindset 92%, correct reference 96%), but the mindset gain is three tasks of 24 and is not statistically significant at this sample size, so we no longer call the probe “powered”. This version also discloses that 6 of the 24 tasks were retrieval misses that served no mindset passages, fixes two internal inconsistencies (“19 reported here” and “+10”), narrows “structurally cannot commit” to the training-time failure, describes TKHR as patent pending, and fixes the author line. The paper is otherwise unchanged apart from punctuation. Cite the concept DOI, [10.5281/zenodo.21247053](https://doi.org/10.5281/zenodo.21247053), which always resolves to the latest version.
>
> A position/response paper to the 2026 line of work showing that on-policy self-distillation (OPSD) degrades, rather than improves, the reasoning of small ‘thinking’ models by suppressing the deliberation tokens (‘Wait’, ‘Let’, ‘Maybe’) that carry multi-step search. We argue that for a large, under-named class of needs, *temporary, task-scoped functional tuning*, the right response is not to repair weight-level distillation but to avoid it.
>
> **Curated Context Tuning (CCT).** We describe serving a small model reasoning-shaped, human-readable, hash-chained curated context (‘mindsets’) on demand over the Model Context Protocol (MCP), leaving the base reasoning prior untouched. CCT does not commit the training-time failure the literature identifies: it never overwrites the prior, its corpora are δ_IT-shaped (method and heuristics) rather than δ_ref-shaped (answer keys), and its supervision is readable rather than silent.
>
> **Empirical probe (n=144).** An inference-time probe (24 reasoning-trap tasks × 6 context conditions, qwen3:32b, one sample per cell). A correct reference served as context does not reproduce the training-time collapse. A *poisoned* reference most often drove the model into reasoning that did not finish within the 1,200-token generation limit (20 of 24 runs, against 1 to 3 of 24 in the other conditions), so whether it would have adopted the planted answer is not measured. A δ_IT mindset lifted accuracy from 79% to 92% (three tasks of 24) at deliberation parity with base, while a generic ‘think-carefully’ nudge left it at 79%; the correct answer key reached 96% with deliberation below base. The direction matches the δ_IT and δ_ref distinction, but at this sample size none of the differences is statistically significant.
>
> CCT is positioned as complementary to (not a competitor of) weight-level methods: a curated mindset is precisely the clean, question-conditioned reasoning target such methods work to reconstruct, and it is auditable and attributable in a way weight-baked knowledge is not. This record is a preprint (v0.3); the probe harness, per-generation records, and transcripts are released for inspection.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| v1.0 | 2026-10-03 | [10.5281/zenodo.23125189](https://doi.org/10.5281/zenodo.23125189) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [Substring-Grader-Null-Result.pdf](vendor/Substring-Grader-Null-Result.pdf) | 130,390 bytes | `0faac7a6d314760578533baaa9a5ad4a` | mirrored, md5 verified |
| [adjudicate.py](vendor/adjudicate.py) | 6,313 bytes | `6b5822b88e7638aee833034f8fd7c308` | mirrored, md5 verified |
| [analysis.py](vendor/analysis.py) | 10,521 bytes | `a10543ecc2990b423cf497b5608e9653` | mirrored, md5 verified |
| [reconcile.py](vendor/reconcile.py) | 5,560 bytes | `0a915bf2f534711dfcb13a2520344aac` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/cct

Other related identifiers on the record:

- isSupplementTo: https://doi.org/10.5281/zenodo.21247053
- references: https://doi.org/10.5281/zenodo.23124700

## Source

Mirrored from Zenodo record https://zenodo.org/records/23125189 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
