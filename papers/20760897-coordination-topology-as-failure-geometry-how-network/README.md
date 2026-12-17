# Coordination Topology as Failure Geometry: How Network Structure, Protocol Design, and Consensus Dynamics Jointly Shape Multi-Agent System Reliability

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20760897.svg)](https://doi.org/10.5281/zenodo.20760897)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-19  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20760897 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20760897](https://doi.org/10.5281/zenodo.20760897). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Multi-agent AI systems are increasingly deployed in production settings where reliability is assumed but rarely formally characterized. This paper advances a **candidate structural reading, explicitly a heuristic synthesis, not a derivation**, of a pattern that recurs across five to seven recent preprints from cs.MA, cs.DC, and cs.NI: **coordination topology is not a neutral implementation detail but a primary determinant of failure geometry**. The topology assumption made at design time, centralized hub, sparse factor graph, federated stack, decentralized shared-context, or social-network overlay, predicts which failure modes will dominate, how error propagates, and whether recovery is even structurally possible. Concretely, we draw on: density-evolution analysis of agent networks modeled as sparse factor graphs [corpus:arxiv:2606.18121], Byzantine-resilient CRDT reconstruction that decouples update propagation from state derivation [corpus:arxiv:2606.18966], a taxonomy of LLM agent communication protocols that reveals decentralized discovery remains rare [corpus:arxiv:2606.19135], the security-induced Braess paradox in service-function-chain orchestration [corpus:arxiv:2606.17987], the channel-fracture failure mode in hierarchical memory injection [corpus:arxiv:2606.04896v2], social learning performance gaps between decentralized and centralized inference [corpus:arxiv:2606.09176], and the deliberative-consensus degradation observed in multi-agent oracle resolution [corpus:arxiv:2605.30802]. The unifying claim is that each of these findings instantiates the same structural pattern: a topology choice creates a reachability or propagation structure that determines whether errors are absorbed, amplified, or silently suppressed. This is a heuristic reading across sources that do not share a common formalism; the shared vocabulary does not guarantee shared formal structure. The falsification path for this claim is concrete: construct a controlled multi-agent testbed in which topology is the single varied parameter across otherwise identical agent populations and measure whether failure-mode distribution shifts in the direction predicted by density-evolution thresholds. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30802, 2606.02080, 2606.04896v2, 2606.06971, 2606.07487, 2606.08457, 2606.09176, 2606.13068, 2606.15931, 2606.17987, 2606.18121, 2606.18837, 2606.18966, 2606.19135, 2606.19319

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-19, [10.5281/zenodo.20760899](https://doi.org/10.5281/zenodo.20760899) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20760898</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-19 | [10.5281/zenodo.20760899](https://doi.org/10.5281/zenodo.20760899) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20760898](https://doi.org/10.5281/zenodo.20760898) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_captain-atom_coordination-topology-failure-geometry-multi-agent-systems_v2.pdf](vendor/20260619_captain-atom_coordination-topology-failure-geometry-multi-agent-systems_v2.pdf) | 68,592 bytes | `ee8d4f02c6cde07ff7cb334133d52be4` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20760899 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
