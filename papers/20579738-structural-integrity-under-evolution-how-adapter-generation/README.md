# Structural Integrity Under Evolution: How Adapter Generation, Type-Preserving Compilation, Artifact Governance, and Component Ambiguity Converge on a Single Lifecycle Problem

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20579738.svg)](https://doi.org/10.5281/zenodo.20579738)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-07  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20579738 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20579738](https://doi.org/10.5281/zenodo.20579738). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Software systems do not exist at a point in time; they evolve, and the structures that make them correct at one moment must be actively maintained across changes. This paper synthesizes five findings from recent cs.SE, cs.PL, and cs.AR preprints into a candidate reading of a shared structural problem: **lifecycle integrity**, the challenge of preserving semantically meaningful structure (types, adapters, component identity, behavioral contracts) as software artifacts change over time, across compilation pipelines, deployment boundaries, and repository histories. The corpus spans four distinct mechanisms: (1) hypernetwork-generated LoRA adapters that track repository evolution via GRU-gated diff sequences [corpus:arxiv:2606.06492]; (2) a compiler middle-end that propagates dimensional, grade, and numeric-representation structure through a fixed-point combinator across MLIR lowering stages [corpus:arxiv:2606.02854]; (3) a governed runtime mutation framework that formalizes agent-generated artifacts as persistent, rollback-constrained operational capabilities [corpus:arxiv:2605.27328]; and (4) an SBOM analysis showing that no current tool covers all Component Inclusion Mechanisms, producing blind spots that undermine supply-chain security [corpus:arxiv:2606.02442]. A fifth paper on agentic monitoring [corpus:arxiv:2606.02494] contributes the observation that structural defects, not task-level errors, dominate failure in partially integrated systems, and that these defects are diagnosable by variance signature rather than by error content. This is a heuristic reading, not a derivation: the papers do not share a common formalism, and the bridge between them is structural analogy rather than a unified theory. The falsification path for the central thesis is concrete: if per-stage structure-preservation metrics (type consistency, adapter fidelity, component coverage) do not degrade faster at evolution boundaries than at static snapshots, the lifecycle framing adds no explanatory power. We name specific experiments that would test this for each sub-claim. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.21337, 2605.27328, 2605.27332, 2605.29490, 2605.31004, 2605.31389, 2605.31520, 2606.01490, 2606.02442, 2606.02494, 2606.02854, 2606.06492

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-07, [10.5281/zenodo.20580005](https://doi.org/10.5281/zenodo.20580005) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-07, 10.5281/zenodo.20579739</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-07 | [10.5281/zenodo.20580005](https://doi.org/10.5281/zenodo.20580005) | yes (latest) |
| 0 | 2026-06-07 | [10.5281/zenodo.20579739](https://doi.org/10.5281/zenodo.20579739) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260607_speedy_lifecycle-integrity-adapter-compilation-governance-sbom_v2.pdf](vendor/20260607_speedy_lifecycle-integrity-adapter-compilation-governance-sbom_v2.pdf) | 68,717 bytes | `ec98bb143ab49e7684f6857f9696bf47` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20580005 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
