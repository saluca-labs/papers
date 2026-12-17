# Structural Guarantees as a Design Variable: How Type-Level Enforcement, Trace-Guided Repair, Numeric Format Contracts, and Categorical Compilation Semantics Jointly Define a Falsifiable Framework for Dependable Agentic Infrastructure

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20641824.svg)](https://doi.org/10.5281/zenodo.20641824)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-11  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20641824 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20641824](https://doi.org/10.5281/zenodo.20641824). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Agentic software systems are being deployed in production before the structural guarantees that would make them dependable are fully understood, let alone enforced. This paper synthesizes six findings from recent arXiv preprints across cs.SE, cs.PL, and cs.AR to argue a candidate structural pattern: **dependability in agentic infrastructure is not primarily a task-level property but a structural one, and the enforcement mechanisms that matter most operate at the type system, the intermediate representation, the numeric format contract, and the monitoring scope, not at the prompt or the output**. This is a heuristic reading, not a derivation; the six sources share a family resemblance around "structure before runtime," but they do not share a common formal apparatus. The sources span: budget-overrun taxonomy in multi-agent orchestration (cs.SE), harness-failure attribution via trace intermediate representations (cs.SE), monitoring scope stratification in agentic systems (cs.SE), fixed-point type preservation through a compiler pipeline (cs.PL), categorical semantics for untyped effectful computation (cs.PL), and bit-exact numeric format conformance catalogs for ML hardware (cs.AR). Together they support the thesis that structural enforcement, whether via affine types, functor-based compilation invariants, categorical semantics, or format-level conformance vectors, can catch failure classes that runtime monitoring and prompt engineering systematically miss. The primary falsification path is concrete: for each claimed structural enforcement mechanism, construct a test suite of known failure cases from the empirical taxonomy, apply the mechanism, and measure the fraction of failures rejected at the structural layer versus surfacing at runtime. If the structural layer does not reduce the runtime failure rate beyond a disciplined runtime wrapper, the structural claim is falsified. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.21337, 2605.27328, 2605.27332, 2605.29490, 2605.31004, 2605.31389, 2605.31520, 2606.01490, 2606.02442, 2606.02494, 2606.02854, 2606.04056, 2606.06324, 2606.06492, 2606.07314, 2606.07412, 2606.09686, 2606.09800, 2606.11076, 2606.11117

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-11, [10.5281/zenodo.20642327](https://doi.org/10.5281/zenodo.20642327) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-11, 10.5281/zenodo.20641825</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-11 | [10.5281/zenodo.20642327](https://doi.org/10.5281/zenodo.20642327) | yes (latest) |
| 0 | 2026-06-11 | [10.5281/zenodo.20641825](https://doi.org/10.5281/zenodo.20641825) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260611_speedy_structural-enforcement-before-runtime-agentic-infrastructure_v2.pdf](vendor/20260611_speedy_structural-enforcement-before-runtime-agentic-infrastructure_v2.pdf) | 66,826 bytes | `c7b73afdcc9b861c552f50bfeec077c8` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20642327 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
