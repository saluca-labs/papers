# Embodied Deployment Constraints as a Design Variable: How Edge Inference Budgets, Tactile Representation, Temporal Decoupling, Credit Assignment, and Safety Certification Jointly Constrain Real-World Robot Policy Deployment

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20731138.svg)](https://doi.org/10.5281/zenodo.20731138)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-17  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20731138 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20731138](https://doi.org/10.5281/zenodo.20731138). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A persistent gap separates robot policies that perform well in simulation or on large-server inference from those that function reliably when deployed on physical hardware under real-world constraints. This paper proposes a heuristic reading, explicitly not a derivation, of a structural pattern across five to seven recent arXiv preprints spanning cs.RO and eess.SY: that deployment-time constraints (edge compute budgets, physical sensing gaps, temporal resolution mismatches, credit assignment errors, and safety certification requirements) are not incidental engineering obstacles but constitute a primary design variable that shapes what policies can be learned, how they must be structured, and whether they can be certified for real-world use. We synthesize findings from papers on edge-optimized VLA inference [corpus:arxiv:2606.07383], physics-grounded tactile representation for sim-to-real transfer [corpus:arxiv:2605.28812], asynchronous world-action temporal decoupling [corpus:arxiv:2606.09811], hierarchical credit assignment under sparse human interventions [corpus:arxiv:2606.17043], architecture-matched failure monitoring [corpus:arxiv:2605.28726], conformal safety certification under belief-space uncertainty [corpus:arxiv:2606.02562], and test-time compute routing for embodied planners [corpus:arxiv:2606.12402]. Across these sources, a consistent structural pattern emerges: policies trained without explicit modeling of deployment constraints systematically fail to transfer, while methods that treat deployment constraints as first-class design inputs achieve measurable gains in real-hardware success rates, latency, or safety. The falsification path for this thesis is straightforward: if a policy architecture that ignores deployment constraints achieves equivalent or superior real-hardware performance to one that explicitly models them, under matched training data and compute, the thesis is undermined. We identify the weakest link in this synthesis and quarantine it accordingly. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.28726, 2605.28812, 2606.01970, 2606.02562, 2606.06491, 2606.06493, 2606.07383, 2606.08102, 2606.09749, 2606.09811, 2606.11249, 2606.12352, 2606.12402, 2606.12406, 2606.16935, 2606.17011, 2606.17043, 2606.17046

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-17, [10.5281/zenodo.20731632](https://doi.org/10.5281/zenodo.20731632) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-17, 10.5281/zenodo.20731139</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-17 | [10.5281/zenodo.20731632](https://doi.org/10.5281/zenodo.20731632) | yes (latest) |
| 0 | 2026-06-17 | [10.5281/zenodo.20731139](https://doi.org/10.5281/zenodo.20731139) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260617_cyborg_embodied-deployment-constraints-as-design-variable_v2.pdf](vendor/20260617_cyborg_embodied-deployment-constraints-as-design-variable_v2.pdf) | 73,379 bytes | `48abe8553c82954306a13e64d8ff503e` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20731632 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
