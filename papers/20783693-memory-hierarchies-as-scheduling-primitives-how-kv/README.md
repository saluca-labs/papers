# Memory Hierarchies as Scheduling Primitives: How KV Cache Management Borrows from, and Diverges from, Systems-Level Inference Orchestration

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20783693.svg)](https://doi.org/10.5281/zenodo.20783693)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20783693 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20783693](https://doi.org/10.5281/zenodo.20783693). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

The KV cache has become the dominant memory pressure point in large language model (LLM) inference, and recent systems manage it through eviction, quantization, offloading, and architectural compression. This paper offers a **heuristic reading**, not a formal derivation, of a cross-domain connection between ML-layer semantics and systems-level memory-hierarchy policy. Specifically, we observe that the layer-wise variation in KV cache importance documented by xKV and SqueezeAttention bears a structural resemblance to the priority signals used in tiered memory placement, and that systems such as Select-N, Dual-Blade, and MoE-Lightning have independently converged on scheduling-like primitives without formal reduction to real-time scheduling theory. We identify four hedged claims: (1) KV cache management borrows OS concepts without formal scheduling reduction; (2) layer-wise importance signals already implicitly drive differentiated memory allocation, suggesting, but not demonstrating, an analogy to tiered memory placement; (3) the prefill/decode asymmetry documented in DAK implies that no single offloading policy can be simultaneously optimal across both phases; and (4) Dual-Blade and Select-N address orthogonal tiers of the storage hierarchy without a unified tiering policy. Each claim is scoped carefully against what the cited preprints actually demonstrate versus what they leave open, and each is accompanied by a specific falsification path.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.11733v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-21, [10.5281/zenodo.20783694](https://doi.org/10.5281/zenodo.20783694) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-21 | [10.5281/zenodo.20783694](https://doi.org/10.5281/zenodo.20783694) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260621_memory-hierarchies-as-scheduling-primitives-how-kv-cache-man_v2.pdf](vendor/20260621_memory-hierarchies-as-scheduling-primitives-how-kv-cache-man_v2.pdf) | 73,184 bytes | `b99c79baea75caf72bfca2e9188d4034` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20783694 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
