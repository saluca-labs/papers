# Entropy, Topology, and the Execution Boundary: How Silent Failure, Communication Topology, Security Permeability, Governance Gaps, and Distributed Consensus Jointly Define a Candidate Framework for Multi-Agent System Reliability

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20700882.svg)](https://doi.org/10.5281/zenodo.20700882)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-15  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20700882 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20700882](https://doi.org/10.5281/zenodo.20700882). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Large Language Model (LLM)-based multi-agent systems (MAS) are rapidly being deployed in operational environments, cloud networks, robotic control, radio access networks, clinical decision support, and autonomous software engineering, where failures produce consequences beyond mere accuracy loss. Yet the reliability engineering of these systems remains fragmented: security researchers, coordination theorists, and distributed-systems practitioners each diagnose different failure modes without a shared vocabulary. This paper proposes a candidate heuristic framework (explicitly not a derivation) that reads five converging findings as aspects of a single structural problem: **the execution boundary between language generation and physical or irreversible action is systematically under-governed**. The corpus spans cs.MA, cs.DC, and cs.NI preprints from May–June 2026. Five specific findings anchor the synthesis: (1) silent entropy accumulation in LLM agent lifecycles grows monotonically with interaction rounds [corpus:arxiv:2606.08162]; (2) communication topology and memory depth interact non-additively to determine whether consensus or fragmentation emerges [corpus:arxiv:2606.04197]; (3) architectural channel isolation silently prevents cross-agent memory delivery in production orchestration systems [corpus:arxiv:2606.04896]; (4) governance layers inserted at the execution boundary reduce unsafe action rates from 88% to near-zero without modifying the underlying generator [corpus:arxiv:2606.04306]; and (5) deliberative consensus in multi-agent oracle systems degrades accuracy below single-model baselines when confidently wrong agents flip correct ones [corpus:arxiv:2605.30802]. Two supporting findings address topology-conditioned security propagation [corpus:arxiv:2606.12474] and the cost structure of censored-feedback coordination [corpus:arxiv:2605.27076]; the latter is connected to the thesis by structural analogy rather than shared mechanism and is treated accordingly in a weakly-connected addendum. The falsification path is concrete: deploy a controlled MAS in which topology, memory depth, and governance layer presence are independently varied across otherwise identical task environments; measure entropy accumulation rate (α in the S(t) = S₀·e^(αt) formalism), unsafe execution rate, and consensus accuracy jointly. If the three metrics decouple under independent manipulation, the heuristic unification is falsified. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.25653, 2605.27076, 2605.30802, 2606.03543, 2606.04197, 2606.04306, 2606.04896, 2606.06910, 2606.07316, 2606.07948, 2606.08162, 2606.08457, 2606.11169, 2606.12474, 2606.13543, 2606.13639

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-15, [10.5281/zenodo.20701354](https://doi.org/10.5281/zenodo.20701354) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-15, 10.5281/zenodo.20700883</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-15 | [10.5281/zenodo.20701354](https://doi.org/10.5281/zenodo.20701354) | yes (latest) |
| 0 | 2026-06-15 | [10.5281/zenodo.20700883](https://doi.org/10.5281/zenodo.20700883) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260615_captain-atom_execution-boundary-governance-multi-agent-reliability_v2.pdf](vendor/20260615_captain-atom_execution-boundary-governance-multi-agent-reliability_v2.pdf) | 76,899 bytes | `45ba7cb3970bf42efce1e18a9ab41aeb` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20701354 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
