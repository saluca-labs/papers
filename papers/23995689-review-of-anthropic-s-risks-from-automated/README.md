# Review of Anthropic's "Risks from Automated R&D" Section: A Detection Engineering Analysis of an AI Safety Policy Document

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23995689.svg)](https://doi.org/10.5281/zenodo.23995689)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 0.1, published 2026-11-06  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.23995689 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.23995689](https://doi.org/10.5281/zenodo.23995689). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

This working paper examines a document published by METR on November 5, 2026, which reviews the "Risks from automated R&D" section of Anthropic's public August 2026 Risk Report. The review was conducted as part of a high-access assessment in which Anthropic shared a private version of the report alongside extensive non-public data. METR agrees with Anthropic that catastrophic risks from models available by July 15th were low, but argues it is plausible that an early warning threshold, the 2x Acceleration Threshold, had already been crossed. The document debates benchmark methodology, counterfactual acceleration estimation, and the interpretation of capability metrics such as AECI and unnamed leading indicators. From a detection engineering standpoint, this document contains no security content. It describes no attacker behaviour, no intrusion technique, no observable adversary action, and no security telemetry. The only rule produced is a null rule confirming that no applicable detection source exists. This paper explains why the document was routed to a detection queue erroneously, what a defender cannot see from this class of material, and what limitations apply to any analysis built solely from the provided source text.

**Working draft 0.1, machine drafted.** Companion detection content is in [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content) under Apache-2.0.

## Corrections and version notes

**Version 0.1, 2026-11-06, [10.5281/zenodo.23995690](https://doi.org/10.5281/zenodo.23995690) (latest):**

> MACHINE-DRAFTED WORKING PAPER (Saluca edition_detection, on Cristian's Telegram press of the detection choice for https://metr.org/blog/2026-11-05-rd-section-anthropic-risk-report-august-2026-review/). Built from the primary source and a launcher assessment whose quotes were string-checked against it; nothing was reproduced or detonated, no rule has run against real telemetry, and Sigma rules are schema-checked only. It must be read and edited by the named human author before publication. The report text is CC-BY-4.0; the detection content and tooling are Apache-2.0 per the repository LICENSE. Prepared with AI assistance.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0.1 | 2026-11-06 | [10.5281/zenodo.23995690](https://doi.org/10.5281/zenodo.23995690) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [detection-content-2026-11-review-of-the-risks-from-autom-source.zip](vendor/detection-content-2026-11-review-of-the-risks-from-autom-source.zip) | 1,461,722 bytes | `3845791c5c72434dc8ce8c06d5c9d0f4` | mirrored, md5 verified |
| [review-of-the-risks-from-autom-v0.1.md](vendor/review-of-the-risks-from-autom-v0.1.md) | 21,501 bytes | `dfbd2a02533af984be549be3467c918a` | mirrored, md5 verified |
| [review-of-the-risks-from-autom-v0.1.pdf](vendor/review-of-the-risks-from-autom-v0.1.pdf) | 39,617 bytes | `78713ecf344b62bb31b064ca743c5841` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- isDerivedFrom: https://metr.org/blog/2026-11-05-rd-section-anthropic-risk-report-august-2026-review/

## Source

Mirrored from Zenodo record https://zenodo.org/records/23995690 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
