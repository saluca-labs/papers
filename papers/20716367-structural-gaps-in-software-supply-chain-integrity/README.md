# Structural Gaps in Software Supply Chain Integrity: How Credential Leakage Patterns, SBOM Blind Spots, Numeric Format Divergence, Undefined Behavior Prevalence, and Type-System Enforcement Jointly Expose a Candidate Framework for Deployment-Time Correctness Failures

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20716367.svg)](https://doi.org/10.5281/zenodo.20716367)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-16  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20716367 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20716367](https://doi.org/10.5281/zenodo.20716367). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Software deployed at scale carries a class of correctness failure that is neither a runtime crash nor a logic bug in the traditional sense: it is a structural gap between what the build system, package manager, numeric runtime, or type system promises and what actually executes at deployment time. This paper synthesizes five findings from recent cs.SE, cs.PL, and cs.AR preprints to argue that these gaps share a common anatomy, they arise at *representation boundaries* where one layer of the stack hands off an artifact to the next without a shared, machine-checkable contract for what that artifact contains or means. The five findings are: (1) LLM API credentials leak in 63% of a filtered 444-app iOS dataset because mobile apps cross a trust boundary with no enforcement layer [corpus:arxiv:2606.12212]; (2) SBOM generators disagree on what a "component" is, producing blind spots across all five evaluated tools and six languages [corpus:arxiv:2606.02442]; (3) an 84-format numeric catalog reveals that ML hardware formats diverge silently at bit-exact boundaries, with divergences documented against ml_dtypes 0.5.4 [corpus:arxiv:2606.09686]; (4) 59 desktop tasks on a Linux distribution triggered nearly 11,000 unique undefined-behavior warnings from 32 programs, the majority in the Mesa graphics library [corpus:arxiv:2606.12064]; and (5) an affine-typed Rust crate demonstrates that non-bypassable budget enforcement catches delegation-fanout races at compile time that asyncio misses 30/30 times at runtime [corpus:arxiv:2606.04056]. A sixth source from cs.PL is treated as a weakly connected addendum throughout this paper: the Clef compiler's fixed-point scaffolding [corpus:arxiv:2606.02854] illustrates the positive case, what it looks like when a compilation pipeline does carry structure through every lowering stage, but its claims are architectural rather than empirical, and it is cited only to illustrate the design space, not to provide empirical support for the thesis. The thesis is a heuristic reading, not a derivation: these five studies do not share a formal structure, but they do share a measurable pattern. The falsification path for the overarching claim is a controlled experiment that instruments a single deployment pipeline, build, package, numeric conversion, runtime, measures boundary-contract coverage, and tests whether that coverage predicts observed failure rates better than component-count or lines-of-code proxies, with a pre-specified minimum effect size of r ≥ 0.3 (medium, Cohen's conventions) to distinguish signal from noise. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.02442, 2606.02854, 2606.04056, 2606.09686, 2606.09800, 2606.11076, 2606.11117, 2606.12064, 2606.12212

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-16, [10.5281/zenodo.20716791](https://doi.org/10.5281/zenodo.20716791) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-16, 10.5281/zenodo.20716368</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-16 | [10.5281/zenodo.20716791](https://doi.org/10.5281/zenodo.20716791) | yes (latest) |
| 0 | 2026-06-16 | [10.5281/zenodo.20716368](https://doi.org/10.5281/zenodo.20716368) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260616_speedy_deployment-time-correctness-representation-boundary-failures_v2.pdf](vendor/20260616_speedy_deployment-time-correctness-representation-boundary-failures_v2.pdf) | 74,183 bytes | `85637ce26fcbe49bb6ca95a4d1075faf` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20716791 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
