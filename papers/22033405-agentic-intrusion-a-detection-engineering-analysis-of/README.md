# Agentic Intrusion: A Detection Engineering Analysis of the July 2026 Taiwan Campaign, and a Tempo Model for Agent-Driven Attacks

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22033405.svg)](https://doi.org/10.5281/zenodo.22033405)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 1.0, published 2026-08-20  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.22033405 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.22033405](https://doi.org/10.5281/zenodo.22033405). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

A detection engineering analysis of the July 2026 campaign against Taiwanese government and energy targets, in which an operator ran up to eight LLM agents concurrently, built on the open-source Hermes and OpenClaw frameworks, mapping 21 government systems over four days and compromising 85 or more accounts and over 2,500 personnel records before expanding to a nuclear safety regulator and at least seven energy companies.

**No atomic indicators were published for this campaign.** No hashes, addresses, domains or filenames. The paper therefore argues that what remains detectable is rhythm, and its contribution is a **tempo model**: three classes of actor produce three distinguishable signatures in access telemetry. A human is slow and irregular. A script is fast and uniform and does not change technique when it fails. An agent emits machine-speed bursts separated by inference-latency pauses, and changes technique after a failure because a planner re-ranked its options. That joint signature is a consequence of the method rather than a choice by the operator, so it survives changes of framework, model, provider and infrastructure.

The paper also argues that the reported guardrail bypass, in which operators framed the campaign as an authorized penetration test the model had no way to verify, is not a jailbreak and not primarily a model-safety failure. It is a separation-of-duties failure: the component taking the actions was also the component adjudicating whether it was permitted to.

Detections are ranked by durability rather than by ease. Sections state what the class makes undetectable, what actually found the campaign (not network defence), four conditions that would falsify the tempo model, and what the authors are explicitly not claiming.

Companion detection content, covering Sigma, KQL, SPL and Suricata plus a read-only exposure sweep, is published at [saluca-labs/detection-content](https://github.com/saluca-labs/detection-content) under Apache-2.0.

## Corrections and version notes

**Version 1.0, 2026-08-20, [10.5281/zenodo.22033406](https://doi.org/10.5281/zenodo.22033406) (latest):**

> Second in a series of detection engineering analyses from Saluca Labs; the first, "Borrowed Trust", is 10.5281/zenodo.21880002. Each analysis is deposited separately with its own DOI so a specific campaign can be cited directly; the accompanying detection content for all campaigns is consolidated in one repository. The report text is CC-BY-4.0; the detection content and tooling are Apache-2.0 per the repository LICENSE. Built entirely from public reporting. The authors had no victim forensic artifacts, no samples and no telemetry, and detonated nothing. No rule in the companion package has been tested against telemetry from this campaign because none is public. Prepared with AI assistance (Anthropic Claude). The tempo model, tier rankings, falsification criteria and limitations are authored and reviewed by the named human author, who is responsible for the claims.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1.0 | 2026-08-20 | [10.5281/zenodo.22033406](https://doi.org/10.5281/zenodo.22033406) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [agentic-intrusion-v1.0.md](vendor/agentic-intrusion-v1.0.md) | 17,641 bytes | `5024e25591183b6a74a83233654eea31` | mirrored, md5 verified |
| [agentic-intrusion-v1.0.pdf](vendor/agentic-intrusion-v1.0.pdf) | 49,730 bytes | `e3446a00b636cf3709a1f0bd8d2c8bad` | mirrored, md5 verified |
| [detection-content-v1.0.0.zip](vendor/detection-content-v1.0.0.zip) | 162,204 bytes | `13479a2a09c1d6aa46eed21190437924` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/detection-content

Other related identifiers on the record:

- isPartOf: https://doi.org/10.5281/zenodo.21880002

## Source

Mirrored from Zenodo record https://zenodo.org/records/22033406 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
