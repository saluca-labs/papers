# Benchmarks as Proxies: Goodhart's Law, Measurement Rigor, and Proxy Reliability Across Computing Systems and Statistical Evaluation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20770090.svg)](https://doi.org/10.5281/zenodo.20770090)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20770090 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20770090](https://doi.org/10.5281/zenodo.20770090). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Benchmarks function as proxy measures for underlying goals, hardware throughput, reasoning capability, specification correctness, yet the conditions under which optimizing a proxy undermines the goal it represents remain undertheorized across computing domains. This paper synthesizes findings from three distinct bodies of preprint literature: a formal mathematical analysis of Goodhart's Law (El-Mhamdi and Hoang, 2024), microbenchmarking methodology for the Cache-Aware Roofline Model (CARM), and LLM judge evaluation via the C2-Faith benchmark. We identify what we read as a shared structural pattern, each domain independently develops practices to defend proxy validity, whether through tail-distribution analysis, compiler-agnostic runtime assembly generation, iteration standardization under instrumentation, or controlled-injection perturbation design. This parallel is a heuristic reading imposed by the synthesizer, not a result derived from a shared formal structure; readers should treat it accordingly. The cross-domain observation is that the severity of proxy failure appears condition-dependent, and that each domain implicitly operationalizes this insight through domain-specific controls. We further note that formal verification benchmarks and LLM judge benchmarks share a specification-incompleteness failure mode, though the connection between these literatures is the loosest in the corpus and is treated separately. All primary sources are preprints; claims are hedged accordingly, and extensions beyond what the excerpts establish are explicitly flagged as conjecture.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2009.11224v1, 2406.09757v2, 2603.05167v2, 2605.29740v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773138](https://doi.org/10.5281/zenodo.20773138) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-20, 10.5281/zenodo.20770091</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773138](https://doi.org/10.5281/zenodo.20773138) | yes (latest) |
| 0 | 2026-06-20 | [10.5281/zenodo.20770091](https://doi.org/10.5281/zenodo.20770091) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_benchmarks-as-proxies-goodhart-s-law-measurement-rigor-and-p_v2.pdf](vendor/20260619_benchmarks-as-proxies-goodhart-s-law-measurement-rigor-and-p_v2.pdf) | 71,611 bytes | `0904edb3bca14654af3ac36003a0e2b3` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773138 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
