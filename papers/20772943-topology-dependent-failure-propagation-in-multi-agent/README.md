# Topology-Dependent Failure Propagation in Multi-Agent Networks: How Graph Structure, Admission Policy, and Equilibrium Selection Jointly Determine Collective Reliability

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20772943.svg)](https://doi.org/10.5281/zenodo.20772943)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20772943 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20772943](https://doi.org/10.5281/zenodo.20772943). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Multi-agent AI systems are increasingly deployed in topologies ranging from sparse peer graphs to centralized hub-and-spoke orchestration networks. A structural pattern worth investigating emerges across recent work: the reliability of a multi-agent network is not reducible to the reliability of its individual agents, but is instead jointly determined by (1) the graph topology over which agents communicate, (2) the admission and emission policies that govern what information flows across edges, (3) the equilibrium selection mechanism that resolves conflicts when multiple valid coordination outcomes exist, and (4) the failure-propagation dynamics that amplify local errors into system-wide collapse. This synthesis draws on preprints spanning cs.MA, cs.DC, and cs.NI to argue, as a heuristic reading rather than a formal derivation, that these four factors interact in ways that existing single-agent reliability frameworks do not capture. Specific findings grounding the thesis include: a density-evolution model showing that three distinct failure modes (agent abstention, verifier erasure, message loss) propagate differently across sparse factor graphs and require new threshold results beyond standard LDPC theory [corpus:arxiv:2606.18121]; a formal mesh-inference model proving that convergence is guaranteed by M-matrix coupling structure but that identification completeness depends on a carrier-connectivity condition sensitive to topology [corpus:arxiv:2606.19537]; a Braess-paradox result in network function virtualization showing that adding defensive capacity can worsen equilibrium outcomes by concentrating traffic on shared resources [corpus:arxiv:2606.17987]; evidence from multi-agent prediction-market oracles that deliberative consensus degrades accuracy below single-model baselines due to error propagation during debate, with inter-model error correlations of 0.529–0.689 bounding ensemble gains [corpus:arxiv:2605.30802]; and a social-learning analysis establishing an irreducible gap between decentralized and centralized error probabilities that is a function of both network connectivity and prior information [corpus:arxiv:2606.09176]. The falsification path for the central claim is concrete: if a multi-agent system with randomized topology but fixed individual-agent reliability shows no statistically significant variation in system-level failure rates across topologies, the topology-dependence hypothesis is refuted. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30539, 2605.30802, 2606.01170, 2606.08457, 2606.09176, 2606.11284, 2606.13076, 2606.17987, 2606.18121, 2606.18668, 2606.19537, 2606.19931

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773269](https://doi.org/10.5281/zenodo.20773269) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-20, 10.5281/zenodo.20772944</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773269](https://doi.org/10.5281/zenodo.20773269) | yes (latest) |
| 0 | 2026-06-20 | [10.5281/zenodo.20772944](https://doi.org/10.5281/zenodo.20772944) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260620_captain-atom_topology-dependent-failure-propagation-multi-agent-networks_v2.pdf](vendor/20260620_captain-atom_topology-dependent-failure-propagation-multi-agent-networks_v2.pdf) | 72,176 bytes | `3869753a91672a5e735b0a8c301ef4a3` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773269 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
