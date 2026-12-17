# Sampling as Reasoning, Reasoning as Sampling: Structural Symmetries and Statistical Guarantees Across Generative Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20769159.svg)](https://doi.org/10.5281/zenodo.20769159)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20769159 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20769159](https://doi.org/10.5281/zenodo.20769159). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Generative inference, whether in diffusion models, sequential Monte Carlo, or autoregressive chain-of-thought reasoning, shares a common skeletal concern: how to draw high-quality samples from an intractable target distribution using a tractable proposal. This paper argues, on the basis of existing preprint literature, that three structural parallels across these domains are worth making explicit, while carefully delimiting what those parallels do and do not imply. First, antithetic noise in diffusion models exploits an approximate affine antisymmetry of the learned score function to produce strongly negatively correlated sample pairs, consistent with classical variance-reduction logic but not yet formally unified with it. Second, the autoregressive factorization of chain-of-thought reasoning traces is structurally isomorphic to a sequential importance-sampling product of step-conditional distributions, though the sources support only the structural resemblance, not functional equivalence or formal guarantees. Third, faithfulness failures in LLM reasoning, from causal-validity gaps to specification gaming in formal verification, are documented empirical phenomena whose relationship to proposal-quality failure modes in Monte Carlo inference remains analogical rather than formal. We also note that benchmark stratification by information density parallels variance stratification in stratified sampling, suggesting a methodological import. All claims are hedged to what the cited preprints directly support.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20769160](https://doi.org/10.5281/zenodo.20769160) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20769160](https://doi.org/10.5281/zenodo.20769160) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_sampling-as-reasoning-reasoning-as-sampling-structural-symme.pdf](vendor/20260619_sampling-as-reasoning-reasoning-as-sampling-structural-symme.pdf) | 68,509 bytes | `c33a6697684e0c41f12d2c8d888a53c9` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20769160 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
