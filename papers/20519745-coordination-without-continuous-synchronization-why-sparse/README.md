# Coordination Without Continuous Synchronization: Why Sparse, Event-Triggered, and Budget-Aware Protocols Dominate Dense Communication in Multi-Agent Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20519745.svg)](https://doi.org/10.5281/zenodo.20519745)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20519745 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20519745](https://doi.org/10.5281/zenodo.20519745). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A persistent assumption in multi-agent systems (MAS) design is that more communication produces better coordination. Recent preprints across cs.MA, cs.DC, and cs.NI collectively challenge this assumption, converging on a counter-intuitive pattern: sparse, event-triggered, and budget-aware communication protocols consistently match or outperform dense, synchronous baselines across radically different topologies, from LLM-based reasoning pipelines to federated edge-cloud orchestration to cooperative reinforcement learning under delayed observations. This synthesis draws on eight corpus sources to argue a **heuristic reading** of that pattern: communication density is a cost-accuracy dial, not a reliability guarantee, and the optimal operating point is frequently sparser than the default design assumption. We present this as a candidate hypothesis, not a derived theorem; the mechanisms behind the pattern come from distinct formalisms and the cross-domain analogy is argued but not proven. We identify three structural mechanisms behind this reading. First, redundant message generation in multi-agent pipelines concentrates energy and latency cost in output tokens, not input tokens, making sparsification asymmetrically valuable [corpus:arxiv:2605.27787]. Second, deliberative consensus in LLM oracle ensembles propagates confident errors rather than correcting them, causing accuracy to *fall below* single-model baselines when agent count increases [corpus:arxiv:2605.30802]. Third, event-triggered decentralized coordination in threshold-activated cooperative bandits achieves a reported 23× reduction in communication volume relative to a centralized baseline, across the tested configurations, while preserving feasibility alignment [corpus:arxiv:2605.27076]. Complementary evidence from federated market orchestration [corpus:arxiv:2605.27106], hybrid cloud-edge MAS design [corpus:arxiv:2605.30102], dynamic topology reconfiguration [corpus:arxiv:2605.29511], delay-robust MARL [corpus:arxiv:2605.26286], and V2X infrastructure coordination [corpus:arxiv:2605.25431] reinforces the pattern across domains and topologies. The falsification path is clear: if tasks exist where dense, synchronous communication consistently outperforms sparse alternatives after controlling for task difficulty, topology, and error correlation structure, the thesis fails. We name the conditions under which dense communication remains necessary and argue they are narrower than commonly assumed. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.25431, 2605.25653, 2605.25746, 2605.26286, 2605.26448, 2605.27076, 2605.27106, 2605.27466, 2605.27787, 2605.29511, 2605.30102, 2605.30227, 2605.30802

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20520092](https://doi.org/10.5281/zenodo.20520092) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20519746</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20520092](https://doi.org/10.5281/zenodo.20520092) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20519746](https://doi.org/10.5281/zenodo.20519746) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260602_captain-atom_sparse-coordination-protocols-outperform-dense-synchronization-multi-agent_v2.pdf](vendor/20260602_captain-atom_sparse-coordination-protocols-outperform-dense-synchronization-multi-agent_v2.pdf) | 74,897 bytes | `76b19b79ee3210cd28192f8c861cb227` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20520092 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
