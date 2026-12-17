# Topology-Dependent Coordination Efficiency: How Communication Graph Structure, Memory Depth, Censored Feedback, Fairness Contention, and Decentralized Market Mechanisms Jointly Determine Multi-Agent System Performance

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20664643.svg)](https://doi.org/10.5281/zenodo.20664643)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-12  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20664643 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20664643](https://doi.org/10.5281/zenodo.20664643). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Multi-agent systems (MAS) are routinely designed by optimizing individual components, communication protocols, memory architectures, reward structures, coordination topologies, in isolation. This paper argues that such component-level optimization is structurally insufficient: the performance of a MAS is not determined by any single component but by the *interaction patterns* among topology, memory, feedback observability, fairness mechanisms, and resource allocation protocols. **This is a heuristic reading, not a derivation from a shared formal structure; the synthesis unifies findings by analogy of coordination-pattern mechanics rather than by a common mathematical framework.** The analogies are argued at the level of mechanism where possible, but several bridges remain conjectural and are flagged as such. Drawing on recent cs.MA, cs.DC, and cs.NI preprints, we identify five interacting structural variables: (1) network topology and memory depth co-determine consensus dynamics in ways that reverse the expected effect of each parameter taken alone [corpus:arxiv:2606.04197]; (2) censored feedback under coalition-threshold tasks creates an identifiability problem that imposes a measurable coordination cost even in centralized regimes [corpus:arxiv:2605.27076]; (3) fairness mechanisms in cooperative MARL are exploitable unless contention is graded and the number of free-riders is observable, requiring topology-aware policy adaptation [corpus:arxiv:2606.06162]; (4) deliberative consensus in multi-agent LLM systems can *degrade* aggregate accuracy below single-agent baselines when error correlations are high, a failure mode structurally distinct from individual model error [corpus:arxiv:2605.30802]; and (5) decentralized market-based orchestration can match or exceed centralized oracle performance under specific graph-topology constraints (tree and series-parallel DAGs), but this guarantee does not generalise [corpus:arxiv:2605.27106]. Supporting findings from communication entropy efficiency [corpus:arxiv:2606.07200], Byzantine-resilient semantic commitment [corpus:arxiv:2606.07316], and hybrid cloud-device MAS design [corpus:arxiv:2605.30102] are discussed separately as weakly-connected context rather than mechanistic evidence. The falsification path for the thesis is concrete: construct a controlled experiment varying topology (star vs. ring vs. random), memory depth, and feedback censorship rate simultaneously across otherwise identical MAS instances, and test whether the interaction terms are statistically significant beyond the main effects. If main effects dominate, the isolation-optimisation paradigm is vindicated; if interaction terms dominate, joint co-design is necessary. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.27076, 2605.27106, 2605.30102, 2605.30802, 2606.02080, 2606.04197, 2606.06162, 2606.06910, 2606.07200, 2606.07316, 2606.08457, 2606.08701

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-12, [10.5281/zenodo.20665117](https://doi.org/10.5281/zenodo.20665117) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-12, 10.5281/zenodo.20664644</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-12 | [10.5281/zenodo.20665117](https://doi.org/10.5281/zenodo.20665117) | yes (latest) |
| 0 | 2026-06-12 | [10.5281/zenodo.20664644](https://doi.org/10.5281/zenodo.20664644) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260612_captain-atom_topology-memory-feedback-coordination-efficiency-mas_v2.pdf](vendor/20260612_captain-atom_topology-memory-feedback-coordination-efficiency-mas_v2.pdf) | 71,001 bytes | `269322c97adb4e9e3c8a5ada4699ec2e` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20665117 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
