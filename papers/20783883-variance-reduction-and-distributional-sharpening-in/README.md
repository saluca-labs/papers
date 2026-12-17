# Variance Reduction and Distributional Sharpening in Generative Inference: Statistical Bridges Between Sampling Theory and Sequential Reasoning

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20783883.svg)](https://doi.org/10.5281/zenodo.20783883)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20783883 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20783883](https://doi.org/10.5281/zenodo.20783883). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Several recent preprints in machine learning advance distinct methods, antithetic noise pairing in diffusion models, power-distribution sampling for reasoning, diffusion-styled chain-of-thought, faithfulness diagnosis in multimodal reasoning, and inference networks for sequential Monte Carlo, without explicitly connecting the statistical principles that unite them. This paper argues that a common thread runs through these works: each instantiates or approximates a classical variance-reduction or proposal-learning strategy from Monte Carlo theory, applied to the problem of generative inference. Specifically, we show that (1) antithetic noise pairing in diffusion models and VAEs is a direct instantiation of classical antithetic Monte Carlo, grounded in an empirically supported approximate antisymmetry of score networks; (2) the autoregressive factorization of chain-of-thought reasoning traces is structurally analogous to sequential importance sampling paths, motivating but not formally establishing SMC degeneracy as a diagnostic for reasoning collapse; (3) the 'cutting at decision points' strategy for power-distribution sampling concentrates computation at high-variance branching steps, bearing surface resemblance to variance-reduction ideas in SMC without constituting a formal instantiation; and (4) faithfulness failures in multimodal chain-of-thought are mechanistically linked to decaying visual attention and residual stream shifts, interpretable as systematic underweighting of visual evidence. We carefully bound each analogy by what the primary sources directly support, flagging where formal equivalence has not been established.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-21, [10.5281/zenodo.20783884](https://doi.org/10.5281/zenodo.20783884) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-21 | [10.5281/zenodo.20783884](https://doi.org/10.5281/zenodo.20783884) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260621_variance-reduction-and-distributional-sharpening-in-generati.pdf](vendor/20260621_variance-reduction-and-distributional-sharpening-in-generati.pdf) | 66,891 bytes | `bcbd7bb81063031d5d2aed01c7d5f64f` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20783884 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
