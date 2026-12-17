# Measurement Without Ground Truth: Instrument Independence, Proxy Optimization, and Matched Conditions as Cross-Domain Benchmarking Controls

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20763639.svg)](https://doi.org/10.5281/zenodo.20763639)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20763639 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20763639](https://doi.org/10.5281/zenodo.20763639). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Benchmarking in both high-performance computing (HPC) and machine learning (ML) faces a common structural challenge: measurements can be corrupted by the very system under test, by optimization pressure on the metric rather than the underlying goal, or by unequal conditions across comparands. Yet the specific mechanisms and mitigations differ substantially across domains, and no single source draws these connections explicitly. This synthesis paper identifies three cross-domain parallels offered as heuristic readings of primary sources, not as formally derived structural identities. First, the Roofline model's use of runtime-generated assembly code to achieve compiler-agnostic peak-performance measurement shares a structural function, deliberate isolation of the measurement instrument from the system under test, with the use of hidden test sets in ML code-generation benchmarks, though the threat models differ (compiler dead-code elimination vs. training-data leakage). Second, the formally proven relationship between proxy-measure over-optimization and goal degradation under heavy-tailed discrepancy distributions is offered as a candidate mathematical account of ML benchmark score inflation via SOTA-chasing, a connection the primary source does not itself draw and whose applicability depends on unverified distributional assumptions. Third, the methodological requirement for matched testing conditions in LLM-versus-human comparisons reflects a general principle of comparand equivalence that the HPC literature addresses through explicit resource controls, though the sources do not establish these as identical requirements and the mechanisms differ. Together, these parallels suggest a candidate taxonomy of benchmarking pathologies that cuts across systems and ML evaluation; whether this taxonomy reflects deep structural unity or surface analogy remains an open question.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.29740v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773170](https://doi.org/10.5281/zenodo.20773170) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20763640</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773170](https://doi.org/10.5281/zenodo.20773170) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20763640](https://doi.org/10.5281/zenodo.20763640) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_measurement-without-ground-truth-instrument-independence-pro_v2.pdf](vendor/20260619_measurement-without-ground-truth-instrument-independence-pro_v2.pdf) | 79,507 bytes | `723e9febb487c8798d6be49ed51ab7e9` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773170 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
