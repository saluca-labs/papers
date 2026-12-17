# From Cache to Cognition: Structural Parallels and Distinctions Between KV Cache Management in LLM Inference and Memory Hierarchy Principles

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20764352.svg)](https://doi.org/10.5281/zenodo.20764352)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20764352 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20764352](https://doi.org/10.5281/zenodo.20764352). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Key-Value (KV) cache management has emerged as a central engineering challenge in large language model (LLM) inference, driven by the linear growth of cache memory with sequence length and the resulting pressure on fixed hardware budgets. This paper synthesises findings from several recent preprints to characterise the design space of KV cache eviction and compression, and to examine, with explicit hedging, the structural parallels this design space shares with classical memory hierarchy concepts and cognitive working memory frameworks. We identify three defensible cross-domain observations: first, that learned and heuristic retention policies for KV cache eviction share *functional* structure with capacity-constrained eviction policies in classical cache systems, though the primary sources do not establish formal theoretical unification and the optimisation objectives differ in ways that limit the analogy; second, that layer-wise heterogeneity in KV cache importance, motivating per-layer budget allocation, is an empirically documented phenomenon without a confirmed cognitive analog; and third, that the RiM architecture's use of latent memory blocks is explicitly framed by its authors as analogous to human working memory, though this analogy is a design motivation asserted without behavioural or neural evidence. Throughout, we distinguish grounded engineering observations from speculative cross-domain analogies, and identify what evidence would be needed to elevate the latter to testable hypotheses. All primary sources are preprints and have not undergone peer review.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2503.21676v2, 2508.12485v1, 2603.20586v2, 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773163](https://doi.org/10.5281/zenodo.20773163) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-19, 10.5281/zenodo.20764353</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773163](https://doi.org/10.5281/zenodo.20773163) | yes (latest) |
| 0 | 2026-06-19 | [10.5281/zenodo.20764353](https://doi.org/10.5281/zenodo.20764353) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_from-cache-to-cognition-structural-parallels-and-distinction_v2.pdf](vendor/20260619_from-cache-to-cognition-structural-parallels-and-distinction_v2.pdf) | 73,441 bytes | `1622060530f997b27f4d4f3c650868ab` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773163 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
