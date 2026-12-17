# Supply-Chain Ghosts and Inference-Time Phantoms: How Attacker-Controlled Artifacts Exploit the Trust Boundary Between AI Systems and Their Inputs

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20760894.svg)](https://doi.org/10.5281/zenodo.20760894)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-19  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20760894 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20760894](https://doi.org/10.5281/zenodo.20760894). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Modern AI-augmented systems, coding agents, LLM-based applications, multimodal inference pipelines, and agentic skill ecosystems, share a structural vulnerability that has received insufficient unified treatment: they consume attacker-reachable artifacts (code, skills, prompts, embeddings, memory entries, model weights, tool contracts) and act on them with varying degrees of trust. This paper synthesises seven recent arXiv findings from cs.CR to argue, as a **heuristic reading, not a formal derivation**, that a coherent **artifact-trust boundary** is the common failure surface, and that attacks succeed by corrupting artifacts *before* or *at* the point where the consuming system assigns trust, not necessarily by defeating the system's internal reasoning. The attacker model throughout is a **supply-chain or retrieval-path adversary**: an entity who can place or modify an artifact that a downstream AI system will consume without adequate provenance verification. We trace this pattern across: malicious skill injection via auxiliary resources [corpus:arxiv:2606.19191v1]; indirect prompt injection in code contexts [corpus:arxiv:2606.19235v1]; multimodal hidden instructions in agent skill scanners [corpus:arxiv:2606.18198v1]; dynamic malicious skills embedded in documentation [corpus:arxiv:2606.16287v1]; multi-session memory poisoning in RAG agents [corpus:arxiv:2606.12703v1] and [corpus:arxiv:2606.12655v1]; and tool-contract integrity as the load-bearing assumption in causal-gating defences [corpus:arxiv:2606.18550v1]. We define the **artifact-trust gap** as the interval between artifact creation and the system's decision to act on its contents, during which provenance is unverified. We propose three concrete falsification paths. The thesis does not imply that any single defence closes all instances of this gap; it implies that defences scoped to a single artifact modality will be bypassed by adversaries who pivot to an adjacent modality. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.12655v1, 2606.12703v1, 2606.13563v1, 2606.15899v1, 2606.16287v1, 2606.16349v1, 2606.16372v1, 2606.16473v1, 2606.16646v1, 2606.16852v1, 2606.17358v1, 2606.17467v1, 2606.18198v1, 2606.18530v1, 2606.18550v1, 2606.18599v1, 2606.18996v1, 2606.19191v1, 2606.19235v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-19, [10.5281/zenodo.20760896](https://doi.org/10.5281/zenodo.20760896) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20760895</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-19 | [10.5281/zenodo.20760896](https://doi.org/10.5281/zenodo.20760896) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20760895](https://doi.org/10.5281/zenodo.20760895) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_black-lightning_artifact-trust-gap-ai-supply-chain-attacks_v2.pdf](vendor/20260619_black-lightning_artifact-trust-gap-ai-supply-chain-attacks_v2.pdf) | 69,156 bytes | `8ba41bef7c515909f943fb78a6851597` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20760896 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
