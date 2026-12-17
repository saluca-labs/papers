# Ambient Authority at the Controller: A Detection Engineering Analysis of the July 2026 Iranian-Affiliated Water-Sector PLC Campaign

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21752845.svg)](https://doi.org/10.5281/zenodo.21752845)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** not stated, published 2026-08-02  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.21752845 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.21752845](https://doi.org/10.5281/zenodo.21752845). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Between roughly 26 and 27 July 2026, an actor tracked as CyberAv3ngers, assessed by the United States intelligence community to be directed by Iran's IRGC Cyber-Electronic Command, ran a coordinated intrusion set against internet-exposed programmable logic controllers (PLCs) at United States drinking-water and wastewater utilities, affecting more than thirty municipal systems in Minnesota before spreading to Michigan and at least five further states. Unlike the group's 2023 Unitronics campaign, the 2026 activity manipulated controller program logic, Add-On Instructions, and alarm parameters to disable safety-shutdown behavior, producing loss of monitoring and control and, in some cases, pressure loss and localized flooding. The benign safety outcome was contingent on human operators noticing the tamper and reverting, not on the control system refusing an unsafe command.

This report converts the CISA/FBI/EPA joint advisory AA26-097A and the public forensic picture into detection-engineering guidance. It contributes a 22-entry detection catalog and a 21-item control checklist, each mapped to MITRE ATT&CK for ICS, ranked by evasion resistance and proximity to physical impact, with Sigma, Suricata/Snort, and Zeek logic included. It argues that the root enabler is a general anti-pattern, fused ambient authority: the co-location of standing reachability and standing capability on a single asset, with no per-action policy mediating writes and no tamper-evident record of them, and that the same anti-pattern and the same governing controls (deny-by-default per-action policy, cryptographic identity, tamper-evident logging) apply to autonomous AI agents holding ambient authority over connected tools. The report contains only defensive material and no exploitation guidance.

**AI disclosure.** Prepared by the Saluca Agentic AI Research Team with Cristian Ruvalcaba as human author and editor, consistent with prior Saluca Labs publications.

*This analysis is independent and is not endorsed by CISA, the FBI, the EPA, Rockwell Automation, Schneider Electric, Siemens, or any party named in it. Attribution to Iran is a United States intelligence-community assessment, not an adjudicated fact, and the incident is still developing.*

## Corrections and version notes

**Version 0, 2026-08-02, [10.5281/zenodo.21752846](https://doi.org/10.5281/zenodo.21752846) (latest):**

> Companion to the Saluca Labs report 'Machine-Speed Intrusion' (Zenodo, DOI 10.5281/zenodo.21686547). Defensive material only; no exploitation guidance. Incident analysis current to 2026-08-01. The deposit file is a single combined whitepaper (Markdown and PDF).

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-08-02 | [10.5281/zenodo.21752846](https://doi.org/10.5281/zenodo.21752846) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [ambient-authority-at-the-controller-v1.0.md](vendor/ambient-authority-at-the-controller-v1.0.md) | 28,144 bytes | `5877d98b1ff8dd27f3f59c3e82e494a7` | mirrored, md5 verified |
| [ambient-authority-at-the-controller-v1.0.pdf](vendor/ambient-authority-at-the-controller-v1.0.pdf) | 75,677 bytes | `f0dab332127b8931743ab20ba3b87fed` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Other related identifiers on the record:

- references: https://doi.org/10.5281/zenodo.21686547
- references: https://www.cisa.gov/news-events/cybersecurity-advisories/aa26-097a
- references: https://attack.mitre.org/groups/G1027/

## Source

Mirrored from Zenodo record https://zenodo.org/records/21752846 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
