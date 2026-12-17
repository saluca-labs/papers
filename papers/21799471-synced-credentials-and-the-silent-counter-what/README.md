# Synced Credentials and the Silent Counter: What Synchronisation Does to WebAuthn's Anti-Cloning Primitive

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21799471.svg)](https://doi.org/10.5281/zenodo.21799471)

**Authors:** Ruvalcaba, Cristian  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-08-05  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.21799471 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.21799471](https://doi.org/10.5281/zenodo.21799471). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

*Detection-engineering working paper. Saluca Labs.*

**Precondition, stated first because every retelling drops it.** The research this
paper builds on requires malware already running on the victim's device. No privilege escalation is
needed after that, and no user interaction, but this is a post-compromise analysis throughout. The
underlying cryptography is not broken, and the original researchers say so explicitly.

**The finding.** WebAuthn includes a signature counter as an anti-cloning primitive:
an authenticator increments it per assertion, so a relying party that sees the value fail to advance
has evidence a credential has been copied. Synchronised passkey implementations commonly report a
constant instead, because a monotonic per-authenticator counter is meaningless once a credential
exists on several devices.

**Both constants fail, and the specification's own verification algorithm is why.**
The clone check runs only if the incoming or the stored counter is nonzero. A constant of zero means
the check never executes at all, conformantly and silently, in correct code. A constant other than
zero means it fires on every legitimate login and must be suppressed. The anti-cloning control is
therefore not weakened for synchronised credentials, it is absent in both directions, and absent in a
way that produces no error, no warning and no log line. This argument is checked against the
specification source rather than a rendered summary.

The paper also notes that the Backup Eligibility flag, fixed at registration, already gives every
relying party a machine-readable one-time notice that counter-based clone detection will not work for
that credential, and that every worked example in the standard's guidance for that flag concerns
account availability rather than detection.

**What is contributed beyond the source:** the counter argument in full; a detection
surface developed into implementable controls with telemetry, false-positive load and cost stated per
item, including one attractive signal we could not build and record as a gap rather than a detection;
the relying-party control that works today, since correct user-verification flag validation defeats
the primary attack and is available to any service without vendor cooperation; and a short ledger of
what cannot be detected at all.

**Stated against our own argument:** the counter detects a copied private key, and
only one of the three published attacks does that. A working relying-party counter would have been
positioned to catch one of three rather than all three. This narrows the practical loss without
changing its character, and relocates the missing control to the credential provider, which mints all
three.

Extends the same structural argument made for agent-originated intrusion in Detection Without
Indicators (doi:10.5281/zenodo.21770781): a legitimate credential, used through the designed
mechanism, with nothing malformed on the wire, and the one field that would have revealed it
neutralised by the architecture.

Credit for the vulnerability research, the attacks, the disclosure outcomes and the
constant-counter observation belongs to Unit 42 at Palo Alto Networks. This paper analyses what
follows for defenders and claims nothing about the discovery. Patch state is recorded as verified on
2026-08-04 and readers should re-check it; the situation was four days old at the time of writing.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction, and is credited as a contributor. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author, because authorship entails accountability that a model cannot hold.

## Corrections and version notes

**Version 0, 2026-08-05, [10.5281/zenodo.21799472](https://doi.org/10.5281/zenodo.21799472) (latest):**

> Analyses third-party vulnerability research by Unit 42, Palo Alto Networks; the discovery, the attacks and the constant-counter observation are theirs and are credited throughout. Post-compromise scope: all analysed attacks assume malware already present on the device. Scoped to one password manager in one browser on Windows with a TPM; not a general claim about passkeys, which are not broken. Patch state verified 2026-08-04 and expected to move.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-08-05 | [10.5281/zenodo.21799472](https://doi.org/10.5281/zenodo.21799472) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [SYNCED-CREDENTIALS-AND-THE-SILENT-COUNTER.md](vendor/SYNCED-CREDENTIALS-AND-THE-SILENT-COUNTER.md) | 30,628 bytes | `fc743626120036802c2363b1889c5810` | mirrored, md5 verified |
| [SYNCED-CREDENTIALS-AND-THE-SILENT-COUNTER.pdf](vendor/SYNCED-CREDENTIALS-AND-THE-SILENT-COUNTER.pdf) | 329,475 bytes | `5e9b1e7b71481e33aede5c31fa969752` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Other related identifiers on the record:

- isDerivedFrom: https://doi.org/10.5281/zenodo.21770781

## Source

Mirrored from Zenodo record https://zenodo.org/records/21799472 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
