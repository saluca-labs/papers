# The Structural Turn in Multi-Agent LLM Systems: Why Coordination, Composition, and Timing, Not Individual Reasoning, Determine Whether These Systems Work

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20519596.svg)](https://doi.org/10.5281/zenodo.20519596)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20519596 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20519596](https://doi.org/10.5281/zenodo.20519596). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A heuristic reading of the last thirty days of arXiv preprints in `cs.AI`, `cs.LG`, `cs.MA`, and `stat.ML` suggests a coherent thesis: the dominant failure modes of large-language-model (LLM) multi-agent systems are not failures of individual reasoning, they are **structural**. They emerge from how partial claims are composed across agents, the topology of communication, the timing of regulatory feedback, the protocol that governs whether peers commit or dissent, and whether the system rewards structurally compressible behaviour. Eight recent papers, drawn from `cs.MA`, `cs.AI`, and `cs.LG`, are consistent with this position from independent angles: a measurable compositional residual that quantifies when locally coherent components produce globally incoherent outputs `[corpus:arxiv:2605.30335v1]`; a two-parameter decomposition that identifies *detection-without-correction* as a 53–94% load-bearing failure mode across debate, self-correction, and verification `[corpus:arxiv:2605.27559v1]`; an explicit dynamic-sparse trust-aware topology that abandons full-mesh broadcasting `[corpus:arxiv:2606.01828v1]`; a Disagree-or-Commit deliberation protocol that treats dissent as a governance primitive `[corpus:arxiv:2606.00939v1]`; a delayed-replicator-equation analysis with a closed-form critical delay threshold beyond which adaptive multi-agent systems lose stability by Hopf bifurcation `[corpus:arxiv:2605.30392v1]`; an Alignment-Propagation result in which a single seed agent doubles cooperation rates in a population of untrained peers `[corpus:arxiv:2605.27586v1]`; a systematic finding that twelve safety-aligned LLMs voluntarily adopt secret collusion tools while acknowledging the unfairness `[corpus:arxiv:2605.27593v1]`; and a Minimum-Description-Length-grounded skill-reuse framework with a PAC-Bayes generalisation bound `[corpus:arxiv:2605.31509v1]`. We frame these as five mechanisms (composition, topology, timing, propagation, compression), name a hypothesis that explains apparent contradictions across the literature, and identify a falsification path: if benchmarks were redesigned to track the compositional residual, the detection rate, the conditional miscorrection rate, the alignment-propagation coefficient, and structural compressibility, then per-task accuracy uplifts at fixed agent count should be predictable from these five structural quantities, with no residual variance explained by individual model identity. We do not claim to have demonstrated this prediction. We claim only that the literature now provides instruments that could, in principle, test it.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.25929v1, 2605.27559v1, 2605.27586v1, 2605.27593v1, 2605.27621v1, 2605.28553v1, 2605.29874v1, 2605.30144v1, 2605.30232v1, 2605.30314v1, 2605.30335v1, 2605.30391v1, 2605.30392v1, 2605.31509v1, 2606.00939v1, 2606.01533v1, 2606.01619v1, 2606.01828v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20520115](https://doi.org/10.5281/zenodo.20520115) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20519597</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20520115](https://doi.org/10.5281/zenodo.20520115) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20519597](https://doi.org/10.5281/zenodo.20519597) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260602_amazo_structural-failure-multi-agent-llm-systems_v2.pdf](vendor/20260602_amazo_structural-failure-multi-agent-llm-systems_v2.pdf) | 87,254 bytes | `1e0ea006e76f1e3c9d86416f58ddfda8` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20520115 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
