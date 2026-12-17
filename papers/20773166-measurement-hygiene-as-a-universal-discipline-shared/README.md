# Measurement Hygiene as a Universal Discipline: Shared Pathologies Across Hardware Performance Benchmarking and AI Evaluation

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20773166.svg)](https://doi.org/10.5281/zenodo.20773166)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20773166 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20773166](https://doi.org/10.5281/zenodo.20773166). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Rigorous benchmarking is foundational to empirical progress, yet distinct research communities have developed measurement-hygiene practices largely in isolation. This paper offers a **heuristic cross-domain reading** of findings from three domains, hardware performance modeling (roofline/CARM), LLM judge evaluation (C2-Faith), and formal verification benchmarking, to identify candidate structural parallels in how benchmarks fail. We propose that at least three measurement pathologies recur across domains: (1) *proxy divergence*, wherein the measured artifact imperfectly tracks the true target quantity; (2) *reference-standard infidelity*, wherein the ground truth used to calibrate a benchmark is itself imperfect; and (3) *variance-induced corruption*, wherein uncontrolled noise in the measurement process distorts aggregate metrics. Each pathology is documented in at least one primary source, and we identify structurally analogous (though methodologically distinct) responses in the other domains. Critically, we do not claim these domains share a unified theoretical framework, nor that practices transfer directly. The three-pathology taxonomy is a heuristic reading imposed by the authors, not a structure derived from the sources themselves. Rather, we argue that naming these shared pathologies across domains is itself useful: it suggests that benchmark designers in any domain can consult the mitigation strategies developed in others as a source of hypotheses, not prescriptions. All cross-domain connections are presented as analogies grounded in primary sources, with explicit scope limitations noted throughout.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2009.11224v1, 2406.09757v2, 2410.09638v1, 2501.00655v1, 2603.05167v2, 2605.29740v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20773167](https://doi.org/10.5281/zenodo.20773167) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20773167](https://doi.org/10.5281/zenodo.20773167) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260619_measurement-hygiene-as-a-universal-discipline-shared-patholo_v2.pdf](vendor/20260619_measurement-hygiene-as-a-universal-discipline-shared-patholo_v2.pdf) | 75,356 bytes | `b302f05b3eefdbe08790f5ae9213e10b` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773167 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
