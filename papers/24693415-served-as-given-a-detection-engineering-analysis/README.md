# Served As Given: A Detection Engineering Analysis of a Vendor Script Changed at the Source, and Why the Site Owner Could Not Say What Ran

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24693415.svg)](https://doi.org/10.5281/zenodo.24693415)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 1.0, published 2026-11-30  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.24693415 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.24693415](https://doi.org/10.5281/zenodo.24693415). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

A detection engineering analysis of a class of attack: a third-party script that websites load from a vendor is changed at the vendor, so every customer's page runs the changed code with the page's own trust. The anchor is the Optimizely Web Experimentation incident of 16 November 2026, in which, per the vendor, a flaw in a legacy sign-up flow and a legacy impersonation feature let an unauthorised party write JavaScript into customer projects; Report URI counted 188 infected snippets across at least 178 organisations. The defender is the website operator, not the vendor.

It names the structural cause **delegated authorship**: including a vendor script delegates authorship of the page to whoever can write that script, while the operator's controls mostly key on where a script comes from rather than who last changed it. The vendor's own account says it learned of the attack from a customer ("This is how we found out."), and afterwards affected brands could not say what code had run in their visitors' browsers.

Three browser behaviours the ranking depends on were tested with a benign harness in Chrome 158: under a nonce plus 'strict-dynamic' policy (the shape of the vendor's documented example) a second stage loaded by the trusted snippet from an unlisted host runs; 'unsafe-eval' lets strings execute under a host-restricted policy; and connect-src alone does not cover every outbound request type, while default-src does. Detections are ranked by whether they watch something the attacker must do, led by an authorised-change join between the script as served and the operator's own publish record. The paper states the PCI DSS 6.4.3 and 11.6.1 scope and interval gaps, what the class makes undetectable, what actually found each incident (in no primary the operator's own monitoring), what would falsify the argument, and what the authors are not claiming.

Companion detection content (CSP templates, Sigma, KQL, SPL, a read-only script change monitor and the browser test harness) is in [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content), campaign 2026-11-vendor-script-at-source, under Apache-2.0.

## Corrections and version notes

**Version 1.0, 2026-11-30, [10.5281/zenodo.24693416](https://doi.org/10.5281/zenodo.24693416) (latest):**

> Working paper. The text is CC-BY-4.0; the detection content and tooling are Apache-2.0 per the repository LICENSE. Current to 30 November 2026. PROVENANCE: built from Optimizely's incident record and 25 November post-incident account, Report URI's first-hand measurement, StepSecurity's analysis, two ICO penalty notices and Sansec's polyfill.io research. The vendor's and the researcher's timelines disagree on the start (07:51 and 04:21 UTC); both are carried. Mandiant's report is pending and will produce a revision. The authors had no affected-site telemetry and loaded no part of the incident's code. Browser behaviour was tested in Chrome 158 only; Firefox and Safari were not tested. The vendor's change-notification webhook was not tested. Sigma is syntax-validated (sigma-cli 4.1.0); KQL and SPL are authored and not executed. HSBC: the researcher's list names HSBC sites in eleven markets including the UAE and none in the UK. Related identifier 10.5281/zenodo.21770780 is a CONCEPT DOI, verified against the Zenodo API on 2026-11-30. Prepared with AI assistance (Anthropic Claude). The analysis, ranking, falsification criteria and limitations are authored and reviewed by the named human author, who is responsible for the claims.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1.0 | 2026-11-30 | [10.5281/zenodo.24693416](https://doi.org/10.5281/zenodo.24693416) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [detection-content-2026-11-vendor-script-at-source-source.zip](vendor/detection-content-2026-11-vendor-script-at-source-source.zip) | 1,765,416 bytes | `c168086bf3415d19fc1bc0972c5bc7bd` | mirrored, md5 verified |
| [served-as-given-v1.0.md](vendor/served-as-given-v1.0.md) | 26,103 bytes | `25ce6ce0df94d4d0041857d1686cf350` | mirrored, md5 verified |
| [served-as-given-v1.0.pdf](vendor/served-as-given-v1.0.pdf) | 69,119 bytes | `4c2e6e26c028725dff2bf079ff942a6e` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- references: https://doi.org/10.5281/zenodo.21770780
- references: https://www.optimizely.com/field-notes/articles/web-experimentation-security-incident-update
- references: https://blog.report-uri.com/worlds-largest-brands-infected-with-malware-via-optimizely/
- references: https://ico.org.uk/media2/migrated/2618609/ticketmaster-uk-limited-mpn.pdf

## Source

Mirrored from Zenodo record https://zenodo.org/records/24693416 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
