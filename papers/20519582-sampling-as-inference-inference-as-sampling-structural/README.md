# Sampling as Inference, Inference as Sampling: Structural Bridges and Open Questions Between Generative Models and LLM Reasoning Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20519582.svg)](https://doi.org/10.5281/zenodo.20519582)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20519582 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20519582](https://doi.org/10.5281/zenodo.20519582). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Recent work across machine learning and statistics has produced a cluster of results that, taken together, suggest a productive but underexplored structural analogy: the challenges of efficient sampling, error accumulation, and uncertainty quantification in large language model (LLM) reasoning share *surface-level and motivational* similarities with well-studied problems in statistical inference and generative modeling. This paper consolidates and critically examines four such structural connections, grounded strictly in the cited primary sources, and presented explicitly as a **heuristic reading** rather than a derivation from shared formal structure. First, DiffCoT's sliding diffusion window addresses exposure bias in chain-of-thought (CoT) reasoning through step-level denoising within an autoregressive framework, a mechanism that structurally resembles discrete-time score-based denoising, though formal sample-complexity translations remain unestablished. Second, the 'cutting at decision points' heuristic in power-distribution sampling shares surface structure with sequential stopping rules, but no formal optimality guarantee is yet established. Third, RiM's latent reasoning via memory blocks operationalizes a separation between internal computation and external communication, though its relationship to Bayesian marginalization is analogical rather than formal. Fourth, conformal prediction under temporal dependence offers a candidate framework for uncertainty quantification over sequential reasoning, but direct adaptation to autoregressive reasoning chains remains an open problem. We identify what formal results would be needed to upgrade each analogy into a theorem, and flag where current sources leave the connection as conjecture. All cited sources are preprints and have not undergone peer review. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30095v1, 2605.30153v1, 2605.30292v1, 2605.30321v1, 2605.30327v1, 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20520078](https://doi.org/10.5281/zenodo.20520078) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20519583</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20520078](https://doi.org/10.5281/zenodo.20520078) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20519583](https://doi.org/10.5281/zenodo.20519583) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260529_sampling-as-inference-inference-as-sampling-structural-bridg_v2.pdf](vendor/20260529_sampling-as-inference-inference-as-sampling-structural-bridg_v2.pdf) | 83,587 bytes | `e3f572765af054e5efec4fcd2a7be7d0` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20520078 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
