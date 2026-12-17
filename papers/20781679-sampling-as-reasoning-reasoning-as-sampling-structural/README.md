# Sampling as Reasoning, Reasoning as Sampling: Structural Parallels and Their Limits Across Generative Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20781679.svg)](https://doi.org/10.5281/zenodo.20781679)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20781679 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20781679](https://doi.org/10.5281/zenodo.20781679). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Several active research threads, antithetic noise in diffusion models, power-distribution sampling for chain-of-thought reasoning, inference networks for sequential Monte Carlo, diffusion-styled chain-of-thought, and generative replay in continual learning, share a common substrate: they all manipulate the sampling process of a learned generative model to improve some downstream objective. This paper offers a **heuristic reading** of the structural connections across these threads; it does not derive them from a shared formal framework. We identify four hedged cross-domain bridges: (1) antithetic sampling in diffusion models instantiates classical variance-reduction principles, with empirically observed near-minus-one pairwise noise correlations explained by a conjectured, but unproven, affine antisymmetry of the score network; (2) power-distribution sampling for reasoning shares the reweighting intuition of tempered importance sampling but lacks formal statistical guarantees in the surveyed literature; (3) inference networks for SMC construct proposals via learned inverse graphical models, and a structural analogy to proposal design over reasoning traces is conceptually suggestive but entirely unestablished; and (4) generative replay in continual learning faces a model-fidelity degradation problem structurally reminiscent of, but not formally equivalent to, importance-weight degeneracy in SMC. We treat each bridge at the level of structural analogy, not proven equivalence, and flag precisely what evidence would be required to elevate each to a formal result. All cited sources are preprints and have not undergone peer review. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 1602.06701v2, 2103.07492v4, 2504.15253v2, 2506.06185v2, 2512.09535v2, 2601.03559v2, 2602.07833v1, 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-21, [10.5281/zenodo.20783695](https://doi.org/10.5281/zenodo.20783695) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-21, 10.5281/zenodo.20781680</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-21 | [10.5281/zenodo.20783695](https://doi.org/10.5281/zenodo.20783695) | yes (latest) |
| 0 | 2026-06-21 | [10.5281/zenodo.20781680](https://doi.org/10.5281/zenodo.20781680) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260621_sampling-as-reasoning-reasoning-as-sampling-structural-paral_v2.pdf](vendor/20260621_sampling-as-reasoning-reasoning-as-sampling-structural-paral_v2.pdf) | 82,518 bytes | `fca345897dbf14471c201aea0cb98206` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20783695 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
