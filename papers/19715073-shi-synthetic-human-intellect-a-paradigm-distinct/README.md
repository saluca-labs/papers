# SHI: Synthetic Human Intellect - A Paradigm Distinct from AGI

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.19715073.svg)](https://doi.org/10.5281/zenodo.19715073)

> [!IMPORTANT]
> **Corrected.** The latest version (v3) carries a correction notice from the author, quoted under [Corrections and version notes](#corrections-and-version-notes). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Ruvalcaba, Cristian Xavier  
**Type:** preprint  
**Latest version:** v3, published 2026-11-11  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.19715073 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.19715073](https://doi.org/10.5281/zenodo.19715073). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

This paper describes a practitioner's approach to building AI systems with relational depth, what we term Synthetic Human Intellect (SHI). Based on deploying and operating 345 agents in production across a distributed mesh, we identify four architectural requirements that enable sustained human-AI relationships: memory-as-identity, emergent personality, adversarial resilience, and behavioral identity verification. We argue these requirements are orthogonal to AGI capability benchmarks: a system scoring in the 95th percentile on standard reasoning evaluations while retaining no memory of the evaluator is AGI-successful and SHI-absent. Where AGI poses a ceiling problem (how smart can we make it?), SHI poses a depth problem: how well does it know you? We present: a formal four-part orthogonality argument; a motivating cultural signal from seventy-five years of fictional AI characters; a reframing of the Turing Test as an SHI evaluation consistent with Turing's 1950 formulation; the Alfred reference architecture; SHI-specific evaluation criteria and a six-level maturity model; a connection to the emerging Non-Human Identity (NHI) security category; operational security mechanisms including the CIK attack taxonomy, hash-chain audit trails, and constitutional enforcement via cryptographic commitments; and a staked research program of four falsifiable follow-up studies. The Project Alfred-Controlled longitudinal study is pre-registered on OSF at https://osf.io/cwreu/.

Note (added 2026-05-03): SHI's "memory-as-identity" pillar (P1) is orthogonal to recent agentic-memory work arguing that retrieval-based memory (skill/MD files) cannot achieve compositional generalization without parametric weight updates. SHI accepts that capability generalization requires weight-level consolidation; its claim is that identity persistence: continuity of values, history, and behavioral signature across substrate change, is a verification problem distinct from  generalization, and is better served by inspectable, hash-anchored retrieval than by opaque tensor weights. §11.5 (Constitutional Architect) and §14.3.4 (two-fleet architecture) operationalize this distinction.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version v3, 2026-11-11, [10.5281/zenodo.24146457](https://doi.org/10.5281/zenodo.24146457) (latest):**

> Copyright 2026 Cristian Xavier Ruvalcaba / Saluca LLC. Licensed under CC BY 4.0. Patent rights (U.S. Provisional Applications SALUCA-013 through SALUCA-035) are reserved and not granted by this license.
>
> Version 3. Revision of the version deposited 11 August 2026. The concept DOI is unchanged; this version supersedes the previous one. Full version history below and appended to the deposited file.
>
> # Version history
>
> **Concept DOI:** 10.5281/zenodo.19715073. Cite the concept DOI; it always resolves to the latest version.
> **Issued by:** Cristian Xavier Ruvalcaba, Saluca LLC
>
> ---
>
> ### Version 3 (11 November 2026)
>
> **Applies to:** version 2, deposited 11 August 2026.
>
> Section 3.2 adds a closer reading of C-3PO, informed by Ager (2021). It separates alignment on ends from alignment on means, and register from position, and connects the second distinction to the social-sycophancy finding discussed in §4.3.1. Table 3, the pattern list in §3.4 and the appendix table are updated to match, and Ager (2021) is added to the references.
>
> This version also corrects four defects in version 2.
>
> **1. Introduction, contributions list.** Version 2 still classed the feared characters, HAL 9000 among them, as satisfying AGI properties without SHI. §3.3 and Table 3 of the same version place HAL 9000 as SHI present with mis-aligned goals. The list now gives the three-way sort.
>
> **2. Figure 2.** The version 2 figure was not generated from the paper's data. It placed HAL 9000 in the low-SHI region and C-3PO at high AGI capability, contrary to Table 3, and misspelled the y-axis label. Figure 2 is redrawn from a script in which every fictional placement is read from Table 3. It adds R2-D2, which Table 3 lists, and marks aligned and mis-aligned characters by marker shape. The caption is updated to match.
>
> **3. Title page.** In the version 2 PDF a stray byte-order mark made the title print as Markdown source ("# SHI: ..."). The title now renders as a heading. The PDF metadata title, which still read "AHI: Artificial Human Intelligence", is corrected.
>
> **4. Erratum header.** The version 2 erratum gave 10.5281/zenodo.19715074 as the concept DOI. That is the DOI of version 1. The concept DOI is 10.5281/zenodo.19715073, and the header below is corrected.
>
> No other argument, number, table or section is changed. The version 2 erratum follows, unchanged apart from its header.
>
> ---
>
> ### Version 2 (11 August 2026): erratum
>
> **Applies to:** version 1, deposited 24 April 2026.
>
> An internal review of the systems described in this paper established that several passages characterise design targets as measured results. The following corrections are made.
>
> **1. §3.4.1, evaluation metrics (Table 4).** The paper stated that the metrics in Table 4 "are not aspirational" and "are measured characteristics of deployed SHI systems." They are design targets derived from the architectural mechanisms described in that section. No controlled measurement study, retrieval benchmark, or baseline comparison underlies them. The table's third column is relabelled *SHI Design Target*.
>
> **2. §4.6.2, compute savings.** The paper stated that the compute-saving figures "are not theoretical projections; they are measured from production deployments." They are design targets derived from the complexity characteristics of each mechanism. The table's third column, previously headed *Measured Savings*, is relabelled *Design Target*. Two of the four mechanisms (three-tier node degradation and the retrieval-latency figure for the TKHR-Index) depend on memory decay and tiering behaviour that is specified but not active in the deployed configuration.
>
> **3. §4.6.4, global energy implications.** The paper stated of the 198,000 MWh/year figure that "this is not a projection; it is a direct consequence of architectural choice." It is a projection. It follows arithmetically from the per-deployment figures applied to a hypothetical population of 10,000 deployments, as the paragraph containing it states. The arithmetic and the argument are unchanged; only the disclaimer was wrong.
>
> **4. §6.5, chain-of-thought hash chains.** The paper stated that "every reasoning trace is captured into a per-tenant SHA-512 hash chain" producing "a tamper-evident linked record." The construction is as described, but tamper evidence requires verification, and in the reference deployment the write path populates the chain while no read path verifies it before use. Chain continuity across the deployed log has not been established. The property is specified, not demonstrated.
>
> **5. §6.5, Cedar policy enforcement.** The paper stated that the application proxy layer "enforces authorization policies expressed in the Cedar policy language." The evaluation path is implemented; the restrictive policy set is not shipped. The policy bundle distributed with the reference deployment is permissive by default and its validity window has expired, so the deployment as shipped does not constrain agent actions through this mechanism. Enforcement is a design target of the identity layer.
>
> **6. §6.5, Table 8.** The status of the P4 (Behavioral Identity) row is corrected from *Production* to *Partial*: cross-provider chain-of-thought extraction is operational; chain verification and Cedar policy enforcement are specified but not enforced in the current build.
>
> **7. Agent-population figures (Abstract, §2, §6.1, §6.6, §6.7, Table 8, §14.3).** The paper described the deployment as "345 agents in production across a distributed mesh" and repeated the figure as an operating count in twelve places. A reconciliation of the fleet identity registry, the agent-to-agent communication log, and the daily operating output established that 345 is a real number counted on the wrong basis: it is the number of distinct agent identities that completed a session initialisation, recorded on a single channel across five dates between 2026-04-13 and 2026-05-07, with no activity after that date. The figures are restated on their true counting bases: the fleet identity registry defines **90 agent personas**, issued as **369 credentialed identities**; **345** of those identities completed session initialisation between 2026-04-13 and 2026-05-07; and **seven** agents run on a daily operating schedule, producing 213 dated analyst transcripts over the 31 days from 2026-07-08 to 2026-08-08. No phrasing implying sustained production operation of 345 agents remains in the paper. The architectural arguments the figure was cited to motivate, in particular the Chessboard Architecture of §6.6, are unchanged; only the population claims attached to them are restated.
>
> **8. House style.** This version also applies the author's house style to the whole text: em-dashes are replaced by hyphens, or the sentences that carried them are recast. The change is one of punctuation and sentence shape only. No argument, number, figure, table, citation or section number is altered by it. Titles of cited works keep the punctuation under which they were published.
>
> ---
>
> **Not affected.** §6.8 (*Core Principles Layer: The Genesis Architecture*) and the §12 constitutional principles are unchanged and remain accurate as published. The hybrid Ed25519 + ML-DSA-44 sealing of the constitutional principles, and the halt behaviour that aborts at boot and before the reasoning loop on a seal mismatch, are implemented as described.
>
> **Also unchanged.** §14.1 (*Limitations*) already states that the work "does not provide control groups, randomized assignment, blinded evaluation, or statistical power analysis." That statement was correct as published. The corrections above extend the same standard to §3.4.1, §4.6.2, §4.6.4 and §6.5, where it had not been applied.
>
> The paper's central argument (that SHI is a paradigm orthogonal to AGI capability benchmarks, and that the four architectural requirements P1–P4 characterise it) does not depend on the corrected passages and is unchanged.

<details>
<summary>Version v2, 2026-08-11, 10.5281/zenodo.21891003</summary>

Copyright 2026 Cristian Xavier Ruvalcaba / Saluca LLC. Licensed under CC BY 4.0. Patent rights (U.S. Provisional Applications SALUCA-013 through SALUCA-035) are reserved and not granted by this license.

Version 2. Corrections to the version deposited 24 April 2026. The concept DOI is unchanged; this version supersedes the previous one. Full erratum below and appended to the deposited file.

# Erratum - *SHI: Synthetic Human Intellect - A Paradigm Distinct from AGI*

**Concept DOI:** 10.5281/zenodo.19715074
**Applies to:** version deposited 24 April 2026
**Issued by:** Cristian Xavier Ruvalcaba, Saluca LLC

---

An internal review of the systems described in this paper established that several passages characterise design targets as measured results. The following corrections are made.

**1. §3.4.1, evaluation metrics (Table 4).** The paper stated that the metrics in Table 4 "are not aspirational" and "are measured characteristics of deployed SHI systems." They are design targets derived from the architectural mechanisms described in that section. No controlled measurement study, retrieval benchmark, or baseline comparison underlies them. The table's third column is relabelled *SHI Design Target*.

**2. §4.6.2, compute savings.** The paper stated that the compute-saving figures "are not theoretical projections; they are measured from production deployments." They are design targets derived from the complexity characteristics of each mechanism. The table's third column, previously headed *Measured Savings*, is relabelled *Design Target*. Two of the four mechanisms (three-tier node degradation and the retrieval-latency figure for the TKHR-Index) depend on memory decay and tiering behaviour that is specified but not active in the deployed configuration.

**3. §4.6.4, global energy implications.** The paper stated of the 198,000 MWh/year figure that "this is not a projection; it is a direct consequence of architectural choice." It is a projection. It follows arithmetically from the per-deployment figures applied to a hypothetical population of 10,000 deployments, as the paragraph containing it states. The arithmetic and the argument are unchanged; only the disclaimer was wrong.

**4. §6.5, chain-of-thought hash chains.** The paper stated that "every reasoning trace is captured into a per-tenant SHA-512 hash chain" producing "a tamper-evident linked record." The construction is as described, but tamper evidence requires verification, and in the reference deployment the write path populates the chain while no read path verifies it before use. Chain continuity across the deployed log has not been established. The property is specified, not demonstrated.

**5. §6.5, Cedar policy enforcement.** The paper stated that the application proxy layer "enforces authorization policies expressed in the Cedar policy language." The evaluation path is implemented; the restrictive policy set is not shipped. The policy bundle distributed with the reference deployment is permissive by default and its validity window has expired, so the deployment as shipped does not constrain agent actions through this mechanism. Enforcement is a design target of the identity layer.

**6. §6.5, Table 8.** The status of the P4 (Behavioral Identity) row is corrected from *Production* to *Partial*: cross-provider chain-of-thought extraction is operational; chain verification and Cedar policy enforcement are specified but not enforced in the current build.

**7. Agent-population figures (Abstract, §2, §6.1, §6.6, §6.7, Table 8, §14.3).** The paper described the deployment as "345 agents in production across a distributed mesh" and repeated the figure as an operating count in twelve places. A reconciliation of the fleet identity registry, the agent-to-agent communication log, and the daily operating output established that 345 is a real number counted on the wrong basis: it is the number of distinct agent identities that completed a session initialisation, recorded on a single channel across five dates between 2026-04-13 and 2026-05-07, with no activity after that date. The figures are restated on their true counting bases: the fleet identity registry defines **90 agent personas**, issued as **369 credentialed identities**; **345** of those identities completed session initialisation between 2026-04-13 and 2026-05-07; and **seven** agents run on a daily operating schedule, producing 213 dated analyst transcripts over the 31 days from 2026-07-08 to 2026-08-08. No phrasing implying sustained production operation of 345 agents remains in the paper. The architectural arguments the figure was cited to motivate, in particular the Chessboard Architecture of §6.6, are unchanged; only the population claims attached to them are restated.

**8. House style.** This version also applies the author's house style to the whole text: em-dashes are replaced by hyphens, or the sentences that carried them are recast. The change is one of punctuation and sentence shape only. No argument, number, figure, table, citation or section number is altered by it. Titles of cited works keep the punctuation under which they were published.

---

**Not affected.** §6.8 (*Core Principles Layer: The Genesis Architecture*) and the §12 constitutional principles are unchanged and remain accurate as published. The hybrid Ed25519 + ML-DSA-44 sealing of the constitutional principles, and the halt behaviour that aborts at boot and before the reasoning loop on a seal mismatch, are implemented as described.

**Also unchanged.** §14.1 (*Limitations*) already states that the work "does not provide control groups, randomized assignment, blinded evaluation, or statistical power analysis." That statement was correct as published. The corrections above extend the same standard to §3.4.1, §4.6.2, §4.6.4 and §6.5, where it had not been applied.

The paper's central argument (that SHI is a paradigm orthogonal to AGI capability benchmarks, and that the four architectural requirements P1–P4 characterise it) does not depend on the corrected passages and is unchanged.

</details>

<details>
<summary>Version 0, 2026-04-24, 10.5281/zenodo.19715074</summary>

Copyright 2026 Cristian Xavier Ruvalcaba / Saluca LLC. Licensed under CC BY 4.0. Patent rights (U.S. Provisional Applications SALUCA-013 through SALUCA-035) are reserved and not granted by this license.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| v3 | 2026-11-11 | [10.5281/zenodo.24146457](https://doi.org/10.5281/zenodo.24146457) | yes (latest) |
| v2 | 2026-08-11 | [10.5281/zenodo.21891003](https://doi.org/10.5281/zenodo.21891003) | no, on Zenodo |
| 0 | 2026-04-24 | [10.5281/zenodo.19715074](https://doi.org/10.5281/zenodo.19715074) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [SHI_FULL_PAPER.md](vendor/SHI_FULL_PAPER.md) | 499,513 bytes | `463aad3089159f331af06fcb93123ccf` | mirrored, md5 verified |
| [SHI_FULL_PAPER.pdf](vendor/SHI_FULL_PAPER.pdf) | 33,905,000 bytes | `6cc1c9436065a7b277f0c445d70de4da` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Other related identifiers on the record:

- isSupplementedBy: https://osf.io/cwreu/

## Source

Mirrored from Zenodo record https://zenodo.org/records/24146457 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
