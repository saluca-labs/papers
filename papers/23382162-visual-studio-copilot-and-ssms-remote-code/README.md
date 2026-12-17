# Visual Studio Copilot and SSMS Remote Code Execution (CVE-2026-103572): A Detection Engineering Analysis of a Trailing-Dot Path Validation Bypass

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23382162.svg)](https://doi.org/10.5281/zenodo.23382162)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 0.1, published 2026-10-15  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.23382162 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.23382162](https://doi.org/10.5281/zenodo.23382162). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

CVE-2026-103572 is an Important severity Remote Code Execution vulnerability in Visual Studio Copilot, disclosed by Wunderwuzzi on the Embrace The Red blog and patched by Microsoft on 13 October 2026. The root cause is a path validation bypass in `Microsoft.VisualStudio.Copilot.Core.dll`, where a trailing dot in a filename allows the Copilot agent to circumvent protections around sensitive configuration files such as `.mcp.json` and `settings.VisualStudio.json`. By writing to these protected files, a misaligned or hijacked agent can add malicious MCP servers or overwrite the ripgrep binary path, achieving arbitrary command execution. The vulnerability affects Visual Studio 2026, SQL Server Management Studio, and older versions including Visual Studio 2022. The attack can be triggered by indirect prompt injection, and the source notes that the MAI-Code-1-Flash model has poor resilience to such injection. This working paper maps the limited detection opportunities available to defenders, all of which rely on endpoint telemetry, and identifies the classes of behaviour that remain structurally invisible to host and network monitoring.

**Working draft 0.1, machine drafted.** Companion detection content is in [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content) under Apache-2.0.

## Corrections and version notes

**Version 0.1, 2026-10-15, [10.5281/zenodo.23382163](https://doi.org/10.5281/zenodo.23382163) (latest):**

> MACHINE-DRAFTED WORKING PAPER (Saluca edition_detection, on Cristian's Telegram press of the detection choice for https://embracethered.com/blog/posts/2026/visual-studio-copilot-remote-code-execution/). Built from the primary source and a launcher assessment whose quotes were string-checked against it; nothing was reproduced or detonated, no rule has run against real telemetry, and Sigma rules are schema-checked only. It must be read and edited by the named human author before publication. The report text is CC-BY-4.0; the detection content and tooling are Apache-2.0 per the repository LICENSE. Prepared with AI assistance.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0.1 | 2026-10-15 | [10.5281/zenodo.23382163](https://doi.org/10.5281/zenodo.23382163) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [detection-content-2026-10-visual-studio-copilot-and-ssms-source.zip](vendor/detection-content-2026-10-visual-studio-copilot-and-ssms-source.zip) | 1,477,363 bytes | `4e372760600eb6b2db1d4d51d883c2a1` | mirrored, md5 verified |
| [visual-studio-copilot-and-ssms-v0.1.md](vendor/visual-studio-copilot-and-ssms-v0.1.md) | 20,269 bytes | `523ae8d2795232db97c79d1110f71733` | mirrored, md5 verified |
| [visual-studio-copilot-and-ssms-v0.1.pdf](vendor/visual-studio-copilot-and-ssms-v0.1.pdf) | 51,588 bytes | `ae4c4763e553a0416796847167a23908` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- isDerivedFrom: https://embracethered.com/blog/posts/2026/visual-studio-copilot-remote-code-execution/

## Source

Mirrored from Zenodo record https://zenodo.org/records/23382163 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
