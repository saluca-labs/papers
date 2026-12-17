# Bearer Authorship: A Detection Engineering Analysis of Stolen Developer Tokens Against Source Repositories, and Why the Evidence Can Expire Before the Incident Is Found

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24691333.svg)](https://doi.org/10.5281/zenodo.24691333)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 1.0, published 2026-11-30  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.24691333 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.24691333](https://doi.org/10.5281/zenodo.24691333). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

A detection engineering analysis of a class of intrusion: a developer or CI token, already stolen, used to read and write source repositories on GitHub. The current hook is SAP's reported GitHub incident of late November 2026, for which SAP has confirmed only "suspicious activity" and no technical account exists. The analysis therefore rests on five incidents whose own accounts carry forensic detail: Grafana Labs' May 2026 post-incident review, Aikido's November 2026 research on the wfx-loot campaign, the 2025 tj-actions and reviewdog compromise, the 2025 Nx "s1ngularity" compromise, and Salesloft's 2025 GitHub access.

It names the structural cause **bearer authorship**: a bearer token makes whoever holds it the author of record, so nothing in the platform's telemetry distinguishes the owner, a thief, a script or an AI agent using the same token. Consequences: detection must be behavioural; whether an AI agent was involved, at SAP or anywhere in this class, cannot be settled from GitHub's logs; and credential rotation judged by inventory can be wrong, as Grafana's own review states ("We missed one.").

Detections are ranked by whether they watch something the attacker must do. Writes to the build and release path rank first; per-token repository breadth second, with the documented caveat that Enterprise Cloud keeps Git events for seven days through the REST API and streaming is not retroactive. The paper states what this class makes undetectable, what actually found each incident (in no primary was it the victim's own GitHub audit telemetry), what would falsify the argument, and what the authors are not claiming, including that SAP was breached as reported or that AI agents were or were not involved.

Companion detection content (Sigma, KQL, SPL) is in [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content), campaign 2026-11-stolen-token-repo-write, under Apache-2.0.

## Corrections and version notes

**Version 1.0, 2026-11-30, [10.5281/zenodo.24691334](https://doi.org/10.5281/zenodo.24691334) (latest):**

> Working paper. The text is CC-BY-4.0; the detection content and tooling are Apache-2.0 per the repository LICENSE. Current to 30 November 2026. PROVENANCE: SAP facts are SAP statements to the press or reporting, labelled at point of use; Der Spiegel's article body (paywalled) was not read; Salesloft's primary could not be retrieved and is quoted via SecurityWeek. The authors had no victim forensic artifacts, reproduced nothing and detonated nothing. Sigma is syntax-validated (sigma-cli 4.1.0); KQL and SPL are authored and not executed; no rule has been run against GitHub audit data. One platform claim is untested: whether deleting a workflow run removes its creation event from the audit log; the P3 ranking is conditional on it. Related identifier 10.5281/zenodo.21770780 is a CONCEPT DOI, verified against the Zenodo API on 2026-11-30. Prepared with AI assistance (Anthropic Claude); two cases discussed name Claude, which the paper discloses. The analysis, ranking, falsification criteria and limitations are authored and reviewed by the named human author, who is responsible for the claims.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1.0 | 2026-11-30 | [10.5281/zenodo.24691334](https://doi.org/10.5281/zenodo.24691334) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [bearer-authorship-v1.0.md](vendor/bearer-authorship-v1.0.md) | 25,151 bytes | `8e0c7a690e15bade13262c1704b40cf2` | mirrored, md5 verified |
| [bearer-authorship-v1.0.pdf](vendor/bearer-authorship-v1.0.pdf) | 66,721 bytes | `aaae8e51e85edaff4b92ef9b74ee9ef5` | mirrored, md5 verified |
| [detection-content-2026-11-stolen-token-repo-write-source.zip](vendor/detection-content-2026-11-stolen-token-repo-write-source.zip) | 1,746,722 bytes | `7410ab3c6b11b4fe62bc74b81c2b21e9` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content
- https://github.com/nrwl/nx

Other related identifiers on the record:

- references: https://doi.org/10.5281/zenodo.21770780
- references: https://grafana.com/blog/post-incident-review-for-tanstack-npm-supply-chain-ransom-incident/

## Source

Mirrored from Zenodo record https://zenodo.org/records/24691334 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
