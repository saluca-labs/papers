# Failure Before It Happens: How Architecture-Matched Monitoring, Belief-Space Safety Filters, and Distribution-Aware Scheduling Converge on a Proactive Safety Framework for Deployed Robots

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20592370.svg)](https://doi.org/10.5281/zenodo.20592370)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-08  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20592370 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20592370](https://doi.org/10.5281/zenodo.20592370). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Deploying autonomous robots in safety-critical environments demands more than capable policies, it demands principled mechanisms for anticipating and intercepting failures before they cascade into physical harm. This synthesis argues that three structurally distinct lines of recent research converge on a shared heuristic pattern: **safety in deployed robotic systems is not a post-hoc constraint but a proactive inference problem**, and the quality of that inference depends critically on matching the monitoring or scheduling mechanism to the statistical structure of the underlying process. This is a heuristic reading across three subfields, robot learning (cs.RO), human-robot interaction and safety (cs.RO/cs.HC), and networked control (eess.SY), not a formal derivation from a shared mathematical framework. We draw on five primary sources. From cs.RO: architecture-matched VLA failure monitoring via black-box action signals [corpus:arxiv:2605.28726], belief-space safety filtering with conformal prediction certificates [corpus:arxiv:2606.02562], and speed-adaptive execution in Vision-Language-Action models [corpus:arxiv:2606.06491]. From eess.SY: distribution-aware Age of Information scheduling for networked LQR control [corpus:arxiv:2606.04361] and policy gradient sample complexity under multiplicative noise [corpus:arxiv:2605.26640]. Two additional cs.RO sources, multi-agent model-predictive control for cooperative pursuit-evasion [corpus:arxiv:2606.06011] and physics-grounded tactile representation for sim-to-real transfer [corpus:arxiv:2605.28812], provide corroborating intuitions but are flagged as weakly connected to the central thesis and are confined to a dedicated addendum; their analogical connection to the thesis is loose and should not be read as mechanistic support. The unifying heuristic pattern is this: mean-level or architecture-agnostic safety signals systematically underperform when the failure distribution has heavy tails, structural asymmetry, or regime-dependent statistics. Matching the safety mechanism to the distributional geometry of the failure process, whether that means selecting architecture-specific motor monitors, conditioning belief-space filters on inference reliability, or scheduling updates based on higher-order interval moments, consistently recovers performance that mean-level proxies forfeit, at least within the specific settings studied by each source. **Falsification path**: the thesis is overturned if a single universal monitor, mean-AoI scheduler, or architecture-agnostic safety filter achieves parity with distribution-matched counterparts on hardware benchmarks spanning at least two robot morphologies and two failure regimes. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.26640, 2605.27284, 2605.28726, 2605.28812, 2605.29091, 2605.29677, 2605.30280, 2605.30326, 2605.30350, 2605.30864, 2606.01478, 2606.01597, 2606.01970, 2606.02027, 2606.02562, 2606.03876, 2606.04361, 2606.06011, 2606.06423, 2606.06491, 2606.06493

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-08, [10.5281/zenodo.20592871](https://doi.org/10.5281/zenodo.20592871) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-08, 10.5281/zenodo.20592371</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-08 | [10.5281/zenodo.20592871](https://doi.org/10.5281/zenodo.20592871) | yes (latest) |
| 0 | 2026-06-08 | [10.5281/zenodo.20592371](https://doi.org/10.5281/zenodo.20592371) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260608_cyborg_architecture-matched-monitoring-proactive-robot-safety_v2.pdf](vendor/20260608_cyborg_architecture-matched-monitoring-proactive-robot-safety_v2.pdf) | 73,056 bytes | `ead2faed1438b23c1cc3f2fa99200b6b` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20592871 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
