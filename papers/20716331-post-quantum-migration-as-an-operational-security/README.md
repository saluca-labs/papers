# Post-Quantum Migration as an Operational Security Problem: How API Coupling, Covert Channel Evolution, Constant-Time Gaps, Autonomous Penetration Capability, Supply Chain Lock-In, and Adversarial Code Mutation Jointly Define a Candidate Attack Surface for the Cryptographic Transition

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20716331.svg)](https://doi.org/10.5281/zenodo.20716331)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-16  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20716331 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20716331](https://doi.org/10.5281/zenodo.20716331). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

The post-quantum cryptographic (PQC) transition is typically framed as an algorithm-replacement problem: swap RSA and ECDH for CRYSTALS-Kyber and Dilithium, recompile, ship. This paper argues that framing is dangerously incomplete. Drawing on six to seven findings from recent cs.CR preprints, we synthesize a candidate framework that reframes PQC migration as a multi-layer *operational security problem* whose attack surface extends well beyond primitive substitution. The thesis, stated as a heuristic reading rather than a formal derivation, is: the transition window created by PQC migration simultaneously widens at least five distinct attack surfaces, API coupling that prevents agile key creation, covert command-and-control channels that will outlast algorithm rotation, constant-time model gaps that survive primitive replacement, AI-accelerated vulnerability discovery that compresses the remediation window, supply-chain kernel lock-in that blocks firmware-level migration, and adversarial code mutation that persists through model compression, and that no single defensive measure closes more than one of these surfaces. The falsification path for the central thesis is concrete: a longitudinal study of enterprise PQC deployments that measures each surface independently before and after migration would either confirm that the surfaces co-evolve as predicted or reveal that one surface is already closed by existing tooling, falsifying the joint-surface claim. Sources span cryptographic API design, Android malware longitudinal analysis, constant-time model systemization, autonomous penetration evaluation, SOHO supply-chain analysis, and compressed CodeLLM security assessment. Methodological limits, abstract-only reading, preprint status, and heuristic cross-domain bridges, are disclosed throughout. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.06254, 2606.11022, 2606.11175, 2606.12887, 2606.13000, 2606.13079, 2606.13107, 2606.13425, 2606.13445

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-16, [10.5281/zenodo.20716766](https://doi.org/10.5281/zenodo.20716766) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-16, 10.5281/zenodo.20716332</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-16 | [10.5281/zenodo.20716766](https://doi.org/10.5281/zenodo.20716766) | yes (latest) |
| 0 | 2026-06-16 | [10.5281/zenodo.20716332](https://doi.org/10.5281/zenodo.20716332) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260616_black-lightning_pqc-migration-operational-attack-surface-framework_v2.pdf](vendor/20260616_black-lightning_pqc-migration-operational-attack-surface-framework_v2.pdf) | 70,580 bytes | `a6f5e6b20eae3bbf3602153e15316116` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20716766 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
