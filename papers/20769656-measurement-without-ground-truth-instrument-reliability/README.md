# Measurement Without Ground Truth: Instrument Reliability, Proxy Failure, and Specification Gaps Across Computing Domains

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20769656.svg)](https://doi.org/10.5281/zenodo.20769656)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20769656 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20769656](https://doi.org/10.5281/zenodo.20769656). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring pathology in computing systems evaluation is that the instrument used to measure a system's behavior diverges from the true property of interest. This paper synthesises findings from three distinct domains, hardware performance microbenchmarking, large language model (LLM) judge evaluation, and formal specification verification, to identify structurally parallel, though domain-distinct, manifestations of this pathology. Drawing on preprint-stage primary sources, we observe: (1) hardware microbenchmarking tools actively resist compiler interference and detect timing instability through frequency measurement and thread synchronisation to preserve instrument fidelity; (2) LLM judges systematically overestimate coverage scores for incomplete reasoning traces, constituting a measurement bias that inflates reported performance; (3) formal verification frameworks cannot close the gap between a mechanically checked specification and actual user intent, requiring supplementary mechanisms; and (4) Goodhart's Law, formally analysed as a function of the tail distribution of the discrepancy between proxy measure and true goal, provides a candidate theoretical lens for understanding when proxy optimisation diverges from true objectives. We argue that these domain-specific findings, taken together, suggest a shared structural concern: measurement instruments in computing require explicit reliability audits, and proxy measures require explicit modelling of their divergence from true goals. The cross-domain connections presented here are a heuristic reading of the primary sources, not a derivation from a shared formal structure; we are careful to distinguish supported analogies from speculative ones.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2009.11224v1, 2406.09757v2, 2410.09638v1, 2603.05167v2, 2605.29740v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773175](https://doi.org/10.5281/zenodo.20773175) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-20, 10.5281/zenodo.20769657</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773175](https://doi.org/10.5281/zenodo.20773175) | yes (latest) |
| 0 | 2026-06-20 | [10.5281/zenodo.20769657](https://doi.org/10.5281/zenodo.20769657) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_measurement-without-ground-truth-instrument-reliability-prox_v2.pdf](vendor/20260619_measurement-without-ground-truth-instrument-reliability-prox_v2.pdf) | 72,401 bytes | `6aa6f318490dfcff653c0bbbce9cb658` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773175 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
