# Transparency Under Denoising: How Interpretability Bottlenecks, Algebraic Dead Directions, Attention Surrogates, and Structured Inference Jointly Constrain Mechanistic Understanding of Learned Representations

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20772935.svg)](https://doi.org/10.5281/zenodo.20772935)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-20  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20772935 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20772935](https://doi.org/10.5281/zenodo.20772935). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A central challenge in deploying learned models responsibly is the gap between a model's computational process and a human-interpretable account of that process. This paper synthesizes five findings from recent cs.LG and cs.AI preprints to articulate a candidate structural pattern: mechanistic transparency in neural networks is not a single property but a decomposable, layer-wise phenomenon, and recent work across diffusion models, transformer geometry, attention head surrogates, neurosymbolic inference, and structured probabilistic reasoning each independently identifies a distinct *bottleneck* at which interpretable signal either concentrates or dissipates. We argue, as a heuristic reading, not a derivation, that these bottlenecks share a common structural signature: a low-dimensional interface between opaque computation and interpretable state, whose fidelity can be measured, approximated, or exploited without full model access. Specifically, we synthesize: (1) the token bottleneck in diffusion LM transparency [corpus:arxiv:2606.20560]; (2) the algebraic dead-direction structure in LayerNorm transformers [corpus:arxiv:2606.19491]; (3) program-synthesis surrogates for attention heads [corpus:arxiv:2606.19317]; (4) cross-attention attribution of style conditioning in speech diffusion [corpus:arxiv:2606.20532]; and (5) as a heuristic addendum, Gibbs-style structured inference over LLM conditionals [corpus:arxiv:2606.19264]. The falsification path for the central claim is explicit: if interpretable bottleneck insertion degrades downstream task performance, or if the identified dead directions do not predict generalization gaps, the structural-bottleneck hypothesis is disconfirmed. We frame this as a candidate reading of a convergent pattern, not a theorem. **Primary corpus categories:** cs.LG, cs.AI. **Preprint status:** all sources are arXiv preprints, not peer-reviewed. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.18538, 2606.19264, 2606.19317, 2606.19410, 2606.19491, 2606.20532, 2606.20547, 2606.20560

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-20, [10.5281/zenodo.20773264](https://doi.org/10.5281/zenodo.20773264) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-20, 10.5281/zenodo.20772936</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-20 | [10.5281/zenodo.20773264](https://doi.org/10.5281/zenodo.20773264) | yes (latest) |
| 0 | 2026-06-20 | [10.5281/zenodo.20772936](https://doi.org/10.5281/zenodo.20772936) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260620_amazo_interpretable-bottlenecks-transparency-localization-neural-representations_v2.pdf](vendor/20260620_amazo_interpretable-bottlenecks-transparency-localization-neural-representations_v2.pdf) | 68,019 bytes | `f455dbfcbe85f55745ceef3928584715` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20773264 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
