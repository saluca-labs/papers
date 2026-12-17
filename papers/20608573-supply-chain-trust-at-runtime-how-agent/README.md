# Supply-Chain Trust at Runtime: How Agent Skill Injection, Inference-System Fingerprinting, Distributed Attack Evasion, and Speculative Disclosure Define a New Execution-Time Threat Topology

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20608573.svg)](https://doi.org/10.5281/zenodo.20608573)

> [!NOTE]
> This work has 3 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20608573 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20608573](https://doi.org/10.5281/zenodo.20608573). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 3 (2026-09-26) corrects a citation error in versions 1 and 2 and a false correction added in version 2, found by an independent audit and confirmed by re-checking every cited arXiv abstract. The inference-system fingerprinting findings, one of the four topics named in the title, were cited to arXiv:2605.29960; they come from arXiv:2605.29979 (Wimbauer et al., "Fingerprinting Inference Systems of Large Language Models"), which is now cited. arXiv:2605.29960 is the MemPoison memory-poisoning paper (Wang et al.); version 2 wrongly withdrew that correct attribution and published an editorial note and a citation integrity note saying it could not be verified. Both notes are deleted and the MemPoison attribution is restored. Version 3 also corrects the description of SkillSpector (a registry-side semantic scanner, not a runtime signal) and withdraws the argument that the ClawHub data show build-time and runtime signals to be orthogonal; describes the 75.8% MalSkillBench figure as a benchmark verification yield rather than an attack statistic; withdraws the unsupported claims that runtime integrity is the dominant unresolved problem and that the attacks have high success rates; corrects overstated wording about WebMCP and A2A; repairs three malformed citations of arXiv:2605.31593; and corrects the source count. The full list of corrections is at the top of the PDF, and the version 2 change log remains as an appendix with its erroneous citation paragraph marked as withdrawn. A follow-up review on the same day led to further fixes: distributed attacks are described as largely evading per-transcript monitors rather than being invisible to them, the shared structure is renamed observation before commitment (the source's term), the claim that post-hoc filtering is insufficient is limited to the speculative tool-call paper, an unsupported remark about well-aligned models is removed, and the Section 3.4 falsification test now uses a no-speculation baseline.**

Conventional software supply-chain security focuses on build-time artifacts: package hashes, signed binaries, dependency manifests. The emergence of LLM-based agentic systems introduces a parallel but distinct threat surface that operates at *runtime*, after the artifact has been delivered and before the user sees an output. This paper synthesizes five specific findings from recent cs.CR preprints to argue that runtime execution integrity is a distinct problem that build-time provenance controls do not address, and that it deserves to be treated as its own layer of agentic AI security.

The thesis, stated plainly: an attacker who cannot compromise a model's weights or a package's source code can still target the *execution context* (the inference system, the tool registry, the memory pipeline, the communication graph, and the speculative dispatch channel), and several recent preprints document such attacks evading the monitors, filters or detectors they were tested against. This is a heuristic reading that unifies mechanistically distinct attacks under a shared structural property (execution-context manipulation), not a derivation from a single formal model, and it does not claim that these attacks are uniformly successful or that this is the most important problem in agentic AI security.

The corpus sources span agent security (cs.CR), with findings drawn from: a runtime-verified benchmark of malicious agent skills in which the strongest skill-specific detector reaches 98.4% recall on code injection but collapses on prompt-injection and agent-control attacks [arXiv:2606.07131]; an inference-system fingerprinting study showing that hardware and software stack identity leaks through prompt-response deviations [arXiv:2605.29979]; a stateful monitoring study demonstrating that distributed agent attacks evade per-transcript monitors while completing hard cybersecurity tasks [arXiv:2605.31593]; a speculative tool-call privacy study showing that ghost tool calls irreversibly disclose user intent before commit [arXiv:2606.02483]; and a mid-session tool injection study identifying race-condition and lifecycle attacks in the WebMCP protocol [arXiv:2606.06387].

The primary falsification path: if a single-layer execution monitor that combines inference-deviation signatures, tool-registration provenance, and cross-account clustering achieves <1% false positive rate at >90% attack detection across all five attack classes simultaneously, the claim that these threats require *separate* runtime controls is falsified.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus; version 1 drafted 2026-06-09, version 3 revised 2026-09-26.

**Cited arXiv preprints:** 2605.29960, 2605.29979, 2605.31593, 2606.01494, 2606.01508, 2606.02240, 2606.02483, 2606.06387, 2606.07131, 2606.07150

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22980347](https://doi.org/10.5281/zenodo.22980347) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-09, 10.5281/zenodo.20609591</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-09, 10.5281/zenodo.20608574</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22980347](https://doi.org/10.5281/zenodo.22980347) | yes (latest) |
| 1 | 2026-06-09 | [10.5281/zenodo.20609591](https://doi.org/10.5281/zenodo.20609591) | no, on Zenodo |
| 0 | 2026-06-09 | [10.5281/zenodo.20608574](https://doi.org/10.5281/zenodo.20608574) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [saluca-runtime-execution-context-attacks-v3.pdf](vendor/saluca-runtime-execution-context-attacks-v3.pdf) | 79,147 bytes | `c985a3e0c37818792670baa7e748d4ee` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22980347 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
