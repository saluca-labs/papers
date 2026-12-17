# Structural Failure Before Functional Failure: How Harness Governance, Type-Enforced Invariants, Uncertainty Quantification, Monitoring Scope, and SBOM Ambiguity Jointly Define a Pre-Reliability Infrastructure Gap for Agentic Software Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20678253.svg)](https://doi.org/10.5281/zenodo.20678253)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-13  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20678253 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20678253](https://doi.org/10.5281/zenodo.20678253). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Agentic software systems, autonomous AI agents orchestrating tools, executing code, and resolving incidents, are entering production before the infrastructure required to make them reliably observable, governable, and correctable is mature. This paper synthesizes five specific findings from recent cs.SE and cs.PL preprints to argue a single structural thesis: **the dominant failure mode in deployed agentic systems is not task-level error but infrastructure-level deficiency**, and the field currently lacks the measurement primitives, type-level guarantees, and component-identity agreements needed to close this gap systematically. The argument draws on five primary sources spanning cs.SE and cs.PL. First, monitoring research demonstrates that structural defects mask task-level signal entirely, making task-level monitors misleading rather than merely incomplete [corpus:arxiv:2606.02494]. Second, a catalog of 63 production budget-overrun incidents shows that financial integrity properties are enforced ad hoc rather than by the type system, and that affine-typed ownership can make certain delegation races compile-time errors [corpus:arxiv:2606.04056]. Third, a trace-guided harness repair framework shows that failure attribution requires intermediate representations that capture step-level provenance, not just final outcomes [corpus:arxiv:2606.06324]. Fourth, self-evolving agent research demonstrates that closed-loop trace reuse can drive measurable capability gains, but only when task generation is aligned to the agent's own failure modes [corpus:arxiv:2606.07412]. Fifth, SBOM tooling analysis reveals that component identity, the prerequisite for any supply-chain or dependency audit, is ambiguous across all evaluated generators, meaning the "shared understanding" that security-grade SBOMs require does not yet exist [corpus:arxiv:2606.02442]. **This is a heuristic reading, not a derivation:** the five findings share a structural pattern (infrastructure precedes function) but do not share a common formalism, and the pattern is a candidate reading of the corpus rather than a theorem derived from it. The falsification path is concrete: deploy a system with affine-typed budget tokens, HTIR-attributed failure logs, structural monitors, and a security-grade SBOM, then measure whether the rate of undetected structural failures drops to zero before any task-level metric improves. If task-level metrics improve first, the ordering thesis is wrong. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.21337, 2605.27328, 2605.27332, 2605.29490, 2605.31004, 2606.01490, 2606.02442, 2606.02494, 2606.02854, 2606.04056, 2606.06324, 2606.06492, 2606.07314, 2606.07412, 2606.09686, 2606.09800, 2606.11076, 2606.11117, 2606.12064

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-13, [10.5281/zenodo.20678595](https://doi.org/10.5281/zenodo.20678595) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-13, 10.5281/zenodo.20678254</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-13 | [10.5281/zenodo.20678595](https://doi.org/10.5281/zenodo.20678595) | yes (latest) |
| 0 | 2026-06-13 | [10.5281/zenodo.20678254](https://doi.org/10.5281/zenodo.20678254) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260613_speedy_structural-failure-before-functional-failure-agentic-infrastructure-gap_v2.pdf](vendor/20260613_speedy_structural-failure-before-functional-failure-agentic-infrastructure-gap_v2.pdf) | 69,407 bytes | `5f827f11f91924668f0cc3ebe054469d` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20678595 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
