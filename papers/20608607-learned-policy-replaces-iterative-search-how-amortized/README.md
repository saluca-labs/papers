# Learned Policy Replaces Iterative Search: How Amortized Optimization, Differentiable Surrogates, and Data-Augmented Observers Converge on a Candidate Framework for Inference-Time Efficiency in Signal and Image Processing

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20608607.svg)](https://doi.org/10.5281/zenodo.20608607)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-09  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20608607 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20608607](https://doi.org/10.5281/zenodo.20608607). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring bottleneck across signal integrity design, medical image analysis, and task-based image quality assessment is the cost of inference-time computation: iterative black-box optimization loops, large annotated training corpora, and intractable high-dimensional integrals each impose a distinct but structurally similar tax on practical deployment. This synthesis identifies a candidate unifying pattern, **amortizing expensive inference operations offline so that runtime reduces to a single forward pass or a compact low-dimensional projection**, across three recent arXiv preprints spanning electronic design automation (eess.SP) and medical image processing (eess.IV). Specifically, we draw on: (1) amortized neural optimization (ANO) for pre-layout signal integrity design space exploration [corpus:arxiv:2606.07463], which replaces iterative black-box search with a learned global policy trained on differentiable surrogate gradients; (2) synthetic lesional MRI augmentation for focal cortical dysplasia (FCD) detection in low-data regimes [corpus:arxiv:2606.07381], which amortizes annotation cost by substituting generative synthesis for manual labeling; and (3) conjugate-gradient channel construction for ideal observer approximation in medical imaging [corpus:arxiv:2605.29415], which, as a suggestive structural parallel rather than a confirmed instance, amortizes the cost of high-dimensional integral evaluation by projecting image data onto compact, task-matched channel bases computed offline. This is explicitly a heuristic reading, not a derivation: the three works share no common formalism, but each plausibly instantiates the same structural move, shifting expensive computation from the inference phase to an offline learning or construction phase. The candidate thesis is that this offline-amortization pattern constitutes a reusable engineering heuristic whose efficiency gains are governed by a common trade-off: the fidelity loss incurred by the offline approximation versus the computational savings realized at runtime. We propose concrete falsification paths for each claim and acknowledge that the corpus consists of three preprints read at abstract level only; all numerical results should be treated as preliminary. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.29415, 2606.07381, 2606.07463

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-09, [10.5281/zenodo.20609607](https://doi.org/10.5281/zenodo.20609607) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-09, 10.5281/zenodo.20608608</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-09 | [10.5281/zenodo.20609607](https://doi.org/10.5281/zenodo.20609607) | yes (latest) |
| 0 | 2026-06-09 | [10.5281/zenodo.20608608](https://doi.org/10.5281/zenodo.20608608) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260609_static-shock_amortized-inference-signal-integrity-medical-imaging_v2.pdf](vendor/20260609_static-shock_amortized-inference-signal-integrity-medical-imaging_v2.pdf) | 72,329 bytes | `54f63b5ef24993d9970ba9ed22726118` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20609607 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
