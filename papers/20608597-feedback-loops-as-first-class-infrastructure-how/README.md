# Feedback Loops as First-Class Infrastructure: How Trace-Guided Repair, Adapter Evolution, Harness Governance, and Multi-Agent Topology Jointly Expose the Limits of Stateless Software Engineering Agents

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20608597.svg)](https://doi.org/10.5281/zenodo.20608597)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-09  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20608597 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20608597](https://doi.org/10.5281/zenodo.20608597). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring structural pattern across recent software engineering (cs.SE) and programming language (cs.PL) research is that **stateless, single-pass agent pipelines are systematically fragile**, and that the papers which report measurable improvements share a common mechanism: they introduce *persistent, typed, feedback-structured state* into what had previously been a memoryless process. This paper synthesises six findings from the corpus to argue, as a heuristic reading, not a derivation, that feedback loops, when they are (a) grounded in execution traces, (b) typed or formally constrained, and (c) scoped to the layer where failure actually originates, tend to produce better outcomes than architectures that treat each agent invocation as independent. The corpus sources span cs.SE (Socratic-SWE, HarnessFix, Code2LoRA, multi-agent topology experiments, SBOM component analysis, and agentic monitoring methodology) and cs.PL (fixed-point scaffolding in the Clef compiler, treated as a weakly-connected formal analogue). Primary categories are cs.SE and cs.PL. The falsification path for the central claim is concrete: run Socratic-SWE's trace-distillation loop with trace storage disabled (i.e., reduce it to a stateless retry), run Code2LoRA-Evo with the GRU state reset at each commit, and run HarnessFix with random rather than provenance-attributed repair operators; if per-benchmark scores do not degrade relative to the full systems, the feedback-persistence hypothesis is falsified. A secondary claim, that layer-misattribution of failure is a dominant cost in current agentic pipelines, is falsifiable by showing that HarnessFix's scoped HTIR attribution produces no better regression profile than broad prompt-level changes. **Word count target:** ~4,700 words. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.27328, 2605.29490, 2606.01490, 2606.02442, 2606.02494, 2606.02854, 2606.04056, 2606.06324, 2606.06492, 2606.07314, 2606.07412

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-09, [10.5281/zenodo.20609606](https://doi.org/10.5281/zenodo.20609606) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-09, 10.5281/zenodo.20608598</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-09 | [10.5281/zenodo.20609606](https://doi.org/10.5281/zenodo.20609606) | yes (latest) |
| 0 | 2026-06-09 | [10.5281/zenodo.20608598](https://doi.org/10.5281/zenodo.20608598) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260609_speedy_feedback-loops-first-class-agentic-software-infrastructure_v2.pdf](vendor/20260609_speedy_feedback-loops-first-class-agentic-software-infrastructure_v2.pdf) | 77,599 bytes | `54e91c7102bd93ad6abceb52de728847` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20609606 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
