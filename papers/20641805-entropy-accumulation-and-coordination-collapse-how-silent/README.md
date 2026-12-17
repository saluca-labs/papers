# Entropy Accumulation and Coordination Collapse: How Silent Failure, Communication Inefficiency, Deliberation Pathology, and Censored Feedback Jointly Define a Degradation Topology in Multi-Agent LLM Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20641805.svg)](https://doi.org/10.5281/zenodo.20641805)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20641805 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20641805](https://doi.org/10.5281/zenodo.20641805). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**This version removes a result from a withdrawn preprint. Version 2 listed CONCAT ([arXiv:2605.29612](https://arxiv.org/abs/2605.29612)) and its "up to 2.02x efficiency gains" among the architectural interventions that report substantial improvements, in the section on what the synthesis does not imply. On 2026-09-22 the authors withdrew that manuscript, writing: "We identified a potential issue in the repeated-run evaluation of our method that may have caused unintended prompt overlap across runs and affected the reported results. We therefore withdraw the manuscript for further investigation and re-evaluation". The figure is removed and the withdrawal is recorded in the text; nothing else in the synthesis relied on CONCAT, and the thesis is unchanged. Typographic dashes are removed, Greek letters and the entropy growth formula now render in the PDF, and the file carries a neutral name. The abstract below is unchanged apart from punctuation. The problem was found by an automated check and confirmed by hand against arXiv; this version has not had a full claim-by-claim audit.**

Multi-agent LLM systems are increasingly deployed in consequential settings, network diagnostics, clinical reasoning, financial oracles, robotic control, yet their failure modes remain poorly characterised at the system level. This paper advances a candidate structural reading: that degradation in multi-agent LLM systems is not primarily a function of individual model quality but emerges from the interaction of four compounding mechanisms operating across the coordination stack. We identify these as (1) entropy accumulation from intrinsic agent properties that grow monotonically with interaction rounds, (2) communication inefficiency arising from redundant token generation and poorly structured information exchange, (3) deliberation pathology in which consensus mechanisms propagate rather than correct errors, and (4) censored feedback that prevents agents from distinguishing coordination failure from stochastic task failure. Drawing on findings from cs.MA and cs.DC preprints, we argue, as a heuristic reading, not a formal derivation, that these four mechanisms occupy distinct layers of the coordination stack but interact in ways that make system-level degradation substantially harder to diagnose than any single-layer failure. The thesis generates concrete falsification paths: the entropy growth rate α should be measurable and architecture-dependent; communication efficiency gains should be separable from accuracy gains in ablation; deliberation accuracy should correlate negatively with inter-model error correlation; and censored-feedback regret should decompose into structural-search and statistical-monitoring terms with distinct scaling behaviours. We argue that treating these mechanisms as jointly constitutive of a degradation topology, rather than as independent bugs, motivates a candidate class of system-level monitoring primitives. The abstract reports empirical findings from the cited preprints; whether the interaction effects generalise beyond the specific architectures and benchmarks studied is open. All cited papers are arXiv preprints and have not been peer-reviewed; findings should be treated as preliminary.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-11, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981448](https://doi.org/10.5281/zenodo.22981448) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-11, 10.5281/zenodo.20642301</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-11, 10.5281/zenodo.20641806</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981448](https://doi.org/10.5281/zenodo.22981448) | yes (latest) |
| 1 | 2026-06-11 | [10.5281/zenodo.20642301](https://doi.org/10.5281/zenodo.20642301) | no, on Zenodo |
| 0 | 2026-06-11 | [10.5281/zenodo.20641806](https://doi.org/10.5281/zenodo.20641806) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_entropy-accumulation-and-coordination-collapse-how-silent-failure_v3.pdf](vendor/20260926_entropy-accumulation-and-coordination-collapse-how-silent-failure_v3.pdf) | 80,523 bytes | `7a96465d2810856b07cfb34d8fdee29d` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981448 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
