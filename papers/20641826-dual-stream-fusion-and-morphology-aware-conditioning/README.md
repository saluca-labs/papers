# Dual-Stream Fusion and Morphology-Aware Conditioning: How Multimodal Feature Fusion, Auxiliary Supervision, Generative Augmentation, and Amortized Optimization Converge on a Candidate Framework for Data-Efficient Medical Signal and Image Analysis

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20641826.svg)](https://doi.org/10.5281/zenodo.20641826)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-11  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20641826 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20641826](https://doi.org/10.5281/zenodo.20641826). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Medical signal and image analysis faces a recurring structural tension: the information needed for reliable clinical inference is distributed across multiple modalities, waveform morphologies, and population subgroups, yet labeled data are scarce and inference must ultimately be computationally tractable. This paper synthesizes five findings from recent eess.SP, eess.IV, and eess.AS preprints to argue that a coherent, if not yet formally unified, candidate design pattern is visible across these subfields. The pattern has four components: (1) *dual-stream or multi-branch architectures* that encode complementary information sources in parallel before fusion; (2) *auxiliary morphology or task-specific supervision heads* that prevent shortcut learning by forcing attention to clinically meaningful signal features; (3) *conditional generative augmentation* that expands effective training set size in low-data regimes; and (4) *amortized or one-step inference* that replaces iterative search with a learned policy, recovering computational tractability without proportionate loss in output quality. We draw on a cuffless blood-pressure estimator conditioned on demographics and waveform morphology [corpus:arxiv:2606.11125], a multimodal brain-tumor classifier fusing MRI with radiomic features [corpus:arxiv:2606.11107], a one-step generative corrector for multi-channel speech separation [corpus:arxiv:2606.09677], an amortized neural optimizer for signal-integrity design [corpus:arxiv:2606.07463], and a synthetic-lesion augmentation study for focal cortical dysplasia detection [corpus:arxiv:2606.07463]. *(Note for human reviewer: the same arXiv identifier [corpus:arxiv:2606.07463] is used above for both the amortized neural optimizer and the FCD augmentation study; this may indicate a corpus-ID collision in the source material and should be verified before any further use of this synthesis.)* We additionally note a weakly connected result on conjugate-gradient channel construction for ideal observers [corpus:arxiv:2605.29415] in a dedicated addendum subsection; it is not part of the main four-component argument. This synthesis is a heuristic reading, not a derivation: the four components are structurally analogous across domains but share no common formal proof. The primary falsification path is an ablation study that simultaneously removes auxiliary supervision and demographic conditioning from the PPG model and removes radiomic stream gating from the brain-tumor model; if accuracy and calibration do not degrade significantly, the claim that complementary-stream fusion is load-bearing collapses. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.29415, 2606.07463, 2606.09677, 2606.11107, 2606.11125

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-11, [10.5281/zenodo.20642330](https://doi.org/10.5281/zenodo.20642330) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-11, 10.5281/zenodo.20641827</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-11 | [10.5281/zenodo.20642330](https://doi.org/10.5281/zenodo.20642330) | yes (latest) |
| 0 | 2026-06-11 | [10.5281/zenodo.20641827](https://doi.org/10.5281/zenodo.20641827) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260611_static-shock_dual-stream-fusion-morphology-supervision-medical-signal-image_v2.pdf](vendor/20260611_static-shock_dual-stream-fusion-morphology-supervision-medical-signal-image_v2.pdf) | 69,586 bytes | `4be120cba7f1ef8dbe8ff6bf2adee4c5` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20642330 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
