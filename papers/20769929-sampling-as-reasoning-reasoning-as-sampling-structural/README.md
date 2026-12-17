# Sampling as Reasoning, Reasoning as Sampling: Structural Parallels and Their Limits Across Generative Models and Language Model Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20769929.svg)](https://doi.org/10.5281/zenodo.20769929)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20769929 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20769929](https://doi.org/10.5281/zenodo.20769929). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Several recent preprints, spanning diffusion models, variational autoencoders, sequential Monte Carlo, chain-of-thought reasoning, and continual learning, independently develop mechanisms that regulate variance, distributional fidelity, or mode coverage during stochastic generation. This paper identifies three defensible structural parallels across these literatures and carefully delineates where the analogy breaks down. First, antithetic noise in diffusion models exploits an empirically confirmed approximate affine antisymmetry of score networks to achieve variance reduction; this mechanism is structurally analogous to classical antithetic variates in Monte Carlo estimation, but whether analogous directional symmetries exist in chain-of-thought step-spaces is not established by the available evidence. Second, autoregressive neural networks can serve as learned proposal distributions in sequential Monte Carlo, mirroring the role of the autoregressive policy in chain-of-thought generation, though a formal recast of CoT as sequential importance sampling is not present in the cited sources. Third, power-distribution sampling for LLM reasoning sharpens the base model distribution in a manner structurally similar to importance-weight reweighting toward a target, but the practical mixing challenge identified in that literature is only loosely analogous to multi-modal MCMC challenges, and the cited sources do not establish a formal equivalence. Throughout, we distinguish claims grounded in primary sources from conjectures that require further theoretical development. **Important caveats.** All cited sources are preprints and have not undergone peer review. The symmetry conjecture underlying the antithetic noise result is explicitly framed as a conjecture in the source paper, not a proven theorem. The three cross-domain bridges presented here are offered as *heuristic readings* of structural similarity across formalisms, not as derivations from a shared formal theory. They should be treated as hypotheses for future theoretical and empirical investigation. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773248](https://doi.org/10.5281/zenodo.20773248) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-20, 10.5281/zenodo.20769930</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773248](https://doi.org/10.5281/zenodo.20773248) | yes (latest) |
| 0 | 2026-06-20 | [10.5281/zenodo.20769930](https://doi.org/10.5281/zenodo.20769930) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_sampling-as-reasoning-reasoning-as-sampling-structural-paral_v2.pdf](vendor/20260619_sampling-as-reasoning-reasoning-as-sampling-structural-paral_v2.pdf) | 74,669 bytes | `f7b3696f643338901381e5994aff16ec` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773248 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
