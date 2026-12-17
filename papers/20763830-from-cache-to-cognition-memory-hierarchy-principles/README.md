# From Cache to Cognition: Memory Hierarchy Principles as a Unifying Framework for Efficient LLM Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20763830.svg)](https://doi.org/10.5281/zenodo.20763830)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20763830 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20763830](https://doi.org/10.5281/zenodo.20763830). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Key-Value (KV) cache management has emerged as a central bottleneck in large language model (LLM) inference, with memory demands scaling dramatically with context length. This synthesis paper argues, as a *heuristic reading*, not a formal derivation, that several independently developed lines of recent work collectively instantiate principles structurally reminiscent of classical memory hierarchy design: heterogeneous allocation, separation of computation from communication, and frequency-driven retention. The lines of work considered are: layer-wise dynamic cache allocation (XKV [corpus:arxiv:2412.05896v1#chunk0], LAVa [corpus:arxiv:2509.09754v1#chunk0]), latent reasoning via memory blocks (RiM [corpus:arxiv:2605.30343v1]), learned eviction and offloading (IceCache [corpus:arxiv:2604.10539v1#chunk0]), and associative-memory framings of factual learning and hallucination [corpus:arxiv:2503.21676v2#chunk27]. We defend this cross-domain connection by grounding each component in primary sources, while carefully distinguishing what the sources do and do not establish. Specifically, we show that (1) per-layer variation in optimal KV-cache size is an empirically documented phenomenon that renders uniform allocation policies suboptimal; (2) LAVa's entropy-based budget allocation operationalises an information-loss-minimisation rationale at the layer level; (3) RiM's latent reasoning explicitly invokes the working-memory analogy in its design rationale; and (4) research on factual learning dynamics frames LLM knowledge storage in associative-memory terms with implications for hallucination of rare facts. We mark as interpretive extrapolation any connections not directly stated in the primary sources, including the neuroscientific analogies for IceCache and the hypothesised link between KV-cache eviction policy and hallucination reduction. All primary sources are preprints; no claim in this paper should be read as established beyond what those unreviewed sources assert. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2412.05896v1, 2503.21676v2, 2509.09754v1, 2603.20586v2, 2604.10539v1, 2605.09649v1, 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773160](https://doi.org/10.5281/zenodo.20773160) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20763831</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773160](https://doi.org/10.5281/zenodo.20773160) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20763831](https://doi.org/10.5281/zenodo.20763831) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_from-cache-to-cognition-memory-hierarchy-principles-as-a-uni_v2.pdf](vendor/20260619_from-cache-to-cognition-memory-hierarchy-principles-as-a-uni_v2.pdf) | 73,218 bytes | `b818099a87491645c0a436b6ab5cd9e6` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773160 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
