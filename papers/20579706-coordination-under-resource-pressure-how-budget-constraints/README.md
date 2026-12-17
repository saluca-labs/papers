# Coordination Under Resource Pressure: How Budget Constraints, Communication Censorship, and Topology Reconfiguration Jointly Determine Multi-Agent System Efficiency

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20579706.svg)](https://doi.org/10.5281/zenodo.20579706)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20579706 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20579706](https://doi.org/10.5281/zenodo.20579706). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**This version (2026-09-26) corrects citation problems found by an automated check and confirmed by hand against the arXiv records. (1) The CONCAT preprint, [arXiv:2605.29612](https://arxiv.org/abs/2605.29612), which version 2 used as evidence (a 50.1% latency reduction and a 2.02x efficiency gain), has been withdrawn by its authors, who write: "We identified a potential issue in the repeated-run evaluation of our method that may have caused unintended prompt overlap across runs and affected the reported results. We therefore withdraw the manuscript for further investigation and re-evaluation." Its results are removed as evidence, the claim that rested on them is marked as lacking direct support, and the count of primary sources falls from 7 to 6. (2) ATOM was cited under the identifier 2605.25741, an unrelated paper; ATOM is [arXiv:2605.26178](https://arxiv.org/abs/2605.26178). The thesis is unchanged. This version has not had a full claim-by-claim audit. The full list of corrections is at the top of the PDF.**

Multi-agent systems (MAS) are increasingly deployed across domains ranging from software engineering to radio access networks, yet a recurring structural tension cuts across all of these settings: the cost of coordination itself. This paper synthesises findings from recent arXiv preprints in cs.MA, cs.DC, and cs.NI to argue that **resource-aware coordination**, the joint management of communication overhead, computational budget, and information censorship, constitutes a distinct and underexamined design axis in multi-agent systems. Our thesis, offered explicitly as a heuristic reading rather than a derivation from a shared formal structure, is that three mechanisms interact to determine whether a MAS operates near its efficiency frontier: (1) *topology reconfiguration*, which controls which agents communicate and when; (2) *budget-matched task routing*, which aligns computational expenditure with query difficulty; and (3) *censored-feedback coordination*, in which agents must act without confirmation that their coordination succeeded. Together, these mechanisms create compound failure modes that are invisible to designs that optimise any single dimension in isolation. We draw on findings from papers spanning dynamic topological reconfiguration [arXiv:2605.29511](https://arxiv.org/abs/2605.29511), budget-controllable collaboration graphs [arXiv:2605.26178](https://arxiv.org/abs/2605.26178), threshold-activated cooperative bandits [arXiv:2605.27076](https://arxiv.org/abs/2605.27076), energy-attributed output-token costs [arXiv:2605.27787](https://arxiv.org/abs/2605.27787), federated-market edge-cloud orchestration [arXiv:2605.27106](https://arxiv.org/abs/2605.27106), and hybrid cloud-device MAS design [arXiv:2605.30102](https://arxiv.org/abs/2605.30102). Version 2 also drew on a training-free communication-pruning method, CONCAT [arXiv:2605.29612](https://arxiv.org/abs/2605.29612); its authors have since withdrawn that preprint, and its results are no longer used as evidence here. A weakly-connected boundary case involving adversarial constitutional co-evolution [arXiv:2605.26448](https://arxiv.org/abs/2605.26448) and budget-conditioned structural orchestration [arXiv:2605.25746](https://arxiv.org/abs/2605.25746) is treated separately in the addendum. The falsification path for the central thesis is explicit: an experiment that independently varies topology density, per-query budget allocation, and feedback censorship rate in a controlled MAS benchmark would either confirm their interaction effects or reveal that each dimension is independently optimisable, which would falsify the compound-failure hypothesis.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-07, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981502](https://doi.org/10.5281/zenodo.22981502) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-07, 10.5281/zenodo.20579981</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-07, 10.5281/zenodo.20579707</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981502](https://doi.org/10.5281/zenodo.22981502) | yes (latest) |
| 1 | 2026-06-07 | [10.5281/zenodo.20579981](https://doi.org/10.5281/zenodo.20579981) | no, on Zenodo |
| 0 | 2026-06-07 | [10.5281/zenodo.20579707](https://doi.org/10.5281/zenodo.20579707) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_coordination-under-resource-pressure-how-budget-constraints_v3.pdf](vendor/20260926_coordination-under-resource-pressure-how-budget-constraints_v3.pdf) | 73,462 bytes | `2b5e0b491899704ebf871f03aa099c9d` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981502 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
