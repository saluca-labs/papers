# Proxy Ceilings and Measurement Floors: Roofline Benchmarking Rigor as a Structural Template for Statistical Evaluation Reliability

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20773176.svg)](https://doi.org/10.5281/zenodo.20773176)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20773176 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20773176](https://doi.org/10.5281/zenodo.20773176). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Rigorous performance benchmarking in high-performance computing (HPC) and rigorous evaluation of large language model (LLM) judges face structurally analogous methodological challenges: both must characterize the upper bounds of achievable performance, guard against confounds that suppress or inflate measured results, and decompose aggregate scores into diagnostically meaningful components. This paper draws a cross-domain comparison, hedged explicitly as a *heuristic reading* rather than a formally derived equivalence, between the Cache-Aware Roofline Model (CARM) framework and emerging LLM judge evaluation benchmarks such as C2-Faith. We identify three candidate structural parallels: (1) the Roofline ceiling P = min(π, I·β) provides a deterministic, hardware-derived performance bound, while C2-Faith's controlled perturbation design empirically characterises an upper-bound detection performance, the two share a ceiling-bounding logic but differ fundamentally in derivation; (2) compiler dead-code elimination as a benchmarking confound in systems microbenchmarking is structurally analogous to benchmark contamination and shortcut exploitation in LLM judge evaluation; and (3) CARM's hierarchical decomposition of performance bounds across memory levels parallels, in motivation if not in formal grounding, proposals to decompose LLM faithfulness evaluation across output, step, and causal levels. We further ground the analysis in a formal treatment of Goodhart's Law, which demonstrates that proxy-measure failure severity depends critically on the tail distribution of the discrepancy between proxy and true goal, though the applicability of that formal result to LLM evaluation contexts is itself an open empirical question. All sources are preprints; claims are scoped accordingly. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2009.11224v1, 2406.09757v2, 2410.09638v1, 2603.05167v2, 2605.29740v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20773177](https://doi.org/10.5281/zenodo.20773177) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20773177](https://doi.org/10.5281/zenodo.20773177) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_proxy-ceilings-and-measurement-floors-roofline-benchmarking-_v2.pdf](vendor/20260619_proxy-ceilings-and-measurement-floors-roofline-benchmarking-_v2.pdf) | 74,423 bytes | `97e734c16482da922506091b4d954ca9` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773177 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
