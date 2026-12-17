# Variance, Structure, and Guarantees: A Cross-Domain Synthesis of Sampling Foundations Across Generative Models and Statistical Reasoning

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20783023.svg)](https://doi.org/10.5281/zenodo.20783023)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20783023 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20783023](https://doi.org/10.5281/zenodo.20783023). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Variance reduction, structured priors, and faithful inference are foundational concerns shared across statistical sampling theory, generative modeling, and machine reasoning. This paper offers a **heuristic cross-domain reading**, not a formal derivation, of structural parallels identified across several recent preprints. We are explicit throughout about which connections are grounded in the cited sources and which are our own conjectural bridges. First, antithetic sampling in diffusion model inference is empirically documented to produce strongly negative sample correlations across diverse architectures; the authors of the primary source conjecture that score networks learn approximately affine antisymmetric functions, though formal variance bounds remain unestablished and the conjecture is their own, not ours to assert. Second, chain-of-thought reasoning traces in multimodal models are empirically shown to function as post hoc rationalizations rather than faithful reflections of visual evidence; we offer, as our synthesis, not the sources', a heuristic analogy to proposal mismatch in importance sampling. Third, power-distribution sampling for reasoning models concentrates probability mass in ways that superficially resemble tempering in MCMC, with "cutting at decision points" sharing surface structure with SMC resampling; the sources do not assert this equivalence and we do not either. All cited sources are preprints; findings should be treated accordingly. We carefully delimit which connections are source-grounded and which remain conjectural, offering a map of open problems at the intersection of sampling theory and learned inference. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-21, [10.5281/zenodo.20783734](https://doi.org/10.5281/zenodo.20783734) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-21, 10.5281/zenodo.20783024</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-21 | [10.5281/zenodo.20783734](https://doi.org/10.5281/zenodo.20783734) | yes (latest) |
| 0 | 2026-06-21 | [10.5281/zenodo.20783024](https://doi.org/10.5281/zenodo.20783024) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260621_variance-structure-and-guarantees-a-cross-domain-synthesis-o_v2.pdf](vendor/20260621_variance-structure-and-guarantees-a-cross-domain-synthesis-o_v2.pdf) | 75,332 bytes | `d4c749ee5dda78f1c2b4a82285c192f7` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20783734 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
