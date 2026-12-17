# Sampling as Reasoning, Reasoning as Sampling: Structural Symmetries and Statistical Guarantees Across Generative Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20767947.svg)](https://doi.org/10.5281/zenodo.20767947)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20767947 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20767947](https://doi.org/10.5281/zenodo.20767947). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Generative inference, whether in diffusion models, sequential Monte Carlo, or autoregressive chain-of-thought reasoning, shares a common skeletal concern: how to draw high-quality samples from an intractable target distribution using a tractable proposal. This paper offers a *heuristic reading* of existing preprint literature, arguing that three structural parallels across these domains are worth making explicit, while carefully delimiting what those parallels do and do not imply. First, antithetic noise in diffusion models exploits an approximate affine antisymmetry of the learned score function (itself a conjecture supported by empirical evidence, not a formal proof) to produce strongly negatively correlated sample pairs across tested architectures and schedules, consistent with classical variance-reduction logic but not yet formally unified with it. Second, the autoregressive factorization of chain-of-thought reasoning traces shares the same product form as a sequential importance-sampling weight update, though the cited sources support only this formal resemblance, not functional equivalence or guarantee transfer. Third, faithfulness failures in LLM reasoning, from causal-validity gaps to specification gaming in formal verification, are documented empirical phenomena whose relationship to proposal-quality failure modes in Monte Carlo inference remains a vocabulary-level analogy, not a formal mapping. We also note that benchmark stratification by information density parallels variance stratification in stratified sampling, suggesting a methodological import. All claims are hedged to what the cited preprints directly support; the exercise is explicitly a heuristic reading, not a derivation from a shared formal structure. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773251](https://doi.org/10.5281/zenodo.20773251) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-20, 10.5281/zenodo.20767948</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773251](https://doi.org/10.5281/zenodo.20773251) | yes (latest) |
| 0 | 2026-06-20 | [10.5281/zenodo.20767948](https://doi.org/10.5281/zenodo.20767948) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_sampling-as-reasoning-reasoning-as-sampling-structural-symme_v2.pdf](vendor/20260619_sampling-as-reasoning-reasoning-as-sampling-structural-symme_v2.pdf) | 84,673 bytes | `d0edffb290acd4c3a9f643125c920768` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773251 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
