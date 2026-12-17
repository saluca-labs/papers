# From Cache to Cognition: Structural Parallels Between KV-Cache Memory Management and Working Memory Theory in LLM Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20750287.svg)](https://doi.org/10.5281/zenodo.20750287)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-19  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20750287 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20750287](https://doi.org/10.5281/zenodo.20750287). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Modern large language model (LLM) inference systems face a fundamental tension between memory capacity and computational fidelity, a tension that bears structural resemblance to capacity-limited selective retention in human working memory. This paper synthesises recent engineering advances in KV-cache management, including layer-wise eviction with dynamic budget allocation (LAVa, XKV), importance-scoring heuristics (IceCache), global learned retention scoring, and latent reasoning via memory blocks (RiM), and examines where these computational mechanisms exhibit structural parallels to working memory constructs, and where such parallels break down or remain speculative. We identify four candidate structural analogies offered as *heuristic readings*, not formal derivations: (1) learned retention scoring under a global budget constraint is structurally isomorphic to capacity-limited priority-based retention, though the engineering systems are not designed with cognitive models in mind; (2) per-layer heterogeneous budget allocation reflects empirically observed layer-level variation in information utility, though any analogy to distinct working memory subsystems is unsupported by the primary sources; (3) the RiM framework's explicit decoupling of internal computation from token generation mirrors the working memory principle of internal manipulation without externalisation, an analogy the RiM authors themselves draw; and (4) LLM fact-learning dynamics show frequency-dependent memorisation consistent with, but not demonstrating, working-memory-inspired cache-warming hypotheses. We carefully distinguish grounded structural parallels from speculative cross-domain inferences, and identify concrete experiments that could falsify or support each claim. All cited sources are preprints and have not undergone peer review.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-19, [10.5281/zenodo.20760880](https://doi.org/10.5281/zenodo.20760880) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-18, 10.5281/zenodo.20750288</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-19 | [10.5281/zenodo.20760880](https://doi.org/10.5281/zenodo.20760880) | yes (latest) |
| 0 | 2026-06-18 | [10.5281/zenodo.20750288](https://doi.org/10.5281/zenodo.20750288) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260618_from-cache-to-cognition-structural-parallels-between-kv-cach_v2.pdf](vendor/20260618_from-cache-to-cognition-structural-parallels-between-kv-cach_v2.pdf) | 68,889 bytes | `aa739d707389b94794c850e2ec9b213f` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20760880 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
