# ARTEX and Agentic Offensive Frameworks: A Detection Engineering Analysis of Machine-Speed Intrusion Activity

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23874600.svg)](https://doi.org/10.5281/zenodo.23874600)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 0.1, published 2026-11-02  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.23874600 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.23874600](https://doi.org/10.5281/zenodo.23874600). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Between late August 2026 and October 2026, Google Threat Intelligence Group and Mandiant observed multiple threat actors weaponising open-source, multi-agent pentesting frameworks, principally ARTEX, to conduct highly automated intrusions across the attack lifecycle. ARTEX, originally developed by the GitHub user Autumn-27 and written in Go with an embedded Next.js web console, abstracts the attack lifecycle across six specialised sub-agents that leverage APIs from frontier and open source models to translate high-level tactical goals into actionable machine commands. The intrusions are notable not for novel techniques but for their compressed execution velocity. The underlying mechanics, including compromised credentials, SQL injection, Kerberoasting, DCSync and Pass-the-Hash, remain standard adversary tradecraft. The defensive challenge lies in detecting the execution pattern and velocity rather than the individual techniques. This working paper maps the observable behavioural patterns documented in the source to four Sigma detection rules covering probe file creation, account creation with ArtexProbe naming conventions, rapid webshell deployment via MySQL general log poisoning, and high-volume web directory fuzzing. It also identifies what remains invisible to defenders, including the LLM orchestration layer itself, and notes the limitations of detections built on burst timing when adversaries may soon trade velocity for stealth.

**Working draft 0.1, machine drafted.** Companion detection content is in [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content) under Apache-2.0.

## Corrections and version notes

**Version 0.1, 2026-11-02, [10.5281/zenodo.23874601](https://doi.org/10.5281/zenodo.23874601) (latest):**

> MACHINE-DRAFTED WORKING PAPER (Saluca edition_detection, on Cristian's Telegram press of the detection choice for https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks/). Built from the primary source and a launcher assessment whose quotes were string-checked against it; nothing was reproduced or detonated, no rule has run against real telemetry, and Sigma rules are schema-checked only. It must be read and edited by the named human author before publication. The report text is CC-BY-4.0; the detection content and tooling are Apache-2.0 per the repository LICENSE. Prepared with AI assistance.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0.1 | 2026-11-02 | [10.5281/zenodo.23874601](https://doi.org/10.5281/zenodo.23874601) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [artex-and-friends-enter-agenti-v0.1.md](vendor/artex-and-friends-enter-agenti-v0.1.md) | 28,196 bytes | `b23a490f86bffe000b7b593bc7b65ad5` | mirrored, md5 verified |
| [artex-and-friends-enter-agenti-v0.1.pdf](vendor/artex-and-friends-enter-agenti-v0.1.pdf) | 45,042 bytes | `fa89be7e17b61c1aff3f8a2b02576517` | mirrored, md5 verified |
| [detection-content-2026-11-artex-and-friends-enter-agenti-source.zip](vendor/detection-content-2026-11-artex-and-friends-enter-agenti-source.zip) | 1,473,765 bytes | `ad6660134a20ab5103684eeb62190eea` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- isDerivedFrom: https://cloud.google.com/blog/topics/threat-intelligence/artex-and-friends-enter-agentic-offensive-frameworks/

## Source

Mirrored from Zenodo record https://zenodo.org/records/23874601 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
