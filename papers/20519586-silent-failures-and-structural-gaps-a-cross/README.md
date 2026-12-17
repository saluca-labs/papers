# Silent Failures and Structural Gaps: A Cross-Domain Framework for Evaluation Rigor in Large-Model Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20519586.svg)](https://doi.org/10.5281/zenodo.20519586)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20519586 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20519586](https://doi.org/10.5281/zenodo.20519586). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Large-model systems are evaluated at multiple layers, statistical, algorithmic, systems, and behavioral, yet each layer's evaluation methodology has been developed largely in isolation. This paper identifies a shared structural pattern across these layers: evaluations that are locally valid but globally misleading. Drawing on recent preprints spanning federated learning, LLM inference, causal inference, high-dimensional statistics, latent reasoning, and multi-agent coherence, we offer a *heuristic reading* that a common pattern recurs: a system or estimator satisfies its local objective (loss reduction, throughput, oracle test passage, component-level coherence) while concealing a deeper failure that only manifests at a different scale, composition, or distribution shift. We call this the **local-validity trap**. Specifically, we synthesize evidence that (1) oracle-based testing may miss semantically incorrect but symptom-reducing fixes in AI-assisted development; (2) component-level probabilistic coherence does not guarantee joint coherence in multi-agent LLM systems; (3) measurement error silently biases high-dimensional regression even when penalized estimators converge; (4) asynchronous pipeline parallelism bounds staleness locally but may accumulate convergence error globally; and (5) contribution metrics in federated learning should track optimization trajectories rather than static snapshots to avoid misattribution. We propose that evaluation rigor for large-model systems may benefit from explicit cross-scale consistency checks, analogous to structural constraints studied in the algorithmic and statistical literatures, and outline candidate design principles for building such checks into system pipelines. The "local-validity trap" framing is introduced here as an organizing heuristic; it is not a term used in any cited source, and the cross-domain structural analogy is asserted on the basis of shared vocabulary rather than shared mechanism. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.29566v1, 2605.29639v1, 2605.29664v1, 2605.29740v1, 2605.29944v1, 2605.30075v1, 2605.30113v1, 2605.30153v1, 2605.30158v1, 2605.30319v1, 2605.30321v1, 2605.30327v1, 2605.30335v1, 2605.30336v1, 2605.30341v1, 2605.30343v1, 2605.30353v1

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20520079](https://doi.org/10.5281/zenodo.20520079) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20519587</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20520079](https://doi.org/10.5281/zenodo.20520079) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20519587](https://doi.org/10.5281/zenodo.20519587) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260529_silent-failures-and-structural-gaps-a-cross-domain-framework_v2.pdf](vendor/20260529_silent-failures-and-structural-gaps-a-cross-domain-framework_v2.pdf) | 85,837 bytes | `ec1f9220e3b44fc067c2f5d795efa3df` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20520079 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
