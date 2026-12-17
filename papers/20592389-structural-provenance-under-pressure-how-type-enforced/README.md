# Structural Provenance Under Pressure: How Type-Enforced Ownership, Trace-Guided Repair, and Lifecycle Governance Converge on a Single Software Integrity Problem

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20592389.svg)](https://doi.org/10.5281/zenodo.20592389)

> [!NOTE]
> This work has 3 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20592389 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20592389](https://doi.org/10.5281/zenodo.20592389). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 3 (2026-09-26).** Version 3 corrects points found by an independent audit of version 2 and by a second review of the corrected draft, plus one further point found while re-checking sources. (1) Affine types permit use at most once, not "exactly once". (2) The token-budget paper ([arXiv:2606.04056](https://arxiv.org/abs/2606.04056)) reports that three disciplined alternatives also stay under the cap, 0/30. Its claim is non-bypassability under operator error, not that affine ownership is the only fix, and Section 3.1 now says so. (3) Delegated credentials and retry counters are labelled as this synthesis's extrapolation beyond the token-budget catalog. (4) Task-level monitoring before structural monitoring is described with the source's own words, "may be infeasible", on a synthetic testbed ([arXiv:2606.02494](https://arxiv.org/abs/2606.02494)). The headline sentence no longer says provenance must come "before reliability can be measured at all". (5) The outdated HarnessFix note is replaced: the current arXiv version of [arXiv:2606.06324](https://arxiv.org/abs/2606.06324) reports improvements of 6.3% to 18.4%. (6) The claim that SBOM ambiguity makes downstream provenance claims "structurally unsound" is now labelled as this synthesis's own argument, not a finding of [arXiv:2606.02442](https://arxiv.org/abs/2606.02442). (7) HarnessMutation ([arXiv:2605.27328](https://arxiv.org/abs/2605.27328)) has a reference implementation but no empirical evaluation, and the text now says so. (8) All five primary sources are cs.SE, the SBOM study evaluates five tools, and a misread phrase in the topology addendum is corrected. An internal reference to earlier team syntheses was removed, and the file has a neutral name. The thesis is unchanged. The full list of corrections is at the top of the PDF.

Version 2 was revised in response to an external structural review and an automated critique pass; its change log is kept as the "Response to Review" appendix in the PDF.

Modern software systems (whether agentic pipelines, compiled language runtimes, or supply-chain artifacts) share a structural problem that is rarely named as such: *provenance*, the ability to trace every live capability, cost-bearing token, or deployed component back to a validated origin, and to invalidate it when that origin is no longer trustworthy. This paper synthesises five findings from recent cs.SE and cs.PL preprints into the thesis that provenance enforcement is not a policy concern layered on top of working systems, but a *structural property* that must be encoded at the type, trace, or governance layer. One source suggests why this comes early: while structural defects dominate, task-level error detection "may be infeasible" [arXiv:2606.02494](https://arxiv.org/abs/2606.02494). The argument is a **heuristic reading, not a derivation**: the five papers address distinct mechanisms, but each identifies a failure mode that can be characterised as a live capability whose origin has been lost or whose validity has not been checked, and each proposes a remedy that pushes provenance enforcement earlier in the stack. Whether the provenance framing is the correct organising concept is an empirical question; the synthesis is offered as a candidate reading, not a settled conclusion.

Specifically: affine type ownership makes budget delegation non-bypassable at compile time [arXiv:2606.04056](https://arxiv.org/abs/2606.04056); a trace intermediate representation localises harness failures to the layer that caused them rather than the task output that revealed them [arXiv:2606.06324](https://arxiv.org/abs/2606.06324); a hypernetwork adapter architecture encodes repository state as a versioned, updatable artifact rather than a context-length side-channel [arXiv:2606.06492](https://arxiv.org/abs/2606.06492); a governed mutation framework proposes (at a conceptual level, without reported empirical evaluation) that artifact lifecycle be formalised so that runtime adaptation is bounded, auditable, and rollback-capable [arXiv:2605.27328](https://arxiv.org/abs/2605.27328); and SBOM tooling analysis shows that component identity itself is underspecified [arXiv:2606.02442](https://arxiv.org/abs/2606.02442). This synthesis argues, as its own construction rather than a finding of that paper, that this ambiguity undermines any downstream provenance claim built on component identity.

The falsification path is concrete: for each claim, a regression suite or benchmark already exists (RepoPeftBench, SWE-Bench Verified, Terminal-Bench 2.0) or can be constructed from the described failure taxonomy; provenance-unaware baselines should exhibit the failure modes predicted by the taxonomy at measurable rates.

Primary category: cs.SE for all five primary sources; one of them [arXiv:2606.04056](https://arxiv.org/abs/2606.04056) is cross-listed in cs.PL. Corpus size considered: 14 papers; five retained as primary sources, one retained as supporting evidence, one placed in a weakly-connected addendum; reasons for all decisions stated in the Selection Process subsection.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-08, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**Cited arXiv preprints:** [arXiv:2605.21337](https://arxiv.org/abs/2605.21337), [arXiv:2605.27328](https://arxiv.org/abs/2605.27328), [arXiv:2605.27332](https://arxiv.org/abs/2605.27332), [arXiv:2605.29490](https://arxiv.org/abs/2605.29490), [arXiv:2605.31004](https://arxiv.org/abs/2605.31004), [arXiv:2605.31389](https://arxiv.org/abs/2605.31389), [arXiv:2605.31520](https://arxiv.org/abs/2605.31520), [arXiv:2606.01490](https://arxiv.org/abs/2606.01490), [arXiv:2606.02442](https://arxiv.org/abs/2606.02442), [arXiv:2606.02494](https://arxiv.org/abs/2606.02494), [arXiv:2606.02854](https://arxiv.org/abs/2606.02854), [arXiv:2606.04056](https://arxiv.org/abs/2606.04056), [arXiv:2606.06324](https://arxiv.org/abs/2606.06324), [arXiv:2606.06492](https://arxiv.org/abs/2606.06492)

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981341](https://doi.org/10.5281/zenodo.22981341) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-08, 10.5281/zenodo.20592878</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-08, 10.5281/zenodo.20592390</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981341](https://doi.org/10.5281/zenodo.22981341) | yes (latest) |
| 1 | 2026-06-08 | [10.5281/zenodo.20592878](https://doi.org/10.5281/zenodo.20592878) | no, on Zenodo |
| 0 | 2026-06-08 | [10.5281/zenodo.20592390](https://doi.org/10.5281/zenodo.20592390) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [saluca-structural-provenance-v3.pdf](vendor/saluca-structural-provenance-v3.pdf) | 82,884 bytes | `2ee062e06169a95bed565ef10e49134b` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981341 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
