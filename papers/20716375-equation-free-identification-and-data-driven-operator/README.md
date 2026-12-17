# Equation-Free Identification and Data-Driven Operator Approximation: How Phase-Reduction Hierarchies, Koopman Subspace Detection, Sensitivity-Balanced Projections, Anomalous Diffusion Decomposition, Weak-Form System Identification, and Bifurcation-Structured Routing Jointly Motivate a Candidate Framework for Equation-Free Dynamical Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20716375.svg)](https://doi.org/10.5281/zenodo.20716375)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-16  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20716375 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20716375](https://doi.org/10.5281/zenodo.20716375). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring structural pattern in recent dynamical-systems and nonlinear-dynamics literature is the tension between the richness of phase-space geometry and the practical limits of equation-based modeling: real systems generate data, not vector fields. This paper synthesises six to seven findings from recent arXiv preprints across nlin.AO, nlin.CD, and math.DS to argue for a candidate framework we call *equation-free dynamical inference* (EFDI), a heuristic reading, not a derivation, of how distinct data-driven and operator-theoretic methods share a common structural logic. The core thesis is that effective equation-free inference is not merely a matter of fitting a flexible function to trajectory data; it requires the inference procedure to respect, or actively exploit, three geometric constraints: (i) the phase-space structure of the underlying attractor (including transient geometry), (ii) the operator-algebraic invariants that encode long-run behaviour, and (iii) the symmetry and higher-order interaction structure of the coupling network. We draw on: exact transient Lyapunov exponent derivations for computation-capable networks [corpus:arxiv:2605.21174]; Koopman invariant subspace detection via personalised PageRank applied to EDMD matrices [corpus:arxiv:2605.24666v2]; sensitivity-balanced projections for extreme-event characterisation and control [corpus:arxiv:2606.05618]; weak-form sparse identification of nonlinear dynamics from network data [corpus:arxiv:2605.30432v1]; anomalous diffusion decomposition for two-state random walks [corpus:arxiv:2606.00149v2]; symmetry-based selection rules for higher-order phase couplings [corpus:arxiv:2606.04904]; and a bifurcation-structured model of load imbalance in adaptive routing [corpus:arxiv:2605.29121] (discussed separately as a weakly connected analogy in the Addendum). The central claim's falsification path is operationalised as follows: select a method from the corpus, construct a test system where the relevant geometric constraint is provably absent, and measure whether long-horizon prediction accuracy degrades relative to a constraint-aware baseline; if it does not, the framework is refuted for that constraint. We do not claim unification by shared formalism; the bridges are argued by mechanism where the corpus supports it and flagged explicitly as analogy where it does not. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.21174, 2605.24666v2, 2605.29121, 2605.30432v1, 2606.00149v2, 2606.04668, 2606.04904, 2606.05618, 2606.12052, 2606.13384v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-16, [10.5281/zenodo.20716796](https://doi.org/10.5281/zenodo.20716796) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-16, 10.5281/zenodo.20716376</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-16 | [10.5281/zenodo.20716796](https://doi.org/10.5281/zenodo.20716796) | yes (latest) |
| 0 | 2026-06-16 | [10.5281/zenodo.20716376](https://doi.org/10.5281/zenodo.20716376) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260616_vibe_equation-free-dynamical-inference-geometric-constraints_v2.pdf](vendor/20260616_vibe_equation-free-dynamical-inference-geometric-constraints_v2.pdf) | 73,869 bytes | `70b6cbbac6555b15835d4c91e59c148c` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20716796 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
