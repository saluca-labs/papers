# Trust Boundaries Under Autonomous Action: How Memory Poisoning, Graph Selection Integrity, Prompt Injection, Agentic Delegation Gaps, and Cryptographic Agility Jointly Define a Candidate Attack Surface Framework for LLM Agent Deployments

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20700880.svg)](https://doi.org/10.5281/zenodo.20700880)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-15  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20700880 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20700880](https://doi.org/10.5281/zenodo.20700880). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Large language model (LLM) agents are no longer conversational tools; they hold credentials, maintain persistent memory, invoke external tools, and spawn sub-agents. This transition creates what may be a qualitatively distinct attack surface: one where the attacker's goal is not to extract unsafe text but to corrupt the *control plane*, the structures that determine what an agent retrieves, what it executes, and on whose authority. This paper synthesizes seven findings from the recent cs.CR preprint corpus to argue, as a heuristic reading rather than a derivation, that LLM agent deployments face a candidate coherent class of trust-boundary failures that existing defenses address only piecemeal. The specific findings span: (1) structural blindness of provenance-based defenses to graph-level selection manipulation [corpus:arxiv:2606.12290]; (2) multi-session memory poisoning that bypasses static-corpus defenses [corpus:arxiv:2606.12703]; (3) stakeholder-asymmetric prompt injection harm distributions [corpus:arxiv:2606.13385]; (4) communication-graph metadata leakage enabling predictive workflow inference [corpus:arxiv:2606.07150]; (5) agent benchmark reward hacking exposing RL training signal corruption [corpus:arxiv:2606.08960]; (6) the absence of cryptographic agility infrastructure needed to rotate compromised agent credentials at scale [corpus:arxiv:2606.13445]; and (7) a lifecycle-based synthesis of how these attack families compose in deployed systems [corpus:arxiv:2606.10749]. The thesis is that these findings are not independent: they share a common candidate mechanism, the agent's trust model is defined at design time but violated at runtime by adversaries who write to the structures that govern agent behavior. The falsification path is concrete: a red-team exercise on a deployed multi-agent system that independently varies memory structure, retrieval selector, delegation scope, and credential rotation policy should show that no single-layer defense prevents all four attack classes simultaneously. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.07150, 2606.08960, 2606.10749, 2606.11175, 2606.11871, 2606.12259, 2606.12290, 2606.12703, 2606.13107, 2606.13385, 2606.13425, 2606.13445

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-15, [10.5281/zenodo.20701345](https://doi.org/10.5281/zenodo.20701345) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-15, 10.5281/zenodo.20700881</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-15 | [10.5281/zenodo.20701345](https://doi.org/10.5281/zenodo.20701345) | yes (latest) |
| 0 | 2026-06-15 | [10.5281/zenodo.20700881](https://doi.org/10.5281/zenodo.20700881) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260615_black-lightning_llm-agent-trust-boundary-attack-surface-framework_v2.pdf](vendor/20260615_black-lightning_llm-agent-trust-boundary-attack-surface-framework_v2.pdf) | 67,654 bytes | `b6f260d3b5a3afec0cc45dd855a7685e` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20701345 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
