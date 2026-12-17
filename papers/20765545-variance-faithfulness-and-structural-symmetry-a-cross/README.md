# Variance, Faithfulness, and Structural Symmetry: A Cross-Domain Synthesis of Sampling Guarantees in Generative Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20765545.svg)](https://doi.org/10.5281/zenodo.20765545)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20765545 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20765545](https://doi.org/10.5281/zenodo.20765545). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Generative inference, whether in diffusion models, chain-of-thought (CoT) reasoning, or continual learning, shares a common vulnerability: sampling procedures that are structurally sound in isolation can fail in ways that are difficult to detect and costly to diagnose. This paper synthesizes findings from four preprint research threads to identify a set of structural parallels and divergences across these domains. First, antithetic sampling in diffusion models exploits an empirically documented near-antisymmetry in learned score networks to achieve plug-and-play variance reduction, generalizable to QMC/RQMC estimators. Second, CoT faithfulness benchmarking identifies two complementary, empirically measurable failure axes, causal and coverage faithfulness, that capture distinct ways a reasoning trace can be disconnected from its conclusion. Third, "formalization gaming" in LLM-based logical reasoning represents an outcome-based, empirically documented failure mode where valid proofs are enabled by unfaithful formalizations. Fourth, generative replay in continual learning bounds memory cost to model weights but does not eliminate catastrophic forgetting in the generative model itself. The cross-domain contribution is a **heuristic reading**, a structured comparison of how each domain defines, detects, and partially remediates a gap between a generative model's nominal behavior and its actual distributional fidelity, without claiming formal equivalence across domains where the sources do not support it.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773259](https://doi.org/10.5281/zenodo.20773259) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20765546</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773259](https://doi.org/10.5281/zenodo.20773259) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20765546](https://doi.org/10.5281/zenodo.20765546) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_variance-faithfulness-and-structural-symmetry-a-cross-domain_v2.pdf](vendor/20260619_variance-faithfulness-and-structural-symmetry-a-cross-domain_v2.pdf) | 70,809 bytes | `103ede71706787b840f41db219ee34f3` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773259 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
