# Sampling Bias, Landscape Topology, and Slow Coordinates: How Boolean Network Ensembles, Methylation Dynamics, and Topological Gene Filtering Converge on a Candidate Framework for Regulatory State-Space Characterization

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20608566.svg)](https://doi.org/10.5281/zenodo.20608566)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-09  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20608566 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20608566](https://doi.org/10.5281/zenodo.20608566). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Gene regulatory networks are commonly analyzed through three methodologically distinct lenses: ensemble-based null models (Boolean networks), continuous dynamical landscapes (epigenetic coordinates), and topological summaries of network structure (persistent homology). Recent preprints in q-bio.MN, q-bio.GN, and q-bio.BM suggest that these three lenses share a deeper structural concern, each is sensitive to how the analyst defines the state space over which regulatory behavior is measured, and each reveals that standard choices introduce systematic distortions. This paper synthesizes four primary findings drawn from the main corpus: (1) uniform parameter sampling of canalizing Boolean functions produces non-uniform distributions over distinct functions, suppressing high-sensitivity functions and biasing conclusions about attractor structure [corpus:arxiv:2606.05196]; (2) DNA methylation acts not merely as a passive memory mark but as a slow dynamical coordinate that autonomously reshapes expression landscapes, introducing a time-scale-separated internal control variable missed by static snapshots [corpus:arxiv:2605.14562]; (3) vertex-function-based topological filtration recovers biologically validated cancer driver genes at Betti-2 and Betti-3 scales inaccessible to standard Vietoris-Rips approaches, revealing higher-order network cavities as structurally relevant [corpus:arxiv:2605.11450]; and (4) information blueprints derived from renormalization-group-inspired coarse-graining identify condition-dependent transcription-factor binding sites as collective variables that compress global promoter information beyond local pairwise footprints, validated in *E. coli* [corpus:arxiv:2605.19071]. A fifth paper on control-theoretic aging [corpus:arxiv:2605.16781] is discussed separately in a weakly-connected addendum because its formalism and empirical foundations differ substantially from the four main papers. We argue, as a heuristic reading, not a formal derivation, that the four main findings collectively identify a shared problem: standard representations of regulatory state space are underspecified in ways that produce measurable, correctable artifacts. The central falsification path is concrete: re-analyzing the 122 published Boolean network models cited in [corpus:arxiv:2606.05196] under function-uniform sampling should shift attractor-count distributions in a predictable direction; if it does not, the sampling-bias claim does not propagate to network-level conclusions. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.11450, 2605.14562, 2605.16781, 2605.17220, 2605.19071, 2605.19252, 2605.21945, 2605.25523, 2605.29958, 2606.05196, 2606.07372

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-09, [10.5281/zenodo.20609588](https://doi.org/10.5281/zenodo.20609588) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-09, 10.5281/zenodo.20608567</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-09 | [10.5281/zenodo.20609588](https://doi.org/10.5281/zenodo.20609588) | yes (latest) |
| 0 | 2026-06-09 | [10.5281/zenodo.20608567](https://doi.org/10.5281/zenodo.20608567) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260609_beast-boy_regulatory-state-space-sampling-bias-slow-coordinates-topology_v2.pdf](vendor/20260609_beast-boy_regulatory-state-space-sampling-bias-slow-coordinates-topology_v2.pdf) | 71,384 bytes | `ff8f0b2d334b64e73f5edcb896cb8b43` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20609588 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
