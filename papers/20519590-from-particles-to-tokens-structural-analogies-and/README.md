# From Particles to Tokens: Structural Analogies and Open Gaps Between Sequential Monte Carlo and Sampling-Based Reasoning in Language Models

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20519590.svg)](https://doi.org/10.5281/zenodo.20519590)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20519590 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20519590](https://doi.org/10.5281/zenodo.20519590). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Recent work on test-time compute for large language models (LLMs) has converged on methods that generate, score, and aggregate multiple reasoning trajectories. Independently, the Sequential Monte Carlo (SMC) literature has developed rigorous theory for traversing populations of weighted particles through sequences of distributions, with proven guarantees on normalizing-constant estimation and handling of multimodal targets. This paper offers a **heuristic reading**, not a formal derivation, of structural analogies between these two bodies of work, and documents, equally importantly, where the analogy breaks down or remains unestablished. We show that autoregressive chain-of-thought generation admits a product-of-conditionals factorization (established in the DiffCoT preprint) that is superficially similar to sequential importance sampling recursions, but that no cited source formally establishes isomorphism between the two. We document that power-distribution sampling (proposed in the 'Reasoning with Sampling' preprint) shares motivational language with temperature-annealed SMC (analyzed in Salomone et al.), yet no formal derivation of one from the other exists in the available literature. We further note that DiffCoT's sliding diffusion window addresses error-accumulation in multi-step reasoning in ways that are evocative of SMC mutation kernels, but this interpretation is not advanced by the primary source and remains a conjecture. By mapping both the candidate analogies and the open theoretical gaps, we aim to provide a precise agenda for future work that could rigorously import SMC guarantees into LLM reasoning. All cited sources are preprints and have not undergone formal peer review.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30321v1, 2605.30327v1, 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20520080](https://doi.org/10.5281/zenodo.20520080) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20519591</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20520080](https://doi.org/10.5281/zenodo.20520080) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20519591](https://doi.org/10.5281/zenodo.20519591) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260601_from-particles-to-tokens-structural-analogies-and-open-gaps-_v2.pdf](vendor/20260601_from-particles-to-tokens-structural-analogies-and-open-gaps-_v2.pdf) | 81,926 bytes | `a8fbca3ba101f86f45df3e9e64a54765` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20520080 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
