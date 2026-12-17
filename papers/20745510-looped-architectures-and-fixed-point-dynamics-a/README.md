# Looped Architectures and Fixed-Point Dynamics: A Candidate Framework for Adaptive Computation Depth in Transformer-Based Reasoning Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20745510.svg)](https://doi.org/10.5281/zenodo.20745510)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-18  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20745510 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20745510](https://doi.org/10.5281/zenodo.20745510). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring structural pattern appears across several recent preprints in machine learning: rather than scaling model capacity by adding more distinct parameters, systems can instead iterate a shared computational block until a convergence criterion is met, thereby allocating depth adaptively as a function of task difficulty. This paper synthesizes five findings from the cs.AI, cs.LG, and stat.ML arXiv corpus to articulate a candidate framework for what we call *adaptive computation depth via looped fixed-point dynamics*. The central thesis, offered as a heuristic reading rather than a derivation, is that fixed-point convergence provides a principled halting criterion that simultaneously (1) allocates more compute to harder instances, (2) avoids the signal propagation failures that plague deep looped architectures, (3) generalizes across world-model simulation, reasoning benchmarks, and reinforcement learning policy evaluation, and (4) connects mechanistically to the broader idea that iterative refinement in latent space is a distinct scaling axis orthogonal to parameter count and data volume. The five primary sources span: looped transformer architectures for world modelling [corpus:arxiv:2606.18208], fixed-point halting in transformer-based reasoners [corpus:arxiv:2606.18206], compositional generalization via SFT/RL asymmetry [corpus:arxiv:2606.18089], diffusion approximations for temporal-difference learning under Markovian noise [corpus:arxiv:2606.18183], and fast-slow ODE perspectives on hierarchical pretraining [corpus:arxiv:2606.16730]. Two additional sources are included as weakly-connected addenda: infant-inspired exploration noise [corpus:arxiv:2606.16590] and the edge-of-stability continuous-time model [corpus:arxiv:2606.18080]. The primary falsification path is concrete: if fixed-point halting provides no wall-clock or sample-efficiency advantage over depth-matched non-looped baselines on a suite of compositional reasoning tasks stratified by difficulty, the adaptive-depth thesis collapses to a parameter-efficiency story without the claimed computational advantage. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.16590, 2606.16730, 2606.18080, 2606.18089, 2606.18183, 2606.18206, 2606.18208

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-18, [10.5281/zenodo.20745816](https://doi.org/10.5281/zenodo.20745816) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-18, 10.5281/zenodo.20745511</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-18 | [10.5281/zenodo.20745816](https://doi.org/10.5281/zenodo.20745816) | yes (latest) |
| 0 | 2026-06-18 | [10.5281/zenodo.20745511](https://doi.org/10.5281/zenodo.20745511) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260618_amazo_looped-architectures-fixed-point-adaptive-computation-depth_v2.pdf](vendor/20260618_amazo_looped-architectures-fixed-point-adaptive-computation-depth_v2.pdf) | 68,583 bytes | `871dcdec42756058d8c4ab987af2d897` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20745816 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
