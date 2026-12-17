# UAT-11985: A Detection Engineering Analysis of AI-Assisted Event Lures Delivering Real-Time Google AitM Phishing

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23380384.svg)](https://doi.org/10.5281/zenodo.23380384)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 0.1, published 2026-10-15  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.23380384 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.23380384](https://doi.org/10.5281/zenodo.23380384). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Cisco Talos published a threat spotlight on 8 October 2026 documenting an advanced persistent threat spear-phishing campaign tracked as UAT-11985, targeting individuals affiliated with Taiwan research organisations. The campaign combined AI-assisted content generation, institutional impersonation, QR code phishing, and a real-time adversary-in-the-middle phishing kit impersonating Google authentication pages. The threat actor fabricated sender identities purporting to represent the Taiwan European Union Centre, the NCCU Institute of International Relations, and the Taiwan Research Institute, using legitimate public event information as cover. The phishing kit employed a dual-channel architecture using HTTP POST for credential exfiltration and WebSocket for real-time command and control, enabling the interception of credentials and multi-factor authentication challenges. Talos assessed with moderate confidence that the kit's user interface was originally developed in Simplified Chinese and later adapted for Traditional Chinese and English. This working paper translates the observable behaviours described in the source into detection opportunities mapped to four Sigma rules, identifies what remains invisible to network and email defenders, and notes the limitations of a pack built solely from a published writeup without access to underlying telemetry or live infrastructure.

**Working draft 0.1, machine drafted.** Companion detection content is in [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content) under Apache-2.0.

## Corrections and version notes

**Version 0.1, 2026-10-15, [10.5281/zenodo.23380385](https://doi.org/10.5281/zenodo.23380385) (latest):**

> MACHINE-DRAFTED WORKING PAPER (Saluca edition_detection, on Cristian's Telegram press of the detection choice for https://blog.talosintelligence.com/uat-11985/). Built from the primary source and a launcher assessment whose quotes were string-checked against it; nothing was reproduced or detonated, no rule has run against real telemetry, and Sigma rules are schema-checked only. It must be read and edited by the named human author before publication. The report text is CC-BY-4.0; the detection content and tooling are Apache-2.0 per the repository LICENSE. Prepared with AI assistance.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0.1 | 2026-10-15 | [10.5281/zenodo.23380385](https://doi.org/10.5281/zenodo.23380385) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [detection-content-2026-10-uat-11985-ai-assisted-event-lu-source.zip](vendor/detection-content-2026-10-uat-11985-ai-assisted-event-lu-source.zip) | 1,473,761 bytes | `d28615bf58165a5aa85a349e76921cdf` | mirrored, md5 verified |
| [uat-11985-ai-assisted-event-lu-v0.1.md](vendor/uat-11985-ai-assisted-event-lu-v0.1.md) | 21,385 bytes | `4111dd53e2c66a57efad7f13c7d92213` | mirrored, md5 verified |
| [uat-11985-ai-assisted-event-lu-v0.1.pdf](vendor/uat-11985-ai-assisted-event-lu-v0.1.pdf) | 48,255 bytes | `6c96e6ee20cce38592935fe8a7810782` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- isDerivedFrom: https://blog.talosintelligence.com/uat-11985/

## Source

Mirrored from Zenodo record https://zenodo.org/records/23380385 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
