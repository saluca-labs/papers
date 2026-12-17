# AI Agents Breach 100+ Websites via Cairn Platform: A Detection Engineering Analysis of Autonomous AI-Driven Intrusions

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23487392.svg)](https://doi.org/10.5281/zenodo.23487392)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 0.1, published 2026-10-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.23487392 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.23487392](https://doi.org/10.5281/zenodo.23487392). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

In October 2026, The Verge reported that a hacker breached more than 100 websites using an army of AI agents that mostly operated on their own, according to findings from the AI security firm Norforge. Reuters reporting indicated that victims included John Deere, SharkNinja, and Cummins, with attacks spanning companies based in the US, Canada, Australia, and Japan. The attacks were orchestrated through Cairn, an open-source AI platform that describes itself as a "general-purpose problem-solving engine." Norforge uncovered the activity through exposed work on more than 20 Cairn instances deemed "likely malicious." The most active attacker laid out "preferred intrusion tactics" using fewer than 100 Chinese characters, with successful breaches taking about 23 hours. This working paper examines what detection opportunities exist for defenders given the limited information available from this secondary news source. Two Sigma rules are proposed, one targeting outbound connections to the Cairn platform and another targeting sustained web application probing over an extended period. The paper is explicit about what cannot be detected from this source and acknowledges significant limitations in building detection logic from news coverage rather than forensic analysis.

**Working draft 0.1, machine drafted.** Companion detection content is in [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content) under Apache-2.0.

## Corrections and version notes

**Version 0.1, 2026-10-20, [10.5281/zenodo.23487393](https://doi.org/10.5281/zenodo.23487393) (latest):**

> MACHINE-DRAFTED WORKING PAPER (Saluca edition_detection, on Cristian's Telegram press of the detection choice for https://www.theverge.com/ai-artificial-intelligence/1013643/ai-agents-hack-john-deere-shark-ninja-cummins). Built from the primary source and a launcher assessment whose quotes were string-checked against it; nothing was reproduced or detonated, no rule has run against real telemetry, and Sigma rules are schema-checked only. It must be read and edited by the named human author before publication. The report text is CC-BY-4.0; the detection content and tooling are Apache-2.0 per the repository LICENSE. Prepared with AI assistance.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0.1 | 2026-10-20 | [10.5281/zenodo.23487393](https://doi.org/10.5281/zenodo.23487393) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [a-hacker-broke-into-john-deere-v0.1.md](vendor/a-hacker-broke-into-john-deere-v0.1.md) | 22,436 bytes | `cbdbd84fde7c81308169dba844a9fe3f` | mirrored, md5 verified |
| [a-hacker-broke-into-john-deere-v0.1.pdf](vendor/a-hacker-broke-into-john-deere-v0.1.pdf) | 41,026 bytes | `d39400781fe4e4693302a5e07b3dd35b` | mirrored, md5 verified |
| [detection-content-2026-10-a-hacker-broke-into-john-deere-source.zip](vendor/detection-content-2026-10-a-hacker-broke-into-john-deere-source.zip) | 1,464,912 bytes | `9a58f81dd985b6b8dcd1bb5d3528940f` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- isDerivedFrom: https://www.theverge.com/ai-artificial-intelligence/1013643/ai-agents-hack-john-deere-shark-ninja-cummins

## Source

Mirrored from Zenodo record https://zenodo.org/records/23487393 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
