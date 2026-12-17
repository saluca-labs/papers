# Attack Surface Proliferation in Agentic AI Systems: A Threat-Model-First Synthesis of Injection, Impersonation, Poisoning, and Evasion Across the Inference Stack

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20772941.svg)](https://doi.org/10.5281/zenodo.20772941)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20772941 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20772941](https://doi.org/10.5281/zenodo.20772941). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**This version corrects a wrong arXiv identifier. Version 2 cited MAStrike, the Shapley-guided collusive red-teaming framework for hierarchical multi-agent systems, in Section 2.3 and in Claim 3.4 as [arXiv:2606.12887](https://arxiv.org/abs/2606.12887), which is an unrelated paper (LNTest, a testbed for Lightning Network botnets). The correct identifier is [arXiv:2606.12918](https://arxiv.org/abs/2606.12918), and both citations are corrected. What the text says about MAStrike matches its abstract, so the thesis and every claim are unchanged. Typographic dashes are removed, Greek letters and inequality signs now render in the PDF (version 2 dropped them, which made the differential-privacy thresholds in Section 3.3 unreadable), and the file carries a neutral name. The abstract below is unchanged apart from punctuation. The error was found by an automated check and confirmed by hand against arXiv; this version has not had a full claim-by-claim audit.**

Agentic AI systems, autonomous agents that retrieve context, call tools, delegate to sub-agents, and mutate production infrastructure, are not merely LLMs with plugins. They are distributed, multi-principal execution environments with heterogeneous trust boundaries, and the attack surface they expose differs qualitatively from single-turn inference. This paper synthesises seven specific findings from recent cs.CR preprints to argue a single, falsifiable thesis: **the dominant risk in agentic AI deployments is not model capability failure but boundary confusion, the systematic inability of current architectures to enforce which principal (user, operator, retrieved document, peer agent, or model vendor) controls which action at which moment.** We identify four concrete attack classes that exploit this confusion: (1) prompt injection through retrieval pipelines, where poisoned documents hijack operator policy; (2) structural role injection through templating engines, where attacker-controlled data forges higher-privilege turns; (3) federated privacy backdoors, where a malicious parameter server implants per-sample memorisation neurons that survive fine-tuning; and (4) multi-agent collusion, where compromised sub-agents coordinate to bypass distributed safety checks. We then examine two proposed enforcement mechanisms, certificate-bound execution brokers and probabilistic policy verification under correlated predicates, and assess their coverage against these attack classes. This is a heuristic reading, not a derivation from a shared formal structure: the papers share an attacker model (adaptive, query-budgeted, operating across trust boundaries) but not a unified formalism. The falsification path is concrete: a red-team experiment that deploys a Sovereign Execution Broker [arXiv:2606.20520](https://arxiv.org/abs/2606.20520) against a NeuroImprint-style federated attack [arXiv:2606.20553](https://arxiv.org/abs/2606.20553) would determine whether certificate-bound authority actually severs the memorisation channel, or whether the broker's admission logic is itself injectable. Sources span cs.CR preprints from June 2026. Abstract-only reading is a methodological limit acknowledged throughout.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-20, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981457](https://doi.org/10.5281/zenodo.22981457) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-20, 10.5281/zenodo.20773268</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-20, 10.5281/zenodo.20772942</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981457](https://doi.org/10.5281/zenodo.22981457) | yes (latest) |
| 1 | 2026-06-20 | [10.5281/zenodo.20773268](https://doi.org/10.5281/zenodo.20773268) | no, on Zenodo |
| 0 | 2026-06-20 | [10.5281/zenodo.20772942](https://doi.org/10.5281/zenodo.20772942) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_attack-surface-proliferation-in-agentic-ai-systems-a-threat-model_v3.pdf](vendor/20260926_attack-surface-proliferation-in-agentic-ai-systems-a-threat-model_v3.pdf) | 74,159 bytes | `d6764d45bf711fcef0211bb89fde35fb` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981457 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
