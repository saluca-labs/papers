# Selective Retention as a Unifying Lens: How KV-Cache Eviction and Latent Reasoning Independently Converge on Adaptive State Management in Transformer Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20766307.svg)](https://doi.org/10.5281/zenodo.20766307)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20766307 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20766307](https://doi.org/10.5281/zenodo.20766307). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Large language model (LLM) inference faces two compounding pressures as sequence lengths grow: key-value (KV) cache memory expands linearly with context, and chain-of-thought reasoning generates long token sequences that impose further memory and compute costs. Recent literature has addressed these pressures in parallel but largely separate research threads, KV-cache compression via eviction, quantization, and low-rank decomposition, and reasoning efficiency via latent computation. This paper offers a **heuristic editorial reading** of these threads to identify a shared design move: both families of methods replace exhaustive externalization of intermediate state with selective, signal-driven retention. We document the primary-source evidence for this reading, distinguish where the analogy holds from where it breaks down, and identify specific open empirical questions whose resolution would strengthen or falsify the proposed connection. We do not claim a unified theoretical framework exists, the sources do not support one, and we do not claim the convergence is formally derived; it is an interpretive synthesis. All claims are grounded in the cited preprints; where evidence is absent, we explicitly label conjectures as such. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2404.04793v2, 2412.05896v1, 2503.18893v2, 2503.21676v2, 2604.10539v1, 2605.09649v1, 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773252](https://doi.org/10.5281/zenodo.20773252) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20766308</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773252](https://doi.org/10.5281/zenodo.20773252) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20766308](https://doi.org/10.5281/zenodo.20766308) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_selective-retention-as-a-unifying-lens-how-kv-cache-eviction_v2.pdf](vendor/20260619_selective-retention-as-a-unifying-lens-how-kv-cache-eviction_v2.pdf) | 71,757 bytes | `a31b9a7a6ef3eb2fc546247afc9cc07f` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773252 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
