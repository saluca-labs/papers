# Oracle Drawdown: A Detection Engineering Analysis of RSA Signature Forgery from a Raw Signing Oracle, and Why the Key Never Has to Leave

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22981797.svg)](https://doi.org/10.5281/zenodo.22981797)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 1.0, published 2026-09-26  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.22981797 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.22981797](https://doi.org/10.5281/zenodo.22981797). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

A detection engineering analysis of *Forging 1024-bit RSA signatures in nearly SNFS time* by Laura Shea, Miro Haller, Adam Suhl, Nadia Heninger (UC San Diego) and Emmanuel Thomé (Inria Nancy), IACR ePrint 2026/2131, 20 September 2026. The researchers implemented a 2007 algorithm by Joux, Naccache and Thomé and, against a 1024-bit key held in a Thales Luna HSM, made 4,067,419,331 raw signing queries and then forged signatures offline **without ever recovering the key**: about 1,380 core-years in total, against published estimates of 500,000 to 1,000,000 core-years to factor the same modulus.

**The precondition governs the paper.** The attack needs a *raw* RSA oracle, one that computes x^d mod N on attacker-chosen input with no padding. PKCS#1 v1.5 and PSS signers are not meaningfully exposed, by the authors' own assessment. Exposed deployments include RFC 9474 blind RSA (the publicly verifiable Privacy Pass token type among them), HSMs with the raw mechanism CKM_RSA_X_509 enabled, and unpadded decryption APIs. This is research, not an incident: there is no victim and no report of use.

**The defender question.** Two of the attack's three phases, precomputation and forgery, run entirely on the attacker's hardware, and the output is a valid signature that no verifier can distinguish from a real one. The only phase that crosses the defender's estate is the query phase, and against blind RSA the authors state the queries are indistinguishable from legitimate ones.

**Section 3 is the synthesis: oracle drawdown.** A raw signer leaks the capability without leaking the secret, so controls aimed at the key cannot see it happen. Unusually, the attacker's minimum consumption is published in advance (about 2^32 raw queries at 1024 bits, an extrapolated 2^43 at 2048), which turns detection into accounting: cumulative per-key operation budgets set against the published price, rotation before the budget is spent, and signing-ledger reconciliation as the only detection that works after the attacker has gone. Section 3.1 states where this is weaker, including that many HSMs do not count individual operations and that at 2048 bits the precomputation, not the budget, is today's binding constraint. An extension to signing tools delegated to autonomous agents is labelled as a prediction, not an observation.

Detections are ranked by whether they survive an attacker who blinds queries, spreads them over time and uses many clients. Sections state what the attack makes undetectable, what surfaced it (academic research, the sixth consecutive paper in this series in which the finder was not a defensive stack), five falsification conditions, and what the authors are explicitly not claiming, including that RSA is broken, that anyone has been attacked, or that any named deployment is at fault.

Companion detection content, covering Sigma (including a correlation), SPL, KQL, eleven Semgrep rules tested in the real engine with positive and negative fixtures, and a read-only audit tool whose PKCS#11 mode was tested against a real SoftHSM2 token, is published at [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content) under Apache-2.0.

## Corrections and version notes

**Version 1.0, 2026-09-26, [10.5281/zenodo.22981798](https://doi.org/10.5281/zenodo.22981798) (latest):**

> Sixth in the consolidated series of detection engineering analyses from Saluca Labs published alongside the saluca-labs/detection-content repository, and the first built on cryptanalytic research rather than an intrusion. Each analysis is deposited separately with its own DOI; the detection content consolidates in one repository, the citations do not. The report text is CC BY 4.0. THE DETECTION CONTENT IN THE ATTACHED SOURCE ARCHIVE IS APACHE-2.0, which the single licence field above cannot express. Built from IACR ePrint 2026/2131 (read in full); no access to the authors' code, HSMs or any vendor; nothing reproduced. No detection has been run against telemetry from a real signer; the audit tool's PKCS#11 mode was tested against SoftHSM2 only. There is no victim and no reported use of the technique. ATT&CK mappings are the authors' inference. Defensive use only. Current to 26 September 2026.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1.0 | 2026-09-26 | [10.5281/zenodo.22981798](https://doi.org/10.5281/zenodo.22981798) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [detection-content-2026-09-rsa-raw-oracle-source.zip](vendor/detection-content-2026-09-rsa-raw-oracle-source.zip) | 672,484 bytes | `a29cb72328906a74b1f9dca595214cfa` | mirrored, md5 verified |
| [oracle-drawdown-v1.0.md](vendor/oracle-drawdown-v1.0.md) | 23,774 bytes | `f4d0aac657757ef990219d9af1340c90` | mirrored, md5 verified |
| [oracle-drawdown-v1.0.pdf](vendor/oracle-drawdown-v1.0.pdf) | 71,469 bytes | `d2232e0ca76495c7956d4525bfcfffb7` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- isPartOf: https://doi.org/10.5281/zenodo.22903268
- references: https://doi.org/10.5281/zenodo.21770780
- references: https://doi.org/10.5281/zenodo.22678061
- references: https://eprint.iacr.org/2026/2131
- references: https://www.rfc-editor.org/rfc/rfc9474

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981798 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
