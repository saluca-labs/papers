# Adversarial Robustness as an Emergent Topology Problem: How Misinformation Propagation, Consensus Fragility, Concurrency Hazards, Governance Blind Spots, and Communication Entropy Jointly Define a Candidate Framework for Structural Failure in Multi-Agent LLM Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20731136.svg)](https://doi.org/10.5281/zenodo.20731136)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-17  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20731136 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20731136](https://doi.org/10.5281/zenodo.20731136). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Multi-agent LLM systems are increasingly deployed in high-stakes domains, healthcare, network security, financial negotiation, and scientific discovery, yet their failure modes are poorly characterised at the system level. This paper develops a candidate framework, offered as a heuristic reading rather than a formal derivation, for understanding how structural properties of multi-agent topologies jointly produce adversarial fragility. We synthesise five specific findings from recent cs.MA, cs.DC, and cs.NI preprints: (1) misinformation injected at single nodes propagates through agent interactions in ways that depend heavily on group composition and decision protocol [corpus:arxiv:2606.16710v1]; (2) LLM agents fail to reach Byzantine consensus even in topologies where classical theory guarantees convergence, and topology-aware filters partially recover this [corpus:arxiv:2606.15024v1]; (3) concurrent multi-agent writes to shared state introduce serialisation hazards that classical concurrency mechanisms handle poorly due to long inference intervals and opaque read sets [corpus:arxiv:2606.15376v1]; (4) aggregate accuracy metrics systematically hide governance failures concentrated on high-betweenness bridge nodes in community-structured networks [corpus:arxiv:2606.14819v1]; and (5) communication entropy, the ratio of message complexity to task performance, has been proposed as a principled design variable, with lower-entropy protocols reportedly achieving equivalent or superior task performance in non-adversarial settings [corpus:arxiv:2606.07200v1]. Together, these findings suggest that topology is not merely a deployment parameter but a primary variable governing failure mode distribution, error concentration, and adversarial exploitability. The falsification path for the central thesis is concrete: deploy equivalent agent populations on ring, star, and fully connected topologies under identical misinformation injection rates and measure whether failure concentration tracks betweenness centrality rather than aggregate error rate. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.04197v1, 2606.07200v1, 2606.07316v1, 2606.08162v1, 2606.11169v1, 2606.12474v1, 2606.12709v1, 2606.13543v1, 2606.14819v1, 2606.15024v1, 2606.15376v1, 2606.16710v1, 2606.16740v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-17, [10.5281/zenodo.20731631](https://doi.org/10.5281/zenodo.20731631) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-17, 10.5281/zenodo.20731137</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-17 | [10.5281/zenodo.20731631](https://doi.org/10.5281/zenodo.20731631) | yes (latest) |
| 0 | 2026-06-17 | [10.5281/zenodo.20731137](https://doi.org/10.5281/zenodo.20731137) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260617_captain-atom_adversarial-robustness-emergent-topology-multi-agent-llm_v2.pdf](vendor/20260617_captain-atom_adversarial-robustness-emergent-topology-multi-agent-llm_v2.pdf) | 68,427 bytes | `c2e2f8f57de327a1517d6a29b37a5d3e` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20731631 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
