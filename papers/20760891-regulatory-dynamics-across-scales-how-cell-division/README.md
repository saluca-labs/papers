# Regulatory Dynamics Across Scales: How Cell Division, Sampling Bias, Discrete-Continuous Gaps, and Epigenetic Context Jointly Reshape Gene Network Fate Decisions

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20760891.svg)](https://doi.org/10.5281/zenodo.20760891)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-19  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20760891 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20760891](https://doi.org/10.5281/zenodo.20760891). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Gene regulatory networks (GRNs) are canonically analyzed using static Boolean or continuous ODE frameworks, with the implicit assumption that the modeling layer faithfully represents the biology it abstracts. A convergent reading of five recent preprints (q-bio.MN, q-bio.GN, q-bio.PE) challenges this assumption from four mechanistically distinct directions. First, cell division is not a passive backdrop to toggle-switch dynamics: it actively reshapes the separatrix geometry of multistable systems, creating a "region of disagreement" where fate predictions made without division are qualitatively wrong [corpus:arxiv:2606.16803]. Second, the Boolean formalism itself introduces a systematic coarsening that suppresses intermediate behaviors, higher-order multistability and stable periodic orbits, that are recoverable only by embedding Boolean models into richer multilevel or ODE-consistent frameworks [corpus:arxiv:2606.14925]. Third, the ensembles used to benchmark GRN models carry a hidden sampling bias: parameter-uniform generation of canalizing Boolean functions exponentially suppresses high-sensitivity functions, with the abstract of [corpus:arxiv:2606.05196] indicating that this distortion propagates to conclusions about robustness and attractor structure; the paper reports revisiting 122 published network analyses, though the abstract does not summarize which specific biological conclusions are overturned versus quantitatively shifted. Fourth, the epitranscriptomic layer, specifically m6A RNA methylation, adds a site-specific, tissue-conserved regulatory dimension that current GRN inference pipelines largely ignore; [corpus:arxiv:2606.12219] identifies YTHDF2 as one of 19 reader, writer, and eraser proteins whose binding is predicted at m6A sites, and YTHDF2 recognition is associated with mRNA degradation, though the abstract does not establish YTHDF2-mediated decay as the sole or dominant mechanism. Fifth, GRN inference from single-cell data is further distorted by biologically unconstrained graph augmentation; a heterogeneous dynamic gating approach recovers biologically grounded regulatory structure under sparse, noisy conditions [corpus:arxiv:2606.14734]. This synthesis argues, as a heuristic reading rather than a formal derivation, that fate-decision modeling faces a layered error budget: division-induced boundary shifts, discrete-to-continuous coarsening, ensemble sampling bias, epitranscriptomic omission, and inference-graph distortion may compound rather than cancel. The primary falsification path is a computational experiment: re-run published Boolean network analyses flagged in [corpus:arxiv:2606.05196] using function-uniform ensembles, with and without division-corrected separatrices from [corpus:arxiv:2606.16803], and test whether attractor-structure conclusions change significantly. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.21945, 2605.25523, 2605.29958, 2606.02840, 2606.03071, 2606.05196, 2606.07372, 2606.08493, 2606.12219, 2606.12573, 2606.12712, 2606.14734, 2606.14925, 2606.15905, 2606.16803

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-19, [10.5281/zenodo.20760893](https://doi.org/10.5281/zenodo.20760893) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20760892</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-19 | [10.5281/zenodo.20760893](https://doi.org/10.5281/zenodo.20760893) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20760892](https://doi.org/10.5281/zenodo.20760892) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_beast-boy_grn-fate-decision-layered-error-budget_v2.pdf](vendor/20260619_beast-boy_grn-fate-decision-layered-error-budget_v2.pdf) | 80,426 bytes | `8bdd7d336ede558e6844651ffb6bf4d4` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20760893 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
