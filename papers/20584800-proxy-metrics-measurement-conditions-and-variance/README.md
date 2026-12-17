# Proxy Metrics, Measurement Conditions, and Variance Suppression: A Cross-Domain Synthesis of Goodhart's Law, AI Benchmarking, and Statistical Estimation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20584800.svg)](https://doi.org/10.5281/zenodo.20584800)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-08  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20584800 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20584800](https://doi.org/10.5281/zenodo.20584800). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Across systems engineering, AI evaluation, and Bayesian statistics, a common structural failure recurs: a summary metric is optimized or reported in place of a richer target, and the conditions under which that substitution is valid go undocumented. This paper offers a heuristic cross-domain reading of three independently developed bodies of work to argue that these failures share a common diagnostic logic. First, a formal analysis of Goodhart's Law establishes that the severity of proxy-target decoupling depends critically on the tail distribution of the measure-goal discrepancy: normal-tailed discrepancies produce only slow correlation decay, while power-law-tailed discrepancies can produce catastrophic or even sign-reversed divergence. Second, AI cognitive benchmarking literature documents how mismatched testing conditions, such as zero-shot model evaluation against trained human subjects, confound performance comparisons independently of any Goodhart dynamic. Third, the nested sampling literature demonstrates that scalar log-evidence estimates can be produced without posterior uncertainty quantification, and that SMC-based reformulations address this gap by yielding unbiased, consistent estimators. We argue that these three domains converge on a shared prescription: proxy metrics require explicit acknowledgment of proxy-target divergence, and benchmark and estimator reports require documentation of the conditions under which the headline figure holds. All cross-domain connections are analogical and heuristic rather than formally derived; no new empirical results are claimed. All primary sources are preprints and carry the caveats appropriate to that status.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 1805.03924v8, 2405.04048v1, 2410.09638v1, 2605.29740v1, 2605.30327v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-08, [10.5281/zenodo.20592857](https://doi.org/10.5281/zenodo.20592857) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-07, 10.5281/zenodo.20584801</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-08 | [10.5281/zenodo.20592857](https://doi.org/10.5281/zenodo.20592857) | yes (latest) |
| 0 | 2026-06-07 | [10.5281/zenodo.20584801](https://doi.org/10.5281/zenodo.20584801) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260607_proxy-metrics-measurement-conditions-and-variance-suppressio_v2.pdf](vendor/20260607_proxy-metrics-measurement-conditions-and-variance-suppressio_v2.pdf) | 70,008 bytes | `97de66827ba41c208011d8ca5fd93ebd` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20592857 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
