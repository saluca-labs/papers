# Alfred: The Architecture of a Trusted AI Partner

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20219297.svg)](https://doi.org/10.5281/zenodo.20219297)

> [!IMPORTANT]
> **Corrected.** The latest version (v2) carries a correction notice from the author, quoted under [Corrections and version notes](#corrections-and-version-notes). This work has 2 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Ruvalcaba, Cristian  
**Type:** dissertation  
**Latest version:** v2, published 2026-08-11  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20219297 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20219297](https://doi.org/10.5281/zenodo.20219297). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version v2, 2026-08-11, [10.5281/zenodo.21891073](https://doi.org/10.5281/zenodo.21891073) (latest):**

> Version 2. Corrections to the version deposited 16 May 2026. The concept DOI is unchanged; this version supersedes the previous one. Full erratum below and appended to the deposited file.
>
> # Erratum - *Alfred: The Architecture of a Trusted AI Partner*
>
> **Concept DOI:** 10.5281/zenodo.20219298
> **Applies to:** version deposited 16 May 2026
> **Issued by:** Cristian Xavier Ruvalcaba, Saluca LLC
>
> ---
>
> **Scope note.** This whitepaper is an architectural specification. It describes the composition of SALUCA-012 through SALUCA-020 into a single agent and the properties that composition is designed to provide. It is not a deployment report: it presents no measurements, benchmarks, or evaluation of a running system. Where the text states that a property holds, it states what the architecture specifies. Several of the described mechanisms are implemented in part, and some are not yet enforced at runtime. Readers assessing the system as deployed rather than as designed should treat the claims in this paper as specifications to be verified rather than as verified results.
>
> The following passages are corrected because their phrasing does not admit that distinction.
>
> **1. §4, hash-chain tamper evidence.** The paper stated: "There is no plausible deniability about tampering; the math does not allow it." A hash chain provides tamper evidence only when it is verified, and only over the span the verification covers. In the current implementation the chain is written but is not verified on the read path, and continuity across the deployed log has not been established. A chain that is written and never checked provides no more assurance than an ordinary log. The design intent of SALUCA-013 is that verification runs on the read path; that is the condition under which the stated property holds.
>
> **2. §7, forensic sealing.** The paper described sessions as "forensically sealed in a hash-chain archive that can be audited without any possibility of tampering." A hash chain makes tampering detectable, not impossible. The corrected characterisation is that sessions are written into a hash-chain archive designed so that tampering is detectable on audit, subject to the verification condition in item 1.
>
> **3. §8, closing claim.** The paper stated: "The architecture works. The stack is live." The stack runs. What the composition demonstrates is that the described components operate together, not that every property claimed for them has been independently verified in deployment. That verification remains outstanding, and this paper is the specification against which it should be run.
>
> **4. §5, threshold-slider escalation.** The escalation ladder described in this section (stall, honeypot, and terminating responses at successive risk bands) is specified rather than fully enforced in the current build. The risk score is computed and recorded and the escalation policy is expressed, but the terminating actions at the upper bands are not yet interrupting.
>
> **5. Housekeeping.** The front matter carried `DOI: to be assigned on Zenodo deposit`. The DOI is **10.5281/zenodo.20219298**.
>
> **6. House style.** Beyond the corrections above, this version applies the author's house style throughout the paper: em-dashes are replaced by hyphens, or the sentences that used them are recast. This is punctuation and sentence shape only. No claim, mechanism, figure, table or reference changes with it.
>
> ---
>
> **Not affected.** The paper's treatment of the Hermes steganographic layer (§4) is correctly scoped as published, including its explicit disclaimer of theoretical undetectability and its citation of the steganalysis literature against its own position. The prior-art positioning against MemGPT/Letta, Mem0, ChatGPT memory, LangMem, LangGraph, CrewAI and AutoGen, and the regulatory references to the EU AI Act, NIST AI RMF and ISO/IEC 42001, are accurate as published.
>
> No numeric result in this paper is corrected, because the paper reports none of its own.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| v2 | 2026-08-11 | [10.5281/zenodo.21891073](https://doi.org/10.5281/zenodo.21891073) | yes (latest) |
| 0 | 2026-05-16 | [10.5281/zenodo.20219298](https://doi.org/10.5281/zenodo.20219298) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [2026-03-09_SALUCA-whitepaper-alfred-v2.md](vendor/2026-03-09_SALUCA-whitepaper-alfred-v2.md) | 49,358 bytes | `bedb7c47d750ab25597090a45da83e93` | mirrored, md5 verified |
| [saluca-alfred-whitepaper.docx](vendor/saluca-alfred-whitepaper.docx) | 4,528,936 bytes | `8ef8332542e381c156d4e2697323ac73` | mirrored, md5 verified |
| [saluca-alfred-whitepaper.html](vendor/saluca-alfred-whitepaper.html) | 6,215,814 bytes | `18615f019ed6cb59d1f5af387b941db0` | mirrored, md5 verified |
| [saluca-alfred-whitepaper.pdf](vendor/saluca-alfred-whitepaper.pdf) | 4,773,309 bytes | `c789328c0fc3eb8548cc5a8d172a166f` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/21891073 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
