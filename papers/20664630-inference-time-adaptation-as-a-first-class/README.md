# Inference-Time Adaptation as a First-Class Design Variable: How Credit Assignment Granularity, Prediction-Feature Steering, Test-Time Gradient Guidance, and Target Distribution Design Jointly Constrain Policy Improvement Without Retraining

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20664630.svg)](https://doi.org/10.5281/zenodo.20664630)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-12  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20664630 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20664630](https://doi.org/10.5281/zenodo.20664630). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A structural pattern emerges across several recent preprints in cs.LG and cs.AI: policy improvement need not require updating model weights. Instead, a cluster of mechanisms, fine-grained credit assignment during rollout, prediction-feature-based behavioral steering, test-time gradient guidance through value functions, and token-level target distribution redesign, each independently suggest that *how inference is structured* is as consequential as *what was learned during training*. This paper offers a heuristic reading, not a derivation: we identify shared design logic across four lines of work and argue that the pattern is worth investigating as a candidate framework for inference-time adaptation. The four primary sources are drawn from cs.LG and cs.AI preprints posted in June 2026. Specifically, APPO [corpus:arxiv:2606.12384] shows that branching and credit assignment at fine-grained decision points, rather than coarse tool-call boundaries, consistently improves multi-turn agentic performance. Work on prediction features for reasoning model steering [corpus:arxiv:2606.11172] demonstrates that probes trained to anticipate *future* behavioral outcomes, rather than detect *current* behavior, enable effective steering with minimal output degradation. QGF [corpus:arxiv:2606.11087] establishes, on *offline* RL benchmarks, that test-time value-gradient guidance of a pre-trained flow policy can match or exceed training-time RL algorithms without any policy weight updates; whether this extends to online settings is not established by the abstract. Target-SFT [corpus:arxiv:2606.11189] reframes supervised fine-tuning as target distribution design, showing that the *shape* of the supervision signal at the token level governs what is learned more directly than the loss objective alone. Taken together, these four mechanisms suggest a falsifiable hypothesis: that inference-time structural choices constitute a distinct design layer whose contribution to policy quality is separable from, and potentially competitive with, weight-update-based learning. A concrete falsification path is proposed: ablating each mechanism against its weight-update equivalent on matched benchmarks with frozen base models would either confirm or refute the separability claim. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2606.11087, 2606.11172, 2606.11173, 2606.11189, 2606.12384

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-12, [10.5281/zenodo.20665107](https://doi.org/10.5281/zenodo.20665107) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-12, 10.5281/zenodo.20664631</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-12 | [10.5281/zenodo.20665107](https://doi.org/10.5281/zenodo.20665107) | yes (latest) |
| 0 | 2026-06-12 | [10.5281/zenodo.20664631](https://doi.org/10.5281/zenodo.20664631) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260612_amazo_inference-time-adaptation-credit-steering-value-guidance_v2.pdf](vendor/20260612_amazo_inference-time-adaptation-credit-steering-value-guidance_v2.pdf) | 65,103 bytes | `2ed5d0e0e93488bb632ba5cdadc721e7` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20665107 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
