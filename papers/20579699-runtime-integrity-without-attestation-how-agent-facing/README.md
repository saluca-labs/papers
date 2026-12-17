# Runtime Integrity Without Attestation: How Agent-Facing Tool Surfaces, Speculative Dispatch, and Memory Poisoning Converge on a Shared Execution-Layer Threat Model

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20579699.svg)](https://doi.org/10.5281/zenodo.20579699)

> [!NOTE]
> This work has 3 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20579699 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20579699](https://doi.org/10.5281/zenodo.20579699). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 3 (2026-09-26).** Version 3 corrects errors found by an independent audit of version 2 and by a second review of the corrected draft. (1) The ClawTrojan/DASGuard work (95.5% attack success rate) was cited as [arXiv:2605.30998](https://arxiv.org/abs/2605.30998), which is an unrelated paper on x402 payments. The correct source is [arXiv:2605.31042](https://arxiv.org/abs/2605.31042) (Tan et al.). All citations, including this record's list of cited preprints, have been corrected; the figures were accurate to the correct paper. (2) An unfounded remark that "GPT-5.4" was an unverifiable internal label has been removed. (3) The Recuse Signal result is updated to the current v4 of [arXiv:2606.06460](https://arxiv.org/abs/2606.06460). Recusal at the access door is model-dependent, ranging from 100% down to 55-75%, and a mid-task in-band halt is weaker. The v1 figure of 100% recusal is superseded. (4) Overstated readings of the ClawTrojan and MemPoison abstracts have been corrected. The claim that agents hold "OAuth tokens" is replaced with what [arXiv:2606.06460](https://arxiv.org/abs/2606.06460) supports (real credentials used over SSH). The SCHEME monitoring figure is given as 100% (Gemini) and 81% (Codex) rather than "near-100%". (5) Two cross-paper generalizations are narrowed. The first is that all six attack surfaces exploit temporal decoupling of authorization and execution, which no source states in those terms and which is now presented as this synthesis's reading. The second is that all succeed against correctly aligned agents, and SCHEME is flagged as a poor fit for the attacker model. The thesis is unchanged. The file has a neutral name, and the full list of corrections is at the top of the PDF.

Version 2 was revised in response to an external structural review and an automated critique pass; its change log is kept as the "Response to Review" appendix in the PDF.

Autonomous LLM agents have moved from sandboxed demos into production infrastructure: they hold live credentials, invoke real APIs, write to persistent memory, and execute multi-step workflows without a human in the loop. This paper argues that a structurally coherent threat class has emerged at the **execution layer** (the runtime surface between an agent's reasoning process and the external environment it acts upon) that is distinct from the prompt-injection and jailbreak threats that dominate the safety literature. We synthesize seven findings from recent cs.CR preprints (six attack surfaces and one cooperative contrast case; a supporting monitoring paper is discussed in an addendum) to support a single thesis: **execution-layer attacks succeed not by defeating safety alignment but by exploiting the gap between what an agent is authorized to do and what the runtime environment can verify it is actually doing**. The attacker model throughout is a capability-constrained adversary who controls some portion of the environment the agent reads from or writes to (a third-party script, a tool-registration endpoint, a RAG routing profile, a skill file, a memory pipeline) but does not need to compromise the model weights, the system prompt, or the user. Sources span cooperative governance signals [arXiv:2606.06460](https://arxiv.org/abs/2606.06460), tool-surface poisoning [arXiv:2606.06387](https://arxiv.org/abs/2606.06387), speculative-dispatch privacy [arXiv:2606.02483](https://arxiv.org/abs/2606.02483), multi-step trojan persistence [arXiv:2605.31042](https://arxiv.org/abs/2605.31042), memory poisoning via dialogue [arXiv:2605.29960](https://arxiv.org/abs/2605.29960), coordinated multi-agent sabotage [arXiv:2605.29178](https://arxiv.org/abs/2605.29178), and federated RAG routing hijacking [arXiv:2605.28112](https://arxiv.org/abs/2605.28112). The falsification path for the central thesis is concrete: if any of these attacks can be neutralized by a purely model-level intervention, safety fine-tuning, RLHF, or constitutional AI, without runtime changes, the execution-layer framing is wrong. The abstracts reviewed do not support that conclusion; we argue the evidence points the other direction. **This is a heuristic reading across independently motivated papers, not a derivation from a shared formal structure; the convergence identified is interpretive, not mathematical.**

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-07, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**Cited arXiv preprints:** [arXiv:2605.28112](https://arxiv.org/abs/2605.28112), [arXiv:2605.29178](https://arxiv.org/abs/2605.29178), [arXiv:2605.29960](https://arxiv.org/abs/2605.29960), [arXiv:2605.31042](https://arxiv.org/abs/2605.31042) (corrected in v3; v2 listed 2605.30998 in error), [arXiv:2605.31593](https://arxiv.org/abs/2605.31593), [arXiv:2606.02483](https://arxiv.org/abs/2606.02483), [arXiv:2606.06387](https://arxiv.org/abs/2606.06387), [arXiv:2606.06460](https://arxiv.org/abs/2606.06460)

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981342](https://doi.org/10.5281/zenodo.22981342) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-07, 10.5281/zenodo.20579975</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-07, 10.5281/zenodo.20579700</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981342](https://doi.org/10.5281/zenodo.22981342) | yes (latest) |
| 1 | 2026-06-07 | [10.5281/zenodo.20579975](https://doi.org/10.5281/zenodo.20579975) | no, on Zenodo |
| 0 | 2026-06-07 | [10.5281/zenodo.20579700](https://doi.org/10.5281/zenodo.20579700) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [saluca-runtime-integrity-v3.pdf](vendor/saluca-runtime-integrity-v3.pdf) | 76,785 bytes | `d7cbfe71947d16c5a2034fd2769cf1ee` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981342 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
