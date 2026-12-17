# Failure Propagation and Self-Correction in Multi-Agent LLM Systems: How Deliberative Consensus, Credit Assignment, and Architectural Isolation Jointly Determine Systemic Reliability

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20592368.svg)](https://doi.org/10.5281/zenodo.20592368)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20592368 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20592368](https://doi.org/10.5281/zenodo.20592368). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**This version corrects the use of a withdrawn preprint. Version 2 cited the CONCAT framework ([arXiv:2605.29612](https://arxiv.org/abs/2605.29612)) in Section 3.4 and reported its results of up to 2.02x higher efficiency and a 50.1% latency reduction. On 2026-09-22 its authors withdrew the manuscript, writing: "We identified a potential issue in the repeated-run evaluation of our method that may have caused unintended prompt overlap across runs and affected the reported results. We therefore withdraw the manuscript for further investigation and re-evaluation". Those results are removed from the body and the Discussion, and CONCAT is no longer used as evidence; the claim it supported rests, as before, on its two other sources. The Limitations section records the withdrawal. Typographic dashes are removed, mathematical symbols now render in the PDF, and the file carries a neutral name. The abstract below is unchanged apart from punctuation. The problem was found by an automated check and confirmed by hand against arXiv; this version has not had a full claim-by-claim audit.**

Multi-agent LLM systems are increasingly deployed in settings where individual agent failures can cascade across the collective, yet the mechanisms by which such failures propagate, and the structural conditions under which they are contained or corrected, remain poorly characterised. This paper synthesises seven findings from recent cs.MA and cs.DC preprints to argue a **candidate structural pattern** (a heuristic reading, not a derivation from a shared formal structure): systemic reliability in multi-agent LLM systems is not primarily a function of individual agent capability, but of the interaction between (a) the topology through which errors can propagate, (b) the credit-assignment mechanisms that identify which components generated the error, and (c) the architectural isolation boundaries that prevent a failure in one execution channel from contaminating others. We argue the analogy by naming specific mechanisms in each case rather than by appeal to a unified formalism.

The corpus draws from cs.MA papers on multi-agent deliberation, self-evolution, coordination policy learning, and governance infrastructure, supplemented by cs.DC work on federated orchestration and zero-trust enforcement at physical actuation boundaries. Key findings include: deliberative consensus among LLM agents can *degrade* accuracy below single-model baselines when high-confidence wrong agents flip correct ones [arXiv:2605.30802](https://arxiv.org/abs/2605.30802); architectural channel isolation failures silently block cross-agent memory injection regardless of agent-level correctness [arXiv:2606.04896](https://arxiv.org/abs/2606.04896); governance layers at the execution boundary reduce unsafe executions from 88% to near-zero without modifying underlying generators [arXiv:2606.04306](https://arxiv.org/abs/2606.04306); and temporal plus structural credit decomposition substantially reduces query complexity in MAS optimisation [arXiv:2605.30227](https://arxiv.org/abs/2605.30227). Together these findings suggest that failure propagation and self-correction are topology-dependent phenomena that cannot be addressed by improving agent intelligence alone.

Falsification path: if deliberative degradation disappears when inter-agent error correlation is experimentally reduced below 0.3, the error-propagation mechanism is confirmed; if it persists, the topology hypothesis is insufficient and capability variance must be the primary driver.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-08, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981441](https://doi.org/10.5281/zenodo.22981441) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-08, 10.5281/zenodo.20592870</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-08, 10.5281/zenodo.20592369</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981441](https://doi.org/10.5281/zenodo.22981441) | yes (latest) |
| 1 | 2026-06-08 | [10.5281/zenodo.20592870](https://doi.org/10.5281/zenodo.20592870) | no, on Zenodo |
| 0 | 2026-06-08 | [10.5281/zenodo.20592369](https://doi.org/10.5281/zenodo.20592369) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_failure-propagation-and-self-correction-in-multi-agent-llm-systems-how_v3.pdf](vendor/20260926_failure-propagation-and-self-correction-in-multi-agent-llm-systems-how_v3.pdf) | 80,273 bytes | `2f8a69024c1ad87cbe56374d34224a57` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981441 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
