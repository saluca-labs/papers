# Coordination Topology as a Design Variable: How Memory Depth, Communication Sparsity, Censored Feedback, and Governance Boundaries Jointly Determine Multi-Agent System Behavior

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20608577.svg)](https://doi.org/10.5281/zenodo.20608577)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-09  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20608577 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20608577](https://doi.org/10.5281/zenodo.20608577). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Multi-agent systems (MAS) are typically designed by fixing a task objective and then selecting agents, communication protocols, and memory configurations as secondary implementation details. This paper argues for a candidate reframing: **coordination topology**, the joint specification of communication graph structure, memory depth, governance boundaries, and feedback censorship, should be treated as a primary design variable whose configuration determines not merely efficiency but qualitative system behavior, including whether consensus is reached, whether free-riding is suppressed, whether failures propagate silently, and whether governance constraints hold at the execution boundary. This is a heuristic reading, not a formal derivation; the corpus sources share structural analogies rather than a unified formalism, and the connections between domains are argued by mechanism where possible and flagged as analogies where they are not. We synthesize findings from six recent arXiv preprints spanning cs.MA and cs.DC. The evidence base includes: a controlled simulation study showing that memory depth and network topology interact to flip the sign of coordination speed [corpus:arxiv:2606.04197]; a formal result demonstrating that decentralized free-rider suppression is topology-dependent under graded contention [corpus:arxiv:2606.06162]; an empirical characterisation of silent cross-agent memory injection failures caused by architectural isolation guards [corpus:arxiv:2606.04896]; a governance layer study showing that separating proposal generation from execution reduces unsafe actions from 88% to near-zero [corpus:arxiv:2606.04306]; a threshold-bandit analysis showing that censored feedback creates a structural learning cost decomposable into search and monitoring terms [corpus:arxiv:2605.27076]; and a federated-market orchestration result showing that decentralised price-based allocation matches centralised welfare under specific graph-topology conditions [corpus:arxiv:2605.27106]. The last source connects to the synthesis through analogy between service-dependency DAG topology and agent communication graph topology; it is treated as corroborating rather than primary evidence and is discussed in a dedicated weakly-connected addendum. Together these findings suggest that topology, memory, censorship, and governance are not independent tuning knobs but coupled coordinates of a single configuration space. The falsification path for the central claim is stated concretely: construct a factorial experiment varying topology, memory depth, and governance boundary placement across a fixed task, and test whether the interaction effects on coordination outcome are statistically significant and sign-reversing. All six corpus sources are arXiv preprints; none are peer-reviewed, and all claims should be treated as hypotheses pending replication. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.27076, 2605.27106, 2605.30802, 2606.04197, 2606.04306, 2606.04896, 2606.06162, 2606.06189, 2606.07487

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-09, [10.5281/zenodo.20609594](https://doi.org/10.5281/zenodo.20609594) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-09, 10.5281/zenodo.20608578</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-09 | [10.5281/zenodo.20609594](https://doi.org/10.5281/zenodo.20609594) | yes (latest) |
| 0 | 2026-06-09 | [10.5281/zenodo.20608578](https://doi.org/10.5281/zenodo.20608578) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260609_captain-atom_coordination-topology-memory-governance-multi-agent-design_v2.pdf](vendor/20260609_captain-atom_coordination-topology-memory-governance-multi-agent-design_v2.pdf) | 71,534 bytes | `146bc1ee11d24fc8d842cf85b05dafdc` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20609594 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
