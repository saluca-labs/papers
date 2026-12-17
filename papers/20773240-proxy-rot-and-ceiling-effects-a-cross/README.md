# Proxy Rot and Ceiling Effects: A Cross-Domain Synthesis of Measurement Pathologies in Hardware Benchmarking and AI Evaluation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20773240.svg)](https://doi.org/10.5281/zenodo.20773240)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20773240 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20773240](https://doi.org/10.5281/zenodo.20773240). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Measurement pathologies, in which the instrument used to evaluate a system systematically misrepresents the system's true capability, appear across multiple technical domains, yet the structural commonalities are rarely made explicit. This synthesis paper draws on four bodies of preprint literature to identify three such commonalities between hardware performance benchmarking and AI/LLM evaluation. The connections are offered as a *heuristic reading* of shared structure, not as formal derivations: the source preprints originate in different domains and their variables do not map onto each other in any mathematically precise way. First, Goodhart's Law provides a formal basis for understanding proxy metric collapse in both domains, though the severity of collapse depends on the tail distribution of the proxy–goal discrepancy and may differ substantially between hardware and AI contexts. Second, the Roofline model's distinction between coarse-grained ceiling detection and fine-grained bottleneck localization is structurally *reminiscent of*, though not formally identical to, the C2-Faith benchmark finding that LLM judges achieve substantially higher accuracy on binary causal-error detection than on step-level localization. Third, the hardware benchmarking practice of using runtime-generated assembly to bypass compiler dead-code elimination shares a design motivation with C2-Faith's controlled error injection: both isolate the measurement instrument from the optimization pressure applied to the system under test. All sources cited are preprints and have not undergone peer review; claims are scoped accordingly. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2405.04048v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20773241](https://doi.org/10.5281/zenodo.20773241) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20773241](https://doi.org/10.5281/zenodo.20773241) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_proxy-rot-and-ceiling-effects-a-cross-domain-synthesis-of-me_v2.pdf](vendor/20260619_proxy-rot-and-ceiling-effects-a-cross-domain-synthesis-of-me_v2.pdf) | 70,835 bytes | `29e97c0bfa0406e84ca2132ba6713b8f` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773241 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
