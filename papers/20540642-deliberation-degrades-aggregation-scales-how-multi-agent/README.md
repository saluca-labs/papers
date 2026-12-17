# Deliberation Degrades, Aggregation Scales: How Multi-Agent Consensus Mechanisms Produce Divergent Reliability Profiles Across Coordination Topologies

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20540642.svg)](https://doi.org/10.5281/zenodo.20540642)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20540642 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20540642](https://doi.org/10.5281/zenodo.20540642). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**This version removes evidence from a withdrawn preprint, found by an automated check and confirmed by hand. Version 2 used the CONCAT framework (arXiv:2605.29612) as evidence that pruning the agent communication graph recovers coordination quality. Its authors have withdrawn that preprint, stating: "We identified a potential issue in the repeated-run evaluation of our method that may have caused unintended prompt overlap across runs and affected the reported results. We therefore withdraw the manuscript for further investigation and re-evaluation". Every claim that rested on CONCAT is removed, the count of synthesised findings drops from 7 to 6, and the topology-adaptation argument now rests on two papers only (DynaGraph and AgensFlow), which makes it weaker than version 2 presented it. Typographic dashes are also removed. This version has not had a full claim-by-claim audit. The correction note is at the top of the PDF.**

A recurring structural pattern across recent multi-agent systems (MAS) research is that the *mechanism* by which agents reach collective decisions, aggregation versus deliberation, produces systematically different reliability and scalability profiles, and that neither mechanism dominates unconditionally. This paper synthesises 6 findings from recent arXiv preprints spanning cs.MA, cs.DC, and cs.NI to argue that this divergence is not incidental but is rooted in three interacting properties: (1) error correlation among agents, (2) the topology through which agents exchange information, and (3) the degree to which feedback signals are censored or delayed. We treat this as a **heuristic reading** across mechanistically distinct systems, not a derivation from a shared formal structure; the pattern is proposed, not proven.

The core finding from prediction market oracle evaluation ([arXiv:2605.30802](https://arxiv.org/abs/2605.30802)) is the sharpest anchor: independent aggregation with confidence-weighted voting outperforms deliberative consensus, which *degrades below single-model baselines*, because deliberation propagates confident errors across agents whose outputs are already correlated (r = 0.529-0.689). This failure mode recurs in credit assignment for multi-agent prompt optimisation ([arXiv:2605.30227](https://arxiv.org/abs/2605.30227)) and in the censored-feedback coordination problem ([arXiv:2605.27076](https://arxiv.org/abs/2605.27076)). Complementary evidence from federated edge-cloud orchestration ([arXiv:2605.27106](https://arxiv.org/abs/2605.27106)) and dynamic topology reconfiguration ([arXiv:2605.29511](https://arxiv.org/abs/2605.29511)) suggests, by structural analogy, not direct equivalence, that topology-adaptive routing can recover coordination quality that static deliberation loses. The incremental voter model ([arXiv:2605.28984](https://arxiv.org/abs/2605.28984)) provides a mean-field analytic baseline for understanding how step-wise opinion updating in a fully-mixed topology converges or fails to converge under persuader bias; its connection to LLM deliberation is analogical and is treated as a weakly-connected addendum.

The falsification path for the central claim is concrete: construct a benchmark where agent error correlation is experimentally varied from near-zero to near-one while holding task difficulty constant; if deliberative consensus degrades monotonically with correlation while aggregation does not, the mechanism is confirmed. If both degrade similarly, the topology assumption is the confound.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-04, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981440](https://doi.org/10.5281/zenodo.22981440) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-04, 10.5281/zenodo.20541081</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-04, 10.5281/zenodo.20540643</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981440](https://doi.org/10.5281/zenodo.22981440) | yes (latest) |
| 1 | 2026-06-04 | [10.5281/zenodo.20541081](https://doi.org/10.5281/zenodo.20541081) | no, on Zenodo |
| 0 | 2026-06-04 | [10.5281/zenodo.20540643](https://doi.org/10.5281/zenodo.20540643) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_deliberation-degrades-aggregation-scales-how-multi-agent-consensus_v3.pdf](vendor/20260926_deliberation-degrades-aggregation-scales-how-multi-agent-consensus_v3.pdf) | 70,001 bytes | `8f8616f5906d2454802de51f6c49cfdc` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981440 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
