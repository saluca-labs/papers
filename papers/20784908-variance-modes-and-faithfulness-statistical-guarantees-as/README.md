# Variance, Modes, and Faithfulness: Statistical Guarantees as a Unifying Lens for Sampling and Reasoning in Generative Models

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20784908.svg)](https://doi.org/10.5281/zenodo.20784908)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20784908 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20784908](https://doi.org/10.5281/zenodo.20784908). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Several active research threads in generative modeling, antithetic sampling for diffusion models, power-distribution sampling for reasoning elicitation, autoregressive chain-of-thought factorization, faithfulness evaluation in multimodal reasoning, and correlated latent-variable priors, are typically treated as independent engineering contributions. We argue that classical statistical concepts (variance reduction, mode coverage, and support faithfulness) provide a partial but useful unifying lens across these threads, while carefully demarcating where the analogies are structurally grounded and where they remain surface-level conjectures. Specifically, we show that: (1) antithetic noise in diffusion models is empirically documented to reduce sample correlation across architectures, consistent with the classical antithetic variates principle, though the formal variance bound derivation awaits confirmation of the score-function symmetry conjecture; (2) the autoregressive factorization of chain-of-thought traces is structurally analogous to sequential probabilistic decompositions used in inference networks for SMC, though formal isomorphism is not established; (3) faithfulness failures in multimodal CoT bear surface resemblance to proposal degeneracy in importance sampling, but this analogy is not endorsed by the primary sources; and (4) GP-VAE latent sampling consistency and generative-replay coverage requirements share structural patterns with support-coverage conditions in sequential inference, though no formal equivalence is claimed. We identify concrete, falsifiable conditions under which these analogies could be strengthened or refuted.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-21, [10.5281/zenodo.20784909](https://doi.org/10.5281/zenodo.20784909) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-21 | [10.5281/zenodo.20784909](https://doi.org/10.5281/zenodo.20784909) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260621_variance-modes-and-faithfulness-statistical-guarantees-as-a-.pdf](vendor/20260621_variance-modes-and-faithfulness-statistical-guarantees-as-a-.pdf) | 65,721 bytes | `28df84e5c74292b9abc5cf462794df32` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20784909 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
