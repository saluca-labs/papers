# Closing the Sim-to-Real Loop Through Representation, Interface, and Feedback: How Dynamics-Aware Perception, Factored Policy Structure, and Embodied Feedback Jointly Determine Transfer Fidelity in Robot Learning

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20608583.svg)](https://doi.org/10.5281/zenodo.20608583)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-11  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20608583 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20608583](https://doi.org/10.5281/zenodo.20608583). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A persistent structural bottleneck in robot learning is the gap between what a system learns in simulation or from demonstrations and what transfers robustly to physical hardware. This synthesis argues that three candidate mechanisms, (1) dynamics-aware visual representation, (2) principled world-task factorization in policy architecture, and (3) embodied sensorimotor feedback during training, jointly constitute a candidate reading of why learned behaviors survive or fail contact with the real world. This is explicitly a heuristic reading, not a derivation: the three mechanisms are connected by shared vocabulary around "transfer fidelity" rather than by a shared formal structure, and we argue the analogy explicitly rather than projecting a unified formalism. Drawing from recent cs.RO and cs.HC preprints (candidate pool: 25 papers posted 2025-05-20 to 2025-06-20; six primary sources retained, two supporting sources), we synthesize findings across the following. DynaFLIP [corpus:arxiv:2605.30350] demonstrates that encoding 3D motion flow into visual representations yields gains reaching +22.5% under out-of-distribution scenarios, though the baseline success rate and exact out-of-distribution conditions are not specified in the abstract. Beyond Binary [corpus:arxiv:2605.28812] shows that physics-grounded tactile representations enable zero-shot sim-to-real transfer on contact-rich tasks on a single hardware platform, where coarser representations fail. World-Task Factorization [corpus:arxiv:2606.02027] formalizes the separation of embodiment-invariant world structure from task-specific parameters, offering a Bayesian motivation for reduced retraining burden, though quantitative transfer results are not reported in the abstract. TempoVLA [corpus:arxiv:2606.06491] shows that execution-speed conditioning during training improves baseline performance even at the default speed, though the mechanism for this improvement is not established in the abstract. HANDOFF [corpus:arxiv:2606.06493] demonstrates that a compact, explicit command-space interface between planning and whole-body control enables hardware deployment without task-specific fine-tuning on a single humanoid platform. A BCI study on embodied VR feedback [corpus:arxiv:2605.29677] is included in a dedicated weakly-connected addendum as a structural analogy only; its mechanism (sensorimotor-parietal desynchronization in human neural tissue) is distinct from any robot learning mechanism, and it should not be read as evidence for the robot learning thesis. The falsification path for the central thesis is concrete: a controlled ablation that holds policy architecture and training data fixed while independently varying representation type (static vs. dynamics-aware), policy factorization (monolithic vs. world-task separated), and feedback modality (sparse vs. embodied), measuring sim-to-real transfer gap on a standardized contact-rich manipulation benchmark. If the three factors contribute independently and additively, the thesis is supported; if only one dominates, the synthesis requires revision. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.27284, 2605.28812, 2605.29091, 2605.29677, 2605.30326, 2605.30350, 2606.01478, 2606.01597, 2606.01970, 2606.02027, 2606.04361, 2606.06491, 2606.06493, 2606.07375, 2606.07383, 2606.07437, 2606.07464

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-11, [10.5281/zenodo.20642294](https://doi.org/10.5281/zenodo.20642294) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-09, 10.5281/zenodo.20608584</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-11 | [10.5281/zenodo.20642294](https://doi.org/10.5281/zenodo.20642294) | yes (latest) |
| 0 | 2026-06-09 | [10.5281/zenodo.20608584](https://doi.org/10.5281/zenodo.20608584) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260609_cyborg_sim-to-real-representation-factorization-feedback-transfer_v2.pdf](vendor/20260609_cyborg_sim-to-real-representation-factorization-feedback-transfer_v2.pdf) | 69,105 bytes | `9dfe851ed7cc5ba03d331267f06b675b` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20642294 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
