# Structural Debt in the Execution Layer: How Oracle Weakness, Harness Fragility, Type-System Gaps, and Behavioral Fingerprinting Jointly Expose a Candidate Framework for Agent Runtime Integrity

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20760931.svg)](https://doi.org/10.5281/zenodo.20760931)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-19  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20760931 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20760931](https://doi.org/10.5281/zenodo.20760931). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Agentic AI systems deployed in production exhibit a recurring failure pattern that is not primarily about model capability: the execution layer surrounding the model, its test oracles, harness infrastructure, runtime governance, and type-enforcement mechanisms, systematically fails to catch errors that the model itself cannot self-report. This paper synthesises seven findings from recent cs.SE, cs.PL, and cs.AR preprints into a candidate framework we call *structural execution debt*: the gap between what an agent runtime claims to enforce and what it actually enforces, measured at the layer of program structure rather than task outcome. The core thesis is a **heuristic reading, not a derivation**: across empirically distinct domains, AI coding agents, LLM-driven network operations, quantum software debugging, budget enforcement, and harness repair, the same structural pattern is observed by analogy. Verification signals are weak or absent at the oracle level [corpus:arxiv:2606.18168v1]; post-hoc selection operators cannot recover what oracle weakness discards [corpus:arxiv:2606.16999v1]; harness layers introduce failure modes that mask task-level signal [corpus:arxiv:2606.02494v1]; behavioral fingerprinting reveals that procedural identity persists even when benchmark scores converge [corpus:arxiv:2606.16988v1]; type-system enforcement can make entire classes of runtime hazard non-bypassable at compile time [corpus:arxiv:2606.04056v1]; governed mutation frameworks can bound runtime adaptation without sacrificing auditability [corpus:arxiv:2605.27328v1]; and fixed-point scaffolding in a compiled ML-family language demonstrates that structural invariants can be preserved through compilation rather than checked post-hoc [corpus:arxiv:2606.02854v1]. The last source connects to the thesis by analogy across formalisms and is treated separately in a weakly-connected addendum. The falsification path is concrete: an agentic system that combines oracle-aware quality gates, affine-typed budget enforcement, and structured harness monitoring should exhibit lower undetected failure rates than one relying on task-outcome metrics alone. The claim is falsifiable by constructing both systems on the same benchmark suite and measuring held-out failure escape rate. Sources span cs.SE (primary), cs.PL (secondary), and cs.AR (weakly connected addendum). All sources are preprints; none are peer-reviewed at time of synthesis. All empirical figures cited below are as reported in preprint abstracts and have not been independently replicated. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.21337v1, 2605.27328v1, 2605.27332v1, 2605.29490v1, 2605.31004v1, 2606.01490v1, 2606.02442v1, 2606.02494v1, 2606.02854v1, 2606.04056v1, 2606.06324v1, 2606.07314v1, 2606.09686v1, 2606.09800v1, 2606.11076v1, 2606.11117v1, 2606.12064v1, 2606.12212v1, 2606.16988v1, 2606.16999v1, 2606.18168v1, 2606.19055v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-19, [10.5281/zenodo.20760933](https://doi.org/10.5281/zenodo.20760933) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20760932</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-19 | [10.5281/zenodo.20760933](https://doi.org/10.5281/zenodo.20760933) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20760932](https://doi.org/10.5281/zenodo.20760932) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_speedy_structural-execution-debt-oracle-harness-type-agent-runtime_v2.pdf](vendor/20260619_speedy_structural-execution-debt-oracle-harness-type-agent-runtime_v2.pdf) | 68,972 bytes | `4c83a0bbd5c754832af489fb86280ea1` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20760933 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
