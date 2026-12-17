# Variance Reduction Principles Across Generative Inference: Antithetic Sampling, Amortized Proposals, and Diffusion-Augmented Reasoning Chains

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20782691.svg)](https://doi.org/10.5281/zenodo.20782691)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20782691 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20782691](https://doi.org/10.5281/zenodo.20782691). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Several recent preprints, spanning diffusion generative models, sequential Monte Carlo (SMC) inference, chain-of-thought (CoT) reasoning in large language models (LLMs), and continual learning, independently engage with a shared structural problem: how to obtain lower-variance, higher-quality samples from complex distributions without proportionally increasing computational cost. This paper offers a **heuristic reading**, not a formal derivation, of these lines of work through the lens of classical variance-reduction principles from Monte Carlo statistics: antithetic variates, amortized proposal learning, and structured noise. We examine: (1) antithetic noise in diffusion models, where pairing Gaussian noise $z$ with $-z$ yields strongly negatively correlated samples across architectures and schedules, with the authors conjecturing (not proving) an approximate affine antisymmetry in score functions; (2) learned SMC proposals via inference networks that amortize the cost of constructing good importance distributions for directed graphical models; (3) diffusion-augmented CoT generation (DiffCoT), which uses a sliding window with causal noise masks to enable revision of earlier reasoning steps; and (4) power-distribution sampling for base LLMs. We identify structural analogies among these approaches while carefully delimiting where the analogy is grounded in cited evidence and where extension to new domains remains speculative. All cited sources are preprints; none of the cross-domain analogies developed here constitutes a proven equivalence. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-21, [10.5281/zenodo.20783696](https://doi.org/10.5281/zenodo.20783696) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-21, 10.5281/zenodo.20782692</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-21 | [10.5281/zenodo.20783696](https://doi.org/10.5281/zenodo.20783696) | yes (latest) |
| 0 | 2026-06-21 | [10.5281/zenodo.20782692](https://doi.org/10.5281/zenodo.20782692) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260621_variance-reduction-principles-across-generative-inference-an_v2.pdf](vendor/20260621_variance-reduction-principles-across-generative-inference-an_v2.pdf) | 75,651 bytes | `411b1e67876a72a5ac56d2e3ca8ec89b` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20783696 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
