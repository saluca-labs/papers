# Statistical Sampling Principles as a Partial Unifying Lens for Generative Model Inference: Antithetic Sampling, Amortized Proposals, and Reasoning Chains

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20784580.svg)](https://doi.org/10.5281/zenodo.20784580)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20784580 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20784580](https://doi.org/10.5281/zenodo.20784580). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Several recent lines of work in generative modeling and language model reasoning independently rediscover or repurpose classical statistical sampling ideas, antithetic sampling, amortized proposal distributions, and variance-stratified evaluation, without explicitly connecting them to their shared statistical foundations. This paper synthesizes these parallel developments, identifying a common structural thread: each line of work addresses the challenge of obtaining lower-variance or more representative samples from complex distributions, and each does so by exploiting structural regularities in the target or the model. Specifically, we show that (1) antithetic noise in diffusion models is grounded in classical variance-reduction theory and supported by empirical evidence of near-antisymmetric score functions; (2) amortized inference networks for SMC share the formal objective of learning a parameterized conditional distribution to approximate a posterior, a property that bears structural resemblance, though not formal equivalence, to chain-of-thought policy optimization; and (3) power-distribution sampling for LLM reasoning and stratified evaluation in multimodal benchmarks each invoke sampling efficiency arguments whose classical statistical analogues are well-understood. We are careful to distinguish where the analogy is formally grounded from where it remains a suggestive structural parallel. The synthesis is conceptual rather than empirical; we identify open problems that would need to be solved to make the connections formal.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-21, [10.5281/zenodo.20784581](https://doi.org/10.5281/zenodo.20784581) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-21 | [10.5281/zenodo.20784581](https://doi.org/10.5281/zenodo.20784581) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260621_statistical-sampling-principles-as-a-partial-unifying-lens-f.pdf](vendor/20260621_statistical-sampling-principles-as-a-partial-unifying-lens-f.pdf) | 71,961 bytes | `8d42a731226295879cefcab4c215e9fc` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20784581 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
