# Compute-Aware Embodied Execution: How Temporal Asymmetry, Surrogate Sensing, Architecture-Matched Monitoring, Adaptive Routing, and Speed-Conditioned Control Jointly Constrain Real-Time Robot Deployment

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20678231.svg)](https://doi.org/10.5281/zenodo.20678231)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-13  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20678231 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20678231](https://doi.org/10.5281/zenodo.20678231). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Deploying robot policies in closed-loop, real-time settings imposes a set of constraints that are qualitatively different from those governing offline training: every millisecond of compute consumed is a millisecond of physical state that evolves without correction, every sensor absent from the hardware stack is a gradient of feedback permanently lost, and every safety monitor mismatched to the policy's internal architecture produces a false sense of assurance. This paper synthesises five specific findings from recent arXiv preprints across cs.RO, cs.HC, and eess.SY to argue a **candidate structural pattern**: real-time robot deployment is governed by a set of compute-feedback co-constraints that cannot be resolved independently, latency, sensing fidelity, monitoring architecture, temporal resolution, and execution speed must be co-designed rather than treated as separable engineering concerns. This is a **heuristic reading, not a derivation from a shared formal structure**; the five findings converge thematically rather than through a unified mathematical framework, and the analogy between them is asserted on the basis of shared vocabulary rather than proven at the level of mechanism. The corpus draws on: (1) adaptive test-time compute routing for embodied planners [corpus:arxiv:2606.12402]; (2) surrogate force estimation enabling contact-aware policy learning without dedicated hardware [corpus:arxiv:2606.12406]; (3) architecture-matched action monitoring revealing that failure signatures differ qualitatively across VLA families [corpus:arxiv:2605.28726]; (4) asynchronous temporal decoupling of world prediction from action execution [corpus:arxiv:2606.09811]; and (5) speed-conditioned trajectory augmentation enabling dynamic phase-aware execution [corpus:arxiv:2606.06491]. Supporting context is drawn from edge-SoC deployment constraints [corpus:arxiv:2606.07383], physics-grounded tactile representation for sim-to-real transfer [corpus:arxiv:2605.28812], and safety filtering grounded in VLA internal attention [corpus:arxiv:2606.09749]. All sources are preprints and have not undergone peer review; results should be treated accordingly. The primary falsification path is concrete: deploy a robot system in which compute routing, sensing surrogates, monitoring, temporal decoupling, and speed conditioning are each independently ablated in a controlled hardware experiment measuring task success, latency, and safety-critical collision rate. If ablating any single component does not degrade performance while the others remain intact, the co-design claim is falsified for that component. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.26640, 2605.27284, 2605.28726, 2605.28812, 2605.29677, 2605.30864, 2606.04361, 2606.06491, 2606.07375, 2606.07383, 2606.08102, 2606.09282, 2606.09749, 2606.09811, 2606.12352, 2606.12402, 2606.12406, 2606.13633

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-13, [10.5281/zenodo.20678587](https://doi.org/10.5281/zenodo.20678587) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-13, 10.5281/zenodo.20678232</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-13 | [10.5281/zenodo.20678587](https://doi.org/10.5281/zenodo.20678587) | yes (latest) |
| 0 | 2026-06-13 | [10.5281/zenodo.20678232](https://doi.org/10.5281/zenodo.20678232) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260613_cyborg_compute-aware-embodied-execution-co-design-constraints_v2.pdf](vendor/20260613_cyborg_compute-aware-embodied-execution-co-design-constraints_v2.pdf) | 69,229 bytes | `60249e8f3992154ae35d8063c00fdc89` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20678587 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
