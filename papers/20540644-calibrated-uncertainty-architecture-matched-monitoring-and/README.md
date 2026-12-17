# Calibrated Uncertainty, Architecture-Matched Monitoring, and Embodied Feedback: How Runtime Inference Quality Shapes Safe and Generalizable Robot Control

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20540644.svg)](https://doi.org/10.5281/zenodo.20540644)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-07  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20540644 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20540644](https://doi.org/10.5281/zenodo.20540644). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring structural pattern across recent robotics and human-computer interaction research is that the quality of *runtime inference*, the online estimation of uncertainty, contact state, action structure, or neural representation, determines whether a system can be both safe and capable, not just one at a time. This synthesis argues, as a heuristic reading rather than a formal derivation, that three distinct mechanisms converge on the same bottleneck: (1) safety filters that certify high-probability guarantees only within regions where inference is expected to be reliable [corpus:arxiv:2606.02562]; (2) action monitors whose predictive power is architecture-specific, meaning that a monitor calibrated to the wrong inference structure provides near-zero safety signal [corpus:arxiv:2605.28726]; and (3) embodied feedback modalities that reshape neural representations toward forms that appear more decodable and generalizable under the specific decoder architectures tested, directly affecting the quality of the inference a decoder must perform [corpus:arxiv:2605.29677]. Supporting evidence comes from sim-to-real tactile representation [corpus:arxiv:2605.28812], dynamics-aware visual pre-training [corpus:arxiv:2605.30350], fine-grained instruction alignment [corpus:arxiv:2605.27284], and world-task factorization [corpus:arxiv:2606.02027], all of which treat inference quality as an upstream design variable rather than an emergent downstream property. Sources span cs.RO, cs.HC, and eess.SY preprints from May–June 2026; none are peer-reviewed at time of writing. The central falsification path is concrete: a robot deploying a safety filter with a mismatched inference module and an architecture-mismatched action monitor should exhibit measurably higher unsafe-intervention rates than a system where both are co-designed, testable in hardware with the SafeContract toolkit and a BeliefSF filter on a shared manipulation platform. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.26640, 2605.27284, 2605.28726, 2605.28812, 2605.29091, 2605.29677, 2605.30280, 2605.30326, 2605.30350, 2605.30864, 2606.01597, 2606.01970, 2606.02027, 2606.02562

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-07, [10.5281/zenodo.20579963](https://doi.org/10.5281/zenodo.20579963) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-04, 10.5281/zenodo.20540645</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-07 | [10.5281/zenodo.20579963](https://doi.org/10.5281/zenodo.20579963) | yes (latest) |
| 0 | 2026-06-04 | [10.5281/zenodo.20540645](https://doi.org/10.5281/zenodo.20540645) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260604_cyborg_runtime-inference-quality-safety-robot-control_v2.pdf](vendor/20260604_cyborg_runtime-inference-quality-safety-robot-control_v2.pdf) | 73,023 bytes | `237b8fbb60161a90b3f67f3f1690ab6b` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20579963 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
