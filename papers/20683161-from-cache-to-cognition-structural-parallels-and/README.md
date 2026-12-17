# From Cache to Cognition: Structural Parallels and Disanalogies Between KV Cache Memory Management and Working Memory in Large Language Model Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20683161.svg)](https://doi.org/10.5281/zenodo.20683161)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-14  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20683161 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20683161](https://doi.org/10.5281/zenodo.20683161). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Recent advances in large language model (LLM) inference have produced a family of KV cache management techniques, including XKV, MEDA, ReST-KV, IceCache, and latent-reasoning approaches such as RiM, that share structural features with concepts drawn from cognitive and memory systems research. This synthesis paper examines three concrete, grounded parallels: (1) transformer layers exhibit measurably heterogeneous sensitivity to KV cache size, and layer-aware non-uniform allocation demonstrably outperforms uniform allocation under equivalent memory budgets; (2) KV cache eviction policies implement selective retention of token representations ranked by attention-derived or learned utility scores, bearing a functional, though not mechanistic, resemblance to attentional filtering in working memory; and (3) the RiM framework explicitly decouples internal latent reasoning from token generation, with its authors drawing an analogy to working memory manipulation versus verbal output, an analogy asserted by those authors but not empirically validated against cognitive benchmarks. We also examine a looser, explicitly metaphorical parallel between tiered GPU/CPU KV cache offloading and hierarchical memory consolidation. Throughout, we carefully distinguish computational mechanisms from cognitive metaphors, identify where analogies are asserted rather than established, and flag claims that remain speculative. The contribution is the cross-domain bridge itself, offered as a heuristic reading rather than a formal derivation, not new empirical results.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2503.21676v2, 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-14, [10.5281/zenodo.20688773](https://doi.org/10.5281/zenodo.20688773) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-13, 10.5281/zenodo.20683162</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-14 | [10.5281/zenodo.20688773](https://doi.org/10.5281/zenodo.20688773) | yes (latest) |
| 0 | 2026-06-13 | [10.5281/zenodo.20683162](https://doi.org/10.5281/zenodo.20683162) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260613_from-cache-to-cognition-structural-parallels-and-disanalogie_v2.pdf](vendor/20260613_from-cache-to-cognition-structural-parallels-and-disanalogie_v2.pdf) | 67,546 bytes | `e9d57df9a3f2a1f4f1d599ea23a49891` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20688773 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
