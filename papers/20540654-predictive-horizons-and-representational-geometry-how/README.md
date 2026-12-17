# Predictive Horizons and Representational Geometry: How Temporal Depth, Behavioral Regime, and Substrate-Independent Structure Co-Organize Internal Representations Across Biological and Artificial Systems

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20540654.svg)](https://doi.org/10.5281/zenodo.20540654)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-04  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20540654 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20540654](https://doi.org/10.5281/zenodo.20540654). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A structural pattern worth investigating has emerged across several recent preprints spanning computational neuroscience (q-bio.NC) and language modeling (cs.CL): the *temporal depth* of a predictive objective, how far ahead a system predicts, and at what granularity, appears to co-determine the geometric organization of the internal representations that system develops. This is a heuristic reading, not a formal derivation; the papers cited do not share a single mathematical framework, but they do converge on a family of related empirical findings that invite a unified interpretive lens. We synthesize six to eight specific findings: (1) successor representations trained on natural language with variable temporal horizons spontaneously produce syntactic and semantic geometric organization whose character depends systematically on horizon length [corpus:arxiv:2605.24585]; (2) exploratory behavioral regimes, which implicitly extend effective predictive horizon, yield more spatially organized and transition-preserving latent geometries in maze-navigating agents [corpus:arxiv:2605.27929]; (3) digital twins of mouse V1 that predict neural responses more accurately exhibit flatter eigenspectra, higher-dimensional, less dominated by a few modes, suggesting that representational geometry is diagnostic of model quality beyond accuracy alone [corpus:arxiv:2605.23122]; (4) event segmentation and metastable neural dynamics are argued to constitute the same phenomenon at different levels of description, with a spatio-temporally nested hierarchy of timescales [corpus:arxiv:2605.31473], a connection we treat as analogical rather than mechanistic (see §3 and Weakly-Connected Addendum); (5) sparse autoencoder decomposition of LLM layers reveals that semantic features alone recover ~94% of peak brain-encoding performance, and that these features map onto cortical topography with spatial specificity [corpus:arxiv:2605.23035]; (6) efficient coding under resource constraints theoretically drives neural systems toward criticality, providing a normative account of why temporal and spatial correlation structure takes the form it does, though the derivation is for Gaussian population coding models and has not been formally extended to transformer architectures [corpus:arxiv:2605.22598]; (7) maximum-entropy network connectivity, constrained by task requirements rather than by a specific learning algorithm, predicts the emergence of functionally specialized neuron populations whose diversity scales with context number, with the derivation specific to 2-layer feed-forward networks [corpus:arxiv:2605.25607]. The falsification path for the central claim, that predictive horizon is a primary organizer of representational geometry, is concrete: train matched architectures on the same corpus with identical capacity but systematically varied horizon lengths, then measure eigenspectrum flatness, syntactic decodability, and cortical alignment as a function of horizon. If geometry varies non-monotonically with horizon independently of accuracy, the hypothesis is supported; if geometry tracks accuracy alone, it is refuted. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.22598, 2605.23032, 2605.23035, 2605.23122, 2605.24585, 2605.25214, 2605.25607, 2605.26551, 2605.27929, 2605.28693, 2605.28710, 2605.28740, 2605.28773, 2605.30295, 2605.30315, 2605.30882, 2605.31473, 2606.01311, 2606.02544, 2606.02559

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-04, [10.5281/zenodo.20541090](https://doi.org/10.5281/zenodo.20541090) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-04, 10.5281/zenodo.20540655</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-04 | [10.5281/zenodo.20541090](https://doi.org/10.5281/zenodo.20541090) | yes (latest) |
| 0 | 2026-06-04 | [10.5281/zenodo.20540655](https://doi.org/10.5281/zenodo.20540655) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260604_martian-manhunter_predictive-horizon-representational-geometry-cross-domain_v2.pdf](vendor/20260604_martian-manhunter_predictive-horizon-representational-geometry-cross-domain_v2.pdf) | 76,567 bytes | `ba15ac300692f80624c3d380702c7815` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20541090 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
