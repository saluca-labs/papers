# From Cache to Cognition: Cross-Domain Principles Unifying Memory Efficiency in Neural Systems and LLM Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20519578.svg)](https://doi.org/10.5281/zenodo.20519578)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20519578 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20519578](https://doi.org/10.5281/zenodo.20519578). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Key-Value (KV) cache memory in large language model (LLM) inference grows dramatically with sequence length, from approximately 5 GB to 40 GB on LLaMA-3.1-8B at batch size 10 as context scales from 1k to 8k tokens, eventually dominating total memory requirements. Concurrently, research on latent reasoning (RiM), per-layer cache budgeting (XKV), importance-based eviction (IceCache), and associative memory frameworks for hallucination dynamics has produced a set of architectural and algorithmic insights that, taken together, exhibit a structural coherence not yet made explicit in the literature. This paper consolidates these threads into a cross-domain synthesis with three defensible claims. First, the RiM framework's explicit analogy to working memory, separating internal computation from token generation, provides a principled architectural motivation for latent reasoning that differs structurally from chain-of-thought. Second, attention-score-based eviction policies improve generation quality beyond mere compression, suggesting that importance signals could systematically enrich classical recency/frequency cache replacement heuristics. Third, the combination of latent reasoning and KV cache compression represents an unexplored but tractable design space: if reasoning steps are never externalized as tokens, their KV footprint may be independently compressible. These connections are offered as a **heuristic reading** of the reviewed literature, not as theorems derived from a shared formal structure. All claims are hedged to what the cited preprints support, and falsification paths are stated explicitly. All cited sources are preprints and have not undergone peer review.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20520077](https://doi.org/10.5281/zenodo.20520077) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20519579</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20520077](https://doi.org/10.5281/zenodo.20520077) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20519579](https://doi.org/10.5281/zenodo.20519579) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260529_from-cache-to-cognition-cross-domain-principles-unifying-mem_v2.pdf](vendor/20260529_from-cache-to-cognition-cross-domain-principles-unifying-mem_v2.pdf) | 74,866 bytes | `5e6233f56e239c0269c03a0c5a980686` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20520077 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
