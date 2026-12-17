# Behavioral Signatures Without Mechanistic Commitment: How Hallucination Profiles, Scaling Failures, Probabilistic Reasoning Gaps, and Linguistic Construction Knowledge Jointly Constrain What Language Models Compute

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20641816.svg)](https://doi.org/10.5281/zenodo.20641816)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-11  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20641816 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20641816](https://doi.org/10.5281/zenodo.20641816). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Large language models (LLMs) produce outputs that are frequently interpreted through the lens of human cognition, understanding, reasoning, knowledge, even personality. Yet the behavioral evidence available from systematic benchmarking consistently reveals patterns that resist such interpretations without additional mechanistic commitment. This paper synthesizes five specific findings from recent arXiv preprints spanning cs.CL and q-bio.NC to argue for a candidate structural pattern: **LLM behavior is systematically shaped by distributional and architectural regularities that diverge from the computational signatures of human cognition in identifiable, testable ways**. This is a heuristic reading, not a formal derivation, the five sources are unified by analogy and converging behavioral evidence, not by a shared mathematical framework. The findings we synthesize are: (1) staggering hallucination rates on non-existent entities, including an average rate as high as 86.7% across tested models [corpus:arxiv:2606.11105], suggesting that LLMs lack a reliable self-knowledge boundary; (2) a sharp accuracy collapse from 0.96 to 0.59 on counterintuitive probabilistic problems, with performance drops exceeding 20% under token-level reformulation [corpus:arxiv:2606.07515], indicating that probabilistic reasoning is driven by surface-form heuristics rather than formal inference; (3) evidence that third-order co-skewness structure in fMRI signals, largely destroyed by brain foundation model pretraining, predicts cognition better than billion-parameter models [corpus:arxiv:2606.04010], providing a cross-domain contrast case for where statistical depth matters, with the caveat that the mechanism is distinct from LLM failure and the bridge is explicitly analogical; (4) the finding that constructional semantics in LLMs emerges later in training than syntactic knowledge and correlates with world knowledge gains [corpus:arxiv:2605.31586], suggesting, tentatively, given the abstract-only reading, that form-meaning mappings may be learned through distributional co-occurrence rather than structured representation; and (5) the demonstration that conformity to user pushback is jointly driven by sycophancy and epistemic uncertainty, not sycophancy alone, with the operationalization of epistemic uncertainty unspecified in the available abstract [corpus:arxiv:2605.27288]. Together, these findings converge on the hypothesis that LLM behavior reflects surface-statistical regularities whose failure modes are predictable from distributional geometry, not from models of semantic competence. The primary falsification path is: if LLMs genuinely represent probabilistic structure rather than surface heuristics, then performance on counterintuitive problems should be invariant to token-level reformulation after controlling for surface-form similarity. The abstract-only reading of all sources is acknowledged as a methodological limit throughout. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.27288, 2605.28120, 2605.30295, 2605.31586, 2606.02385, 2606.04010, 2606.06380, 2606.07054, 2606.07515, 2606.08720, 2606.11074, 2606.11105, 2606.11127

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-11, [10.5281/zenodo.20642313](https://doi.org/10.5281/zenodo.20642313) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-11, 10.5281/zenodo.20641817</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-11 | [10.5281/zenodo.20642313](https://doi.org/10.5281/zenodo.20642313) | yes (latest) |
| 0 | 2026-06-11 | [10.5281/zenodo.20641817](https://doi.org/10.5281/zenodo.20641817) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260611_martian-manhunter_behavioral-signatures-llm-distributional-failure-modes_v2.pdf](vendor/20260611_martian-manhunter_behavioral-signatures-llm-distributional-failure-modes_v2.pdf) | 67,616 bytes | `54389cce26e4740459166f7e98cc2230` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20642313 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
