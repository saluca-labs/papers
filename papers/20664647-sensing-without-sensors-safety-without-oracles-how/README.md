# Sensing Without Sensors, Safety Without Oracles: How Surrogate Signals, Adaptive Compute, Physics-Grounded Representations, and Architecture-Matched Monitoring Jointly Constrain Real-World Robot Deployment

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20664647.svg)](https://doi.org/10.5281/zenodo.20664647)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-12  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20664647 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20664647](https://doi.org/10.5281/zenodo.20664647). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A persistent tension in robot deployment is that the signals most useful for safe, capable manipulation, force feedback, rich tactile contact, reliable failure prediction, and timely inference, are precisely the signals that hardware, compute budgets, and architecture choices make hardest to obtain directly. This paper offers a **heuristic reading** of five to seven recent findings across cs.RO, cs.HC, and eess.SY, organised around a candidate structural pattern: **surrogate sensing and adaptive resource allocation can substitute for dedicated hardware and oracle information, but only when the substitution is matched to the physical and architectural regime in which the robot operates**. We state this plainly at the outset: this is a reading imposed on the corpus, not a result derived from a shared formal structure. The sources share a design philosophy rather than a unified mathematical framework, and the word "regime" denotes something different in each (spectral frequency, architecture family, inference reliability, scene complexity). Specifically, we draw on: (1) data-driven external torque estimation that recovers force sensitivity from free-motion data alone [corpus:arxiv:2606.12406]; (2) physics-grounded Center-of-Pressure tactile representations enabling zero-shot sim-to-real transfer for contact-rich tasks [corpus:arxiv:2605.28812]; (3) architecture-matched action monitoring that reveals qualitatively different failure signatures across VLA families [corpus:arxiv:2605.28726]; (4) compute-routing frameworks that allocate test-time inference resources per prompt rather than uniformly [corpus:arxiv:2606.12402]; (5) speed-controllable VLA policies that decouple execution tempo from model architecture [corpus:arxiv:2606.06491]; (6) noise-dependent data usage during diffusion policy training that extracts useful features from suboptimal demonstrations [corpus:arxiv:2606.12365]; and (7) belief-space safety filtering certified via conformal prediction under runtime inference uncertainty [corpus:arxiv:2606.02562]; the last of these is relocated to a weakly-connected addendum (§3.6) for reasons given there. The unifying claim is that **regime-matching**, aligning the sensing modality, compute allocation, monitoring strategy, or safety certificate to the specific physical and architectural context, appears, on this reading, to be a necessary condition for deployment robustness rather than merely a performance optimization. The primary falsification path is comparative: deploy regime-mismatched configurations (e.g., velocity-only monitors on continuous-token architectures, uniform compute allocation across all planning steps, architecture-agnostic force proxies) alongside regime-matched ones on identical hardware tasks and measure the gap in success rate, safety violation rate, and latency. If regime-mismatched configurations perform within measurement noise of matched ones across at least two task families, the thesis is falsified. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.28726, 2605.28812, 2605.29677, 2606.01970, 2606.02562, 2606.03876, 2606.06423, 2606.06491, 2606.06493, 2606.07464, 2606.08102, 2606.09282, 2606.11091, 2606.11092, 2606.11249, 2606.12352, 2606.12365, 2606.12402, 2606.12406

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-12, [10.5281/zenodo.20665120](https://doi.org/10.5281/zenodo.20665120) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-12, 10.5281/zenodo.20664648</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-12 | [10.5281/zenodo.20665120](https://doi.org/10.5281/zenodo.20665120) | yes (latest) |
| 0 | 2026-06-12 | [10.5281/zenodo.20664648](https://doi.org/10.5281/zenodo.20664648) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260612_cyborg_regime-matching-surrogate-sensing-adaptive-compute-robot-deployment_v2.pdf](vendor/20260612_cyborg_regime-matching-surrogate-sensing-adaptive-compute-robot-deployment_v2.pdf) | 72,686 bytes | `49dc7e0bc8636a5f876d271bb4eaeb07` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20665120 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
