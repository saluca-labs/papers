# From Rooflines to Goodhart: Measurement Reliability as a Shared Structural Problem Across Hardware Benchmarking and LLM Evaluation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20745836.svg)](https://doi.org/10.5281/zenodo.20745836)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-18  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20745836 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20745836](https://doi.org/10.5281/zenodo.20745836). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Benchmarking is the primary mechanism by which computing systems and machine learning models are evaluated, yet the reliability of benchmarks faces structurally analogous threats across domains that are rarely examined together. This paper offers a heuristic cross-domain reading connecting three bodies of work: the Roofline model for hardware performance analysis, formal mathematical treatments of Goodhart's Law, and empirical studies of LLM benchmark contamination and logical-reasoning evaluation. We identify a shared structural requirement, that the measuring instrument must remain independent of the system being optimized, and observe how violations of this requirement manifest differently but analogously across hardware and software evaluation contexts. The Roofline model bounds attainable kernel performance via physical hardware ceilings, making the measurement resistant to optimization pressure by construction. In contrast, LLM benchmarks are documented to suffer from Goodhart's Law dynamics and benchmark contamination, causing reported metrics to diverge from true capability. El-Mhamdi and Hoang's formal model (preprint; not peer-reviewed) establishes that the severity of such divergence depends critically on the tail distribution of the proxy-target discrepancy, though that paper does not itself analyse LLM benchmarking. We further note that decomposed metrics, as illustrated by consistency-rate and definite-precision analysis in LLM logical reasoning, can expose capability distinctions that aggregate scores obscure. These connections are offered explicitly as a heuristic reading and structural analogy, not as formally proven equivalences, and point toward testable design principles for more reliable benchmarks. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2405.04048v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-18, [10.5281/zenodo.20745837](https://doi.org/10.5281/zenodo.20745837) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-18 | [10.5281/zenodo.20745837](https://doi.org/10.5281/zenodo.20745837) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260618_from-rooflines-to-goodhart-measurement-reliability-as-a-shar_v2.pdf](vendor/20260618_from-rooflines-to-goodhart-measurement-reliability-as-a-shar_v2.pdf) | 68,716 bytes | `5534ce89bce56062c3257a9f46f4a283` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20745837 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
