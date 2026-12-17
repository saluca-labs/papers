# Structured Dimensionality Reduction for Ideal Observers: Conjugate Gradient Channels as Adaptive Spectral Filters in Task-Based Image Quality Assessment

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20579743.svg)](https://doi.org/10.5281/zenodo.20579743)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-07  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20579743 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20579743](https://doi.org/10.5281/zenodo.20579743). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Task-based image quality assessment (IQ) in medical imaging is governed by the performance of ideal observers, mathematical constructs that set theoretical upper bounds on detection task performance. The Bayesian Ideal Observer (IO) and the Hotelling Observer (HO), the canonical ideal linear observer, provide objective figures of merit (FOMs) that quantify imaging system performance independent of human perceptual heuristics. Yet their direct application to high-dimensional image data is computationally intractable, a barrier that has historically constrained their deployment in practical system optimization workflows. This paper synthesizes the single corpus source available, an unreviewed preprint on conjugate gradient (CG)-based channel construction for ideal observer approximation [corpus:arxiv:2605.29415], into a broader signal-processing framework. We argue, as a *heuristic reading rather than a derivation*, that CG-based channel construction is structurally analogous to adaptive spectral filtering: the iterative CG process preferentially selects directions in image space that carry maximum task-relevant signal energy, suppressing dimensions that contribute noise without detection benefit. This framing connects channel mechanisms to classical matched-filter theory, Karhunen-Loève decomposition, and iterative Krylov-subspace solvers, providing a conceptual scaffold that may guide both algorithmic extensions and hardware-level system optimization. The primary corpus source is drawn from eess.IV (image and video processing). Because only a single preprint anchors this synthesis, the analysis is necessarily more expository than comparative; all claims about mechanism generalization are explicitly hedged as hypotheses requiring empirical or derivational confirmation. Cross-domain analogies to rate-distortion theory and Bayesian estimation are the least tightly coupled to the source and are relocated to a dedicated addendum. The central falsification path is concrete: if CG-constructed channels do not demonstrably concentrate task-relevant Fisher information into a small subspace more efficiently than fixed basis alternatives (e.g., PCA channels, Laguerre-Gauss channels) on matched detection tasks, the adaptive-filter framing collapses to a restatement of standard dimensionality reduction. We identify specific experimental designs capable of testing this claim. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.29415

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-07, [10.5281/zenodo.20580010](https://doi.org/10.5281/zenodo.20580010) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-07, 10.5281/zenodo.20579744</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-07 | [10.5281/zenodo.20580010](https://doi.org/10.5281/zenodo.20580010) | yes (latest) |
| 0 | 2026-06-07 | [10.5281/zenodo.20579744](https://doi.org/10.5281/zenodo.20579744) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260607_static-shock_cg-channels-adaptive-spectral-filters-ideal-observers_v2.pdf](vendor/20260607_static-shock_cg-channels-adaptive-spectral-filters-ideal-observers_v2.pdf) | 73,933 bytes | `c1c33b3b324914e4c429418a84584f8c` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20580010 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
