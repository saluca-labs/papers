# Storm-3358 ARTEX Abuse: A Detection Engineering Analysis of Agentic AI-Driven Intrusions Against the Financial Sector

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24040219.svg)](https://doi.org/10.5281/zenodo.24040219)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 0.1, published 2026-11-07  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.24040219 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.24040219](https://doi.org/10.5281/zenodo.24040219). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

In October 2026, the financially motivated threat actor Storm-3358 began targeting organisations in the financial sector using the agentic AI offensive framework ARTEX. Microsoft Threat Intelligence tracks Storm-3358 as a Cambodia-based intrusion cluster that primarily targets financial organisations in Southeast Asia, alongside a smaller number of large financial organisations globally. The actor used ARTEX in combination with conventional automated tools to scan internet-connected systems, exploit security flaws including anonymous file upload and server-side request forgery, and install open-source remote access trojans including WISP, vshell, and AdaptixC2. ARTEX agents leveraged common utilities such as netcat and curl to download these RATs to compromised systems, and used web shells for persistence on compromised web servers. This working paper translates the behavioural patterns described in the Microsoft Security Blog publication into concrete detection opportunities, each tied to a Sigma rule, and identifies the classes of activity that remain invisible to defenders. The analysis covers network connections to published IOC infrastructure, curl-based file downloads, shell execution spawned by PHP processes, and executable permission modifications on downloaded files. It also addresses the limitations of IP-based detection given the actor's use of proxies and VPNs, and the challenge of distinguishing agentic AI tooling from legitimate administrative automation.

**Working draft 0.1, machine drafted.** Companion detection content is in [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content) under Apache-2.0.

## Corrections and version notes

**Version 0.1, 2026-11-07, [10.5281/zenodo.24040220](https://doi.org/10.5281/zenodo.24040220) (latest):**

> MACHINE-DRAFTED WORKING PAPER (Saluca edition_detection, on Cristian's Telegram press of the detection choice for https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/). Built from the primary source and a launcher assessment whose quotes were string-checked against it; nothing was reproduced or detonated, no rule has run against real telemetry, and Sigma rules are schema-checked only. It must be read and edited by the named human author before publication. The report text is CC-BY-4.0; the detection content and tooling are Apache-2.0 per the repository LICENSE. Prepared with AI assistance.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0.1 | 2026-11-07 | [10.5281/zenodo.24040220](https://doi.org/10.5281/zenodo.24040220) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [artex-abuse-expands-as-cybercr-v0.1.md](vendor/artex-abuse-expands-as-cybercr-v0.1.md) | 20,840 bytes | `a86bdbac713a167f55e6f9b78dadc519` | mirrored, md5 verified |
| [artex-abuse-expands-as-cybercr-v0.1.pdf](vendor/artex-abuse-expands-as-cybercr-v0.1.pdf) | 42,544 bytes | `fe8678c47ba9cf319aae9c6629d9707b` | mirrored, md5 verified |
| [detection-content-2026-11-artex-abuse-expands-as-cybercr-source.zip](vendor/detection-content-2026-11-artex-abuse-expands-as-cybercr-source.zip) | 1,468,714 bytes | `1bdb68779c0cfa4d05987be3a6ee3730` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- isDerivedFrom: https://www.microsoft.com/en-us/security/blog/2026/11/06/artex-abuse-expands-as-cybercriminals-target-financial-sector/

## Source

Mirrored from Zenodo record https://zenodo.org/records/24040220 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
