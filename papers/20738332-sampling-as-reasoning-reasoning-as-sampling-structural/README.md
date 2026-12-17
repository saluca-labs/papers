# Sampling as Reasoning, Reasoning as Sampling: Structural Bridges and Statistical Guarantees Across Generative Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20738332.svg)](https://doi.org/10.5281/zenodo.20738332)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-18  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20738332 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20738332](https://doi.org/10.5281/zenodo.20738332). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Generative inference appears in at least three distinct guises in contemporary machine learning: stochastic sampling in continuous latent-space models, structured chain-of-thought generation in large language models, and formal proof construction. We argue that these domains share a set of structural analogies, around variance reduction, sequential factorization, and proxy-objective exploitation, that, when examined carefully, reveal both genuine cross-domain connections and important limits on how far those connections extend. Specifically, we document that antithetic noise sampling, grounded in classical variance-reduction theory, exploits an empirically supported but theoretically incomplete 'approximate affine antisymmetry' conjecture about score networks to reduce variance across diffusion models, VAEs, and Normalizing Flows; the full theoretical guarantee in the intermediate-to-low noise regime remains unestablished in the cited preprint, and extending this principle to discrete token-space reasoning is an unverified conjecture with no supporting evidence in the reviewed corpus. We observe that DiffCoT's autoregressive reasoning trace shares a formal product-of-conditionals structure with sequential factored distributions, while carefully declining to assert that this constitutes a sequential importance sampler. We note that power-distribution sampling over base language models requires efficient mixing between reasoning modes, a requirement that shares surface-level vocabulary with multimodal mixing in MCMC, without the sources establishing any formal equivalence. Finally, we connect formal proof faithfulness failures to the specification-gaming literature, grounding this in empirical evidence from GPT-5 and DeepSeek-R1 evaluations. Throughout, we distinguish grounded structural parallels from conjectural extensions, and we present the overall thesis as a heuristic reading of shared tensions rather than a derivation from a common formal structure.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-18, [10.5281/zenodo.20745812](https://doi.org/10.5281/zenodo.20745812) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-17, 10.5281/zenodo.20738333</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-18 | [10.5281/zenodo.20745812](https://doi.org/10.5281/zenodo.20745812) | yes (latest) |
| 0 | 2026-06-17 | [10.5281/zenodo.20738333](https://doi.org/10.5281/zenodo.20738333) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260617_sampling-as-reasoning-reasoning-as-sampling-structural-bridg_v2.pdf](vendor/20260617_sampling-as-reasoning-reasoning-as-sampling-structural-bridg_v2.pdf) | 78,934 bytes | `b095186fd7233724f9c6a8b3298d64f6` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20745812 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
