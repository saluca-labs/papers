# Layered Provenance Failure: How Supply-Chain Attacks on LLM Watermarking, Billing Attestation, and Inference Fingerprinting Expose a Shared Audit-Layer Vulnerability

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20540640.svg)](https://doi.org/10.5281/zenodo.20540640)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-04  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20540640 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20540640](https://doi.org/10.5281/zenodo.20540640). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring structural pattern appears across three distinct domains of deployed large language model (LLM) infrastructure: cryptographic watermarking, per-token billing, and inference-system fingerprinting. In each case, the security guarantee depends on an audit artifact whose provenance is controlled entirely by the party being audited. We call this the **audit-layer provenance problem**: the entity whose behaviour is under scrutiny also controls the evidence chain that the auditor must trust. This paper offers a **heuristic reading**, not a formal derivation, of recent cs.CR findings, arguing that this shared failure mode is not coincidental but arises from a common architectural pattern in which LLM deployments treat the serving layer as a black box and therefore must rely on provider-supplied signals for any post-hoc verification. Specifically, we draw on: a supply-chain attack on LLM watermarking PRNG integrity, evaluated on three open-source LLMs and three watermarking schemes [corpus:arxiv:2605.28632v1]; a systematic analysis of token-billing inflation enabled by the same trust paradox [corpus:arxiv:2605.30040v1]; a fingerprinting method that reveals inference-system components through observable output deviations [corpus:arxiv:2605.29963v1] (as a diagnostic complement); a benchmark of autonomous LLM penetration-testing consistency that illustrates how provider-side opacity produces observational confusion [corpus:arxiv:2605.30096v1]; and a position paper on "secret alignment" brittleness that extends the failure mode to trigger-behaviour attestation [corpus:arxiv:2605.28597v1]. We further draw on a LoRA backdoor characterisation [corpus:arxiv:2605.30189v1] as a weakly-connected addendum illustrating how the same provenance gap may extend to distributed model artefacts. The falsification path is concrete: if a trusted-execution-environment (TEE) attestation mechanism were deployed at the serving layer, the billing inflation attack [corpus:arxiv:2605.30040v1] and the PRNG hijacking attack [corpus:arxiv:2605.28632v1] would both lose their necessary condition (provider-controlled evidence). Measuring whether TEE attestation eliminates the audit gap, or merely shifts it to the attestation-key supply chain, is the test that would overturn the central claim. This is a heuristic reading, not a derivation: the three domains share a structural analogy, not a unified formal model. All cited papers are arXiv preprints and have not been independently peer-reviewed or replicated as reported here. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.28074v1, 2605.28588v1, 2605.28597v1, 2605.28632v1, 2605.29963v1, 2605.30040v1, 2605.30096v1, 2605.30189v1, 2605.31326v1, 2606.01691v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-04, [10.5281/zenodo.20541080](https://doi.org/10.5281/zenodo.20541080) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-04, 10.5281/zenodo.20540641</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-04 | [10.5281/zenodo.20541080](https://doi.org/10.5281/zenodo.20541080) | yes (latest) |
| 0 | 2026-06-04 | [10.5281/zenodo.20540641](https://doi.org/10.5281/zenodo.20540641) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260604_black-lightning_audit-layer-provenance-failure-llm-watermarking-billing-fingerprinting_v2.pdf](vendor/20260604_black-lightning_audit-layer-provenance-failure-llm-watermarking-billing-fingerprinting_v2.pdf) | 63,810 bytes | `48aa05d1adee4c96cea9fda6ce8b3a53` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20541080 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
