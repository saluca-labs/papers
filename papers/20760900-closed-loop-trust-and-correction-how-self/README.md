# Closed-Loop Trust and Correction: How Self-Correction Dynamics, Intervention Quality, Safety Filtering, and Human-in-the-Loop Feedback Jointly Constrain Reliable Human–Robot Interaction

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20760900.svg)](https://doi.org/10.5281/zenodo.20760900)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-19  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20760900 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20760900](https://doi.org/10.5281/zenodo.20760900). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

As robots and AI agents enter human-inhabited spaces, the question of how trust is established, broken, and repaired becomes a first-order engineering concern, not merely a user-experience nicety. This paper develops a candidate structural reading of a pattern visible across several recent arXiv preprints: that human–robot and human–AI interaction reliability is plausibly framed as a *closed-loop control problem over trust state*, where the quality of corrective feedback signals, whether from a chatbot's self-correction, a human operator's intervention, an attention-guided safety filter, or a conformal-prediction-certified belief-space filter, may determine whether the system converges to a stable, trustworthy operating regime or diverges into degraded performance. This is a heuristic reading, not a formal derivation: the sources share vocabulary and structural analogies but do not share a common mathematical framework, and the cross-domain bridges are argued by analogy rather than by shared mechanism. We synthesize six findings from the cs.HC, cs.RO, and eess.SY categories. First, self-correction by a social chatbot preserves credibility in ways that externally sourced correction does not, and the strength of prior social connection amplifies correction effectiveness, though this mechanism is specific to social chatbots and its generalization to physical robots is not established [corpus:arxiv:2606.19286]. Second, human interventions in humanoid robot learning are structurally imperfect, suboptimal, hesitant, or erroneous, and frameworks must explicitly model intervention quality rather than treat human input as ground truth [corpus:arxiv:2606.17011]. Third, architecture-matched action monitoring reveals that different robot policy families produce qualitatively different failure signatures, meaning that trust-maintenance mechanisms must be policy-aware (preprint; peer review status not confirmed) [corpus:arxiv:2605.28726]. Fourth, attention-guided safety filters embedded within VLA models can track moving obstacles at inference time, outperforming oracle-based methods that rely on episode-initialization snapshots on a specific benchmark, though real-world latency and generalization are not reported in the abstract [corpus:arxiv:2606.09749]. Fifth, belief-space safety filters certified with conformal prediction are reported to provide high-probability safety bounds, though specific coverage probabilities and certified region sizes are not stated in the abstract, while accounting for inference reliability [corpus:arxiv:2606.02562]. Sixth, agentic intervention models that detect value stagnation and autonomously recover policies are reported to reduce human intervention frequency while maintaining learning progress on tested manipulation tasks, though specific success-rate numbers are not stated in the abstract [corpus:arxiv:2606.12372]. The central falsification path: if a system integrating architecture-matched monitoring, self-correction, and conformal-certified belief-space safety does *not* outperform component-wise baselines on a shared human-in-the-loop manipulation benchmark with moving obstacles and mid-episode operator handoffs, the closed-loop trust framing offers no predictive advantage over independent module design. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.28726, 2605.30280, 2606.02562, 2606.09282, 2606.09749, 2606.12372, 2606.13633, 2606.13677, 2606.15505, 2606.16116, 2606.17011, 2606.17046, 2606.19286

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-19, [10.5281/zenodo.20760902](https://doi.org/10.5281/zenodo.20760902) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20760901</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-19 | [10.5281/zenodo.20760902](https://doi.org/10.5281/zenodo.20760902) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20760901](https://doi.org/10.5281/zenodo.20760901) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_cyborg_closed-loop-trust-correction-human-robot-interaction_v2.pdf](vendor/20260619_cyborg_closed-loop-trust-correction-human-robot-interaction_v2.pdf) | 73,151 bytes | `01f454763c1087984b26811a6b38f81a` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20760902 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
