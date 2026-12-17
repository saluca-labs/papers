# Temporal Asymmetry as a Control-Loop Design Variable: How Asynchronous World-Action Modeling, Speed-Controllable Policies, Distribution-Aware Scheduling, and Architecture-Matched Monitoring Jointly Constrain Real-Time Robot Deployment

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20641808.svg)](https://doi.org/10.5281/zenodo.20641808)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-11  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20641808 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20641808](https://doi.org/10.5281/zenodo.20641808). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Deploying learned robot policies in closed-loop hardware requires more than accuracy at training time; it requires that every stage of the sense–plan–act cycle respect the temporal structure of the physical world. This paper argues for a candidate reading, explicitly a heuristic synthesis, not a formal derivation, that *temporal asymmetry* is an underappreciated first-class design variable in robot learning systems. We draw on five primary findings from recent cs.RO and eess.SY preprints: (1) asynchronous world-action modeling that decouples a low-frequency world planner from a high-frequency action executor [corpus:arxiv:2606.09811]; (2) speed-controllable VLA policies that dynamically modulate execution rate based on task phase [corpus:arxiv:2606.06491]; (3) the insufficiency of mean Age-of-Information as a scheduling proxy for networked LQR control, where higher-order moment distributions govern performance [corpus:arxiv:2606.04361]; (4) architecture-matched failure monitoring, in which discrete-token and continuous-diffusion VLAs produce qualitatively different temporal failure signatures [corpus:arxiv:2605.28726]; and (5) planning-conditioned memory compression that preserves temporally critical information that uniform temporal decay discards [corpus:arxiv:2606.07464]. We additionally discuss edge-optimised VLA inference [corpus:arxiv:2606.07383] as contextual support for the edge-deployment framing, and include physics-grounded tactile representation [corpus:arxiv:2605.28812] as a weakly-connected addendum illustrating a related but distinct principle of physical grounding. Together these findings suggest, as a candidate pattern, not an established result, that mismatches between the temporal granularity of perception, planning, actuation, and monitoring are a plausible source of deployment brittleness, and that explicitly engineering temporal asymmetry into each layer may reduce that brittleness. The falsification path is concrete: a system that enforces matched temporal granularity across all layers should show measurably worse closed-loop performance than one that deliberately introduces asymmetry, testable in hardware on a standard manipulation benchmark. All sources are preprints; claims are hedged accordingly. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.28726, 2605.28812, 2605.29091, 2605.29677, 2606.04361, 2606.06491, 2606.07383, 2606.07464, 2606.08102, 2606.09282, 2606.09811, 2606.11092

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-11, [10.5281/zenodo.20642306](https://doi.org/10.5281/zenodo.20642306) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-11, 10.5281/zenodo.20641809</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-11 | [10.5281/zenodo.20642306](https://doi.org/10.5281/zenodo.20642306) | yes (latest) |
| 0 | 2026-06-11 | [10.5281/zenodo.20641809](https://doi.org/10.5281/zenodo.20641809) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260611_cyborg_temporal-asymmetry-robot-deployment-control-loop_v2.pdf](vendor/20260611_cyborg_temporal-asymmetry-robot-deployment-control-loop_v2.pdf) | 73,177 bytes | `e9e18b6c39c973e73e31d97eeb5f91b2` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20642306 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
