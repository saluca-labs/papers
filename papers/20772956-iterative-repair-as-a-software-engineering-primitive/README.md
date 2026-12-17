# Iterative Repair as a Software Engineering Primitive: How Feedback-Driven Loops, Harness Integrity, and Behavioral Fingerprinting Jointly Define Agent Reliability

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20772956.svg)](https://doi.org/10.5281/zenodo.20772956)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20772956 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20772956](https://doi.org/10.5281/zenodo.20772956). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A structural pattern emerges across a cluster of recent software engineering and programming-language preprints: **iterative repair loops**, in which an agent or tool repeatedly generates, executes, observes failure, and patches, are both the primary mechanism by which LLM-based systems achieve non-trivial correctness and the primary mechanism by which they fail silently when the feedback signal is corrupted, absent, or mismeasured. This synthesis draws on eight papers spanning cs.SE and cs.PL (arXiv IDs: 2606.20512, 2606.19725, 2606.06324, 2606.07314, 2606.04056, 2606.18168, 2606.16988, 2606.02494) to argue, as a **candidate heuristic reading** rather than a formal derivation, that iterative repair is not merely a useful engineering trick but the load-bearing epistemological primitive of current agentic software development, and that its reliability is determined almost entirely by three upstream factors: (1) the quality of the oracle signal feeding each repair iteration, (2) the structural integrity of the harness executing and observing the agent, and (3) the behavioral fingerprint the agent leaves in its trajectory, which is currently the only practical instrument for auditing whether the repair process is sound. The sources share a common engineering substrate but not a shared formal framework; the three-factor structure is a reading imposed by the synthesiser, not derived from the papers themselves. The falsification path is concrete: instrument a controlled SWE-bench variant in which oracle strength is systematically degraded from ground-truth test execution to assertion-free presence checks, and measure whether resolve rates track oracle quality monotonically. If they do not, the oracle-primacy claim fails. The synthesis selects from a candidate pool of roughly 31 papers; selection criteria and dropped candidates are disclosed in the dedicated Selection Process subsection (§2.1). ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.27328, 2605.27332, 2605.29490, 2605.31389, 2606.01490, 2606.02442, 2606.02494, 2606.02854, 2606.04056, 2606.06324, 2606.06492, 2606.07314, 2606.07412, 2606.09686, 2606.09800, 2606.11076, 2606.11117, 2606.12064, 2606.12212, 2606.16187, 2606.16988, 2606.16999, 2606.18168, 2606.19055, 2606.19616, 2606.19725, 2606.20243, 2606.20512, 2606.31004, 2606.31520

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773290](https://doi.org/10.5281/zenodo.20773290) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-20, 10.5281/zenodo.20772957</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773290](https://doi.org/10.5281/zenodo.20773290) | yes (latest) |
| 0 | 2026-06-20 | [10.5281/zenodo.20772957](https://doi.org/10.5281/zenodo.20772957) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260620_speedy_iterative-repair-oracle-harness-fingerprint-agent-reliability_v2.pdf](vendor/20260620_speedy_iterative-repair-oracle-harness-fingerprint-agent-reliability_v2.pdf) | 72,438 bytes | `db7ae1a15bb60183177eb2e1f0bc654e` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773290 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
