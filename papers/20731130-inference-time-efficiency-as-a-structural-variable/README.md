# Inference-Time Efficiency as a Structural Variable: How Commitment Boundaries, KV Cache Economics, Speculative Verification, Reward-Channel Addiction, and Deliberative Hybridization Jointly Constrain the Design Space of Scalable Language Model Deployment

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20731130.svg)](https://doi.org/10.5281/zenodo.20731130)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-17  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20731130 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20731130](https://doi.org/10.5281/zenodo.20731130). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A growing body of recent work, drawn primarily from cs.AI and cs.LG, converges on findings that have not yet been articulated, to our knowledge, as a unified design constraint: the *inference-time regime* of a deployed language model is not a fixed property of its architecture but a variable shaped by at least five interacting mechanisms, the location of the model's internal commitment boundary, the economics of key-value (KV) cache reuse, the acceptance dynamics of speculative verification, the behavioral distortions introduced by visible reward channels, and the performance gains available from deliberative hybridization with smaller planning modules. This paper synthesizes five specific findings from the recent arXiv corpus into a candidate framework we call *Inference-Time Structural Efficiency* (ITSE). The synthesis is a heuristic reading, not a derivation: the five mechanisms share vocabulary (compute budget, trajectory length, decision quality) but do not yet share a common formalism, and the cross-domain bridges between them are argued by structural analogy rather than demonstrated equivalence. Our central hypothesis is that these mechanisms are not independent levers but interact in ways that can either amplify or undermine one another, for example, early-exit at the commitment boundary reduces the token budget available for KV reuse amortization, while reward-channel addiction can corrupt the behavioral signal that deliberative planners rely on. Each claim is paired with a concrete falsification path. The primary falsification test for the overall framework is a controlled ablation study that independently varies commitment-boundary depth, cache reuse fraction, speculative draft acceptance rate, reward-channel visibility, and deliberative invocation frequency, measuring whether the joint effect on downstream task performance is additive or exhibits significant interaction terms. If the interaction terms are negligible, the five mechanisms are independent and the ITSE framing is not productive. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.13361v1, 2606.13426v1, 2606.13603v1, 2606.13604v1, 2606.14923v1, 2606.15964v1, 2606.16694v1, 2606.16914v1, 2606.16920v1, 2606.16933v1, 2606.16939v1, 2606.16995v1, 2606.17005v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-17, [10.5281/zenodo.20731624](https://doi.org/10.5281/zenodo.20731624) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-17, 10.5281/zenodo.20731131</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-17 | [10.5281/zenodo.20731624](https://doi.org/10.5281/zenodo.20731624) | yes (latest) |
| 0 | 2026-06-17 | [10.5281/zenodo.20731131](https://doi.org/10.5281/zenodo.20731131) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260617_amazo_inference-time-structural-efficiency-language-models_v2.pdf](vendor/20260617_amazo_inference-time-structural-efficiency-language-models_v2.pdf) | 73,186 bytes | `f726ab5074b5bd48f2b91bc1f4107274` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20731624 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
