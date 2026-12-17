# Attack Surface Proliferation in Agentic AI: How Tool Calls, Memory Persistence, Skill Ecosystems, and Payment Rails Compose Into a Systemic Threat

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20525492.svg)](https://doi.org/10.5281/zenodo.20525492)

> [!NOTE]
> This work has 3 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20525492 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20525492](https://doi.org/10.5281/zenodo.20525492). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**This version (2026-09-26) corrects a citation error found by an automated check and confirmed by hand against the arXiv abstracts. Version 2 cited the identifier 2605.30998 for the ClawTrojan multi-step trojan benchmark and its DASGuard defense; that identifier is a security analysis of x402 payments, and ClawTrojan is [arXiv:2605.31042](https://arxiv.org/abs/2605.31042). All six trojan citations are corrected. The x402 payment-layer claims keep [arXiv:2605.30998](https://arxiv.org/abs/2605.30998), which is right for them, and the version 2 caveats warning that the two topics shared one identifier are replaced with what that paper's abstract reports. An unsupported phrase ("or redirect funds") and a pointer to internal drafting instructions are removed. The thesis is unchanged. This version has not had a full claim-by-claim audit. The full list of corrections is at the top of the PDF.**

The deployment of large language model (LLM) agents into production environments has outpaced the security frameworks designed to contain them. This paper argues a candidate structural pattern worth investigating: **the attack surface of agentic AI systems is not additive across components but compositional**, meaning that tool invocation, persistent memory, third-party skill ecosystems, and machine-to-machine payment rails each introduce independent vulnerabilities that compound when combined in a single agent harness. This is a heuristic reading, not a formal derivation; the mechanism we identify is the chaining of trust assumptions across subsystems that were designed and evaluated independently.

We synthesize findings from seven recent preprints spanning cs.CR, covering: speculative tool-call privacy leakage before commitment [arXiv:2606.02483](https://arxiv.org/abs/2606.02483), indirect prompt injection through enterprise SaaS integrations [arXiv:2606.02240](https://arxiv.org/abs/2606.02240), multi-step trojan persistence in local agentic workspaces [arXiv:2605.31042](https://arxiv.org/abs/2605.31042), memory poisoning via dialogue interaction [arXiv:2605.29960](https://arxiv.org/abs/2605.29960), skill marketplace malware distribution [arXiv:2605.28588](https://arxiv.org/abs/2605.28588), machine-to-machine payment protocol vulnerabilities in x402 [arXiv:2605.30998](https://arxiv.org/abs/2605.30998), and coordinated multi-agent sabotage [arXiv:2605.29178](https://arxiv.org/abs/2605.29178). A supplementary source on attribute-based access control for tool-use agents [arXiv:2605.28071](https://arxiv.org/abs/2605.28071) provides a candidate defense framing.

The attacker model throughout is a **motivated external adversary with read access to at least one integration endpoint or skill marketplace listing**, who exploits the trust transitivity inherent in composed agentic pipelines. The primary falsification path: if deploying layered, cross-subsystem monitoring (covering speculative calls, skill ingestion, memory writes, and payment state) reduces the compound attack success rate to that of the weakest single-subsystem baseline, the compositionality claim fails and the threat is merely additive.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-03, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981436](https://doi.org/10.5281/zenodo.22981436) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-03, 10.5281/zenodo.20525993</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20525493</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981436](https://doi.org/10.5281/zenodo.22981436) | yes (latest) |
| 1 | 2026-06-03 | [10.5281/zenodo.20525993](https://doi.org/10.5281/zenodo.20525993) | no, on Zenodo |
| 0 | 2026-06-03 | [10.5281/zenodo.20525493](https://doi.org/10.5281/zenodo.20525493) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_attack-surface-proliferation-in-agentic-ai-how-tool-calls-memory_v3.pdf](vendor/20260926_attack-surface-proliferation-in-agentic-ai-how-tool-calls-memory_v3.pdf) | 73,094 bytes | `73f12ed82a4cf9e4b4b02452ead61fa7` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981436 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
