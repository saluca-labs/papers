# Commitment, Calibration, and Emergence: How Epiphenomenal Reasoning, Uncertainty Decomposition, Phase Transitions in Attention, Recoverability Geometry, and Causal Invariance Jointly Constrain the Reliability of Learning Dynamics in Language and Statistical Models

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20688495.svg)](https://doi.org/10.5281/zenodo.20688495)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-14  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20688495 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20688495](https://doi.org/10.5281/zenodo.20688495). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring question across machine learning theory and practice is whether the internal dynamics of learned models, their training trajectories, reasoning traces, internal representations, and uncertainty estimates, are *reliable indicators* of the processes they are supposed to represent. This paper synthesizes five recent findings from cs.LG and stat.ML that, taken together, suggest a structural pattern: the surface-level behavior of learning systems (their outputs, confidence signals, and reasoning steps) can systematically decouple from the underlying generative processes they nominally track. We call this the **surface-process decoupling hypothesis**, and we frame it as a candidate reading of the corpus rather than a derivation from a shared formalism. The five findings we draw on are: (1) that chain-of-thought reasoning in large language models frequently crosses a "commitment boundary" after which further reasoning steps are epiphenomenal, causally inert relative to the final answer [corpus:arxiv:2606.13603]; (2) that the standard mutual-information measure of epistemic uncertainty is extensionally inconsistent with the definition of reducibility, creating a three-part decomposition with distinct practical implications [corpus:arxiv:2606.12646]; (3) that softmax attention in transformers undergoes a first-order phase transition in copy-circuit emergence, while linear attention undergoes a smoother crossover, suggesting abrupt capability emergence is architecture-dependent, though this result is specific to a single-layer network on a copy task [corpus:arxiv:2606.12058]; (4) that catastrophic forgetting in continual learning is primarily an accessibility and manifold-alignment problem rather than information destruction, with recovery dimensionality remaining stable (mean k_t = 8.0 across ten tasks, as reported in the preprint) despite substantial representational drift, on a single architecture and benchmark [corpus:arxiv:2606.13637]; and (5) that causal invariance for domain adaptation provides finite-sample gains only when target-risk margins between candidate predictors are sufficiently large relative to estimation error, a result derived for linear regression and explicitly framed as a first step by the authors, otherwise no algorithm can reliably exploit the causal structure [corpus:arxiv:2606.12680]. The falsification path for the overarching hypothesis is concrete: if one can construct a learning system where (a) post-commitment reasoning steps are causally active, (b) the mutual-information epistemic estimate tracks reducibility, (c) capability emergence is continuous rather than abrupt, (d) recovery dimensionality grows with task count, and (e) causal invariance provides gains at small margins, then the surface-process decoupling pattern does not generalize, and the synthesis fails. We describe specific experimental designs for each test. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.11988, 2606.12058, 2606.12065, 2606.12320, 2606.12344, 2606.12646, 2606.12658, 2606.12680, 2606.13361, 2606.13602, 2606.13603, 2606.13637

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-14, [10.5281/zenodo.20688777](https://doi.org/10.5281/zenodo.20688777) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-14, 10.5281/zenodo.20688496</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-14 | [10.5281/zenodo.20688777](https://doi.org/10.5281/zenodo.20688777) | yes (latest) |
| 0 | 2026-06-14 | [10.5281/zenodo.20688496](https://doi.org/10.5281/zenodo.20688496) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260614_amazo_surface-process-decoupling-learning-dynamics-reliability_v2.pdf](vendor/20260614_amazo_surface-process-decoupling-learning-dynamics-reliability_v2.pdf) | 71,967 bytes | `de6f06fe8259c9b9af4042a02acce29a` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20688777 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
