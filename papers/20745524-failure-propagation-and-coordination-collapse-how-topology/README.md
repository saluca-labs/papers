# Failure Propagation and Coordination Collapse: How Topology, Censorship, and Entropy Shape Reliability in Multi-Agent AI Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20745524.svg)](https://doi.org/10.5281/zenodo.20745524)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20745524 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20745524](https://doi.org/10.5281/zenodo.20745524). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

This version removes reliance on a withdrawn source. CONCAT ([arXiv:2605.29612](https://arxiv.org/abs/2605.29612)), cited in section 3.5 as a practical instance of the communication-efficiency tradeoff, has been withdrawn by its authors, who write: "We identified a potential issue in the repeated-run evaluation of our method that may have caused unintended prompt overlap across runs and affected the reported results. We therefore withdraw the manuscript for further investigation and re-evaluation." Its reported figures have been removed, it is no longer used as evidence, and section 3.5 now rests on two sources rather than three. This correction was found by an automated check and confirmed by hand; this version has not had a full claim-by-claim audit.

Multi-agent AI systems are increasingly deployed in production environments, yet the mechanisms governing their collective failure remain poorly characterised. This paper synthesises seven findings from recent cs.MA, cs.DC, and cs.NI preprints to argue a **candidate structural thesis**: reliability in multi-agent systems is not a property of individual agents but emerges from the interaction of three co-determining factors, graph topology, feedback censorship, and entropy accumulation, and interventions that ignore any one factor are structurally incomplete. This is explicitly a **heuristic reading** that unifies sources by shared coordination-pattern logic rather than by a common formal derivation; readers should treat the synthesis as a hypothesis for investigation rather than a proof.

The corpus spans formal reliability modelling of agent networks via density-evolution machinery [arXiv:2606.18121](https://arxiv.org/abs/2606.18121), entropy-driven degradation dynamics in production multi-agent systems [arXiv:2606.18065](https://arxiv.org/abs/2606.18065), the Braess paradox in network security orchestration [arXiv:2606.17987](https://arxiv.org/abs/2606.17987), censored-feedback coordination costs [arXiv:2605.27076](https://arxiv.org/abs/2605.27076), communication delay robustness [arXiv:2605.26286](https://arxiv.org/abs/2605.26286), the consistency illusion in multi-agent debate [arXiv:2606.08457](https://arxiv.org/abs/2606.08457), and deliberative consensus degradation in oracle resolution [arXiv:2605.30802](https://arxiv.org/abs/2605.30802). Together these sources describe a failure landscape with three distinct layers: structural propagation thresholds (graph-level), identifiability collapse under censored feedback (coordination-level), and entropy-driven drift toward disorder (system-level). A railway traffic paper [arXiv:2606.13068](https://arxiv.org/abs/2606.13068) provides suggestive but domain-distant evidence on topology-density tradeoffs and is treated separately in a weakly-connected addendum rather than as primary evidence.

The falsification path for the central thesis is concrete: if an intervention that simultaneously controls topology density, feedback observability, and entropy rate does *not* outperform interventions targeting any single factor, the three-factor model is not predictive and should be abandoned. No fabricated benchmarks are used; all numerical claims are drawn directly from the cited abstracts.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-18, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981456](https://doi.org/10.5281/zenodo.22981456) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-18, 10.5281/zenodo.20745826</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-18, 10.5281/zenodo.20745525</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981456](https://doi.org/10.5281/zenodo.22981456) | yes (latest) |
| 1 | 2026-06-18 | [10.5281/zenodo.20745826](https://doi.org/10.5281/zenodo.20745826) | no, on Zenodo |
| 0 | 2026-06-18 | [10.5281/zenodo.20745525](https://doi.org/10.5281/zenodo.20745525) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_failure-propagation-and-coordination-collapse-how-topology-censorship_v3.pdf](vendor/20260926_failure-propagation-and-coordination-collapse-how-topology-censorship_v3.pdf) | 75,240 bytes | `ed215d0f7c18e8baeb78d8496881c9bb` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981456 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
