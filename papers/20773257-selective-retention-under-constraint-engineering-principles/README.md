# Selective Retention Under Constraint: Engineering Principles Unifying KV-Cache Compression Across Layer, Sequence, and Storage Dimensions

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20773257.svg)](https://doi.org/10.5281/zenodo.20773257)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20773257 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20773257](https://doi.org/10.5281/zenodo.20773257). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

The key-value (KV) cache is the dominant memory bottleneck in transformer-based large language model (LLM) inference, scaling linearly with sequence length and threatening to dwarf model-parameter storage at long contexts. Recent systems engineering work has produced a cluster of compression strategies that, taken together, suggest a coherent set of principles: redundancy exists and is exploitable along at least two orthogonal axes (layer depth and sequence position), storage-tier routing can substitute for on-device memory at the cost of I/O latency, and learned retention scoring can preferentially preserve high-utility cache entries. This paper offers a **heuristic reading** of findings from several preprints, xKV, SqueezeAttention, XKV, IceCache, and Dual-Blade, to argue that these axes are not independent optimizations but complementary facets of a single resource-allocation problem. The three-axis framework is a conceptual synthesis, not a result derived from a shared formal structure; it is a reading of convergent engineering choices, and should be evaluated as such. We further note a speculative, unconfirmed analogy between inference-time KV eviction of factually anchoring tokens and training-time learning dynamics described in mechanistic studies of factual recall, while explicitly flagging this connection as conjecture unsupported by direct mechanistic evidence. All primary sources are preprints and have not undergone formal peer review. The synthesis contribution is the cross-domain framing; no new experiments are reported. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2503.21676v2, 2603.20586v2, 2604.14214v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20773258](https://doi.org/10.5281/zenodo.20773258) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20773258](https://doi.org/10.5281/zenodo.20773258) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_selective-retention-under-constraint-engineering-principles-_v2.pdf](vendor/20260619_selective-retention-under-constraint-engineering-principles-_v2.pdf) | 72,814 bytes | `ad585704ffe422ea463b10aa2352ec41` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773258 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
