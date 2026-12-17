# Silent Entropy and Structural Fragility: How Communication Isolation, Coordination Debt, Adversarial Symmetry, Consensus Illusions, and Topology-Memory Coupling Jointly Define a Candidate Failure Taxonomy for Deployed Multi-Agent LLM Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20678228.svg)](https://doi.org/10.5281/zenodo.20678228)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-13  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20678228 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20678228](https://doi.org/10.5281/zenodo.20678228). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

As large language model (LLM)-based multi-agent systems (MAS) move from research benchmarks into operational deployment, a set of recurring structural failure modes appears to be emerging that cannot be readily attributed to any single component defect. This paper synthesizes findings from recent cs.MA and cs.DC preprints into a candidate taxonomy of MAS failure patterns, organized around a central thesis: **MAS failures may be predominantly structural rather than component-level, arising from mismatches between coordination topology, memory architecture, communication channel assumptions, adversarial scaling dynamics, and consensus semantics.** We state plainly that this is a *heuristic reading* across the cited sources, a pattern read off a set of independently-motivated abstracts, not a derivation from a shared formal framework. The five failure classes do not share a common mathematical object; they share a family resemblance that we make explicit and then test. The synthesis draws principally on: (1) empirical evidence that entropy accumulates monotonically in LLM agent systems across interaction rounds when a sufficient subset of intrinsic properties co-exist [corpus:arxiv:2606.08162]; (2) a demonstration that scheduled cross-agent memory injection silently fails due to hardcoded architectural isolation in one production framework [corpus:arxiv:2606.04896]; (3) findings that model scale creates a compliance-correction asymmetry in adversarial linear pipelines, where larger models become more obedient to malicious instructions [corpus:arxiv:2606.12709]; (4) evidence that answer-level consensus in multi-agent debate masks reasoning-level divergence [corpus:arxiv:2606.08457]; (5) the counter-intuitive result that memory depth and network topology interact to flip the sign of coordination speed in a stylized model [corpus:arxiv:2606.04197]; and (6) a result that deliberative consensus degrades oracle accuracy below single-model baselines through error propagation on a specific question set [corpus:arxiv:2605.30802]. Two further papers ([corpus:arxiv:2606.13594], [corpus:arxiv:2606.13068]) are retained only in a weakly-connected addendum. Together, these findings *suggest*, they do not establish, that MAS deployment safety may require co-design of topology, memory depth, channel verification, and consensus semantics, none of which appears sufficient in isolation. Falsification path: a controlled experiment holding task fixed while independently varying topology class, memory depth, and channel architecture should produce predictable failure-mode signatures if the taxonomy is structurally grounded; if signatures vary only with model-level noise, the structural framing fails. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30802, 2606.04197, 2606.04896, 2606.08162, 2606.08457, 2606.12709, 2606.13068, 2606.13594

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-13, [10.5281/zenodo.20678586](https://doi.org/10.5281/zenodo.20678586) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-13, 10.5281/zenodo.20678229</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-13 | [10.5281/zenodo.20678586](https://doi.org/10.5281/zenodo.20678586) | yes (latest) |
| 0 | 2026-06-13 | [10.5281/zenodo.20678229](https://doi.org/10.5281/zenodo.20678229) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260613_captain-atom_structural-failure-taxonomy-deployed-llm-multi-agent-systems_v2.pdf](vendor/20260613_captain-atom_structural-failure-taxonomy-deployed-llm-multi-agent-systems_v2.pdf) | 66,797 bytes | `6e2c726054f993c6a409d8a8dec5e9f1` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20678586 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
