# Verification Gaps at the Execution Boundary: How Credential Exposure, Undefined Behavior Propagation, Numeric Format Divergence, SBOM Blind Spots, and Harness Lifecycle Debt Jointly Define a Correctness Infrastructure Deficit in Deployed Software Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20688523.svg)](https://doi.org/10.5281/zenodo.20688523)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-14  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20688523 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20688523](https://doi.org/10.5281/zenodo.20688523). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Modern software stacks are increasingly assembled from components whose correctness properties are assumed rather than verified at integration points: credentials are assumed protected, numeric formats are assumed consistent across accelerators, dependency inventories are assumed complete, and runtime harnesses are assumed sound. This paper synthesizes five specific empirical findings from recent cs.SE, cs.PL, and cs.AR preprints to argue that these are not independent quality failures but instances of a single structural pattern, a *correctness infrastructure deficit*, in which the gap between what a system is assumed to do and what it provably does is systematically widest at integration and execution boundaries. The five findings are: (1) 63.5% of iOS apps with LLM API credential leakage remained unpatched three months after disclosure, with unauthenticated backend proxies as the dominant persistent pattern [corpus:arxiv:2606.12212]; (2) 59 desktop tasks on a standard Linux distribution generated nearly 11,000 unique undefined-behavior warnings, predominantly in the Mesa graphics library, with virtual-table-pointer violations as the leading class [corpus:arxiv:2606.12064]; (3) 84 numeric formats across 13 families exhibit silent cross-accelerator divergence that existing vendor-neutral reference material cannot diagnose [corpus:arxiv:2606.09686]; (4) no evaluated SBOM generation tool covers all Component Inclusion Mechanisms, leaving systematic blind spots across Python, Java, Go, PHP, Rust, and C [corpus:arxiv:2606.02442]; and (5) agent harness failures, not task-level errors, dominate agentic system failure landscapes, and structural monitors are required to surface them [corpus:arxiv:2606.02494]. The thesis is a heuristic reading, not a derivation: the five findings share a structural pattern (assumption-versus-proof gap at integration boundaries) but do not share a formal mechanism. The primary falsification path is a cross-cutting audit: instrument a single production deployment stack with the sanitizers, conformance packs, SBOM ground-truth analysis, harness trace analysis, and credential traffic interception described in these five papers simultaneously, and measure whether defect categories co-occur or are independent. Independent co-occurrence would weaken the unified framing; systematic co-occurrence at shared integration layers would strengthen it. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.21337, 2605.27328, 2605.27332, 2605.29490, 2605.31004, 2605.31389, 2605.31520, 2606.01490, 2606.02442, 2606.02494, 2606.02854, 2606.04056, 2606.06324, 2606.06492, 2606.07314, 2606.07412, 2606.09686, 2606.09800, 2606.11076, 2606.11117, 2606.12064, 2606.12212

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-14, [10.5281/zenodo.20688792](https://doi.org/10.5281/zenodo.20688792) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-14, 10.5281/zenodo.20688524</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-14 | [10.5281/zenodo.20688792](https://doi.org/10.5281/zenodo.20688792) | yes (latest) |
| 0 | 2026-06-14 | [10.5281/zenodo.20688524](https://doi.org/10.5281/zenodo.20688524) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260614_speedy_correctness-infrastructure-deficit-integration-boundary-gaps_v2.pdf](vendor/20260614_speedy_correctness-infrastructure-deficit-integration-boundary-gaps_v2.pdf) | 67,814 bytes | `bf17d7a576e1e07a846febfcf50bc4ed` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20688792 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
