# Measurement Pathologies Across Domains: Shared Structural Failures in Systems Benchmarking and Statistical Evaluation of Machine Learning

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20773168.svg)](https://doi.org/10.5281/zenodo.20773168)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20773168 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20773168](https://doi.org/10.5281/zenodo.20773168). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Benchmarking failures recur across domains that rarely communicate with each other. This paper offers a heuristic cross-domain reading, not a formal derivation, identifying three structural pathologies shared by hardware-performance benchmarking and machine-learning evaluation, grounded in primary sources rather than analogy alone. First, *silent invalidation*: in compiler missed-optimization testing, LLM-generated mutations intended to insert dead code can instead produce live code that passes compilation without error, requiring dynamic instruction-count validation to detect the failure; a structurally similar confound, where naturally occurring errors conflate error type, severity, and model behavior, is documented in LLM-judge evaluation benchmarks. Second, *precision–overhead trade-offs*: the CARM hardware benchmarking tool runs 1024 repetitions with ISA-specific memory fences and thread barriers for stability, but reduces repetitions to 10 under dynamic binary instrumentation to maintain feasibility, a quantified trade-off that contrasts with the largely unquantified sampling and contamination trade-offs documented in ML benchmarking. Third, *proxy divergence under optimization pressure*: Goodhart's Law provides a theoretical basis for understanding SOTA-chasing and benchmark contamination in ML evaluation, though the available sources do not document an observed divergence trajectory for specific hardware metrics. Together, these parallels suggest, as a candidate reading, not an established result, that explicit variance-reduction protocols and controlled-perturbation designs from systems benchmarking could inform more rigorous ML evaluation methodology, though cross-domain transfer remains to be demonstrated empirically. All sources cited are preprints and have not undergone formal peer review.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2009.11224v1, 2405.04048v1, 2406.09757v2, 2410.09638v1, 2501.00655v1, 2603.05167v2, 2605.29740v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20773169](https://doi.org/10.5281/zenodo.20773169) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20773169](https://doi.org/10.5281/zenodo.20773169) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_measurement-pathologies-across-domains-shared-structural-fai_v2.pdf](vendor/20260619_measurement-pathologies-across-domains-shared-structural-fai_v2.pdf) | 67,438 bytes | `78d62c6f45a4e843ffbb06ffcbe4b49f` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773169 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
