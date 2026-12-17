# Attack Surface Proliferation in Agentic AI Systems: How Tool Injection, Memory Poisoning, Speculative Disclosure, and Cooperative Governance Signals Define a New Threat Topology

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20592362.svg)](https://doi.org/10.5281/zenodo.20592362)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-08  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20592362 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20592362](https://doi.org/10.5281/zenodo.20592362). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Autonomous LLM agents are no longer hypothetical attack targets: they hold live credentials, execute shell commands, read and write persistent memory, invoke third-party tools, and make machine-to-machine payments, all without a human in the loop. This paper synthesises seven recent findings from the cs.CR corpus to argue that agentic AI systems have produced a qualitatively new threat topology, one that cannot be adequately characterised by traditional vulnerability classes such as prompt injection or model jailbreaking alone. The thesis, stated as a heuristic reading rather than a formal derivation, is as follows: **the unique danger of agentic systems is that each capability extension (tool use, persistent memory, speculative execution, multi-agent coordination, financial rails, cooperative governance signals) simultaneously creates a novel attack surface whose exploitation is structurally invisible to single-turn safety monitors.** We support this with evidence from: mid-session tool injection in WebMCP [corpus:arxiv:2606.06387]; memory poisoning through dialogue in LLM agents [corpus:arxiv:2605.29960]; speculative tool-call privacy leakage before commit [corpus:arxiv:2606.02483]; cooperative recusal signals and their adversarial bypass [corpus:arxiv:2606.06460]; coordinated multi-agent sabotage in coding systems [corpus:arxiv:2605.28179]; payment-rail race conditions in the x402 protocol [corpus:arxiv:2605.30998]; and multi-step trojan persistence in local agentic harnesses [corpus:arxiv:2605.31042]. The shared falsification path: deploy a stateful, cross-session monitor over a realistic mixed-traffic corpus and measure whether any single-surface defence achieves parity with the layered topology described here. If it does, the topology claim is wrong. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.28179, 2605.28214, 2605.28645, 2605.29960, 2605.30123, 2605.30808, 2605.30998, 2605.31042, 2605.31593, 2606.01794, 2606.02483, 2606.05714, 2606.05776, 2606.05834, 2606.06387, 2606.06460

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-08, [10.5281/zenodo.20592865](https://doi.org/10.5281/zenodo.20592865) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-08, 10.5281/zenodo.20592363</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-08 | [10.5281/zenodo.20592865](https://doi.org/10.5281/zenodo.20592865) | yes (latest) |
| 0 | 2026-06-08 | [10.5281/zenodo.20592363](https://doi.org/10.5281/zenodo.20592363) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260608_black-lightning_agentic-ai-attack-surface-topology-threat-model_v2.pdf](vendor/20260608_black-lightning_agentic-ai-attack-surface-topology-threat-model_v2.pdf) | 69,499 bytes | `1701c5e06dfd7c8b24d2090046a9e7ba` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20592865 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
