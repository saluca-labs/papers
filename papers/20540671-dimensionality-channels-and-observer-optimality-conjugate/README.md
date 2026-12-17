# Dimensionality, Channels, and Observer Optimality: Conjugate Gradient Methods as a Signal-Processing Bridge in Task-Based Medical Image Quality Assessment

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20540671.svg)](https://doi.org/10.5281/zenodo.20540671)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-04  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20540671 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20540671](https://doi.org/10.5281/zenodo.20540671). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Task-based image quality assessment (IQA) in medical imaging demands objective figures of merit (FOMs) that faithfully reflect diagnostic utility rather than perceptual aesthetics. The theoretical gold standard, the Bayesian Ideal Observer (IO) and its linear approximation, the Hotelling Observer (HO), provides exactly such FOMs, but their direct computation on high-dimensional image data is computationally intractable in nearly all clinically realistic scenarios. This paper synthesizes recent work on conjugate gradient (CG)-based channel construction [corpus:arxiv:2605.29415] into a broader signal-processing framework, situating the approach within the classical tension between observer optimality and computational tractability. Our thesis, stated explicitly as a heuristic reading of the abstract rather than a derivation from a shared formal structure, is that the CG method functions as a structured dimensionality-reduction operator whose iterative geometry, Krylov subspace expansion, is naturally aligned with the covariance structure of the signal detection task, making it a principled rather than heuristic compression step. We argue that this alignment is the conjectured mechanism distinguishing CG channels from generic basis projections, and we identify three testable falsification paths: (1) comparing CG-channel HO performance against matched-dimension PCA channels on a fixed detection task, (2) measuring how CG convergence rate scales with the condition number of the background covariance matrix, and (3) verifying that CG-derived channels yield monotonically non-decreasing AUC estimates as the channel count increases. The paper also places the approach in context relative to prior channel families (Laguerre-Gauss, PCA, etc.), discusses the methodological limits imposed by abstract-only reading, and flags where extrapolation beyond the reported abstract is required. This synthesis is intended to assist practitioners designing or optimising medical imaging pipelines where ideal-observer analysis is desired but computationally constrained. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.29415

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-04, [10.5281/zenodo.20541103](https://doi.org/10.5281/zenodo.20541103) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-04, 10.5281/zenodo.20540672</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-04 | [10.5281/zenodo.20541103](https://doi.org/10.5281/zenodo.20541103) | yes (latest) |
| 0 | 2026-06-04 | [10.5281/zenodo.20540672](https://doi.org/10.5281/zenodo.20540672) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260604_static-shock_cg-channels-ideal-observer-medical-image-quality_v2.pdf](vendor/20260604_static-shock_cg-channels-ideal-observer-medical-image-quality_v2.pdf) | 71,258 bytes | `52cfe9f07f5fc8af922289dea292ec15` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20541103 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
