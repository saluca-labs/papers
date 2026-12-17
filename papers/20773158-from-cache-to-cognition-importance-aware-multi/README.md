# From Cache to Cognition: Importance-Aware, Multi-Granularity Retention as a Unifying Heuristic for Memory-Efficient Long-Context LLM Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20773158.svg)](https://doi.org/10.5281/zenodo.20773158)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20773158 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20773158](https://doi.org/10.5281/zenodo.20773158). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

The KV cache is a central memory management challenge in long-context LLM inference: its size scales as O(B·T·n_l·n_h·d_h), and at sequence lengths of thousands of tokens it can dominate total memory consumption, exceeding even model-parameter storage. Existing compression strategies address this challenge along three largely independent dimensions, sequence-wise token eviction, layer-wise budget reallocation, and storage-tier offloading to DRAM or NVMe SSD, yet no single prior work frames these as instantiations of a common principle. This paper proposes that **importance-aware, multi-granularity retention** constitutes a useful *heuristic reading* of these strategies: each selectively preserves high-importance information at a different granularity (token, layer, or storage tier), and the orthogonality of these dimensions suggests, but does not yet demonstrate, that their combination could yield additive efficiency gains. We ground this reading in four preprint-stage systems, XKV, SqueezeAttention, Dual-Blade, and xKV, and note structural parallels to classical OS virtual memory hierarchies, while carefully scoping the analogy and its limits. We identify token eviction's irreversibility as a key limitation that distinguishes inference-time cache management from classical caching, and flag joint co-optimization of all three dimensions as an under-explored research direction. All quantitative figures are attributed to specific preprint sources and hedged accordingly. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2404.04793v2, 2412.05896v1, 2503.18893v2, 2511.00321v1, 2604.26557v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20773159](https://doi.org/10.5281/zenodo.20773159) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20773159](https://doi.org/10.5281/zenodo.20773159) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_from-cache-to-cognition-importance-aware-multi-granularity-r_v2.pdf](vendor/20260619_from-cache-to-cognition-importance-aware-multi-granularity-r_v2.pdf) | 70,139 bytes | `737c6a4866726dfbe25d2cd8de986106` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773159 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
