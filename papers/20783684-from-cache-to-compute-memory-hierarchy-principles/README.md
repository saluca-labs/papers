# From Cache to Compute: Memory Hierarchy Principles and LLM Inference Efficiency, A Cross-Domain Synthesis

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20783684.svg)](https://doi.org/10.5281/zenodo.20783684)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20783684 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20783684](https://doi.org/10.5281/zenodo.20783684). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Modern large language model (LLM) inference systems face memory and latency constraints that bear structural resemblance to classical problems in computer architecture and systems design, cache replacement, memory tiering, real-time scheduling, and roofline-bounded compute. This paper offers a *heuristic reading* of a curated set of recent preprints spanning ML-systems and systems research to examine where these analogies are substantive and where they break down. We identify four defensible cross-domain connections: (1) KV-cache eviction in LLMs is formulated as minimising attention-output or logit loss rather than importing Bélády-style theoretical guarantees, representing a domain-appropriate reformulation whose relationship to classical optimality theory remains unexamined in the surveyed literature; (2) per-operation memory-bound versus compute-bound characterisation, drawn from roofline-model reasoning in computer architecture, is explicitly applied in at least one LLM offloading system to select offloading ratios, outperforming uniform strategies; (3) SLO-aware LLM serving systems enforce latency deadlines through empirical profiling and heuristic scheduling rather than formal real-time scheduling theory; and (4) MoE expert offloading achieves high cache-hit rates via LRU-style caching, structurally analogous to dynamic library loading, yet no primary source proposes OS-level demand paging as an alternative. All source material consists of preprints and should be treated accordingly; no claim in this paper has been validated by formal peer review. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2512.21309v2

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-21, [10.5281/zenodo.20783685](https://doi.org/10.5281/zenodo.20783685) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-21 | [10.5281/zenodo.20783685](https://doi.org/10.5281/zenodo.20783685) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260621_from-cache-to-compute-memory-hierarchy-principles-and-llm-in_v2.pdf](vendor/20260621_from-cache-to-compute-memory-hierarchy-principles-and-llm-in_v2.pdf) | 82,250 bytes | `8e3ef17f4dec45b7c50468e3aa295898` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20783685 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
