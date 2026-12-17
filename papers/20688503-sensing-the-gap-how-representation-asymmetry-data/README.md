# Sensing the Gap: How Representation Asymmetry, Data Quality Stratification, Behavioral Granularity, Tactile Grounding, and Architecture-Matched Monitoring Jointly Constrain Generalizable Robot Manipulation Policy Learning

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20688503.svg)](https://doi.org/10.5281/zenodo.20688503)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-14  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20688503 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20688503](https://doi.org/10.5281/zenodo.20688503). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A persistent gap separates manipulation policies that succeed in controlled lab settings from those that generalise reliably to novel objects, disturbances, and deployment conditions. This synthesis argues that the gap is not primarily a model-capacity problem but a **representation and supervision problem**: policies fail because the perceptual, sensory, and linguistic signals fed into them systematically discard the information that matters most at contact. Drawing on seven recent arXiv preprints spanning cs.RO, we identify five interlocking mechanisms that jointly *characterise* this gap and propose a candidate reading, explicitly heuristic rather than derivational, of how addressing each mechanism compounds generalisation gains. The mechanisms are: (1) dynamics-blind visual pre-training that encodes static scene structure but not motion-relevant change [corpus:arxiv:2605.30864]; (2) spectral structure in robot action data that governs how suboptimal demonstrations corrupt diffusion policy learning [corpus:arxiv:2606.12365]; (3) coarse goal-level language supervision that leaves execution-critical details unspecified [corpus:arxiv:2605.27284]; (4) contact representation collapse in sim-to-real transfer that sacrifices tactile density for robustness [corpus:arxiv:2605.28812]; and (5) architecture-specific failure signatures at the motor-command level that are invisible to generic velocity-threshold monitors [corpus:arxiv:2605.28726]. Two additional sources on articulated tool manipulation [corpus:arxiv:2606.13677] and force estimation without dedicated hardware [corpus:arxiv:2606.12406] ground the synthesis in hardware-validated findings. The falsification path for the overall thesis is concrete: a controlled ablation that restores each omitted signal in isolation should produce monotonically increasing generalisation performance on a held-out distribution; if any restoration yields no gain, the corresponding mechanism is not load-bearing in the proposed account. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.27284, 2605.28726, 2605.28812, 2605.30326, 2605.30864, 2606.01597, 2606.03876, 2606.08102, 2606.09282, 2606.11091, 2606.12365, 2606.12402, 2606.12406, 2606.13677

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-14, [10.5281/zenodo.20688781](https://doi.org/10.5281/zenodo.20688781) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-14, 10.5281/zenodo.20688504</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-14 | [10.5281/zenodo.20688781](https://doi.org/10.5281/zenodo.20688781) | yes (latest) |
| 0 | 2026-06-14 | [10.5281/zenodo.20688504](https://doi.org/10.5281/zenodo.20688504) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260614_cyborg_representation-gaps-robot-manipulation-policy-generalization_v2.pdf](vendor/20260614_cyborg_representation-gaps-robot-manipulation-policy-generalization_v2.pdf) | 68,682 bytes | `4629965c86901e7dd2546d4505300241` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20688781 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
