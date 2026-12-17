# Dimensionality, Channels, and the Limits of Ideal Observers: A Signal-Processing Synthesis of Computational Tractability in Task-Based Medical Image Quality Assessment

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20519769.svg)](https://doi.org/10.5281/zenodo.20519769)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20519769 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20519769](https://doi.org/10.5281/zenodo.20519769). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Medical imaging systems are routinely designed and optimized against figures of merit (FOMs) that are meant to capture how well a system supports a clinician's diagnostic task, not merely how a reconstructed image looks. The gold standard for such task-based image quality (IQ) assessment is the ideal observer: either the Bayesian Ideal Observer (IO), which is optimal over all possible decision strategies, or its tractable linear cousin, the Hotelling Observer (HO). Both, however, become computationally intractable when applied directly to high-dimensional image data, a barrier that has long prevented their routine use in practical imaging system optimization pipelines. This paper synthesizes the theoretical and algorithmic landscape surrounding this tractability problem, drawing on a recent corpus contribution that introduces a conjugate gradient (CG)-based method for constructing efficient channels, dimensionality-reduction operators that project image data into a subspace where IO and HO computations become feasible [corpus:arxiv:2605.29415]. The thesis advanced here is offered as a *heuristic reading*, not a formal derivation: the channel-construction problem can be productively viewed as a signal subspace estimation problem, and iterative Krylov-space methods such as conjugate gradient appear well-matched to its structure because they implicitly exploit the low-rank geometry of the task-relevant signal manifold without requiring explicit eigendecomposition of the full covariance operator. Whether this reading captures the operative mechanism, rather than merely a structural analogy at the level of formalism, is an open empirical question identified throughout. We situate this contribution within the broader signal-processing framework of dimensionality reduction, matched filtering, and Fisher information geometry, arguing, as a candidate interpretive framing, that the CG-channel approach resembles an adaptive matched filter in a statistical detection sense. We identify the key falsification paths: the approach's practical advantage over prior channel-construction methods (e.g., PCA-based or Laguerre-Gauss channels) is hypothesized to hold when the task-relevant signal occupies a low-dimensional but non-trivially structured subspace, a condition that should fail, and thereby falsify the advantage, when the signal covariance is nearly isotropic or when the background covariance is highly non-stationary in ways that defeat Krylov convergence. We discuss implications for adaptive imaging system design, open algorithmic questions, and the fundamental information-theoretic limits that no channel mechanism can circumvent. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.29415

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20520109](https://doi.org/10.5281/zenodo.20520109) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20519770</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20520109](https://doi.org/10.5281/zenodo.20520109) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20519770](https://doi.org/10.5281/zenodo.20519770) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260602_static-shock_cg-channels-ideal-observers-medical-imaging_v2.pdf](vendor/20260602_static-shock_cg-channels-ideal-observers-medical-imaging_v2.pdf) | 85,162 bytes | `345241df4eebc1a9923c0854c6c6b5c2` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20520109 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
