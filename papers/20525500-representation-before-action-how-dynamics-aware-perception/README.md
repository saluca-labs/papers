# Representation Before Action: How Dynamics-Aware Perception, Tactile Grounding, and Instruction Granularity Define the Upstream Bottleneck in Robot Generalization

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20525500.svg)](https://doi.org/10.5281/zenodo.20525500)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20525500 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20525500](https://doi.org/10.5281/zenodo.20525500). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

This version corrects one citation error found by an automated check and confirmed by hand: PhySwarm, a paper listed among those considered and excluded, was cited under the identifier 2605.01597, which belongs to an unrelated paper; the correct identifier is [arXiv:2606.01597](https://arxiv.org/abs/2606.01597). No claim of the synthesis changes. Dashes were also normalised and labels referring to an internal review rubric removed. This version has not had a full claim-by-claim audit.

A persistent structural pattern across recent robotics preprints is that generalization failures in robot learning are predominantly *upstream* failures, they originate in how the robot represents the world before any action is computed, not in the action-selection mechanism itself. This paper synthesizes five to seven findings from recent cs.RO and cs.HC preprints to argue that three complementary upstream bottlenecks, dynamics-aware visual representation, physics-grounded tactile encoding, and fine-grained language supervision, each independently constrain downstream policy generalization, and that addressing any one in isolation yields bounded gains. This is offered as a **heuristic reading**, not a formal derivation: the three bottlenecks share a structural pattern (richer upstream signal → more decodable downstream behavior) but are not unified by a single formalism, and the analogies drawn across modalities are structural rather than mechanistic.

The corpus spans cs.RO and cs.HC preprints from May-June 2026, with supporting evidence from eess.SY on sample complexity. Key falsifiable claims include: (1) dynamics-aware visual encoders trained on image-language-3D flow triplets outperform static encoders by up to +22.5% in out-of-distribution manipulation scenarios, but only under the simulation and limited real-world conditions reported in the abstract [arXiv:2605.30350](https://arxiv.org/abs/2605.30350); (2) Center-of-Pressure tactile representations achieve zero-shot sim-to-real transfer on contact-rich tasks where coarse binary-contact baselines fail, evaluated on two tasks with a single multi-fingered hand platform [arXiv:2605.28812](https://arxiv.org/abs/2605.28812); (3) fine-grained instruction supervision follows an inverted-U mixing curve, peaking at FG:Raw = 1:2 to 1:1 and reaching 86.8% success in simulation only [arXiv:2605.27284](https://arxiv.org/abs/2605.27284); (4) embodied VR feedback reshapes neural representations to yield r = 0.762 motor-imagery decoding correlation versus r = 0.672 for screen feedback, with improvements of 8.9-13.0% across movement dimensions, in a ten-participant human BCI study [arXiv:2605.29677](https://arxiv.org/abs/2605.29677). The primary falsification path is: train matched policies on identical downstream tasks with and without each upstream enrichment, controlling for policy architecture and data volume, and test whether gains persist under held-out embodiment transfer.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-03, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981499](https://doi.org/10.5281/zenodo.22981499) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-03, 10.5281/zenodo.20525999</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20525501</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981499](https://doi.org/10.5281/zenodo.22981499) | yes (latest) |
| 1 | 2026-06-03 | [10.5281/zenodo.20525999](https://doi.org/10.5281/zenodo.20525999) | no, on Zenodo |
| 0 | 2026-06-03 | [10.5281/zenodo.20525501](https://doi.org/10.5281/zenodo.20525501) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_representation-before-action-how-dynamics-aware-perception-tactile_v3.pdf](vendor/20260926_representation-before-action-how-dynamics-aware-perception-tactile_v3.pdf) | 72,748 bytes | `bf19fec32821307bc8de5b2ac323f7f0` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981499 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
