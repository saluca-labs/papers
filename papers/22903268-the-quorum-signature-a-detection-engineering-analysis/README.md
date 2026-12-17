# The Quorum Signature: A Detection Engineering Analysis of CLOSEDQUORUM, and Why the Best Signal in LLM-Tasked Command and Control Is Scheduled to Disappear

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22903268.svg)](https://doi.org/10.5281/zenodo.22903268)

> [!IMPORTANT]
> **Corrected.** The latest version (1.1) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 2 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 1.1, published 2026-10-07  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.22903268 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.22903268](https://doi.org/10.5281/zenodo.22903268). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 1.1 (7 October 2026) is an erratum.** Version 1.0 said that version 1.1 of *Detection Without Indicators* (concept DOI 10.5281/zenodo.21770780) withdrew agent narration as a detection surface. It did not. It narrowed it: the detections that test narration against ground truth (C1 and C3) were kept, C2 was demoted from alert to hunt, and C5 was added, which bars a monitor from treating narration as exculpatory context. The sentence is corrected in this abstract and in section 5, and a dated note at the top of the paper says what changed and why. The vendor figures (about 1% and about 50%, Anthropic, 9 September 2026) and everything else in the paper are unchanged.

A detection engineering analysis of **CLOSEDQUORUM**, disclosed by Ryan Fetterman of Cisco Talos on 22 September 2026: a 16.4 MB Go implant for Windows with **no command-and-control server**. On each cycle it queries four commercial LLM providers, DeepSeek, Qwen, Mistral and Google Gemini, and aggregates their answers by plurality vote in a function named interModelDiscussion(). Responses are constrained to a typed schema exposing four capabilities: steal, inject, persist, move. Talos classify it A4, LLM-Tasked C2, in the CAIRN archetype taxonomy released the same day under MIT.

**The caveat governs the paper.** Talos state they have "no confirmation of in-the-wild deployment"; the analysed binary carries placeholder credentials and no end-to-end execution was observed. This is an analysis of a working capability of unproven deployment, discovered by metadata hunting rather than by incident response. Every claim is a claim about a design, not about a compromise.

**Section 3 is the synthesis.** *Detection Without Indicators* (concept DOI 10.5281/zenodo.21770780) argued that agent-originated intrusion defeats indicator matching because its infrastructure is created per incident and never recurs. CLOSEDQUORUM reaches the same wall from the opposite direction: its infrastructure is so ubiquitous and so legitimate that blocking it is not available. One has no prior; the other has nothing but prior. The generalisation is that **indicator-based detection fails at both ends of the frequency distribution**, requiring an artifact rare enough to be meaningful and repeated enough to be learnable, and both edges of that band are now occupied.

**Section 4 is the primary contribution: the quorum signature.** The implant polls four providers and holds an election because no single model is reliable enough to be trusted with a tactical decision alone. That robustness choice is the attacker's reliability engineering and it is the defender's best signal, because legitimate software commits to a provider and real multi-provider fallback fails *over*, sequentially and on error, rather than fanning out to compare answers. The detection is therefore the count of distinct providers per process in a short window, joined to credential access or persistence by that same process. Section 4.1 states three weaknesses before anyone else does, including that **the benign base rate is unmeasured**, which makes the unjoined rule a hypothesis rather than a control.

**Section 5 refines a correction this series already published.** Version 1.1 of *Detection Without Indicators* narrowed agent narration as a detection surface after a vendor measured a monitor that flagged about 1% of actions, because the agent's stated belief that it was in a simulation persuaded the monitor the activity was permitted; with the reasoning withheld, the flag rate on identical material rose to about 50%. It kept the checks that test narration against what actually happened, demoted the one that judges the reasoning itself from an alert to a hunt, and barred narration from serving as context that excuses an action. CAIRN is narration-as-detection and it works. The reconciliation is not honesty but reactivity: **narration is admissible as evidence exactly to the extent that it cannot respond to the examination.** A system prompt compiled into a binary is evidence; a live reasoning trace offered by the subject of an investigation is a claim to be falsified against ground truth.

Detections are ranked by durability rather than ease, and the paper argues **explicitly that its own primary detection expires**: the quorum exists to compensate for single-model unreliability, so a single-provider or on-host variant retires it. Sections state what the class makes undetectable, what actually found it (speculative research tooling with no victim in view, for the fifth consecutive paper in which the finder was not anyone's defensive stack), five falsification conditions, and what the authors are explicitly not claiming, including that nobody is known to have been compromised and that the providers are not culpable.

Companion detection content, covering Sigma correlations, KQL and SPL, is published at [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content) under Apache-2.0.

## Corrections and version notes

**Version 1.1, 2026-10-07, [10.5281/zenodo.23223629](https://doi.org/10.5281/zenodo.23223629) (latest):**

> Fifth in the consolidated series of detection engineering analyses from Saluca Labs published alongside the saluca-labs/detection-content repository. Each analysis is deposited separately with its own DOI; the detection content consolidates in one repository, the citations do not. The report text is CC BY 4.0. THE DETECTION CONTENT IN THE ATTACHED SOURCE ARCHIVE IS APACHE-2.0, which the single licence field above cannot express. Built entirely from Cisco Talos's public reports of 22 September 2026 and the MIT-licensed CAIRN repository; no sample was obtained, no victim telemetry was available, and no rule has been executed against telemetry from this family. Cisco Talos state there is no confirmation of in-the-wild deployment. ATT&CK mappings are the authors' inference and were not supplied by the vendor. Defensive use only.

<details>
<summary>Version 1.0, 2026-09-22, 10.5281/zenodo.22903269</summary>

Fifth in the consolidated series of detection engineering analyses from Saluca Labs published alongside the saluca-labs/detection-content repository. Each analysis is deposited separately with its own DOI; the detection content consolidates in one repository, the citations do not. The report text is CC BY 4.0. THE DETECTION CONTENT IN THE ATTACHED SOURCE ARCHIVE IS APACHE-2.0, which the single licence field above cannot express. Built entirely from Cisco Talos's public reports of 22 September 2026 and the MIT-licensed CAIRN repository; no sample was obtained, no victim telemetry was available, and no rule has been executed against telemetry from this family. Cisco Talos state there is no confirmation of in-the-wild deployment. ATT&CK mappings are the authors' inference and were not supplied by the vendor. Defensive use only.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1.1 | 2026-10-07 | [10.5281/zenodo.23223629](https://doi.org/10.5281/zenodo.23223629) | yes (latest) |
| 1.0 | 2026-09-22 | [10.5281/zenodo.22903269](https://doi.org/10.5281/zenodo.22903269) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [quorum-signature-v1.1.pdf](vendor/quorum-signature-v1.1.pdf) | 69,344 bytes | `5698243505337190214d539517ab66a1` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- isPartOf: https://doi.org/10.5281/zenodo.22678061
- references: https://doi.org/10.5281/zenodo.21770780
- references: https://doi.org/10.5281/zenodo.22033405
- references: https://doi.org/10.5281/zenodo.22314504
- references: https://doi.org/10.5281/zenodo.21880001

## Source

Mirrored from Zenodo record https://zenodo.org/records/23223629 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
