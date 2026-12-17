# Authorship Signals, Detectability Gradients, and Mixed-Origin Text: How Progressive Human-AI Co-Editing, Constructional Semantics, and Statistical Redundancy Jointly Reveal the Limits of Surface-Level Linguistic Attribution

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20592381.svg)](https://doi.org/10.5281/zenodo.20592381)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-08  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20592381 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20592381](https://doi.org/10.5281/zenodo.20592381). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring assumption in computational linguistics holds that authorship, whether human or AI, leaves stable, monotonically accumulating traces that surface-level detectors can reliably read. This paper challenges that assumption by synthesising findings from three converging research directions: the non-monotonic detectability patterns that emerge during progressive human-AI co-editing, the late-training emergence of rare constructional semantics in language models, and the theoretical constraints on what sparse dictionary learning can actually recover from high-dimensional text representations. The thesis is a heuristic reading, not a derivation: we argue that linguistic attribution is governed by a *detectability-structure gap*, a systematic mismatch between the distributional signals that detectors exploit and the latent organisational features (constructional, hierarchical, representational) that actually determine meaning and origin. Evidence is drawn from preprints in cs.CL and q-bio.NC. Specifically: (1) mixed-authorship intermediate documents are empirically harder to detect than either fully human or fully AI-generated endpoints, exposing non-monotonic detection patterns [corpus:arxiv:2606.06481]; (2) constructional semantics in language models emerges later in training than syntactic knowledge and is correlated with world-knowledge gains, suggesting that meaning-bearing structures are late-consolidating and distribution-dependent, a finding specific to Paired-Focus constructions as studied [corpus:arxiv:2605.31586]; (3) sparse autoencoder features extracted from neural representations satisfy optimality constraints, derived for an idealised approximation of deployed SAE architectures, that entangle hierarchical splitting, absorption, and antipodal structure, making naive feature-to-concept mappings unreliable [corpus:arxiv:2606.02385]; and (4) brain foundation models that optimise for variance-dominant fMRI signals systematically destroy third-order co-skewness, a proxy for the same kind of higher-order structure that detection systems may miss, though whether this extends to the text domain is an open empirical question [corpus:arxiv:2606.04010]. The falsification path is concrete: a detection system trained exclusively on intermediate-revision documents should close the mixed-authorship gap if and only if non-monotonicity reflects a feature-space coverage failure rather than an intrinsic property of mixed-origin text. If the gap persists after targeted training, the detectability-structure thesis is supported. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.31586, 2606.02385, 2606.04010, 2606.06481

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-08, [10.5281/zenodo.20592874](https://doi.org/10.5281/zenodo.20592874) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-08, 10.5281/zenodo.20592382</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-08 | [10.5281/zenodo.20592874](https://doi.org/10.5281/zenodo.20592874) | yes (latest) |
| 0 | 2026-06-08 | [10.5281/zenodo.20592382](https://doi.org/10.5281/zenodo.20592382) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260608_martian-manhunter_detectability-structure-gap-mixed-authorship-attribution_v2.pdf](vendor/20260608_martian-manhunter_detectability-structure-gap-mixed-authorship-attribution_v2.pdf) | 66,300 bytes | `f85ecae44c390fd11d71bb5936c826e9` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20592874 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
