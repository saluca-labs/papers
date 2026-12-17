# Looped Computation and Fixed-Point Dynamics: Adaptive Depth, Compositional Generalization, and the Geometry of Iterative Refinement in Transformers and World Models

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20760888.svg)](https://doi.org/10.5281/zenodo.20760888)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-19  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20760888 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20760888](https://doi.org/10.5281/zenodo.20760888). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A structurally coherent pattern emerges across several recent preprints: when transformer-based architectures are organized around *iterative refinement through shared parameters*, rather than fixed-depth feedforward passes, they exhibit qualitatively different computational properties along at least three axes: parameter efficiency, adaptive compute allocation, and compositional generalization. This paper synthesizes five specific findings from the cs.AI and cs.LG corpus to articulate this pattern as a candidate structural hypothesis, not a derivation. The core thesis is heuristic: looped or iteratively refined architectures appear to instantiate a form of *depth-on-demand* that (a) enables fixed-point convergence as a halting mechanism, (b) scales simulation fidelity without proportional parameter growth, (c) facilitates compositional reuse of learned modules, and (d) introduces signal-propagation pathologies that require specific architectural remedies. We draw on findings from fixed-point reasoning models [corpus:arxiv:2606.18206], looped world models [corpus:arxiv:2606.18208], compositional generalization theory for SFT+RL post-training [corpus:arxiv:2606.18089], mechanism-guided selective unlearning [corpus:arxiv:2606.19222], and rubric-conditioned self-distillation [corpus:arxiv:2606.19327] to triangulate the hypothesis. The primary falsification path is concrete: if looped architectures with fixed-point halting do *not* outperform depth-matched non-looped baselines on tasks requiring multi-step compositional reasoning at equivalent parameter counts, the depth-on-demand hypothesis is undermined. Secondary falsification targets the claim that RL post-training decomposes SFT-supplied traces into reusable atomic modules, this can be tested by ablating RL on tasks that require recombination of modules never co-occurring in SFT data. **Primary corpus categories:** cs.LG, cs.AI. **Abstract-only reading** is acknowledged as a methodological limit throughout. The fifth source [corpus:arxiv:2606.19327] connects to the thesis by structural analogy rather than shared mechanism and is flagged as weakly connected throughout; see Section 5.1. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.18089, 2606.18206, 2606.18208, 2606.19222, 2606.19315, 2606.19317, 2606.19327, 2606.19328

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-19, [10.5281/zenodo.20760890](https://doi.org/10.5281/zenodo.20760890) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20760889</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-19 | [10.5281/zenodo.20760890](https://doi.org/10.5281/zenodo.20760890) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20760889](https://doi.org/10.5281/zenodo.20760889) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_amazo_looped-computation-fixed-point-adaptive-depth-transformers_v2.pdf](vendor/20260619_amazo_looped-computation-fixed-point-adaptive-depth-transformers_v2.pdf) | 72,083 bytes | `fdc837d9bb8d1523061d00e24ac6ac6a` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20760890 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
