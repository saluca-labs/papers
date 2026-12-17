# From Cache to Cognition: Structural Parallels and Divergences Between KV Cache Memory Management and Working Memory in Large Language Model Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20738293.svg)](https://doi.org/10.5281/zenodo.20738293)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-18  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20738293 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20738293](https://doi.org/10.5281/zenodo.20738293). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Key-Value (KV) cache memory management has emerged as a critical bottleneck in large language model (LLM) inference, with cache footprints scaling from approximately 5 GB to 40 GB as sequence length grows from 1×10³ to 8×10³ tokens on LLaMA-3.1-8B at batch size 10 (as reported in a preprint; not peer-reviewed) [corpus:arxiv:2412.05896v1#chunk3]. Recent systems address this through complementary but distinct strategies: layer-wise heterogeneous budget allocation (XKV, MEDA), sequence-wise token eviction driven by learned retention scores (MKA, IceCache), and latent working-memory blocks that decouple internal reasoning from autoregressive token generation (RiM). This paper offers a **heuristic reading**, not a formal derivation, of these engineering developments through the lens of cognitive working memory. The shared pressure to selectively retain high-utility state under strict resource constraints provides a useful organising vocabulary, but the parallel is structural and analogical rather than mechanistic or causal. We delineate where the analogy is productive, where it breaks down, and what specific empirical tests would strengthen or falsify each bridge claim. All claims are grounded in cited preprints, which are unreviewed and framed as such throughout. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2503.21676v2, 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-18, [10.5281/zenodo.20745805](https://doi.org/10.5281/zenodo.20745805) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-17, 10.5281/zenodo.20738294</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-18 | [10.5281/zenodo.20745805](https://doi.org/10.5281/zenodo.20745805) | yes (latest) |
| 0 | 2026-06-17 | [10.5281/zenodo.20738294](https://doi.org/10.5281/zenodo.20738294) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260617_from-cache-to-cognition-structural-parallels-and-divergences_v2.pdf](vendor/20260617_from-cache-to-cognition-structural-parallels-and-divergences_v2.pdf) | 72,770 bytes | `af9e86a9267df899be7f9f068a19295d` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20745805 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
