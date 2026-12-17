# Sampling as Reasoning, Reasoning as Sampling: Structural Parallels and Their Limits Across Generative Inference and Chain-of-Thought

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20780089.svg)](https://doi.org/10.5281/zenodo.20780089)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20780089 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20780089](https://doi.org/10.5281/zenodo.20780089). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Chain-of-thought (CoT) reasoning in large language models and sequential Monte Carlo (SMC) inference in probabilistic graphical models share a common mathematical skeleton: both decompose a joint distribution as a product of conditional distributions over sequential steps. This paper consolidates that structural parallel and examines where it yields actionable insights and where it breaks down. We draw on recent preprints to establish four grounded observations. First, the autoregressive product-of-conditionals formulation of CoT reasoning is formally analogous to the sequential factorization used in SMC, though the primary sources do not derive principled resampling or degeneracy diagnostics from this analogy; the parallel is therefore offered as a *heuristic reading* of shared mathematical form, not a derivation. Second, antithetic sampling demonstrably reduces variance and improves diversity in diffusion model outputs (a preprint-only, conjecture-dependent result); whether an analogous construction for reasoning traces would reduce answer variance remains speculative. Third, sample-consistency hallucination detectors such as SelfCheckGPT measure inter-sample disagreement as a proxy for hallucination risk, bearing surface resemblance to SMC variance diagnostics, but the sources do not characterize them as such. Fourth, faithfulness failures in CoT involve distinct causal and coverage dimensions that formal verification does not resolve. Throughout, we carefully distinguish what the cited sources establish from what remains conjecture, offering a hedged map of where sampling theory may, and may not, illuminate language model reasoning. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-21, [10.5281/zenodo.20783679](https://doi.org/10.5281/zenodo.20783679) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-21, 10.5281/zenodo.20780090</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-21 | [10.5281/zenodo.20783679](https://doi.org/10.5281/zenodo.20783679) | yes (latest) |
| 0 | 2026-06-21 | [10.5281/zenodo.20780090](https://doi.org/10.5281/zenodo.20780090) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260620_sampling-as-reasoning-reasoning-as-sampling-structural-paral_v2.pdf](vendor/20260620_sampling-as-reasoning-reasoning-as-sampling-structural-paral_v2.pdf) | 87,798 bytes | `10c63e804565d986dce1a14b1c34fca1` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20783679 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
