# Manifold-Aware Inference Under Data Scarcity: How Resolution Agnosticism, Morphology Conditioning, Multimodal Fusion, Generative Augmentation, Amortized Optimization, and Channel-Based Dimensionality Reduction Jointly Inform a Candidate Signal-Processing Framework for Low-Data Medical Imaging

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20731163.svg)](https://doi.org/10.5281/zenodo.20731163)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-17  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20731163 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20731163](https://doi.org/10.5281/zenodo.20731163). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Medical imaging and physiological signal processing share a structural constraint that rarely receives unified treatment: high-dimensional, heterogeneous measurements must be mapped to clinically meaningful outputs under conditions of systematic data scarcity, resolution mismatch, and distribution shift. This paper synthesizes six recent preprints spanning eess.IV, eess.SP, and eess.AS to argue, as a candidate heuristic reading rather than a formal derivation, that a coherent set of design principles is converging across these domains. Specifically, we identify six mechanisms, resolution-agnostic voxel encoding, demographic-morphology conditioning, cross-modal feature fusion, conditional generative augmentation, amortized surrogate optimization, and conjugate-gradient channel construction, each of which addresses a distinct bottleneck in the inference pipeline. Our thesis is that these mechanisms are not independent engineering choices but rather complementary responses to a shared underlying problem: the mismatch between the effective dimensionality of clinically relevant signal and the dimensionality of the raw measurement space. Drawing on FlexiBrain's native-space fMRI encoding [corpus:arxiv:2606.11500], DMT's FiLM-conditioned PPG transformer [corpus:arxiv:2606.11125], multimodal brain tumor classification via gated cross-attention [corpus:arxiv:2606.11107], MeCo's one-step generative corrector for speech separation [corpus:arxiv:2606.09677], amortized neural optimization for signal integrity design [corpus:arxiv:2606.07463], synthetic FCD lesion augmentation [corpus:arxiv:2606.07381], and conjugate-gradient ideal-observer channel construction [corpus:arxiv:2605.29415], we argue that effective medical inference systems must simultaneously manage three signal-processing tensions: dimensionality versus specificity, fidelity versus generalization, and computational cost versus optimality. The falsification path for the overarching thesis is concrete: a controlled ablation study across at least three of the named systems, removing each mechanism independently, should produce monotonically degrading performance on held-out clinical benchmarks if the mechanisms are genuinely complementary rather than redundant. The ANO framework [corpus:arxiv:2606.07463] connects to the medical inference theme through analogy rather than shared mechanism and should be treated as a hypothesis; see the Weakly-Connected Addendum in the Discussion. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.29415, 2606.07381, 2606.07463, 2606.09677, 2606.11107, 2606.11125, 2606.11500

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-17, [10.5281/zenodo.20731648](https://doi.org/10.5281/zenodo.20731648) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-17, 10.5281/zenodo.20731164</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-17 | [10.5281/zenodo.20731648](https://doi.org/10.5281/zenodo.20731648) | yes (latest) |
| 0 | 2026-06-17 | [10.5281/zenodo.20731164](https://doi.org/10.5281/zenodo.20731164) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260617_static-shock_manifold-aware-inference-low-data-medical-imaging_v2.pdf](vendor/20260617_static-shock_manifold-aware-inference-low-data-medical-imaging_v2.pdf) | 66,199 bytes | `5c24e3613aee787e4719ece6dcee7a73` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20731648 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
