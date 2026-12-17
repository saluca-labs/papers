# Compiler Correctness as a Runtime Liability: How Undefined Behavior Prevalence, Type-System Gaps, Obliviousness Enforcement, Fixed-Point Compilation Structure, and Post-Hoc Operator Limits Jointly Define a Candidate Framework for Deployment-Time Semantic Failures in Software Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20731161.svg)](https://doi.org/10.5281/zenodo.20731161)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-17  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20731161 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20731161](https://doi.org/10.5281/zenodo.20731161). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Software systems fail at deployment not primarily because programmers write wrong algorithms, but because the substrate between source intent and running binary is riddled with semantic gaps that no single layer of tooling currently closes. This paper synthesizes five specific findings from recent cs.SE, cs.PL, and cs.AR preprints to argue a candidate structural claim: **deployment-time semantic failure is a layered problem, and the layers are mutually reinforcing rather than independently patchable**. The claim is a heuristic reading imposed on papers that do not share a formal framework and were not designed as a coordinated research programme; it is not a derivation. The five findings are: (1) undefined behavior in C/C++ is not a corner-case pathology but a pervasive runtime condition, nearly 11,000 unique warnings across 32 programs from 59 ordinary desktop tasks [corpus:arxiv:2606.12064]; (2) SBOM tooling cannot reliably enumerate the components that carry that undefined behavior because no shared definition of "component" exists across tools or languages [corpus:arxiv:2606.02442]; (3) obliviousness enforcement at compile time is achievable for C++ but requires a new type-discipline layer that existing compilers do not provide [corpus:arxiv:2606.16187]; (4) a structurally sound fixed-point compilation pipeline can, in an ML-family research language, carry type and proof invariants through every lowering stage, but requires deliberate categorical scaffolding that mainstream compilers do not implement, the bridge to C/C++ is analogical, not demonstrated [corpus:arxiv:2606.02854]; and (5) post-hoc semantic operators applied to code-model outputs cannot rescue programs that a frozen small model cannot generate correctly, because the failure is a coverage wall, not a selection problem, with one exception: an expression-layer recovery operator that fixes the extraction layer rather than the semantic layer [corpus:arxiv:2606.16999]. Together these findings suggest that patching individual layers, better sanitizers, better SBOMs, better LLM output filters, cannot close the gap if the underlying compilation and type-discipline infrastructure does not carry semantic invariants end-to-end. The falsification path for the central thesis is concrete: instrument a production C++ codebase with obliv-clang and a UBSan pass simultaneously, then measure whether the sets of flagged locations are disjoint or overlapping; overlap would indicate that the failure modes are not independent and that a unified enforcement layer is both necessary and feasible. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.31004, 2606.01490, 2606.02442, 2606.02854, 2606.09686, 2606.11076, 2606.11117, 2606.12064, 2606.16187, 2606.16988, 2606.16999

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-17, [10.5281/zenodo.20731645](https://doi.org/10.5281/zenodo.20731645) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-17, 10.5281/zenodo.20731162</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-17 | [10.5281/zenodo.20731645](https://doi.org/10.5281/zenodo.20731645) | yes (latest) |
| 0 | 2026-06-17 | [10.5281/zenodo.20731162](https://doi.org/10.5281/zenodo.20731162) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260617_speedy_compiler-correctness-runtime-liability-semantic-failures_v2.pdf](vendor/20260617_speedy_compiler-correctness-runtime-liability-semantic-failures_v2.pdf) | 75,811 bytes | `173a6949d67d05a628dd787f5042c836` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20731645 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
