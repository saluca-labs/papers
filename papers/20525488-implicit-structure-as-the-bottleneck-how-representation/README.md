# Implicit Structure as the Bottleneck: How Representation Opacity, State Tracking Failure, and Evaluation Blindness Compound Across Long-Horizon Agentic Tasks

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20525488.svg)](https://doi.org/10.5281/zenodo.20525488)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20525488 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20525488](https://doi.org/10.5281/zenodo.20525488). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A structural pattern emerges across several recent preprints in cs.AI and cs.LG: long-horizon agentic tasks systematically fail not because individual reasoning steps are wrong, but because the *implicit* structure underlying those tasks, information-acquisition sequences, analytical state dependencies, search tree topology, and behavioral configuration drift, is never made explicit enough for agents to track reliably. This paper synthesizes five to seven specific findings into a candidate thesis: **representation opacity is the primary bottleneck in long-horizon agentic performance, and making latent structure explicit, whether in search histories, analytical states, behavioral trajectories, or evaluation protocols, consistently yields measurable gains or reveals previously invisible failure modes.** We draw on findings from cs.AI and cs.LG preprints covering clinical decision simulation [corpus:arxiv:2606.02568], long-horizon data analysis [corpus:arxiv:2605.30434], explicit search-tree structure in reasoning [corpus:arxiv:2605.31492], behavioral trajectory tracking [corpus:arxiv:2606.02536], continual learning evaluation [corpus:arxiv:2606.02461], multi-hop question-answering routing [corpus:arxiv:2606.02488], and agentic tool use in personalized applications [corpus:arxiv:2606.02470]. This is a heuristic reading, not a derivation: the papers share no common formal framework, but they do share a common diagnostic pattern, implicit structure that agents cannot inspect causes degradation that outcome-only metrics cannot detect. The primary falsification path is concrete: take any two of these benchmarks, add an explicit structural annotation layer (parent pointers, state checksums, acquisition logs), and measure whether the performance gap between early and late task stages narrows. If it does not, the thesis reduces to a selection artifact. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30434, 2605.31492, 2606.02461, 2606.02470, 2606.02488, 2606.02536, 2606.02568

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20525991](https://doi.org/10.5281/zenodo.20525991) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20525489</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20525991](https://doi.org/10.5281/zenodo.20525991) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20525489](https://doi.org/10.5281/zenodo.20525489) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260603_amazo_implicit-structure-bottleneck-long-horizon-agentic-tasks_v2.pdf](vendor/20260603_amazo_implicit-structure-bottleneck-long-horizon-agentic-tasks_v2.pdf) | 62,818 bytes | `b0c6d42d95ea50aeecaf12fb66f54e29` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20525991 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
