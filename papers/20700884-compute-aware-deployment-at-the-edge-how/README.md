# Compute-Aware Deployment at the Edge: How Test-Time Routing, Temporal Asymmetry, Inference Efficiency, Force-Sensor Surrogates, and Safety Certification Jointly Constrain Real-Time Robot Policy Execution

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20700884.svg)](https://doi.org/10.5281/zenodo.20700884)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20700884 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20700884](https://doi.org/10.5281/zenodo.20700884). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**This version corrects two citation errors found by an automated check and confirmed by hand. In the Selection Process, HANDOFF was cited as arXiv:2606.06491 (TempoVLA) and now cites arXiv:2606.06493, and RoboNaldo was cited as arXiv:2606.11091 (QUIET, a network-neuroscience paper) and now cites arXiv:2606.11092. A reference to an earlier internal synthesis and labels pointing to an internal review rubric are removed, and typographic dashes are removed. This version has not had a full claim-by-claim audit. The correction note is at the top of the PDF.**

Deploying learned robot policies on physical hardware imposes constraints that laboratory benchmarks routinely ignore: bounded computational budgets, closed-loop latency requirements, the absence of expensive sensing modalities, and the need for certifiable safety under uncertainty. This paper synthesises five recent findings from the cs.RO and eess.SY arXiv corpus to argue that **real-time robot policy execution is jointly constrained by a cluster of deployment-time engineering decisions**, decisions about when to spend compute, how to schedule temporal streams, how to meet inference-speed targets on edge silicon, how to recover missing sensing modalities cheaply, and how to certify safety without compromising task efficiency. This is a heuristic reading, not a formal derivation: the five findings do not share a common mathematical framework, but they converge on a shared structural problem, the gap between what a policy can do at training time and what it can do within the hard real-time envelope of physical deployment. We draw on DIRECT's test-time compute routing ([arXiv:2606.12402](https://arxiv.org/abs/2606.12402)), AHA-WAM's asynchronous temporal decoupling ([arXiv:2606.09811](https://arxiv.org/abs/2606.09811)), RhinoVLA's edge-codesign methodology ([arXiv:2606.07383](https://arxiv.org/abs/2606.07383)), FACTR 2's sensor-surrogate approach ([arXiv:2606.12406](https://arxiv.org/abs/2606.12406)), and the belief-space safety filter certification of ([arXiv:2606.02562](https://arxiv.org/abs/2606.02562)). Together, these sources suggest that the deployment gap is not primarily a model-capacity problem but a **resource allocation problem**: latency, token count, sensor cost, and safety conservatism are all currencies that can be traded against one another if the right architectural interfaces are in place. Falsification paths are identified for each claim. The abstract-only reading methodology is disclosed as a limitation throughout. The BeliefSF result ([arXiv:2606.02562](https://arxiv.org/abs/2606.02562)) connects to the deployment-efficiency thesis through conservatism reduction rather than through a shared mechanism with the other four papers; it is treated as a weakly connected but plausible component and should be read accordingly.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-15, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981452](https://doi.org/10.5281/zenodo.22981452) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-15, 10.5281/zenodo.20701356</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-15, 10.5281/zenodo.20700885</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981452](https://doi.org/10.5281/zenodo.22981452) | yes (latest) |
| 1 | 2026-06-15 | [10.5281/zenodo.20701356](https://doi.org/10.5281/zenodo.20701356) | no, on Zenodo |
| 0 | 2026-06-15 | [10.5281/zenodo.20700885](https://doi.org/10.5281/zenodo.20700885) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_compute-aware-deployment-at-the-edge-how-test-time-routing-temporal_v3.pdf](vendor/20260926_compute-aware-deployment-at-the-edge-how-test-time-routing-temporal_v3.pdf) | 76,392 bytes | `362f3960cf3f180746b9163a48336311` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981452 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
