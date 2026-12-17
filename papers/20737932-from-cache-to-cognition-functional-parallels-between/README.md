# From Cache to Cognition: Functional Parallels Between KV Cache Memory Management and Cognitive Memory Systems in LLM Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20737932.svg)](https://doi.org/10.5281/zenodo.20737932)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-18  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20737932 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20737932](https://doi.org/10.5281/zenodo.20737932). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

The key-value (KV) cache is a central bottleneck in long-context large language model (LLM) inference: memory consumption grows proportionally with sequence length and can come to dominate GPU memory relative to fixed model parameters. Recent engineering work has responded with selective eviction policies that score and rank cached tokens by utility, dynamic layer-wise budget allocation driven by cross-modal attention entropy, and architectural decoupling of internal computation from token generation. Separately, cognitive science and associative memory theory offer frameworks, working memory, selective attention, content-addressable retrieval, that describe how biological and connectionist systems manage limited representational capacity. This paper draws explicit functional parallels between these two bodies of work, grounding each analogy strictly in the cited primary sources and clearly marking where the analogy is partial or unsubstantiated. We argue that: (1) learned-utility-score eviction is functionally analogous to selective retention in working memory, though the analogy is a heuristic structural reading rather than a mechanistic derivation; (2) layer-wise heterogeneity in KV cache importance is consistent with, but not yet linked to, hierarchical encoding in cortical memory systems, and this parallel is offered as a conjecture only; and (3) RiM's explicit decoupling of latent reasoning from token generation is the most directly source-supported parallel to working memory's internal manipulation function. We flag several popularly cited analogies, phase transitions, catastrophic forgetting bridges, and cognitive speed-accuracy trade-offs, as unsupported by the available evidence. All cited sources are preprints and have not undergone formal peer review.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2503.21676v2, 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-18, [10.5281/zenodo.20745803](https://doi.org/10.5281/zenodo.20745803) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-17, 10.5281/zenodo.20737933</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-18 | [10.5281/zenodo.20745803](https://doi.org/10.5281/zenodo.20745803) | yes (latest) |
| 0 | 2026-06-17 | [10.5281/zenodo.20737933](https://doi.org/10.5281/zenodo.20737933) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260617_from-cache-to-cognition-functional-parallels-between-kv-cach_v2.pdf](vendor/20260617_from-cache-to-cognition-functional-parallels-between-kv-cach_v2.pdf) | 73,100 bytes | `140ec6cb4e394b3ab817f3b16c6b9fc3` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20745803 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
