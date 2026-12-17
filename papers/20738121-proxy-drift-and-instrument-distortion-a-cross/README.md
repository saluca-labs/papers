# Proxy Drift and Instrument Distortion: A Cross-Domain Framework for Measurement Integrity in Computing Systems Benchmarking

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20738121.svg)](https://doi.org/10.5281/zenodo.20738121)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-18  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20738121 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20738121](https://doi.org/10.5281/zenodo.20738121). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Measurement integrity failures in computing systems evaluation share a recurring pattern: a tractable proxy metric diverges from the underlying goal under optimization pressure. This paper offers a heuristic reading, not a formal derivation, of findings from three domains: hardware performance modeling, large language model (LLM) evaluation, and formal verification benchmarking. We argue that at least two distinct but related failure modes recur across these settings. The first, *proxy-goal divergence*, is formalized by Goodhart's Law: when a measure becomes a target, optimizing it can decouple or even negatively correlate with the true objective, with severity depending on the tail distribution of the proxy-goal discrepancy. The second, *instrument distortion*, occurs when the act of measurement is itself altered by the system under evaluation, as when compilers eliminate benchmark code, or when mismatched testing conditions invalidate cross-system comparisons. Drawing on preprints analyzing Goodhart's Law formally, hardware Roofline benchmarking methodology, LLM cognitive science evaluation, and LLM-driven formalization benchmarks, we identify how each domain instantiates one or both failure modes, and we propose a two-dimensional diagnostic vocabulary, *proxy drift* and *instrument distortion*, as a conceptual scaffold for benchmark designers. We are careful to note where the analogy is suggestive rather than formally established, and where the sources do not directly support stronger claims. All primary sources are preprints and have not undergone peer review. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.29740v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-18, [10.5281/zenodo.20745810](https://doi.org/10.5281/zenodo.20745810) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-17, 10.5281/zenodo.20738122</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-18 | [10.5281/zenodo.20745810](https://doi.org/10.5281/zenodo.20745810) | yes (latest) |
| 0 | 2026-06-17 | [10.5281/zenodo.20738122](https://doi.org/10.5281/zenodo.20738122) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260617_proxy-drift-and-instrument-distortion-a-cross-domain-framewo_v2.pdf](vendor/20260617_proxy-drift-and-instrument-distortion-a-cross-domain-framewo_v2.pdf) | 73,989 bytes | `662d1fdbbc911b369183b6c242dcc0f1` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20745810 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
