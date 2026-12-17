# Representation Before Action: How Dynamics-Aware Perception, Factored World Models, and Fine-Grained Instruction Alignment Jointly Determine Robot Policy Generalization

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20579710.svg)](https://doi.org/10.5281/zenodo.20579710)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-07  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20579710 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20579710](https://doi.org/10.5281/zenodo.20579710). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring bottleneck in robot learning is the gap between what a policy *sees* and what it needs to *do*. This synthesis argues, as a heuristic reading across complementary mechanisms, not a unified formal derivation, that three structurally distinct research threads converge on a single diagnostic: policy generalization fails not primarily because policies are underpowered, but because the representations fed into them are misaligned with the causal structure of manipulation. Drawing on cs.RO and eess.SY preprints from May–June 2026, we examine how DynaFLIP's simplex-volume alignment pushes motion understanding upstream into perception [corpus:arxiv:2605.30350], how World-Task Factorization's Bayesian model-evidence argument formalizes the asymmetry between environment priors and task intent [corpus:arxiv:2606.02027], and how FineVLA's fine-grained instruction supervision closes the gap between coarse goal-level language and execution-critical motor detail [corpus:arxiv:2605.27284]. We further consider how architecture-matched monitoring (SafeContract) reveals that failure signatures are representation-class-specific [corpus:arxiv:2605.28726] and how the CoP tactile representation achieves zero-shot sim-to-real transfer by preserving physics-grounded contact geometry [corpus:arxiv:2605.28812]. A weakly-connected extension to the temporal dimension, TempoVLA's speed-conditioned augmentation [corpus:arxiv:2606.06491], is discussed in a dedicated addendum with appropriate hedging. The synthesis proposes that *representation specificity*, the degree to which an encoder captures action-relevant causal structure rather than static scene statistics, is a candidate organizing concept across these findings. A concrete falsification path for the synthesis-level claim: assemble a single system combining dynamics-aware encoding, world-task factorization, and fine-grained instruction alignment, and test it against a matched monolithic VLA baseline on the RoboWits mutation protocol [corpus:arxiv:2605.30326]. If the combined system does not outperform the monolithic baseline by more than the sum of individual gains would predict, the representation-specificity thesis as a unified lever is not supported. A component-level falsification path: train matched policies on DynaFLIP versus standard CLIP encoders under the RoboWits mutation protocol and measure performance degradation slope across geometry, material, and assembly mutations. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.27284, 2605.28726, 2605.28812, 2605.29091, 2605.30280, 2605.30326, 2605.30350, 2606.01478, 2606.02027, 2606.02562, 2606.06423, 2606.06491, 2606.06493

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-07, [10.5281/zenodo.20579991](https://doi.org/10.5281/zenodo.20579991) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-07, 10.5281/zenodo.20579711</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-07 | [10.5281/zenodo.20579991](https://doi.org/10.5281/zenodo.20579991) | yes (latest) |
| 0 | 2026-06-07 | [10.5281/zenodo.20579711](https://doi.org/10.5281/zenodo.20579711) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260607_cyborg_representation-specificity-robot-policy-generalization_v2.pdf](vendor/20260607_cyborg_representation-specificity-robot-policy-generalization_v2.pdf) | 66,216 bytes | `99a00e4c98c891ad6b216ca3e4cc0862` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20579991 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
