# Closed-Loop Integrity Under Uncertainty: How Inference-Time Verification, Credit Assignment, and Architecture-Matched Monitoring Jointly Shape Deployable Robotic Policy Learning

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20772945.svg)](https://doi.org/10.5281/zenodo.20772945)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20772945 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20772945](https://doi.org/10.5281/zenodo.20772945). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Deploying robotic policies in the real world requires more than high benchmark accuracy, it requires that policies remain reliable under distribution shift, sparse feedback, imperfect human guidance, and hardware-imposed latency constraints. This paper synthesises seven findings from recent cs.RO, cs.HC, and eess.SY preprints around a candidate structural pattern: **closed-loop integrity depends on three coupled mechanisms, inference-time verification that filters or steers policy outputs before execution, credit assignment schemes that correctly attribute sparse episode-level outcomes to individual transitions, and architecture-matched monitoring that exploits the distinct failure signatures of different policy families.** This is a heuristic reading, not a formal derivation; the three mechanisms are unified by analogy through a shared control-loop framing rather than a common mathematical structure. The corpus spans simulation and real-hardware results across manipulation, humanoid locomotion, and multi-agent coordination. Key findings include: gradient-free visual verification at inference time can approach the data efficiency of expert demonstrations without human intervention [corpus:arxiv:2606.18247]; hierarchical advantage weighting separates viability and efficiency credit signals to avoid conflating binary episode outcomes [corpus:arxiv:2606.17043]; architecture-specific failure signatures (direction reversal, jerk, velocity) require matched monitors rather than universal heuristics [corpus:arxiv:2605.28726]; imperfect human interventions can be filtered through optimistic value estimation rather than treated as expert supervision [corpus:arxiv:2606.17011]; language-sequence steering of frozen VLAs can be conformalized to reduce the risk of harmful interventions [corpus:arxiv:2606.12299]; test-time compute routing improves the success-cost Pareto frontier over fixed model selection [corpus:arxiv:2606.12402]; and force-signal re-sampling during behaviour cloning improves contact-rich policy learning without dedicated hardware [corpus:arxiv:2606.12406]. **Falsification path (summary):** The coupling claim, that all three mechanisms are necessary and jointly sufficient for closed-loop integrity, is falsified if any single mechanism achieves comparable deployment reliability in isolation, measurable as task success rate and intervention frequency on a standardised contact-rich manipulation benchmark with moving obstacles and sparse rewards. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.28726, 2605.28812, 2605.30280, 2606.01597, 2606.07375, 2606.09749, 2606.09811, 2606.11249, 2606.12299, 2606.12352, 2606.12402, 2606.12406, 2606.17011, 2606.17043, 2606.17046, 2606.17739, 2606.18247, 2606.19632

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773274](https://doi.org/10.5281/zenodo.20773274) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-20, 10.5281/zenodo.20772946</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773274](https://doi.org/10.5281/zenodo.20773274) | yes (latest) |
| 0 | 2026-06-20 | [10.5281/zenodo.20772946](https://doi.org/10.5281/zenodo.20772946) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260620_cyborg_closed-loop-integrity-verification-credit-monitoring-robot-policy_v2.pdf](vendor/20260620_cyborg_closed-loop-integrity-verification-credit-monitoring-robot-policy_v2.pdf) | 67,252 bytes | `8439d8c911cb4e539059b4e8a222a346` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773274 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
