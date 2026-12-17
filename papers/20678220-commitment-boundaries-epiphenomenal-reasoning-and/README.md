# Commitment Boundaries, Epiphenomenal Reasoning, and Calibration Collapse: How Chain-of-Thought Structure, Uncertainty Decomposition, Phase Transitions in Attention, and Intrinsic Reward Geometry Jointly Constrain What Inference-Time Computation Actually Buys

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20678220.svg)](https://doi.org/10.5281/zenodo.20678220)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-13  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20678220 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20678220](https://doi.org/10.5281/zenodo.20678220). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A growing industry consensus treats inference-time computation, longer chain-of-thought traces, multi-agent debate, test-time scaling, as an unambiguous resource: more compute buys better answers. This paper argues, on the basis of five specific findings from recent cs.AI, cs.LG, and stat.ML preprints, that this consensus is underspecified in at least three mechanistically distinct ways. First, a substantial fraction of chain-of-thought (CoT) steps may be *epiphenomenal*, occurring after a model has already committed to an answer, which means that scaling trace length buys verbosity, not necessarily deliberation [corpus:arxiv:2606.13603]. Second, the standard taxonomy of uncertainty used to motivate additional data collection or computation is internally inconsistent: the canonical measure of epistemic uncertainty (mutual information) can assign maximal uncertainty to quantities that no additional data can reduce, making "collect more" prescriptions formally ungrounded [corpus:arxiv:2606.12646]. Third, the capability for in-context learning itself emerges through a sharp first-order phase transition in attention weight structure in a controlled single-layer setting, suggesting, though not formally establishing for multi-layer models, that the value of inference-time compute may be discontinuous across a training-data threshold rather than smoothly increasing [corpus:arxiv:2606.12058]. Fourth, multi-agent systems, a popular inference-time scaling strategy, consistently underperform single-agent chain-of-thought with self-consistency on standard benchmarks despite order-of-magnitude cost increases, with the gap attributed by the authors to architectural rather than compute factors [corpus:arxiv:2606.13003]. Fifth, intrinsic reward signals based on compression progress can be made Goodhart-resistant through a sealed-audit telescoping construction, providing a concrete formal template for what "credible" inference-time signals may require [corpus:arxiv:2606.11417]. Together these findings suggest a candidate structural pattern: inference-time compute may deliver more reliable gains when the underlying attention mechanism has crossed its phase transition, the uncertainty being resolved is genuinely sample-reducible, and the reward signal guiding computation is audit-sealed against self-gaming. Each claim is accompanied by a concrete falsification path. This is a heuristic reading across related but formally distinct results, not a derivation from a shared formalism; the cross-domain bridges are analogies named as such, not mechanistic proofs. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.11417, 2606.12058, 2606.12646, 2606.13003, 2606.13576, 2606.13591, 2606.13603

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-13, [10.5281/zenodo.20678583](https://doi.org/10.5281/zenodo.20678583) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-13, 10.5281/zenodo.20678221</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-13 | [10.5281/zenodo.20678583](https://doi.org/10.5281/zenodo.20678583) | yes (latest) |
| 0 | 2026-06-13 | [10.5281/zenodo.20678221](https://doi.org/10.5281/zenodo.20678221) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260613_amazo_inference-time-compute-commitment-boundaries-uncertainty-phase-transitions_v2.pdf](vendor/20260613_amazo_inference-time-compute-commitment-boundaries-uncertainty-phase-transitions_v2.pdf) | 70,973 bytes | `714b433a67937c5bfd8d2cabfa4663d4` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20678583 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
