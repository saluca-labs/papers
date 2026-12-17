# Verification Without Ground Truth: How Oracle Weakness, Post-Hoc Selection Failure, Behavioral Fingerprinting, and Structural Monitoring Jointly Expose a Candidate Framework for Agent Output Trustworthiness

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20745544.svg)](https://doi.org/10.5281/zenodo.20745544)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-18  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20745544 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20745544](https://doi.org/10.5281/zenodo.20745544). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

A recurring pattern across recent software engineering and programming-language research is that verification signals for AI-generated code and agent behavior are systematically weaker than they appear. This paper synthesizes six findings from the cs.SE and cs.PL corpus to argue, as a heuristic reading, not a derivation, that agent output trustworthiness faces a structural measurement problem: the instruments used to assess correctness (test oracle presence, post-hoc selection operators, benchmark pass rates, merge-rate proxies, and structural monitors) each suffer from a distinct failure mode that, taken together, constitute a layered gap between observed signal and actual verification strength. The specific findings are: (1) 80.2% of agent-authored test patches contain weak or no explicit oracle signals, so test-file presence substantially overestimates verification [corpus:arxiv:2606.18168]; (2) under a leakage-free, matched-compute protocol, 26 post-hoc selection and repair operators fail to improve over Best-of-N on held-out accuracy, due to a coverage wall, a capability scissors, and a near-empty consensus trap [corpus:arxiv:2606.16999]; (3) coding agents are identifiable by behavioral fingerprints at 85.7% accuracy, and distilled model pairs show Jensen-Shannon divergence of ~0.25, half the distance between unrelated pairs, suggesting (as an inference from the JSD finding, not a directly reported result) that benchmark scores may conflate procedural diversity with capability [corpus:arxiv:2606.16988]; (4) structural defects in agentic systems mask task-level error signals, making task-level monitoring unreliable until integration defects are resolved, based on Stage 1 synthetic-testbed evidence [corpus:arxiv:2606.02494]; (5) a self-evolving agent framework (Socratic-SWE) reaches 50.40% on SWE-bench Verified by reusing failure traces, demonstrating that the failure signal itself is a tractable training substrate [corpus:arxiv:2606.07412]; and (6) agent harness flaws, not model capability, are often the proximate cause of trajectory failures, and trace-guided repair of harness layers yields benchmark gains over initial harnesses on multiple held-out benchmarks [corpus:arxiv:2606.06324]. The falsification path for the central thesis is concrete: construct a benchmark where oracle strength, post-hoc operator type, agent behavioral fingerprint, and structural monitor scope are all independently varied and crossed; if agent accuracy is orthogonal to oracle strength and operator type after controlling for fingerprint, the layered-gap thesis is wrong. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.29490, 2606.01490, 2606.02442, 2606.02494, 2606.06324, 2606.07314, 2606.07412, 2606.09686, 2606.16988, 2606.16999, 2606.18168

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-18, [10.5281/zenodo.20745849](https://doi.org/10.5281/zenodo.20745849) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-18, 10.5281/zenodo.20745545</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-18 | [10.5281/zenodo.20745849](https://doi.org/10.5281/zenodo.20745849) | yes (latest) |
| 0 | 2026-06-18 | [10.5281/zenodo.20745545](https://doi.org/10.5281/zenodo.20745545) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260618_speedy_verification-signal-weakness-agent-code-trustworthiness_v2.pdf](vendor/20260618_speedy_verification-signal-weakness-agent-code-trustworthiness_v2.pdf) | 70,032 bytes | `799ee5d114fde3b9a0ed1c8299db13ff` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20745849 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
