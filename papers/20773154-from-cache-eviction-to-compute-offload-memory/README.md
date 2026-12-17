# From Cache Eviction to Compute Offload: Memory Hierarchy Principles in LLM Inference Efficiency

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20773154.svg)](https://doi.org/10.5281/zenodo.20773154)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20773154 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20773154](https://doi.org/10.5281/zenodo.20773154). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

The memory bottleneck in long-context large language model (LLM) inference has driven a convergence of optimization strategies that bear a structural resemblance to classical memory hierarchy principles from operating systems and computer architecture. This paper offers a **heuristic reading**, not a formal derivation, of findings from several recent preprints, identifying three cross-domain parallels of varying strength. First, KV cache growth from approximately 5 GB to 40 GB as sequence length scales from 1K to 8K tokens in LLaMA-3.1-8B makes GPU memory, not compute, the dominant inference bottleneck, mirroring the RAM-overflow problem that motivated virtual memory systems. Second, NVMe-direct KV cache offloading (Dual-Blade) instantiates a two-level GPU DRAM/SSD hierarchy that directly parallels the DRAM/disk hierarchy in classical virtual memory, achieving up to 33.1%/42.4% prefill/decode latency reductions (as reported in a preprint; not peer-reviewed). Third, layer-nonuniform KV cache budget allocation, as implemented in SqueezeAttention and LAVa, treats the cache as a structured two-dimensional resource rather than a flat sequence buffer, bearing a surface-level resemblance to non-uniform memory quota assignment in OS schedulers, though the primary sources establish no formal equivalence and do not invoke OS memory management theory. We are careful to distinguish architecturally grounded parallels from speculative analogies, and we explicitly scope claims about composability, content-addressable retrieval, and hallucination that the primary evidence does not support. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2404.04793v2, 2412.05896v1, 2503.21676v2, 2509.09754v1, 2604.10539v1, 2604.14214v1, 2604.26557v1, 2605.11733v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20773155](https://doi.org/10.5281/zenodo.20773155) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20773155](https://doi.org/10.5281/zenodo.20773155) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_from-cache-eviction-to-compute-offload-memory-hierarchy-prin_v2.pdf](vendor/20260619_from-cache-eviction-to-compute-offload-memory-hierarchy-prin_v2.pdf) | 69,366 bytes | `64c24dd9aeed2cc8f1876ae8616b2f3c` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773155 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
