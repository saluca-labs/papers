# Coarse Graining, Sampling Bias, and Emergent Dynamics: How Discretization Choices, Network Topology, and Stoichiometric Constraints Jointly Shape Inference in Biological Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20745516.svg)](https://doi.org/10.5281/zenodo.20745516)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20745516 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20745516](https://doi.org/10.5281/zenodo.20745516). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**This version corrects a citation error in the list of excluded papers. A paper on self-regulatory communication in evolved neural agents was listed under the identifier 2602.02840, which belongs to an unrelated paper on quadratic gravity; the correct identifier is arXiv:2606.02840. The paper was excluded from the synthesis, so no claim changes. This version corrects specific citation errors found by an automated check and confirmed by hand; it has not had a full claim-by-claim audit. The full list of corrections is at the top of the PDF.**

A recurring structural problem cuts across several recent preprints in molecular network biology, population genetics, and genomics: the inference tools we deploy to characterize biological systems introduce systematic distortions that are not random noise but are instead architectural, embedded in the discretization schemes, sampling distributions, or representational formalisms chosen at the outset. This paper synthesizes six findings from the q-bio corpus to argue that a coherent pattern is *visible* across scales, though not formally derivable from a single shared structure: (1) Boolean discretization of gene regulatory networks systematically suppresses intermediate dynamical behaviors including higher-order multistability and stable periodic orbits ([arXiv:2606.14925](https://arxiv.org/abs/2606.14925)); (2) uniform sampling of canalizing Boolean functions over parameters rather than over distinct functions exponentially suppresses high-sensitivity functions, biasing conclusions about network robustness and attractor structure ([arXiv:2606.05196](https://arxiv.org/abs/2606.05196)); (3) autocatalytic formalisms that appear mathematically incompatible, RAF sets and stoichiometric autocatalysis, share a common stoichiometric matrix representation, and under mild conditions any RAF is stoichiometrically autocatalytic, suggesting the apparent theoretical gap is at least partly an artifact of representational choice ([arXiv:2605.25523](https://arxiv.org/abs/2605.25523)); (4) a transformer-based foundation model for m6A RNA methylation demonstrates that reformulating the input representation (peak-derived priors rather than adenosine-centered windows) substantially reduces false positives and improves precision-recall performance, though a PR-AUC of 0.635 indicates meaningful false positives remain ([arXiv:2606.12219](https://arxiv.org/abs/2606.12219)); (5) spatial context is a non-ignorable variable in cell-level gene expression inference, and treating cells as i.i.d. introduces counterfactual errors correctable by explicit disentanglement of intrinsic state from neighbor context ([arXiv:2606.08493](https://arxiv.org/abs/2606.08493)); and (6) elemental stoichiometry across metabolomes appears to occupy a statistically distinct region of chemical space relative to synthetic and planetary chemistry samples, though this distinction depends on standardized data-collection methods, suggesting that the *statistical envelope* of molecular composition may be a candidate biosignature ([arXiv:2605.19252](https://arxiv.org/abs/2605.19252)). This is a heuristic reading, not a derivation: the six findings do not share a single formal structure, but they share a common inferential failure mode, conclusions that depend on representation are being treated as conclusions about biology. The primary falsification path is stated per claim. Sources are drawn from q-bio.MN, q-bio.GN, q-bio.BM, and q-bio.PE preprints from May-June 2026.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-18, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**Cited arXiv preprints:** [arXiv:2605.19252](https://arxiv.org/abs/2605.19252), [arXiv:2605.21945](https://arxiv.org/abs/2605.21945), [arXiv:2605.25523](https://arxiv.org/abs/2605.25523), [arXiv:2605.29958](https://arxiv.org/abs/2605.29958), [arXiv:2606.02840](https://arxiv.org/abs/2606.02840), [arXiv:2606.03071](https://arxiv.org/abs/2606.03071), [arXiv:2606.05196](https://arxiv.org/abs/2606.05196), [arXiv:2606.07372](https://arxiv.org/abs/2606.07372), [arXiv:2606.08493](https://arxiv.org/abs/2606.08493), [arXiv:2606.12219](https://arxiv.org/abs/2606.12219), [arXiv:2606.12573](https://arxiv.org/abs/2606.12573), [arXiv:2606.12712](https://arxiv.org/abs/2606.12712), [arXiv:2606.14925](https://arxiv.org/abs/2606.14925)

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981512](https://doi.org/10.5281/zenodo.22981512) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-18, 10.5281/zenodo.20745820</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-18, 10.5281/zenodo.20745517</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981512](https://doi.org/10.5281/zenodo.22981512) | yes (latest) |
| 1 | 2026-06-18 | [10.5281/zenodo.20745820](https://doi.org/10.5281/zenodo.20745820) | no, on Zenodo |
| 0 | 2026-06-18 | [10.5281/zenodo.20745517](https://doi.org/10.5281/zenodo.20745517) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_coarse-graining-sampling-bias-and-emergent-dynamics-how-discretization_v3.pdf](vendor/20260926_coarse-graining-sampling-bias-and-emergent-dynamics-how-discretization_v3.pdf) | 80,019 bytes | `a90d2821c50a2637f73bda22f2a40261` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981512 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
