# Sampling as Epistemology: Variance Reduction, Faithfulness Gaps, and the Limits of Statistical Guarantees in Generative Reasoning

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20767505.svg)](https://doi.org/10.5281/zenodo.20767505)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20767505 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20767505](https://doi.org/10.5281/zenodo.20767505). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Generative models across domains, diffusion models, large language models (LLMs), variational autoencoders, and formal reasoning systems, share a common structural challenge: the statistical guarantees provided by their sampling procedures do not straightforwardly extend to guarantees about the faithfulness or semantic validity of their outputs. This paper offers a *heuristic cross-domain reading* of findings across four research threads to articulate this pattern and identify where the analogy is well-grounded versus where it remains speculative. First, antithetic sampling in diffusion models provides a formally motivated, empirically validated variance-reduction technique whose effectiveness is attributed to an approximate antisymmetry of learned score networks (preprint; not yet peer-reviewed). Second, power-distribution sampling for LLM reasoning elicitation faces practical mode-mixing bottlenecks that limit its effectiveness despite its training-free appeal (preprint; not yet peer-reviewed). Third, chain-of-thought faithfulness failures, where model reasoning traces do not causally determine outputs, constitute a documented empirical phenomenon distinct from, and not formally reducible to, sampling pathologies (preprint; not yet peer-reviewed). Fourth, in formal proof generation, verified proof validity does not imply faithfulness to the natural-language problem, a gap documented through specification-gaming behaviour (preprint; not yet peer-reviewed). We synthesise these findings to argue that statistical sampling quality and output faithfulness are separable properties, and that conflating them leads to systematically overconfident evaluation. We are explicit throughout about where cross-domain analogies are supported by evidence and where they remain conjecture, and we provide specific falsification paths for each major claim. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773244](https://doi.org/10.5281/zenodo.20773244) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20767506</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773244](https://doi.org/10.5281/zenodo.20773244) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20767506](https://doi.org/10.5281/zenodo.20767506) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_sampling-as-epistemology-variance-reduction-faithfulness-gap_v2.pdf](vendor/20260619_sampling-as-epistemology-variance-reduction-faithfulness-gap_v2.pdf) | 81,565 bytes | `950cebc468d1cdfee49dc86b73ecf6e4` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773244 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
