# From Cache to Clockwork: Structural Parallels Between Memory Hierarchy Management and Scheduling Theory in LLM Inference Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20783671.svg)](https://doi.org/10.5281/zenodo.20783671)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20783671 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20783671](https://doi.org/10.5281/zenodo.20783671). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Recent work on large language model (LLM) inference has independently developed techniques for KV-cache compression, memory offloading, and request scheduling that bear structural resemblance to classical problems in computer systems: tiered memory management, deadline-constrained scheduling, and job-size-aware queueing. This paper draws explicit, hedged connections across these domains, grounding each analogy in primary-source evidence while carefully distinguishing demonstrated structural similarity from unverified formal equivalence. These analogies are offered as *heuristic readings* of the primary sources, not as formal derivations from a shared mathematical structure. We find that (1) layer-wise KV-cache budget allocation exhibits non-uniform, depth-dependent importance, empirically grounded in cosine-similarity measurements, motivating differentiated allocation analogous to tiered storage, though the mechanisms differ (access-frequency vs. static depth-proxy) and classical cache replacement theory has not been formally validated in this context; (2) response-length prediction enabling an ISRTF scheduling policy in ELIS is structurally analogous to job-size estimation in Shortest-Job-First scheduling, with the preprint reporting reduced average waiting time relative to FCFS, though formal queueing-theoretic recapitulation is not established; (3) SLO-aware offloading in Select-N shares admission-control logic with deadline-constrained scheduling without demonstrating formal equivalence to EDF; and (4) MoE expert paging structurally resembles the working-set model, though the underlying mechanisms differ (routing-function-determined sparsity vs. temporal access frequency) and Belady-optimal replacement is not claimed. Each analogy is scoped to what the primary sources support, and we identify where classical theory could productively inform future LLM systems work. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2604.26557v1, 2606.09061v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-21, [10.5281/zenodo.20783672](https://doi.org/10.5281/zenodo.20783672) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-21 | [10.5281/zenodo.20783672](https://doi.org/10.5281/zenodo.20783672) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260620_from-cache-to-clockwork-structural-parallels-between-memory-_v2.pdf](vendor/20260620_from-cache-to-clockwork-structural-parallels-between-memory-_v2.pdf) | 79,183 bytes | `70abcb2194baee61641ce3a171ff2dbc` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20783672 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
