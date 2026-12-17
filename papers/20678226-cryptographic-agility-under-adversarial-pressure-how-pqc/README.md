# Cryptographic Agility Under Adversarial Pressure: How PQC Migration Gaps, Intent-Blind APIs, Timing Leaks, Grammar-Constrained Jailbreaks, and Covert-Channel Evolution Jointly Define a Structural Attack Surface for the Quantum Transition

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20678226.svg)](https://doi.org/10.5281/zenodo.20678226)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-13  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20678226 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20678226](https://doi.org/10.5281/zenodo.20678226). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

The post-quantum cryptographic (PQC) transition is widely framed as an algorithm-substitution problem: swap RSA/ECC for CRYSTALS-Kyber or ML-DSA and move on. This paper argues that framing is dangerously incomplete. Drawing on six findings from recent cs.CR preprints, we synthesize a broader structural thesis: **the real attack surface for the quantum transition is not the algorithm itself but the four layers that surround it, API coupling, specification-level timing contracts, model-level inference pathways, and covert communication channels, each of which can independently defeat a correctly chosen PQC primitive**. This is a heuristic reading unifying papers across sub-domains by shared threat-model logic, not a derivation from a common formal structure. The corpus sources span application-level API design (cs.CR), constant-time model analysis (cs.CR), LLM code-generation security (cs.CR), malware covert-channel longitudinal measurement (cs.CR), LLM-assisted PQC migration (cs.CR), and grammar-constrained decoding attacks (cs.CR). Together they reveal: (1) no evaluated cryptographic API achieves full agility across all seven dimensions of a structured assessment framework; (2) constant-time model boundaries are routinely violated at the specification level rather than the implementation level, with BoringSSL leaking orders of magnitude more signal than OpenSSL despite stricter stated policy; (3) fine-tuned LLMs can automate PQC code migration with 92.5% functional correctness on a specific Python benchmark, but the automation pipeline itself becomes an attack surface; (4) grammar-constrained decoding, a reliability tool, can be weaponized to bypass LLM safety alignment for malicious code generation; and (5) covert-channel usage in Android malware has grown from 0.3% to 50% of the sample over 13 years, meaning that even a perfectly migrated crypto stack will be tunneled around by adversaries who have had over a decade to practice. The falsification path for the central thesis is concrete: deploy a PQC-migrated codebase that scores high on the seven-dimension agility framework, then measure whether timing side-channels, grammar-constrained jailbreaks, and covert-channel exfiltration still produce exploitable artifacts. If none do, the thesis is falsified. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.07341, 2606.11175, 2606.11817, 2606.12011, 2606.13000, 2606.13107, 2606.13425, 2606.13445

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-13, [10.5281/zenodo.20678585](https://doi.org/10.5281/zenodo.20678585) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-13, 10.5281/zenodo.20678227</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-13 | [10.5281/zenodo.20678585](https://doi.org/10.5281/zenodo.20678585) | yes (latest) |
| 0 | 2026-06-13 | [10.5281/zenodo.20678227](https://doi.org/10.5281/zenodo.20678227) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260613_black-lightning_pqc-migration-four-layer-attack-surface_v2.pdf](vendor/20260613_black-lightning_pqc-migration-four-layer-attack-surface_v2.pdf) | 68,101 bytes | `9d541521f765450fdf73bc0762e9d32c` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20678585 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
