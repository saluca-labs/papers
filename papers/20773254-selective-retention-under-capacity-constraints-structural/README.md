# Selective Retention Under Capacity Constraints: Structural Parallels Between KV-Cache Compression in LLM Inference and Priority-Driven Forgetting in Cognitive Memory Research

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20773254.svg)](https://doi.org/10.5281/zenodo.20773254)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20773254 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20773254](https://doi.org/10.5281/zenodo.20773254). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Key-Value (KV) cache memory has emerged as a primary bottleneck during long-context inference in large language models (LLMs), motivating a family of compression techniques including token eviction, low-rank decomposition, quantization, and layer-wise budget reallocation. This paper identifies and defends a descriptive structural parallel, not a functional isomorphism, between two independently motivated bodies of work: KV-cache compression research in machine learning and priority-driven selective retention in cognitive memory research. Specifically, we argue that attention-score-based and recency-based eviction policies (H2O, StreamingLLM, Scissorhands) share a common logical structure with interference-based and utility-weighted forgetting in cognitive models: both frameworks selectively discard low-salience items under fixed capacity budgets. We further show that the discovery of non-uniform informational contribution across transformer layers, exploited by SqueezeAttention and xKV, constitutes an empirical finding about representational redundancy that has a descriptive analogue in the observation that not all memory storage sites contribute equally to retrieval. We frame these parallels explicitly as a *heuristic reading* of shared logical structure rather than a derivation from a common formal framework, and we explicitly identify the claims that the available primary sources do not support. The contribution is the articulation of a shared logical structure that may guide future cross-domain inquiry, not a claim of deep mechanistic equivalence.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2404.04793v2, 2412.05896v1, 2503.18893v2, 2503.21676v2, 2603.20586v2, 2604.10539v1, 2604.14214v1, 2605.09649v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20773255](https://doi.org/10.5281/zenodo.20773255) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20773255](https://doi.org/10.5281/zenodo.20773255) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_selective-retention-under-capacity-constraints-structural-pa_v2.pdf](vendor/20260619_selective-retention-under-capacity-constraints-structural-pa_v2.pdf) | 71,046 bytes | `bbb1e5877abbc0377640e53c4310bf0c` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773255 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
