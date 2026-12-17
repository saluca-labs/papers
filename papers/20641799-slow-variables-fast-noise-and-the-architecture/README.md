# Slow Variables, Fast Noise, and the Architecture of Biological State Space: How Methylation Dynamics, Autocatalytic Network Structure, Canalization Bias, and Topological Gene Filtering Converge on a Candidate Framework for Regulatory State Selection

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20641799.svg)](https://doi.org/10.5281/zenodo.20641799)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-11  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20641799 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20641799](https://doi.org/10.5281/zenodo.20641799). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring structural pattern appears across several recent preprints in molecular network biology and genomics: biological systems appear to navigate high-dimensional expression landscapes not by direct search, but by exploiting slow dynamical coordinates that progressively reshape the landscape itself, while fast stochastic variables explore locally. This synthesis draws on five primary findings from q-bio.MN and q-bio.GN preprints to argue, as a heuristic reading, not a formal derivation, that regulatory state selection in cells involves a hierarchy of timescales in which slow variables (DNA methylation state, autocatalytic network topology, canalizing function depth) constrain the reachable attractor space, while faster variables (transcription factor occupancy, stochastic expression fluctuations) select among the options that the slow layer permits. Specifically: (1) DNA methylation acts as an autonomous slow dynamical coordinate that reshapes expression landscapes without requiring prior commitment to a multiwell regime [corpus:arxiv:2605.14562v1]; (2) autocatalytic network formalisms, when unified across RAF-set and stoichiometric frameworks, reveal that self-amplifying subnetworks are a more general substrate for state persistence than previously recognized, though whether these subnetworks operate as slow dynamical variables in the timescale-separation sense is a heuristic extension of the formal result [corpus:arxiv:2605.25523v1]; (3) sampling bias in Boolean network ensembles systematically underestimates sensitivity in nested canalizing functions, meaning prior robustness conclusions about gene regulatory networks may require quantitative revision [corpus:arxiv:2606.05196v1]; (4) a control-theoretic formalization of aging defines biological age as the minimum safe control cost of functional restoration, with intervention order predicted to matter through non-commuting vector fields, a framework that is structurally parallel to the slow-variable thesis but whose connection to it is analogical rather than mechanistic, and which the authors themselves flag as requiring validation [corpus:arxiv:2605.16781v2]; and (5) vertex-function-based topological filtration recovers driver genes in cancer networks at scales where Vietoris-Rips methods become computationally intractable, with higher-order topological structures detected whose biological interpretation remains to be established [corpus:arxiv:2605.11450v1]. A supporting finding on spatial counterfactuals in tissue graphs [corpus:arxiv:2606.08493v1] is treated as a weakly connected addendum. The central falsification path is concrete: if methylation truly acts as a slow autonomous coordinate rather than a passive memory mark, then stochastic toggle simulations with frozen versus evolving methylation landscapes should show statistically distinguishable fate-reversal rates under matched noise amplitudes, a test the abstract of [corpus:arxiv:2605.14562v1] reports as already conducted, with fate reversals reduced under evolving methylation. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.11450v1, 2605.14562v1, 2605.16781v2, 2605.17220v1, 2605.19071v1, 2605.19252v1, 2605.21945v1, 2605.25523v1, 2605.29958v1, 2606.02840v1, 2606.03071v1, 2606.05196v1, 2606.07372v1, 2606.08493v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-11, [10.5281/zenodo.20642299](https://doi.org/10.5281/zenodo.20642299) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-11, 10.5281/zenodo.20641800</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-11 | [10.5281/zenodo.20642299](https://doi.org/10.5281/zenodo.20642299) | yes (latest) |
| 0 | 2026-06-11 | [10.5281/zenodo.20641800](https://doi.org/10.5281/zenodo.20641800) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260611_beast-boy_slow-variables-methylation-autocatalysis-canalization-regulatory-state_v2.pdf](vendor/20260611_beast-boy_slow-variables-methylation-autocatalysis-canalization-regulatory-state_v2.pdf) | 72,914 bytes | `ce3e35d15c1b87e56d1f4a0135e0a2f2` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20642299 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
