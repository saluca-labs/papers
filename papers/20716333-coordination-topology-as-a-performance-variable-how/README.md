# Coordination Topology as a Performance Variable: How Communication Structure, Fairness Geometry, Fault Propagation, Consensus Dynamics, and Latency Asymmetry Jointly Constrain Multi-Agent System Behavior

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20716333.svg)](https://doi.org/10.5281/zenodo.20716333)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20716333 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20716333](https://doi.org/10.5281/zenodo.20716333). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**This version corrects two citation problems in the list of weakly connected sources on communication overhead. arXiv:2605.29612 (CONCAT) was withdrawn by its authors on 2026-09-22 because a potential issue in its repeated-run evaluation "may have caused unintended prompt overlap across runs and affected the reported results"; the synthesis now says so and no longer counts it as support. The same list cited the identifier 2605.25741, a paper on threat-aware trajectory planning for unmanned vehicles, where the passage fits arXiv:2605.26178 (ATOM: Instantiating Budget-Controllable Multi-Agent Collaboration via Nucleus-Electron Hierarchy); the citation now points there. The main synthesis is unchanged. Mathematical symbols that the previous PDF failed to render are now typeset. This version corrects specific citation errors found by an automated check and confirmed by hand; it has not had a full claim-by-claim audit. The full list of corrections is at the top of the PDF.**

Multi-agent systems (MAS) are typically designed by fixing a task objective and then selecting a coordination topology as an afterthought. This synthesis argues for inverting that priority: topology is not a passive scaffold but an active performance variable whose choice simultaneously determines convergence speed, fairness distribution, adversarial vulnerability, communication efficiency, and fault propagation dynamics. We draw on seven findings from recent cs.MA, cs.DC, and cs.NI preprints to construct a candidate heuristic framework, explicitly not a formal derivation, in which coordination topology interacts with four orthogonal system properties: (1) memory depth at each node, (2) the information-entropy budget of inter-agent messages, (3) the correction capacity available at topology boundaries, and (4) the latency of observation delivery. Each interaction produces a distinct failure mode that topology-agnostic design cannot anticipate. Specifically, we synthesize evidence that centralized topologies accelerate consensus but lock in fragmented conventions ([arXiv:2606.04197](https://arxiv.org/abs/2606.04197)), that linear pipelines become catastrophically compliant at scale but can be rescued by terminal correction stages ([arXiv:2606.12709](https://arxiv.org/abs/2606.12709)), that short interaction horizons outperform long ones in decentralized safety-critical scheduling ([arXiv:2606.13068](https://arxiv.org/abs/2606.13068)), that fairness-aware objectives require topological contention mechanisms to resist free-riding ([arXiv:2606.06162](https://arxiv.org/abs/2606.06162)), that communication entropy can be minimized without sacrificing task performance ([arXiv:2606.07200](https://arxiv.org/abs/2606.07200)), that proactive simulation of message propagation across the interaction graph reduces attack success more than reactive agent isolation ([arXiv:2606.12474](https://arxiv.org/abs/2606.12474)), and that observation delay degrades coordination in proportion to task dynamism ([arXiv:2605.26286](https://arxiv.org/abs/2605.26286)). The primary falsification path is a controlled topology-swap experiment holding all other parameters constant and measuring the four failure modes across centralized, ring, and fully-connected graphs. This is a heuristic reading of structurally distinct papers; the bridges named are mechanistic analogies, not shared formalisms. The entropy budget source ([arXiv:2606.07200](https://arxiv.org/abs/2606.07200)) is a weaker link than the remaining six and is treated as such throughout.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-16, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**Cited arXiv preprints:** [arXiv:2605.26178](https://arxiv.org/abs/2605.26178), [arXiv:2605.26286](https://arxiv.org/abs/2605.26286), [arXiv:2605.29612](https://arxiv.org/abs/2605.29612), [arXiv:2605.30802](https://arxiv.org/abs/2605.30802), [arXiv:2606.04197](https://arxiv.org/abs/2606.04197), [arXiv:2606.06162](https://arxiv.org/abs/2606.06162), [arXiv:2606.06910](https://arxiv.org/abs/2606.06910), [arXiv:2606.07200](https://arxiv.org/abs/2606.07200), [arXiv:2606.07316](https://arxiv.org/abs/2606.07316), [arXiv:2606.07487](https://arxiv.org/abs/2606.07487), [arXiv:2606.07491](https://arxiv.org/abs/2606.07491), [arXiv:2606.08701](https://arxiv.org/abs/2606.08701), [arXiv:2606.10662](https://arxiv.org/abs/2606.10662), [arXiv:2606.12474](https://arxiv.org/abs/2606.12474), [arXiv:2606.12709](https://arxiv.org/abs/2606.12709), [arXiv:2606.13068](https://arxiv.org/abs/2606.13068), [arXiv:2606.13639](https://arxiv.org/abs/2606.13639)

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981454](https://doi.org/10.5281/zenodo.22981454) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-16, 10.5281/zenodo.20716767</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-16, 10.5281/zenodo.20716334</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981454](https://doi.org/10.5281/zenodo.22981454) | yes (latest) |
| 1 | 2026-06-16 | [10.5281/zenodo.20716767](https://doi.org/10.5281/zenodo.20716767) | no, on Zenodo |
| 0 | 2026-06-16 | [10.5281/zenodo.20716334](https://doi.org/10.5281/zenodo.20716334) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_coordination-topology-as-a-performance-variable-how-communication_v3.pdf](vendor/20260926_coordination-topology-as-a-performance-variable-how-communication_v3.pdf) | 78,986 bytes | `264746efaaa3fd85d2fffc8785765f44` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981454 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
