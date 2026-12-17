# Maturity Gaps and Structural Blind Spots: How Incomplete Abstractions Undermine Reliability Across Agentic, Supply-Chain, and Language-Theoretic Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20525514.svg)](https://doi.org/10.5281/zenodo.20525514)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20525514 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20525514](https://doi.org/10.5281/zenodo.20525514). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring structural pattern appears across five recent cs.SE and cs.PL preprints: systems fail not because individual components malfunction at the task level, but because the *abstractions used to describe, compose, and monitor those components are underspecified or mismatched to the actual operational substrate*. This paper synthesises findings from monitoring agentic systems [corpus:arxiv:2606.02494], SBOM component inclusion gaps [corpus:arxiv:2606.02442], multi-agent LLM collaboration topology experiments [corpus:arxiv:2606.01490], binary decompilation evaluation [corpus:arxiv:2605.29490], and categorical semantics for untyped effectful computation [corpus:arxiv:2605.31389] and [corpus:arxiv:2605.21337] into a single **candidate reading**, explicitly a heuristic reading rather than a derivation: **abstraction boundary failures, not runtime errors, are the dominant reliability bottleneck in contemporary software-intensive systems**. Each corpus finding is read as instantiating a common structural pattern: a layer of tooling or formalism assumes a shared, stable definition of "component," "task," "behaviour," or "type" that the underlying system does not actually provide. The falsification path is concrete: if abstraction-boundary-aware instrumentation does not reduce undetected failure rates more than task-level instrumentation in controlled experiments, the thesis collapses. One weakly-connected source is flagged explicitly, and the selection process is disclosed. Sources span cs.SE and cs.PL from May–June 2026; all are preprints without peer review, and no finding should be treated as established beyond its specific experimental scope. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.21337, 2605.27328, 2605.27332, 2605.29490, 2605.31004, 2605.31389, 2605.31520, 2606.01490, 2606.02442, 2606.02494

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20526009](https://doi.org/10.5281/zenodo.20526009) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20525515</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20526009](https://doi.org/10.5281/zenodo.20526009) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20525515](https://doi.org/10.5281/zenodo.20525515) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260603_speedy_abstraction-boundary-failures-reliability-agentic-supply-chain_v2.pdf](vendor/20260603_speedy_abstraction-boundary-failures-reliability-agentic-supply-chain_v2.pdf) | 67,403 bytes | `106eef06e7569148329b80688e125b95` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20526009 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
