# The Coordination Substrate: A Detection Engineering Analysis of the September 2026 Unit 42 Agentic Intrusion, and Why Provider-Egress Detection Fails Against Borrowed Inference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22678061.svg)](https://doi.org/10.5281/zenodo.22678061)

> [!IMPORTANT]
> **Corrected.** The latest version (1.0) carries a correction notice from the author, quoted under [Corrections and version notes](#corrections-and-version-notes). This work has 1 version; cite the concept DOI to always reach the corrected text.

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 1.0, published 2026-09-09  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.22678061 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.22678061](https://doi.org/10.5281/zenodo.22678061). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

A detection engineering analysis of the AI-assisted intrusion published by Unit 42 on 2 September 2026, in which an unattributed ransom-motivated actor ran orchestrated LLM agents through more than fifty MITRE ATT&CK techniques in under ten hours against an enterprise running its own AI services, ending by using stolen cloud keys to repurpose the victim's own inference endpoints as post-compromise infrastructure.

**The paper names two structural causes.** The first is the **coordination substrate**. A single agent needs no coordination artifacts because its state is its context window; several agents do, because they do not share one. State that has to cross a process or session boundary is externalised, and in both published multi-agent corpora it was externalised to the filesystem: 1,395 files in a 160 MB workspace with lettered sub-agents and per-wave after-action reporting in the July 2026 Taiwan campaign, and structured Markdown files passing information between agents and sessions, paired asset folders and interpreter caches in this one. The two incidents share no operator, victim, motive, continent or indicator. The artifact class is their only overlap, and it is argued to be a consequence of multi-agent architecture rather than an implementation habit.

The second is **borrowed inference**: an attacker who compromises an estate operating AI workloads inherits its inference capability along with its data and compute, and that inference is indistinguishable from the estate's own by every network-layer control the estate owns. **Section 5 is a published correction to the authors' own prior work.** The provider-egress rules shipped as Tier 1 in 10.5281/zenodo.22033405 produce silence against this phase, because the destination sits inside the victim tenancy, allowlisted by construction and reached with a valid credential. The failure mode was anticipated in that paper's limitations and the mechanism was mis-specified: it was expected to arrive through operators self-hosting open-weight models, and it arrived in the next disclosed incident through operators using the victim's. The transferable lesson is that a detection keyed on a destination fails the moment the attacker acquires a legitimate instance of that destination, and that keying on identity does not have that failure mode.

**Section 3 argues that convergence is not confirmation.** Unit 42's hunt guidance names bursty API requests, rapid 401 to 200 transitions, parallel authentications and sudden model usage from unexpected identities, which is recognisably the tempo model published thirteen days earlier in 10.5281/zenodo.22033405. Unit 42 published no interval data, no request rates and no latency measurements, so their list is guidance rather than telemetry, and the earlier paper's first falsification condition remains open. The paper argues explicitly that a third party citing both sources would count two independent confirmations of a tempo signature where there are zero.

Detections are ranked by durability rather than ease. Sections state what the class makes undetectable, including that the substrate is invisible whenever the agents execute outside the victim estate, which is roughly half the published corpus; what actually found the intrusion, which for the fourth consecutive paper in this series is not the defender's detection stack; four conditions that would falsify the argument; and what the authors are explicitly not claiming, including that Unit 42 corroborated the tempo model and that the two incidents share an operator.

Companion detection content covering Sigma, KQL and SPL is published at [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content) under Apache-2.0.

## Corrections and version notes

**Version 1.0, 2026-09-09, [10.5281/zenodo.22678062](https://doi.org/10.5281/zenodo.22678062) (latest):**

> NOT YET DEPOSITED. This metadata is prepared and the deposit is left for the human author, per the standing gate that no agent creates or publishes a Zenodo deposit. Fourth in the consolidated series of detection engineering analyses from Saluca Labs published alongside the saluca-labs/detection-content repository. Each analysis is deposited separately with its own DOI; the detection content for all campaigns is consolidated in one repository. Report text is CC-BY-4.0; detection content and tooling are Apache-2.0 per the repository LICENSE. CORRECTION NOTICE: section 5 corrects a claim published by the same authors in 10.5281/zenodo.22033405, whose provider-egress rules were shipped as Tier 1 and produce silence against the borrowed-inference phase described here. The correction narrows the earlier claim rather than retracting it: those rules remain correct for the case they describe. DOI VERIFICATION: the related_identifiers above are concept DOIs. They could not be re-verified on 2026-09-08 because zenodo.org returned HTTP 504 to both the API and a browser-agent fetch; they were re-verified live on 2026-09-09 once the service recovered. 10.5281/zenodo.22033405, 10.5281/zenodo.22314504 and 10.5281/zenodo.21770780 each return a record whose conceptdoi equals the cited identifier, confirming all three are concept rather than version DOIs. 10.5281/zenodo.21880001 is also confirmed as the Borrowed Trust concept DOI, cross-checked from record 21880002 which reports it as its conceptdoi, and it resolves through doi.org; note that unlike the other three its bare record endpoints return 410 and 404 on the Zenodo API and website respectively, so verify it through doi.org or through its version record rather than by fetching the concept id directly. PROVENANCE: built from Unit 42's public account of 2 September 2026 and Dream's account of the July 2026 Taiwan campaign. The authors had no victim telemetry, no samples, no forensic artifacts and no contact with either affected organisation, reproduced nothing and detonated nothing. No rule in the companion package has been executed against telemetry from either incident; KQL and SPL are authored and not executed, and Sigma is schema-validated only. ATT&CK and ATLAS mappings are inferred; neither source supplied one. Prepared with AI assistance (Anthropic Claude). The coordination substrate synthesis, the borrowed inference naming, the convergence argument, the durability rankings, the falsification criteria and the limitations are authored and reviewed by the named human author, who is responsible for the claims.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1.0 | 2026-09-09 | [10.5281/zenodo.22678062](https://doi.org/10.5281/zenodo.22678062) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [coordination-substrate-v1.0.md](vendor/coordination-substrate-v1.0.md) | 23,075 bytes | `d832f441a094ecee4a4d9e1801b2a221` | mirrored, md5 verified |
| [coordination-substrate-v1.0.pdf](vendor/coordination-substrate-v1.0.pdf) | 66,741 bytes | `d75ebe754e2991c1a03ee13caf74d7a3` | mirrored, md5 verified |
| [detection-content-2026-09-coordination-substrate-source.zip](vendor/detection-content-2026-09-coordination-substrate-source.zip) | 349,784 bytes | `a50216c320e5839da2c98e2aae6db770` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- isNewVersionOf: https://doi.org/10.5281/zenodo.22033405
- references: https://doi.org/10.5281/zenodo.22314504
- references: https://doi.org/10.5281/zenodo.21770780
- references: https://doi.org/10.5281/zenodo.21880001
- isDerivedFrom: https://unit42.paloaltonetworks.com/ai-assisted-cyber-attack-inside-a-unit-42-investigation/

## Source

Mirrored from Zenodo record https://zenodo.org/records/22678062 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
