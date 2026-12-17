# Rooflines, Proxies, and Goodhart's Ghosts: Measurement Pathologies Across Hardware Benchmarking, LLM Evaluation, and Formal Verification

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20773242.svg)](https://doi.org/10.5281/zenodo.20773242)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20773242 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20773242](https://doi.org/10.5281/zenodo.20773242). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Measurement instruments do not passively record capability, they actively constrain and potentially distort what can be observed. This paper draws a hedged, cross-domain synthesis across three bodies of work: hardware performance profiling via the Roofline model, LLM-judge benchmarking via the C2-Faith framework, and Goodhart's Law formalized in a proxy-optimization setting. We identify a structural family of measurement pathologies shared across these domains: (1) instrument design choices impose ceilings or floors on measurable performance that are distinct from the system's true capability; (2) optimizing a proxy metric under pressure can cause that metric to diverge from its intended target, with severity governed by the tail distribution of the proxy–goal discrepancy; and (3) evaluation conditions that are mismatched across systems confound instrument variance with system-level differences. We are careful to distinguish formal mathematical bounds (the Roofline ceiling) from empirical, task-framing-dependent constraints (C2-Faith ranking inversions), and from conceptual analogies (performance–competence distinctions in cognitive science of DNNs). The cross-domain contribution is the articulation of a shared diagnostic structure, not a unified theory, and each analogy is explicitly scoped to what the cited preprints support. No new experiments are reported. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2009.11224v1, 2405.04048v1, 2406.09757v2, 2410.09638v1, 2603.05167v2

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20773243](https://doi.org/10.5281/zenodo.20773243) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20773243](https://doi.org/10.5281/zenodo.20773243) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_rooflines-proxies-and-goodhart-s-ghosts-measurement-patholog_v2.pdf](vendor/20260619_rooflines-proxies-and-goodhart-s-ghosts-measurement-patholog_v2.pdf) | 78,214 bytes | `4f5cf4bd98de93fe4556584d4da02773` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773243 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
