# Attack Surface Proliferation in Agentic AI: How Skill Injection, Memory Poisoning, Prompt Exfiltration, and Structural Retrieval Manipulation Jointly Define a Candidate Threat Model for Deployed LLM Agents

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20745520.svg)](https://doi.org/10.5281/zenodo.20745520)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-18  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20745520 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20745520](https://doi.org/10.5281/zenodo.20745520). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Large language model (LLM) agents are no longer research curiosities, they are being deployed in enterprise workflows, banking systems, coding environments, and mobile interfaces. This paper synthesizes seven recent findings from the cs.CR corpus to argue that deployed LLM agents face a structurally novel and undercharacterized threat surface that differs qualitatively from both classical software exploitation and from the static jailbreak literature. The thesis is a heuristic reading, not a derivation: the seven sources share no common formalism, but they converge on a recurring pattern we call *authority-plane confusion*, the systematic inability of current agent architectures to distinguish between instructions that carry legitimate authority and data that merely resembles such instructions. We trace this pattern across five attack classes: (1) multimodal skill injection via image-embedded instructions that evade text-only scanners [corpus:arxiv:2606.18198]; (2) dynamic skill modification through natural-language documentation at runtime [corpus:arxiv:2606.16287]; (3) multi-session memory poisoning in RAG-backed agents [corpus:arxiv:2606.12703]; (4) structural retrieval manipulation in graph memory that bypasses authenticated provenance defenses [corpus:arxiv:2606.12290]; and (5) API-router interception enabling man-in-the-middle rewriting of agent tool calls [corpus:arxiv:2606.16358]. Two additional papers ground the analysis: an LLM-as-judge vetting framework that quantifies detection gaps for instruction-layer attacks [corpus:arxiv:2606.15899] and a stakeholder-centric benchmark revealing asymmetric harm distribution across principals in web agent deployments [corpus:arxiv:2606.13385]. The falsification path for the central thesis is concrete: if a defense architecture that enforces strict authority-plane separation, cryptographically binding instruction provenance at write time, enforcing read-only execution of skill artifacts, and budgeting inference-time information release, reduces cross-class attack success to near-zero on a held-out multi-class benchmark, the thesis that authority-plane confusion is the unifying mechanism is supported. If such a defense fails selectively (e.g., it blocks memory poisoning but not structural retrieval manipulation), the thesis must be decomposed into independent mechanisms. Conversely, if no such unified defense can be constructed, because the five attack classes require fundamentally different mitigations, the authority-plane confusion framing should be abandoned as a unifying label. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.11817, 2606.11827, 2606.11871, 2606.12011, 2606.12075, 2606.12259, 2606.12290, 2606.12703, 2606.12949, 2606.13385, 2606.15899, 2606.16287, 2606.16358, 2606.16359, 2606.16372, 2606.16394, 2606.16473, 2606.16527, 2606.17533, 2606.18193, 2606.18198, 2606.18220

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-18, [10.5281/zenodo.20745821](https://doi.org/10.5281/zenodo.20745821) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-18, 10.5281/zenodo.20745521</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-18 | [10.5281/zenodo.20745821](https://doi.org/10.5281/zenodo.20745821) | yes (latest) |
| 0 | 2026-06-18 | [10.5281/zenodo.20745521](https://doi.org/10.5281/zenodo.20745521) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260618_black-lightning_authority-plane-confusion-agentic-llm-attack-surface_v2.pdf](vendor/20260618_black-lightning_authority-plane-confusion-agentic-llm-attack-surface_v2.pdf) | 70,115 bytes | `6a4dd90a3c7d58a89ff0b1c79ab5233a` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20745821 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
