# Regulatory Network Inference Under Representational Constraint: How Discretization Bias, Division Dynamics, Autocatalytic Topology, and Epitranscriptomic Context Jointly Shape Gene Network Modeling

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20772939.svg)](https://doi.org/10.5281/zenodo.20772939)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20772939 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20772939](https://doi.org/10.5281/zenodo.20772939). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Gene regulatory network (GRN) modeling rests on a layered stack of representational choices, the discretization scheme for gene states, the dynamical formalism used to encode interactions, the biological context (including cell division) in which those interactions play out, and the molecular marks that modulate transcript fate post-transcriptionally. Recent preprints across q-bio.MN and q-bio.GN collectively expose a structural pattern worth investigating: systematic biases and blind spots accumulate at each representational layer, and these biases are not independent. This synthesis integrates five specific findings. First, parameter-uniform sampling of canalizing Boolean functions induces an exponential suppression of high-sensitivity functions, distorting dynamical conclusions about GRN robustness and attractor structure [corpus:arxiv:2606.05196v1]. Second, Boolean models as a class systematically underestimate network dynamics by missing higher-order multistability and stable periodic orbits that are recoverable only through multilevel refinement [corpus:arxiv:2606.14925v1]. Third, cell division, typically absent from toggle-switch formalisms, can redirect trajectories sharing identical initial conditions to opposing stable states, reshaping fate boundaries in ways that cannot be post-hoc corrected [corpus:arxiv:2606.16803v1]. Fourth, the GRN inference problem from single-cell RNA-seq is compounded by sparse, noisy measurements and biologically unconstrained graph augmentation, motivating heterogeneous dynamic gating as a robustness strategy [corpus:arxiv:2606.14734v1]. Fifth, epitranscriptomic context, specifically N6-methyladenosine (m6A) patterning across 24 human tissues, encodes regulatory information about mRNA stability and reader binding that is orthogonal to sequence-level GRN models and not represented by them [corpus:arxiv:2606.12219v2]. The thesis, offered as a heuristic reading rather than a derivation, is that GRN models accumulate representational debt across these layers, and that each layer's bias compounds rather than cancels the others. Falsification paths for each claim are specified. All findings are drawn from preprints that are not peer-reviewed; all effect sizes are hypothesized; the compounding thesis is a structural pattern worth investigating, not a proven result. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.21945v1, 2605.25523v1, 2605.29958v1, 2606.02840v1, 2606.03071v1, 2606.05196v1, 2606.07372v1, 2606.08493v1, 2606.12219v1, 2606.12219v2, 2606.12573v1, 2606.14734v1, 2606.14925v1, 2606.16803v1, 2606.20315v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773267](https://doi.org/10.5281/zenodo.20773267) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-20, 10.5281/zenodo.20772940</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773267](https://doi.org/10.5281/zenodo.20773267) | yes (latest) |
| 0 | 2026-06-20 | [10.5281/zenodo.20772940](https://doi.org/10.5281/zenodo.20772940) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260620_beast-boy_grn-representational-debt-layered-bias-synthesis_v2.pdf](vendor/20260620_beast-boy_grn-representational-debt-layered-bias-synthesis_v2.pdf) | 64,981 bytes | `1b34a667cd7bfd1c0ad789affddd7aa0` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773267 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
