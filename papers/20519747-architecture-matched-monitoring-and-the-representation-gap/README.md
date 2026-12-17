# Architecture-Matched Monitoring and the Representation Gap: Why VLA Failure Signatures, Perception Encoding, and Safety Certification Must Be Co-Designed

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20519747.svg)](https://doi.org/10.5281/zenodo.20519747)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20519747 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20519747](https://doi.org/10.5281/zenodo.20519747). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Vision-Language-Action (VLA) models are increasingly deployed as the cognitive core of physical robots, yet their failure modes, perceptual representations, and runtime safety mechanisms are almost universally designed and evaluated in isolation. This paper synthesises five to seven specific findings from recent robotics, human-computer interaction, and systems-control preprints to argue a single defensible thesis: **the gap between a VLA's internal representational structure and the monitoring or certification apparatus placed around it is itself a primary source of deployment fragility, not a secondary concern to be patched post hoc.** We advance this thesis as a heuristic reading of the evidence, not a formal derivation; the cited findings are consistent with the thesis but do not uniquely entail it. We draw on empirical evidence that VLA architectures produce architecture-specific failure signatures at the motor-command level [corpus:arxiv:2605.28726], that visual encoders trained without dynamics awareness leave motion understanding to downstream policies that then fail under distribution shift [corpus:arxiv:2605.30350], that fine-grained language supervision reshapes policy behaviour in ways coarse goal-level data cannot [corpus:arxiv:2605.27284], that belief-space safety filters require explicit conformal-prediction certification to handle inference error [corpus:arxiv:2606.02562], and that world-task factorisation provides a principled structural decomposition that could, subject to hardware validation, align these concerns [corpus:arxiv:2606.02027]. Secondary evidence from swarm fault-tolerance [corpus:arxiv:2606.01970] and in-flight reinforcement learning [corpus:arxiv:2606.01478] is used narrowly to bound the latency budget available to any monitoring approach; the structural analogy between those multi-agent contexts and single-robot VLA deployment is argued explicitly in the Discussion rather than assumed. The falsification path is concrete: if architecture-matched monitors do not outperform generic monitors on held-out hardware trials, or if dynamics-aware encoders do not reduce out-of-distribution failure rates beyond what coarse encoders achieve with domain randomisation, the co-design thesis collapses to a restatement of the obvious. We close by identifying the structural conditions under which co-design is tractable and where it currently is not. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.27284, 2605.28726, 2605.29677, 2605.30326, 2605.30350, 2606.01478, 2606.01597, 2606.01970, 2606.02027, 2606.02562

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20520122](https://doi.org/10.5281/zenodo.20520122) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20519748</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20520122](https://doi.org/10.5281/zenodo.20520122) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20519748](https://doi.org/10.5281/zenodo.20519748) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260602_cyborg_vla-architecture-matched-monitoring-representation-safety-codesign_v2.pdf](vendor/20260602_cyborg_vla-architecture-matched-monitoring-representation-safety-codesign_v2.pdf) | 72,754 bytes | `db4d99b1c1fa72c39fde06b890c01257` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20520122 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
