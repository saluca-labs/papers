# Agentic AI Systems as a Persistent Attack Surface: How Memory Poisoning, Skill Injection, Trace Leakage, Delegation Opacity, Instruction Hierarchy Collapse, and Prompt Injection Jointly Define a Candidate Framework for Runtime Integrity Failure

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20731134.svg)](https://doi.org/10.5281/zenodo.20731134)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-17  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20731134 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20731134](https://doi.org/10.5281/zenodo.20731134). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Agentic AI systems, LLM-powered agents that plan, invoke tools, maintain persistent memory, and delegate to sub-agents, are being deployed in production at a pace that has outrun the security primitives available to protect them. This paper synthesizes seven recent findings from the cs.CR corpus to argue that agentic AI systems exhibit a structurally coherent runtime integrity attack surface that is qualitatively distinct from the attack surfaces of either traditional software or single-turn LLMs. The thesis is a heuristic reading, not a derivation: the seven findings share a common threat geometry, an adversary who can write to any writable interface (memory, skill documentation, trace output, prompt context, grammar constraints) can influence agent behavior without touching model weights or privileged code, but they do not share a single formal structure. The corpus sources span several sub-areas: multi-session memory poisoning and certified defenses [corpus:arxiv:2606.12703], graph-memory selection integrity and provenance-blind retrieval [corpus:arxiv:2606.12290], dynamic malicious skill injection via natural-language documentation [corpus:arxiv:2606.16287], procedural skill leakage through execution traces [corpus:arxiv:2606.10813], delegation-scoped attribution failure in audit infrastructure [corpus:arxiv:2606.09692], instruction hierarchy collapse and gravity-weighted preference optimization [corpus:arxiv:2606.10860], and a lifecycle-based synthesis of 247 papers on LLM agent security [corpus:arxiv:2606.10749]. The unifying observation is that every attack channel exploits the same structural feature: agentic systems grant behavioral authority to content that is written at runtime by principals of lower trust than the agent's operator. The falsification path for the central thesis is concrete: if a system enforces strict write-isolation between trust tiers at every runtime interface (memory, skill, trace, context, grammar), and if the attack surface shrinks proportionally, the thesis is supported; if high-severity attacks persist despite write-isolation, the thesis is not. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.09692, 2606.10749, 2606.10813, 2606.10860, 2606.12290, 2606.12703, 2606.12918, 2606.16287

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-17, [10.5281/zenodo.20731628](https://doi.org/10.5281/zenodo.20731628) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-17, 10.5281/zenodo.20731135</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-17 | [10.5281/zenodo.20731628](https://doi.org/10.5281/zenodo.20731628) | yes (latest) |
| 0 | 2026-06-17 | [10.5281/zenodo.20731135](https://doi.org/10.5281/zenodo.20731135) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260617_black-lightning_agentic-ai-runtime-integrity-attack-surface-framework_v2.pdf](vendor/20260617_black-lightning_agentic-ai-runtime-integrity-attack-surface-framework_v2.pdf) | 64,284 bytes | `4d4575d799cada0e9d57cfda3e99fd3d` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20731628 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
