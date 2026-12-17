# Closed-Loop Autonomy Under Uncertainty: How Inference-Time Verification, Hierarchical Credit Assignment, Adaptive Compute Routing, Safety Filtering, and Human-in-the-Loop Correction Jointly Define a Candidate Framework for Deployment-Robust Robot Policy Execution

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20745425.svg)](https://doi.org/10.5281/zenodo.20745425)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-18  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20745425 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20745425](https://doi.org/10.5281/zenodo.20745425). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A persistent gap separates robot policies that perform well in controlled evaluation from those that remain reliable across the messy, partially observable conditions of real deployment. This synthesis argues, as a heuristic reading, not a formal derivation, that five recently reported mechanisms, taken together, sketch a *candidate* architectural framework for *deployment-robust* robot policy execution: (1) visual verification at inference time to steer and self-improve generalist policies without additional human data [corpus:arxiv:2606.18247]; (2) hierarchical advantage weighting that separates viability and efficiency credit during sparse-reward online fine-tuning [corpus:arxiv:2606.17043]; (3) context-sensitive compute routing that matches test-time resource expenditure to scene difficulty rather than applying a fixed scaling strategy [corpus:arxiv:2606.12402]; (4) attention-guided safety filtering that extracts collision-relevant targets directly from VLA internals, enabling dynamic obstacle avoidance without a separate perception query [corpus:arxiv:2606.09749]; and (5) agentic autonomous intervention that detects and recovers from unproductive exploration without requiring constant human supervision [corpus:arxiv:2606.12372]. These mechanisms share a common *candidate* structural theme: each inserts a *secondary evaluation loop* around a primary policy, operating at a different temporal or computational granularity than the base policy itself. Whether this shared vocabulary reflects a genuine mechanistic unity or a useful organising analogy is an open empirical question. The corpus spans cs.RO and eess.SY preprints from May–June 2026. The primary falsification path for the overall framework is a controlled ablation study on a physical robot platform that systematically removes each secondary loop while holding the primary policy fixed, measuring task success rate, intervention frequency, and latency; if performance collapses asymmetrically across removals, the framework's modularity claim is falsified. All cited sources are unreviewed preprints; claims should be treated as hypothesised rather than established. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.28726, 2605.30326, 2605.30864, 2606.04361, 2606.09749, 2606.09758, 2606.12352, 2606.12365, 2606.12372, 2606.12402, 2606.13633, 2606.16116, 2606.17011, 2606.17043, 2606.18109, 2606.18247

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-18, [10.5281/zenodo.20745827](https://doi.org/10.5281/zenodo.20745827) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-18, 10.5281/zenodo.20745426</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-18 | [10.5281/zenodo.20745827](https://doi.org/10.5281/zenodo.20745827) | yes (latest) |
| 0 | 2026-06-18 | [10.5281/zenodo.20745426](https://doi.org/10.5281/zenodo.20745426) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260618_cyborg_secondary-evaluation-loops-deployment-robust-robot-policy_v2.pdf](vendor/20260618_cyborg_secondary-evaluation-loops-deployment-robust-robot-policy_v2.pdf) | 67,994 bytes | `5f22d17d2b53a028b7862a461ad6099b` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20745827 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
