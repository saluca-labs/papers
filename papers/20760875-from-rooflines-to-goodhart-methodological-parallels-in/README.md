# From Rooflines to Goodhart: Methodological Parallels in Measurement Rigor Across Computing Systems and AI Benchmarking

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20760875.svg)](https://doi.org/10.5281/zenodo.20760875)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-19  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20760875 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20760875](https://doi.org/10.5281/zenodo.20760875). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Benchmark validity is under pressure across computing systems and AI evaluation, yet the two communities have developed largely independent methodological vocabularies. This paper identifies three cross-domain methodological parallels, presented as heuristic structural readings rather than formal derivations, grounded in primary sources from both domains. First, the Roofline model's use of hardware-derived theoretical ceilings to bound optimization targets is structurally analogous, as a bounding function, to formal verification specifications that declaratively constrain what an AI benchmark legitimately measures; both approaches reduce but do not eliminate proxy–goal divergence, and both rely on partial rather than exhaustive characterizations. Second, runtime-generated benchmark code in systems performance testing, used to prevent compiler dead-code elimination and isolate peak throughput, shares a methodological parallel with matched-condition testing in AI cognitive evaluation: both practices aim to control confounding optimization pathways that would otherwise inflate measured performance, though the confounds addressed are domain-specific and the parallel is structural rather than mechanistic. Third, the formal statistical analysis of Goodhart's Law shows that proxy–goal divergence under optimization pressure depends critically on the tail distribution of the discrepancy between measure and goal; this result is structurally consistent with, though not demonstrated to predict, the benchmark contamination and SOTA-chasing failures documented in LLM evaluation literature. All three parallels are heuristic readings of structural similarity; they do not constitute a unified formal framework, and the sources do not establish mechanistic identity across domains. Together, these parallels suggest that measurement rigor problems in both domains share identifiable structural features, motivating cross-domain dialogue on benchmark design.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2009.11224v1, 2405.04048v1, 2406.09757v2, 2410.09638v1, 2501.00655v1, 2604.19459v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-19, [10.5281/zenodo.20760876](https://doi.org/10.5281/zenodo.20760876) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-19 | [10.5281/zenodo.20760876](https://doi.org/10.5281/zenodo.20760876) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260617_from-rooflines-to-goodhart-methodological-parallels-in-measu_v2.pdf](vendor/20260617_from-rooflines-to-goodhart-methodological-parallels-in-measu_v2.pdf) | 77,847 bytes | `20e215a25f856ed15631951c7f0fa812` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20760876 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
