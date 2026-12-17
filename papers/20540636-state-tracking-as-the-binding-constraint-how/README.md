# State Tracking as the Binding Constraint: How Long-Horizon Coherence Failures Unify Agentic Data Analysis, Clinical Decision-Making, and Multi-Turn Tool Use

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20540636.svg)](https://doi.org/10.5281/zenodo.20540636)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20540636 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20540636](https://doi.org/10.5281/zenodo.20540636). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**This version corrects two wrong arXiv identifiers in the list of papers that were considered and dropped. IntraShuffler is [arXiv:2606.02563](https://arxiv.org/abs/2606.02563) (version 2 cited [arXiv:2606.02536](https://arxiv.org/abs/2606.02536)), and the paper on tracking the behavioural traits of agents through skill-file edits is [arXiv:2606.02536](https://arxiv.org/abs/2606.02536) (version 2 cited [arXiv:2606.02530](https://arxiv.org/abs/2606.02530), an unrelated paper). Neither paper is used as evidence, so the thesis and every claim are unchanged. Typographic dashes are also removed and the file carries a neutral name. The errors were found by an automated check and confirmed by hand against arXiv; this version has not had a full claim-by-claim audit.**

A recurring failure pattern appears across three superficially distinct domains in recent machine learning research: agents that perform well on isolated steps but degrade sharply when required to maintain coherent, evolving state across many sequential decisions. This paper synthesises findings from benchmarks and theoretical analyses spanning long-horizon data analysis, clinical inpatient simulation, multi-hop question answering, continual learning, MCP-based personal tool use, and agentic mathematical research to argue that *state tracking coherence*, the capacity to maintain, update, and compose an accurate internal representation of task context across turns, is a binding upstream constraint on agentic performance, distinct from and not reducible to per-step reasoning quality. This is a **heuristic reading** that unifies sources by a shared failure signature rather than by a single formal mechanism; we name the mechanism-gap explicitly and propose falsification paths throughout. No single formal derivation connects all cited results; the cross-domain pattern is suggestive, not conclusive.

Sources are drawn primarily from cs.AI and cs.LG preprints from May and June 2026. The central thesis is that long-horizon performance collapse is not primarily a reasoning deficit but a *state representation deficit*: agents lose track of what has been established, what has been revised, and what remains open. Primary evidence comes from [arXiv:2605.30434](https://arxiv.org/abs/2605.30434) (LongDS-Bench, 68 tasks, best model 48.45% accuracy with ~47-point drop from early to late turns), [arXiv:2606.02568](https://arxiv.org/abs/2606.02568) (ClinEnv, 0.17 F1 on management actions vs. 0.51 on discharge diagnosis), [arXiv:2606.02461](https://arxiv.org/abs/2606.02461) (AgentCL, continual learning across compositional task streams), and [arXiv:2606.02488](https://arxiv.org/abs/2606.02488) (RASER, cost-accuracy routing in multi-hop QA). Two additional sources, [arXiv:2606.02470](https://arxiv.org/abs/2606.02470) (MCP-Persona) and [arXiv:2606.02484](https://arxiv.org/abs/2606.02484) (Iteris), are included as suggestive rather than evidential; their connections to the thesis are inferential and are flagged in a dedicated weakly-connected addendum. Falsification path: an ablation that injects a perfect external state ledger into a failing agent and measures whether late-turn performance recovers to early-turn levels would distinguish state-tracking failure from reasoning failure. If performance does not recover, the thesis is weakened.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-04, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981438](https://doi.org/10.5281/zenodo.22981438) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-04, 10.5281/zenodo.20541076</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-04, 10.5281/zenodo.20540637</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981438](https://doi.org/10.5281/zenodo.22981438) | yes (latest) |
| 1 | 2026-06-04 | [10.5281/zenodo.20541076](https://doi.org/10.5281/zenodo.20541076) | no, on Zenodo |
| 0 | 2026-06-04 | [10.5281/zenodo.20540637](https://doi.org/10.5281/zenodo.20540637) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_state-tracking-as-the-binding-constraint-how-long-horizon-coherence_v3.pdf](vendor/20260926_state-tracking-as-the-binding-constraint-how-long-horizon-coherence_v3.pdf) | 70,279 bytes | `75175bd48e93cfbc81c94dba0fc0f328` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981438 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
