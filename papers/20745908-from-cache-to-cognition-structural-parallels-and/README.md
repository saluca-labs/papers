# From Cache to Cognition: Structural Parallels and Disanalogies Between KV Cache Memory Management in LLM Inference and Working Memory Architectures in Human Cognition

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20745908.svg)](https://doi.org/10.5281/zenodo.20745908)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-19  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20745908 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20745908](https://doi.org/10.5281/zenodo.20745908). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Key-Value (KV) cache memory management has become a central engineering challenge in long-context large language model (LLM) inference, with cache consumption growing linearly with sequence length and, in documented cases, coming to dominate GPU memory over static model parameters. Recent work has addressed this through non-uniform, layer-wise budget allocation (XKV, LAVa) and globally calibrated eviction scoring (IceCache), while the RiM framework decouples internal latent computation from token generation by introducing explicit memory blocks. Separately, theoretical work has explored connections between associative memory frameworks, including Hopfield networks, and transformer attention mechanisms in the context of factual knowledge acquisition. This paper synthesises these engineering and theoretical developments to examine where structural parallels with biological working memory are defensible and where they remain mere metaphor. The cross-domain bridge presented here is offered as a **heuristic reading**, a structured interpretive framing of documented engineering choices, not as a derivation from a shared formal structure. We find that three specific features of recent KV cache systems, non-uniform layer-wise retention, utility-driven eviction under capacity constraints, and the decoupling of internal state manipulation from external output, admit cautious functional analogies to working memory phenomena. We carefully delineate what the primary sources do and do not support, explicitly flagging claims that remain speculative or ungrounded. All primary sources cited are preprints and have not been independently peer-reviewed; performance figures and architectural claims carry that caveat throughout. The contribution is the cross-domain framing itself, not new empirical results. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2405.06856v1, 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-19, [10.5281/zenodo.20760879](https://doi.org/10.5281/zenodo.20760879) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-18, 10.5281/zenodo.20745909</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-19 | [10.5281/zenodo.20760879](https://doi.org/10.5281/zenodo.20760879) | yes (latest) |
| 0 | 2026-06-18 | [10.5281/zenodo.20745909](https://doi.org/10.5281/zenodo.20745909) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260618_from-cache-to-cognition-structural-parallels-and-disanalogie_v2.pdf](vendor/20260618_from-cache-to-cognition-structural-parallels-and-disanalogie_v2.pdf) | 79,751 bytes | `0ddbebb21e74a02880ee0a4141503f2e` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20760879 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
