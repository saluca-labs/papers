# Gradient Geometry as a Design Variable: How Loss-Landscape Structure, Feedback Alignment, Score Locality, and Representation Dynamics Jointly Constrain Trainability Across Architectures

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20641795.svg)](https://doi.org/10.5281/zenodo.20641795)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-12  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20641795 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20641795](https://doi.org/10.5281/zenodo.20641795). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring structural question cuts across several recent cs.LG and stat.ML preprints: when and why does the geometric relationship between gradient updates and the loss landscape determine whether a learning procedure succeeds or fails? This paper synthesizes five to seven specific findings into a candidate framework we call *gradient geometry as a design variable*, the hypothesis that the shape of gradient flows (their effective dimensionality, their locality, their alignment with the loss basin, and their feedback structure) is not a passive consequence of architecture and data but an active design axis that practitioners can and should manipulate directly. We draw on: (1) a geometric explanation of why quantization-aware training recovers accuracy that post-training quantization loses, via basin-steering gradient bias [corpus:arxiv:2606.09012]; (2) empirical evidence that feedback alignment in biologically-inspired training fails to scale because its error signals occupy a low-dimensional subspace, and that inducing higher-dimensional update geometry restores performance [corpus:arxiv:2606.11123]; (3) a renormalization-group reading of MLP residual networks in which rank collapse and fixed-point plateaus emerge as measurable, task-selective phenomena [corpus:arxiv:2606.10324]; (4) a closed-form kernel hierarchy showing that gradient descent in deep ReLU networks is governed by weight-induced Gram operators whose structure changes qualitatively at depth three [corpus:arxiv:2606.09744]; (5) the finding that step-aligned critique in self-distillation outperforms reference-solution conditioning because it targets only the tokens where reasoning fails rather than pressuring every token to change [corpus:arxiv:2606.11173]; and (6) a surrogate-trajectory framework for reward backpropagation in flow-matching models that reframes the backward pass itself as a design object [corpus:arxiv:2606.11075]. Together these sources support a heuristic reading, not a formal derivation, that gradient geometry (dimension, alignment, locality, and basin-steering) is a unified axis of failure and recovery across quantization, biologically-plausible learning, continual plasticity, and fine-tuning. The central falsification path is: if inducing higher-dimensional, basin-aligned gradient updates fails to improve trainability in a controlled ablation that holds architecture and data fixed, the framework is falsified. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.09012, 2606.09191, 2606.09473, 2606.09711, 2606.09731, 2606.09744, 2606.09762, 2606.10324, 2606.10734, 2606.11044, 2606.11075, 2606.11123, 2606.11171, 2606.11173, 2606.11190

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-12, [10.5281/zenodo.20665103](https://doi.org/10.5281/zenodo.20665103) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-11, 10.5281/zenodo.20641796</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-12 | [10.5281/zenodo.20665103](https://doi.org/10.5281/zenodo.20665103) | yes (latest) |
| 0 | 2026-06-11 | [10.5281/zenodo.20641796](https://doi.org/10.5281/zenodo.20641796) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260611_amazo_gradient-geometry-design-variable-trainability-architectures_v2.pdf](vendor/20260611_amazo_gradient-geometry-design-variable-trainability-architectures_v2.pdf) | 74,616 bytes | `a4d9d7d71d4287516b2757d2e52f2750` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20665103 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
