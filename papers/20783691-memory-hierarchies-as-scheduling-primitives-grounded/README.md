# Memory Hierarchies as Scheduling Primitives: Grounded Connections Between KV Cache Management and Systems-Level Inference Orchestration

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20783691.svg)](https://doi.org/10.5281/zenodo.20783691)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20783691 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20783691](https://doi.org/10.5281/zenodo.20783691). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Large language model (LLM) inference systems have evolved along two largely parallel tracks: ML-side research optimising KV cache eviction and compression policies, and systems-side research orchestrating memory offloading, request scheduling, and SLO compliance. This paper synthesises findings from both tracks to identify three defensible cross-domain connections that the individual literatures do not explicitly draw. These connections are offered as a heuristic reading of the combined corpus, not as conclusions derived from a shared formal framework. First, SqueezeAttention's per-layer variable token budgets and xKV's cross-layer SVD compression target orthogonal axes of the (layer × sequence) KV-cache matrix, making their composition architecturally non-redundant, though whether doing so yields multiplicative rather than additive memory reduction remains an open empirical question. Second, response-length predictors developed for scheduling fairness in systems such as ELIS are plausible candidates for pre-allocating per-request KV cache budgets before generation begins, but no reviewed source demonstrates that ML-side eviction schemes currently exploit this signal. Third, Dual-Blade's dynamic page-cache budget estimation, which reduces thrashing and improves NVMe utilisation at the component level, suggests a structural role for bandwidth-aware budget signals in layer-wise allocators, a connection not yet validated end-to-end. Together, these observations identify concrete interface points between the two tracks where coordinated design could reduce over-eviction and improve memory efficiency, subject to empirical validation. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.09061v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-21, [10.5281/zenodo.20783692](https://doi.org/10.5281/zenodo.20783692) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-21 | [10.5281/zenodo.20783692](https://doi.org/10.5281/zenodo.20783692) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260621_memory-hierarchies-as-scheduling-primitives-grounded-connect_v2.pdf](vendor/20260621_memory-hierarchies-as-scheduling-primitives-grounded-connect_v2.pdf) | 71,277 bytes | `6656425888a36e8d84f55cf0dbaba9d1` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20783692 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
