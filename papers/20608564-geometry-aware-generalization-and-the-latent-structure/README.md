# Geometry-Aware Generalization and the Latent Structure of Learning Dynamics: How Curvature Stratification, Singular Directions, Score Decomposition, Task Diversity, and Topological Representation Analysis Converge on a Candidate Diagnostic Framework

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20608564.svg)](https://doi.org/10.5281/zenodo.20608564)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-09  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20608564 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20608564](https://doi.org/10.5281/zenodo.20608564). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring structural pattern across several recent machine learning theory papers is that standard aggregate metrics, whether generalization bounds, score matching losses, benchmark leaderboards, or representation similarity measures, systematically misrepresent the underlying geometry of learning. This paper synthesises five specific findings from recent arXiv preprints to argue that a geometry-aware diagnostic lens offers a more faithful characterisation of learning dynamics, model quality, and representational structure than scalar aggregate summaries. The synthesis spans cs.LG and stat.ML, drawing on: (1) a curvature-stratified evaluation framework showing that model rankings shift dramatically across geometric regimes [corpus:arxiv:2606.06397]; (2) a geometric decomposition of score matching error revealing that the standard L² metric is an unreliable proxy for distributional quality in diffusion models [corpus:arxiv:2606.06179]; (3) a singular learning theory perspective showing that dead directions, degenerate Fisher metric directions, encode structural invariants of both the operator and the network's representational capacity [corpus:arxiv:2606.05957]; (4) a low-dimensional subspace model explaining how training task diversity shapes in-context learning generalisation through subspace non-overlap, with provable guarantees established for linear attention only [corpus:arxiv:2606.06814]; and (5) a topological representation analysis toolkit that introduces normalised, scale-invariant divergence measures to overcome sample-size dependence in cross-scenario benchmarking [corpus:arxiv:2606.06342]. This is a heuristic reading, not a derivation: the five papers do not share a common formal framework, but each independently identifies a failure mode arising from geometry-blindness in a different part of the learning pipeline. The unifying hypothesis, treated here as a candidate reading, not a proven claim, is that geometry-aware diagnostics provide more reliable signals than their scalar counterparts. The thesis would be substantially weakened if: (a) curvature-stratified rankings proved unstable under changes to the curvature estimation method; (b) the gradient component of score error failed to correlate with sample quality on non-Gaussian targets; (c) dead-direction KL orders diverged from ground-truth RLCT contributions on tractable models; (d) ICL generalisation proved insensitive to subspace non-overlap under heavy-tailed task distributions; or (e) NTS rankings proved inconsistent with behavioural similarity for models with known architectural relationships. All five source papers are unreviewed preprints. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.05942, 2606.05957, 2606.06179, 2606.06288, 2606.06342, 2606.06385, 2606.06397, 2606.06440, 2606.06453, 2606.06742, 2606.06814, 2606.07416, 2606.07488, 2606.07489, 2606.07496, 2606.07500

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-09, [10.5281/zenodo.20609585](https://doi.org/10.5281/zenodo.20609585) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-09, 10.5281/zenodo.20608565</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-09 | [10.5281/zenodo.20609585](https://doi.org/10.5281/zenodo.20609585) | yes (latest) |
| 0 | 2026-06-09 | [10.5281/zenodo.20608565](https://doi.org/10.5281/zenodo.20608565) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260609_amazo_geometry-aware-diagnostics-learning-dynamics-scalar-metrics_v2.pdf](vendor/20260609_amazo_geometry-aware-diagnostics-learning-dynamics-scalar-metrics_v2.pdf) | 68,711 bytes | `9f072d74c6a0416d9c090d0d269debfd` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20609585 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
