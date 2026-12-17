# Evaluation Dimensions as Structural Primitives: How Decompilation, Agentic Monitoring, and Smart-Contract Verification Independently Converge on Multi-Axis Quality Decomposition

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20540668.svg)](https://doi.org/10.5281/zenodo.20540668)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-04  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20540668 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20540668](https://doi.org/10.5281/zenodo.20540668). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring structural pattern appears independently across three distinct software-engineering subdomains in the recent arXiv corpus: when a system's output is evaluated along only a single axis, that axis systematically misreports quality in ways that are empirically measurable and practically consequential. Binary decompilation research demonstrates that readability, recompilability, and functionality are orthogonal, optimising for readability yields the lowest functionality, and cross-decompiler variation at the functional level is 20× larger than cross-LLM variation [corpus:arxiv:2605.29490]. Agentic-system monitoring research demonstrates that within-run, cross-run, and structural monitoring scopes surface categorically different failure types, injected task-level errors are reported as indistinguishable from clean baselines when structural defects are present [corpus:arxiv:2606.02494]. Smart-contract credential-leakage detection demonstrates that binary classification of secrets versus non-secrets fails to distinguish genuine credentials from placeholders, and that making placeholder credentials a first-class third category improves F1 from 54% to 81% on that category [corpus:arxiv:2605.31520]. This paper argues, as a heuristic reading rather than a formal derivation, that these three findings share a common structural diagnosis: single-axis evaluation creates masking, where the dominant signal in one dimension suppresses diagnostic information in another. The falsification path is concrete: for any proposed single-axis quality metric in software engineering, a controlled experiment that holds the metric constant while varying a second axis should produce measurable divergence in downstream outcomes. We draw supporting context from multi-agent topology experiments [corpus:arxiv:2606.01490] to show that the masking problem is not isolated to evaluation methodology but also appears in tool-chain design. The SBOM tooling gap study [corpus:arxiv:2606.02442] is discussed separately as a weakly-connected analogy rather than a primary instance of the pattern. Sources are drawn from cs.SE and cs.PL preprints from May–June 2026; all are v1 preprints and have not been peer-reviewed. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.27328, 2605.27332, 2605.29490, 2605.31004, 2605.31389, 2605.31520, 2606.01490, 2606.02442, 2606.02494

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-04, [10.5281/zenodo.20541102](https://doi.org/10.5281/zenodo.20541102) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-04, 10.5281/zenodo.20540669</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-04 | [10.5281/zenodo.20541102](https://doi.org/10.5281/zenodo.20541102) | yes (latest) |
| 0 | 2026-06-04 | [10.5281/zenodo.20540669](https://doi.org/10.5281/zenodo.20540669) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260604_speedy_evaluation-axis-masking-software-quality-decomposition_v2.pdf](vendor/20260604_speedy_evaluation-axis-masking-software-quality-decomposition_v2.pdf) | 64,417 bytes | `e3411b5a0474c447866ed54fc424e15b` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20541102 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
