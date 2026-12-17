# From Cache to Cognition: How LLM Inference Systems Are Independently Reconstructing Classical Memory-Hierarchy Principles

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20773156.svg)](https://doi.org/10.5281/zenodo.20773156)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20773156 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20773156](https://doi.org/10.5281/zenodo.20773156). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Large language model (LLM) inference has generated a cluster of engineering innovations, selective KV-cache eviction, layer-aware budget allocation, NVMe offloading, external memory attention, and prompt regularization, that are typically studied in isolation within the ML systems literature. This paper argues, as a *heuristic structural reading* rather than a formal derivation, that several of these innovations, when examined together, exhibit parallels to well-established principles from computer architecture and systems design: tiered memory hierarchies, replacement-policy sensitivity, and quality-efficiency tradeoffs. Drawing exclusively on a corpus of recent preprints selected by an explicit rule described in §1.1, we identify four grounded cross-domain connections. First, Dual-Blade's explicit diagnosis that LRU-based page caching causes cascading eviction failures under auto-regressive access patterns demonstrates that classical replacement policies can be actively harmful when transplanted without modification into LLM inference contexts. Second, Dual-Blade's three-tier storage architecture (GPU HBM → CPU DRAM → NVMe SSD) structurally instantiates the classical memory pyramid. Third, SqueezeAttention's and XKV's layer-aware budget allocation strategies respond to non-uniform redundancy across transformer layers in a manner that *resembles* heterogeneous resource allocation in multi-level memory systems, an analogy that is ours, not the authors', and is offered as a conjecture. Fourth, MKA's external memory-keyed attention converges architecturally on the Differentiable Neural Computer's dynamic external memory, a connection MKA's own reference list acknowledges. These parallels are structural analogies grounded in the cited sources, not formal equivalences, and each is stated in falsifiable terms. All cited sources are preprints and have not undergone formal peer review. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2404.04793v2, 2412.05896v1, 2503.18893v2, 2511.00321v1, 2603.20586v2, 2604.10539v1, 2604.14214v1, 2604.26557v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20773157](https://doi.org/10.5281/zenodo.20773157) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20773157](https://doi.org/10.5281/zenodo.20773157) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_from-cache-to-cognition-how-llm-inference-systems-are-indepe_v2.pdf](vendor/20260619_from-cache-to-cognition-how-llm-inference-systems-are-indepe_v2.pdf) | 76,490 bytes | `174df9c55fb1cf3622b603c453a6332a` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773157 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
