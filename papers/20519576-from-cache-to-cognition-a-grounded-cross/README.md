# From Cache to Cognition: A Grounded Cross-Domain Synthesis of KV Cache Management and Cognitive Memory Frameworks in LLM Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20519576.svg)](https://doi.org/10.5281/zenodo.20519576)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20519576 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20519576](https://doi.org/10.5281/zenodo.20519576). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

The key-value (KV) cache has become a primary memory bottleneck in long-context large language model (LLM) inference, prompting a wave of compression and eviction strategies. Separately, cognitive and neuroscientific frameworks, including associative memory models and working-memory analogies, have been invoked to interpret how LLMs store and retrieve factual knowledge and how they reason. This paper offers a **heuristic cross-domain reading** of these two lines of work: not a formal derivation from shared structure, but an identification of where functional parallels are defensible given the cited sources, where they break down, and what testable questions the juxtaposition raises. We examine four concretely documented systems: TrimKV/DBTrimKV (XKV), IceCache, Reasoning in Memory (RiM), and Memory-Keyed Attention (MKA), alongside associative-memory and Hopfieldian analyses of LLM fact-learning. We argue that (1) globally calibrated KV eviction implements a form of utility-ranked selective retention whose functional role is *analogous to, but not derived from, *working-memory consolidation; (2) RiM's decoupling of internal computation from token generation mirrors the working-memory principle of not externalising every internal state, and this decoupling *may* reduce KV cache pressure as a secondary effect (unverified in the reviewed sources); and (3) hallucination is attributable to learning-phase failures rather than to KV eviction, despite surface similarity to source-monitoring errors. All claims are hedged to what the cited preprints, all unpublished, none peer-reviewed, directly support. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30343v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20520074](https://doi.org/10.5281/zenodo.20520074) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20519577</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20520074](https://doi.org/10.5281/zenodo.20520074) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20519577](https://doi.org/10.5281/zenodo.20519577) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260529_from-cache-to-cognition-a-grounded-cross-domain-synthesis-of_v2.pdf](vendor/20260529_from-cache-to-cognition-a-grounded-cross-domain-synthesis-of_v2.pdf) | 68,260 bytes | `d0c059b1723ecb59d99f6c074f0f33da` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20520074 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
