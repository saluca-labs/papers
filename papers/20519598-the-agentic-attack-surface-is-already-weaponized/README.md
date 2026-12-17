# The Agentic Attack Surface Is Already Weaponized: A Synthesis of Concurrent Threats Against LLM-Driven Pipelines

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20519598.svg)](https://doi.org/10.5281/zenodo.20519598)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-03  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20519598 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20519598](https://doi.org/10.5281/zenodo.20519598). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

The agentic AI stack, LLMs orchestrating tools, memory, skills, and inter-agent communication, has accumulated a threat surface that is broader, more persistent, and more difficult to instrument than the chat-model threat surface it is displacing. This paper synthesizes eight specific findings from the recent arXiv corpus to argue a single, falsifiable thesis: **the dominant security failure mode in deployed agentic systems is not model-level jailbreak but architectural trust-boundary collapse, where attacker-controlled content injected at one layer persists, propagates, or amplifies across layers that were never designed to distrust it.** The corpus sources span four primary categories: (1) agentic attack primitives, prompt injection, skill poisoning, memory poisoning, and multi-agent coordination attacks; (2) detection and defense mechanisms, stateful monitors, agent guards, and access-control frameworks; (3) infrastructure-layer threats, supply-chain attacks on watermarking PRNGs, LoRA adapter backdoors, and token-billing fraud; and (4) benchmark methodology, attack-success-rate measurement, consistency studies, and overeager-behavior elicitation. The falsification path for the central thesis is: if a comprehensive deployment study found that model-level safety alignment (refusal rates, RLHF) reliably contained the attack classes described here without architectural instrumentation, the thesis would be falsified. No such study exists in the corpus; the evidence runs in the opposite direction. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.28071, 2605.28122, 2605.28588, 2605.28632, 2605.29178, 2605.29960, 2605.30040, 2605.30096, 2605.30189, 2605.30883, 2605.31042, 2605.31593, 2606.01494, 2606.01508, 2606.01567, 2606.02240

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-03, [10.5281/zenodo.20520087](https://doi.org/10.5281/zenodo.20520087) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20519599</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-03 | [10.5281/zenodo.20520087](https://doi.org/10.5281/zenodo.20520087) | yes (latest) |
| 0 | 2026-06-03 | [10.5281/zenodo.20519599](https://doi.org/10.5281/zenodo.20519599) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260602_black-lightning_agentic-attack-surface-trust-boundary-collapse_v2.pdf](vendor/20260602_black-lightning_agentic-attack-surface-trust-boundary-collapse_v2.pdf) | 62,220 bytes | `22c09a609917131f9297ecdc8318fa6e` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20520087 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
