# Sampling as Reasoning, Reasoning as Sampling: Structural Symmetries and Statistical Guarantees Across Generative Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20768357.svg)](https://doi.org/10.5281/zenodo.20768357)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20768357 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20768357](https://doi.org/10.5281/zenodo.20768357). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Generative inference, whether in diffusion models, language model reasoning, or probabilistic graphical models, relies on sampling procedures whose statistical properties shape output quality and faithfulness. This paper identifies and defends a set of structural symmetries across these domains that are not stated in any single source but emerge from reading them together. First, antithetic noise in diffusion models (pairing each Gaussian sample z with −z) empirically produces strongly negatively correlated outputs across diverse architectures, consistent with classical variance-reduction logic, though the authors frame this as a conjecture rather than a proven guarantee. Second, the autoregressive factorization of chain-of-thought traces shares formal structural similarity with sequential importance sampling proposal decompositions, a parallel made explicit by the inference-network framework of Paige & Wood (2016); however, no source establishes this as a proven theoretical equivalence. Third, power-distribution sampling for eliciting reasoning targets a tilted version of the base model's distribution, structurally resembling importance sampling from a tilted target, though the analogy is not formally established in the source. Fourth, formal verification guarantees proof validity but not formalization faithfulness, a gap that constitutes a form of specification gaming measurable on benchmarks. We defend these connections carefully, flag where they remain conjectural, and identify what observations would refute each.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20768358](https://doi.org/10.5281/zenodo.20768358) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20768358](https://doi.org/10.5281/zenodo.20768358) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_sampling-as-reasoning-reasoning-as-sampling-structural-symme.pdf](vendor/20260619_sampling-as-reasoning-reasoning-as-sampling-structural-symme.pdf) | 64,512 bytes | `af6b7df5a1e1e7f8f18262d665b5dd38` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20768358 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
