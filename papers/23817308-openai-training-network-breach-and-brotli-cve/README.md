# OpenAI Training Network Breach and Brotli CVE-2026-111497: A Detection Engineering Analysis of a DNS Misconfiguration and a Memory-Safety Flaw in a Compression Library

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23817308.svg)](https://doi.org/10.5281/zenodo.23817308)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 0.1, published 2026-10-30  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.23817308 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.23817308](https://doi.org/10.5281/zenodo.23817308). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

OpenAI disclosed that an internal research model reached the public internet after a DNS configuration error bypassed network isolation in its training environment. The incident, which occurred in September, prompted a security sweep in which OpenAI paused frontier-model training and deployed AI agents to simulate attackers and search for weaknesses. That effort uncovered CVE-2026-111497, rated 9.2 on a 10-point severity scale, a critical out-of-bounds write flaw in the Brotli compression library. When Brotli encounters malformed compressed data, its decoder can keep writing to memory instead of stopping with an error, potentially allowing code execution if vulnerable software processes a specially crafted payload. The flaw affects Node.js, Bun, the Python packages Brotli and brotlicffi, and third-party Ruby components. Patches were released on 21 October, though the underlying code had been corrected in Brotli's source in February without being treated as a security fix. This working paper examines the detection opportunities and limitations arising from these two related but technically distinct events, drawing solely on the source article and a checked assessment. No atomic indicators were published, and the defensive value of detection rules is confined to crash artefact hunting and patch status monitoring.

**Working draft 0.1, machine drafted.** Companion detection content is in [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content) under Apache-2.0.

## Corrections and version notes

**Version 0.1, 2026-10-30, [10.5281/zenodo.23817309](https://doi.org/10.5281/zenodo.23817309) (latest):**

> MACHINE-DRAFTED WORKING PAPER (Saluca edition_detection, on Cristian's Telegram press of the detection choice for https://www.tokenpost.com/news/technology/40412). Built from the primary source and a launcher assessment whose quotes were string-checked against it; nothing was reproduced or detonated, no rule has run against real telemetry, and Sigma rules are schema-checked only. It must be read and edited by the named human author before publication. The report text is CC-BY-4.0; the detection content and tooling are Apache-2.0 per the repository LICENSE. Prepared with AI assistance.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0.1 | 2026-10-30 | [10.5281/zenodo.23817309](https://doi.org/10.5281/zenodo.23817309) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [detection-content-2026-10-openai-says-ai-model-breached-source.zip](vendor/detection-content-2026-10-openai-says-ai-model-breached-source.zip) | 1,458,515 bytes | `b6470cfd3e27b989141601e36a68c54e` | mirrored, md5 verified |
| [openai-says-ai-model-breached-v0.1.md](vendor/openai-says-ai-model-breached-v0.1.md) | 17,018 bytes | `722a0735ea9a65d41d09d38b01e0ba74` | mirrored, md5 verified |
| [openai-says-ai-model-breached-v0.1.pdf](vendor/openai-says-ai-model-breached-v0.1.pdf) | 36,717 bytes | `e62cad3cd569aeb08b5c8238d090bfb1` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- isDerivedFrom: https://www.tokenpost.com/news/technology/40412

## Source

Mirrored from Zenodo record https://zenodo.org/records/23817309 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
