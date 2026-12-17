# Complexity as Curriculum: A Critical Cross-Domain Survey of Ordering Signals in Metaheuristic Optimization, Algorithmic Information Theory, and Distributed Learning

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20773270.svg)](https://doi.org/10.5281/zenodo.20773270)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20773270 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20773270](https://doi.org/10.5281/zenodo.20773270). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Three active research areas, metaheuristic optimization, algorithmic information theory applied to networks, and distributed machine learning, each grapple with a structurally related but domain-specific problem: how should a search or learning process order or prioritise its engagement with the solution space over time? This paper offers a *heuristic reading* of findings from these domains, identifying candidate points of contact while rigorously marking the boundaries of what the primary sources actually support. We establish that metaheuristic algorithms exhibit a well-documented trajectory from diversification to intensification that is not equivalent to curriculum learning's easy-to-hard sequencing, though both involve time-varying engagement with the search space. We show that Standish's (2011) information-theoretic complexity measure for networks correlates with structural properties such as link count and real-world versus random network distinctions, making it a candidate, though empirically unvalidated, ordering signal for graph-structured learning tasks; the measure is defined for the specific prefix-free representation language used in that work and its properties under alternative encodings are not established by the cited sources. We document that gradient compression in distributed SGD achieves communication efficiency through magnitude-based prioritisation, a mechanism distinct from curriculum design; the cited source addresses Byzantine-resilient SGD in a specific heterogeneous-data setting and its findings should not be generalised beyond that scope without further evidence. We note that quantum curriculum learning (Tran et al., arXiv:2407.02419v4) foregrounds resource efficiency as a learning dimension. Finally, we survey the meta-mathematical research programme on bounded arithmetic as a self-contained contribution without overreaching into AI analogies unsupported by the sources. Throughout, we flag which cross-domain analogies are tempting but ungrounded, and we label the overall synthesis explicitly as a heuristic reading rather than a formal derivation. All cited sources are arXiv preprints and should be treated as unreviewed unless independently corroborated.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 0911.3482v5, 1003.1599v2, 2005.07866v1, 2407.02419v4, 2503.12687v1, 2504.04416v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-20, [10.5281/zenodo.20773271](https://doi.org/10.5281/zenodo.20773271) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-20 | [10.5281/zenodo.20773271](https://doi.org/10.5281/zenodo.20773271) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260620_complexity-as-curriculum-a-critical-cross-domain-survey-of-o_v2.pdf](vendor/20260620_complexity-as-curriculum-a-critical-cross-domain-survey-of-o_v2.pdf) | 76,138 bytes | `f78f5ede65c252efd89f2cabfb9f5ae9` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773271 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
