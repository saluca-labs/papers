# Cascade Alignment Under Semantic Compression: A Pilot Study of System-Prompt Identity Layers in Agent Architectures

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20278232.svg)](https://doi.org/10.5281/zenodo.20278232)

> [!IMPORTANT]
> **Corrected.** The latest version (v2) carries a correction notice from the author, quoted under [Corrections and version notes](#corrections-and-version-notes). This work has 2 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Ruvalcaba, Cristian  
**Type:** article  
**Latest version:** v2, published 2026-08-11  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20278232 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20278232](https://doi.org/10.5281/zenodo.20278232). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

We examine how compressing the layered system-prompt cascade of an LLM-backed agent affects identity-level alignment, measured by keyword recurrence in the agent’s responses to identity-probing prompts. Using a 15-call pilot (3 conditions × 5 prompts × 1 sample) against claude-haiku-4-5, we replaced the cascade’s vision and department layers with content-hash + 120-character semantic summaries. Aggressive compression (5.71×, 337 → 59 tokens) cut absolute alignment by 54% (24/75 → 11/75 keyword hits), but per-token information density rose 2.62×. A hybrid condition preserving the vision layer while compressing the department layer (1.55× compression) preserved 87.5% of alignment, suggesting an asymmetry: the cross-domain bridging layer resists compression while the role-specific layer absorbs it. We further observe that compression failures concentrate on cross-domain prompts (where the cascade must bridge two of its layers) rather than on-axis prompts. The findings are limited by small sample, single agent, single model, and a blunt keyword-counting alignment proxy. We position this study as a pilot within a broader evaluation framework (SHI Eval Framework) and outline the larger study (5 agents × 25 prompts × 5 samples with an LLM-based personality evaluator) that this work is a precursor to.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version v2, 2026-08-11, [10.5281/zenodo.21891083](https://doi.org/10.5281/zenodo.21891083) (latest):**

> Version 2. Corrections to the version deposited 19 May 2026. The concept DOI is unchanged; this version supersedes the previous one. No result, figure, or conclusion is corrected. Full erratum below and appended to the deposited file.
>
> # Erratum - *Cascade Alignment Under Semantic Compression: A Pilot Study of System-Prompt Identity Layers in Agent Architectures*
>
> **Concept DOI:** 10.5281/zenodo.20278233
> **Applies to:** version deposited 19 May 2026
> **Issued by:** Cristian Xavier Ruvalcaba, Saluca LLC
>
> ---
>
> No result, figure, or conclusion in this paper is corrected. The measurements, their internal consistency, and the paper's statements about its own limitations (including that a 54% drop cannot be distinguished from sample noise at n=5 per condition) stand as published. The following are corrections to the paper's statements about its own artifacts.
>
> **1. Unresolved DOI placeholder (§Reproducibility).** The deposited text reads: "This paper itself is archived at Zenodo with DOI: 10.5281/zenodo.XXXXXXX (to be filled in upon deposit)." The placeholder was not resolved before deposit. The DOI is **10.5281/zenodo.20278233**.
>
> **2. Reproduction kit location (§Reproducibility).** The paper gives the reproduction kit's location as
> `https://github.com/saluca-labs/pantheon/tree/main/experiments/saluca-013cascade-compression`
> and enumerates seven contents, including the paper's own markdown source. That path does not exist in the repository, and the kit is not currently published at any location. Readers wanting to reproduce the study should contact the author; the kit's location will be recorded here once it is released. This correction matters more than its length suggests: the paper's principal answer to its own small sample size is that the experiment can be rerun for approximately $0.025, and that answer depends on the kit being reachable.
>
> **3. Unsupported agent count (§1).** The introduction described the SHI research programme as "grounded in operational deployment across 345 production agents on a distributed mesh." That figure is not established by this study and is not load-bearing for its argument. The sentence is corrected to refer to a distributed agent mesh without a count.
>
> **4. Citation form (References).** The entry for *Alfred: The Architecture of a Trusted AI Partner* (10.5281/zenodo.20219298) described it as a thesis. It is a white paper.
>
> **5. House style.** These erratum pages are set in the author's house style, which does not use em-dashes; hyphens or recast sentences are used instead. The paper's own twelve pages are reproduced from the deposited file and are unchanged, so nothing in the study's text, figures, or numbers is affected.
>
> ---
>
> The pilot's design, its 15-call protocol against `claude-haiku-4-5`, the reported alignment and density figures, the hybrid-condition asymmetry between the bridging and role layers, and the stated limitations are unchanged.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| v2 | 2026-08-11 | [10.5281/zenodo.21891083](https://doi.org/10.5281/zenodo.21891083) | yes (latest) |
| 0 | 2026-05-19 | [10.5281/zenodo.20278233](https://doi.org/10.5281/zenodo.20278233) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [zen3.pdf](vendor/zen3.pdf) | 456,732 bytes | `9de4b1d558a0bcea6b91adcf5ffc736d` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/21891083 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
