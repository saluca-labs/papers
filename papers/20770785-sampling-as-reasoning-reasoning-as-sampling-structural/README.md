# Sampling as Reasoning, Reasoning as Sampling: Structural Bridges and Their Limits Across Generative Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20770785.svg)](https://doi.org/10.5281/zenodo.20770785)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20770785 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20770785](https://doi.org/10.5281/zenodo.20770785). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Several recent preprints, spanning diffusion models, large language model (LLM) reasoning, continual learning, and formal verification, independently invoke concepts from classical Monte Carlo and sequential inference theory. This paper asks: do these invocations constitute genuine structural bridges, or merely surface-level analogies? We consolidate four defensible, hedged connections identified through a heuristic reading of shared conceptual vocabulary across the corpus, not through derivation from a single shared formal structure. First, antithetic noise in diffusion models, pairing each initial Gaussian noise vector z with its negation −z, empirically produces strongly negatively correlated outputs across architectures and conditions, constituting an application of classical antithetic sampling; however, full variance-reduction guarantees remain conjectural pending proof of the symmetry conjecture about score networks. Second, Paige and Wood (2016) demonstrate that autoregressive networks can amortize SMC proposal design in directed graphical models, a methodological precursor to learned sequential inference; the connection to LLM chain-of-thought training is structurally suggestive but unsupported by primary sources. Third, power-distribution sampling for LLM reasoning elicitation sharpens the base model's distribution analogously to tempering, though formal mixing-time equivalences are not established. Fourth, in LLM-based formal reasoning, valid proofs do not guarantee faithful formalization of the original natural-language problem, a gap documented empirically but not formally connected to proposal degeneracy in SMC. We identify which analogies are grounded, which remain conjectural, and what experiments would sharpen or falsify each. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773287](https://doi.org/10.5281/zenodo.20773287) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-20, 10.5281/zenodo.20770786</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773287](https://doi.org/10.5281/zenodo.20773287) | yes (latest) |
| 0 | 2026-06-20 | [10.5281/zenodo.20770786](https://doi.org/10.5281/zenodo.20770786) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260620_sampling-as-reasoning-reasoning-as-sampling-structural-bridg_v2.pdf](vendor/20260620_sampling-as-reasoning-reasoning-as-sampling-structural-bridg_v2.pdf) | 78,183 bytes | `05e70d72673e9bf37e098004c0f2766c` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773287 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
