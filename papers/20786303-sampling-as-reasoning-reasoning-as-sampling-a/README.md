# Sampling as Reasoning, Reasoning as Sampling: A Hedged Structural Survey of Inference Analogies Across Generative Models

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20786303.svg)](https://doi.org/10.5281/zenodo.20786303)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20786303 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20786303](https://doi.org/10.5281/zenodo.20786303). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Several recent lines of work in machine learning have independently converged on a shared operational motif: iterative, correctable sampling as a mechanism for improving the quality of generative outputs. Chain-of-thought reasoning in autoregressive language models, diffusion-styled revision of reasoning traces, power-distribution sampling for training-free reasoning elicitation, differentiable antithetic sampling for variational inference, amortized sequential Monte Carlo proposals in graphical models, and generative replay in continual learning each address a distinct problem yet share a recognizable structural pattern, progressive refinement of a sample toward a higher-quality target. This paper surveys these connections as structural analogies rather than formal equivalences. We carefully distinguish what the primary sources establish from what remains conjecture: none of the cited works formally proves that chain-of-thought generation is sequential importance sampling, that SMC convergence bounds govern power-distribution reasoning, or that antithetic variance reduction transfers to reasoning-trace scoring. What the sources do establish, and what we synthesize, is that each domain independently identifies sample impoverishment or variance as a central bottleneck, and proposes corrective mechanisms (iterative refinement, correlated sampling, amortized proposals, mode-mixing) that are structurally analogous. We argue that recognizing these analogies, while respecting their limits, can guide cross-domain borrowing of techniques. All primary sources are preprints; claims are hedged accordingly.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1, 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-21, [10.5281/zenodo.20786304](https://doi.org/10.5281/zenodo.20786304) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-21 | [10.5281/zenodo.20786304](https://doi.org/10.5281/zenodo.20786304) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260621_sampling-as-reasoning-reasoning-as-sampling-a-hedged-structu.pdf](vendor/20260621_sampling-as-reasoning-reasoning-as-sampling-a-hedged-structu.pdf) | 64,196 bytes | `33973737778855b1cdc44d03be29da9d` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20786304 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
