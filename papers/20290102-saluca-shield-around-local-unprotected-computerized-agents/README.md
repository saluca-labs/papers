# SALUCA: Shield Around Local Unprotected Computerized Agents

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20290102.svg)](https://doi.org/10.5281/zenodo.20290102)

> [!IMPORTANT]
> **Corrected.** The latest version (v2) carries a correction notice from the author, quoted under [Corrections and version notes](#corrections-and-version-notes). This work has 2 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Ruvalcaba, Cristian  
**Type:** publication  
**Latest version:** v2, published 2026-08-11  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20290102 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20290102](https://doi.org/10.5281/zenodo.20290102). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Artificial intelligence agents are no longer chatbots. They execute code, retrieve documents, manage schedules, call
external APIs, and act on real-world systems with increasing autonomy. This shift from conversational to autonomous
operation exposes a fundamental gap: the infrastructure that makes agents capable has outrun the infrastructure that
makes them safe. An AI agent today operates with the power of a networked software system and the trust model of a
demo.
This paper describes a complete infrastructure-level security stack for AI agents, comprising four technical pillars
developed across a portfolio of seven patent applications. The four pillars are: (1) a cryptographic API forcefield that
detects prompt injection attacks without reading a byte of conversation content; (2) a persistent memory architecture
that survives context resets while maintaining hash-verified integrity at every read and write; (3) a personalized recall
engine that surfaces the right memories at the right moment using topic-keyed routing and adaptive weighting; and (4)
a verifiable identity and provenance framework that makes every memory retrievable with a cryptographically
auditable chain of custody.
Three of these pillars are unified under the Tiresias Platform brand: tiresias.watch (injection detection) and
tiresias.report (hybrid PII detection with compliance audit) ship as named products, while a third pillar, federated
anonymized threat intelligence, is covered by a separate patent application (the Tiresias Network patent) and is
described in this paper as an architectural layer rather than a packaged product. The fourth pillar, memory
infrastructure, is implemented in the Soul/Elysium memory engine. A fifth invention, the cross-layer orchestration
patent, acts as the capstone, binding all signals into a single composite risk score, a single configurable enforcement
policy, and a single hash-chained audit trail that satisfies GDPR, HIPAA, and SOC 2 requirements without requiring
separate data collection.
The unifying thesis is this: AI agents need not be secured by reading and filtering their content. They can be secured at
the infrastructure level, through cryptographic guarantees, structural integrity verification, and adaptive risk
correlation, in ways that are blind to content but aware of everything that matters about how that content flows
through the system. This paper de

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version v2, 2026-08-11, [10.5281/zenodo.21890974](https://doi.org/10.5281/zenodo.21890974) (latest):**

> Version 2. Corrections to the version deposited 19 May 2026. The concept DOI is unchanged; this version supersedes the previous one. Full erratum below and appended to the deposited file.
>
> # Erratum - *SALUCA: Shield Around Local Unprotected Computerized Agents*
>
> **Concept DOI:** 10.5281/zenodo.20290103
> **Applies to:** version deposited 19 May 2026
> **Issued by:** Cristian Xavier Ruvalcaba, Saluca LLC
>
> ---
>
> An internal review established that several passages describe security controls as operative that are specified but not yet enforced in the shipped build, and that one cryptographic standard is misattributed. Because a reader could reasonably rely on the affected passages when assessing or implementing the architecture, the corrections are set out in full.
>
> ## Corrections affecting security properties
>
> **1. `integrity_status` is not a verification result (Part III §6.1).** The paper stated that the `integrity_status` field returned by `soul_session_init` propagates the worst-case verification outcome across a session's records, and concluded: "The agent knows whether its memory is trustworthy before it acts on it." In the current build the field is returned as a fixed value. It is not derived from a verification pass. The verification routine described in §6.1 is present in the codebase but is not invoked on the session-load path, and the per-record hash column it would check is unpopulated. `integrity_status` should be treated as a placeholder for the intended design and not as a security signal. **An agent must not act on it as evidence that its memory is trustworthy.**
>
> **2. The §5.3 worked example illustrates the constant, not verification.** Both tool-call responses in the §5.3 example show `integrity_status: "VALID"`. Those are the literal values the build returns, and the transcript is accurate as a record of the API, but they are constants rather than computed results. This is clearest in the first response, where `"VALID"` accompanies a `[FRESH_AGENT_BOOTSTRAP]` payload for a session with no stored memories, a case in which there is nothing to verify. The example demonstrates the tool-call sequence and tier-assignment behaviour; it does not demonstrate integrity verification.
>
> **3. Denying verdicts do not interrupt requests (Part V, *The Policy Engine*).** The paper presented a four-action ladder (ALLOW, WARN, BLOCK, QUARANTINE) and described the behaviour of each. In the current build the policy engine computes the composite score, selects the action, and writes the audit entry, but BLOCK and QUARANTINE are recorded rather than enforced: a request resolving to a denying verdict is not prevented from completing. This also applies to the end-to-end scenario in Part V, which describes an HTTP 202 quarantine response the build does not produce. **Deployments should not rely on BLOCK or QUARANTINE as a control.** Enforcement of the denying verdicts is a design target of the orchestration layer.
>
> **4. The zero-knowledge property is operational, not formal (Part I §4).** The paper stated that the term "zero-knowledge" here "carries a specific and provable meaning," that the guarantee is "structural," and that "the mechanism is physically incapable of leaking conversation content because it never processes conversation content." The term is used in an operational sense (no conversation content is retained, transmitted, or acted upon) and not in the formal sense of a zero-knowledge proof system; no completeness, soundness, or simulator argument is claimed. The stronger assertion is also inaccurate as to mechanism: extraction is performed by a regular expression evaluated against the full model response, so the response text is traversed by the matcher. Only the extracted tag value is hashed, compared, stored, logged, transmitted, or analysed, and no conversation content reaches any durable or transmitted artifact. The defensible property is content-blind *collection*. Mutual information between the response and the detector's transient state during matching is not zero.
>
> **5. Memory integrity is committed at write, not verified at recall (Part III §7).** The paper listed "Cryptographically committed, every memory must carry proof of its integrity, from write through recall" among five properties, and stated that the Soul memory engine "delivers all five properties in a single production-deployed system." Hashes are computed at write time; they are not verified on the recall path. Of the five properties, semantic coherence, namespace-isolated privacy and graph-preserving erasure are implemented; cryptographic commitment is implemented at write and not enforced at recall; temporal adaptation through decay is specified but not active in the deployed configuration, where the decay rate is set to zero and is not read by the reindexing cycle. Descriptions of the memory record as "verified" and "sealed against tampering" state the target of the design rather than the behaviour of the running system.
>
> **6. Signature coverage is partial (Part IV §4.2).** The paper stated that HD key derivation, Ed25519-signed identity records and tiered memory zeroization "constitute a complete answer to the impersonation and credential exfiltration problems." The construction is cryptographic rather than policy-based, but in the reference deployment a minority of memory records carry a signature, and those that do are signed by a shared provenance service identity rather than by the owning agent's soul key. A signature by a shared service identity does not bind a record to the agent that wrote it. The impersonation guarantee is a property of the protocol as specified, not of the deployment as run.
>
> **7. Routing distribution is a design estimate (§5, *Performance*).** The paper stated that "empirical distributions in mixed enterprise corpora show approximately 8–15% of retrieved segments exceeding the threshold." The 8–15% range is a design estimate derived from the routing parameters. The telemetry collected to date is produced by a synthetic activity generator rather than production traffic, and the figure has not been established against an enterprise corpus.
>
> ## Citation correction
>
> **8. NIST SP 800-208 is cited incorrectly (Part III §4.4).** The cryptographic standards table cites *NIST SP 800-208* as the standard for SHA3-256 and SHAKE-256. SP 800-208 is *Recommendation for Stateful Hash-Based Signature Schemes*, which specifies the LMS/HSS and XMSS/XMSS^MT signature schemes; it specifies neither hash function. Both SHA3-256 and SHAKE-256 are specified in **FIPS 202** (*SHA-3 Standard: Permutation-Based Hash and Extendable-Output Functions*); KMAC and cSHAKE constructions over SHAKE are in SP 800-185. Relatedly, the accompanying text stated that SHA3-256 "is NIST-certified as quantum-resistant." NIST does not certify hash functions as quantum-resistant. The accurate statement is that Grover's algorithm gives only a quadratic speedup against preimage search, so SHA3-256 retains approximately 128 bits of preimage security against a quantum adversary. The forward-migration references to ML-KEM-768 (FIPS 203) and ML-DSA-65 (FIPS 204) are correct as published.
>
> ## Housekeeping
>
> **9.** The front matter carried `DOI: to be assigned on Zenodo deposit`. The DOI is **10.5281/zenodo.20290103**.
>
> **10. House style.** This version also applies the author's house style across the whole document: em-dashes are replaced by hyphens, or the sentences that used them are recast. The edit is confined to punctuation and sentence shape. No security property, policy verdict, standard citation, figure, table or section number changes with it, and none of the corrections above depends on it. Passages quoted from the deposited version, here and in the corrections above, keep the punctuation they were published with.
>
> ---
>
> The four-pillar architecture the paper describes (content-blind injection detection, hybrid PII detection with ambiguity routing, tiered persistent memory, and cross-layer orchestration over a single audit chain) is unchanged. The corrections above distinguish, within that architecture, what is enforced in the current build from what is specified and not yet enforced.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| v2 | 2026-08-11 | [10.5281/zenodo.21890974](https://doi.org/10.5281/zenodo.21890974) | yes (latest) |
| 0 | 2026-05-19 | [10.5281/zenodo.20290103](https://doi.org/10.5281/zenodo.20290103) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [saluca-shield-whitepaper.html](vendor/saluca-shield-whitepaper.html) | 12,400,320 bytes | `a5370647bd577fbeeb5ad142238204c0` | mirrored, md5 verified |
| [saluca-shield-whitepaper.pdf](vendor/saluca-shield-whitepaper.pdf) | 9,873,854 bytes | `37dcae9865f8c0f0efb8d87b98d22c34` | mirrored, md5 verified |
| [whitepaper.md](https://zenodo.org/api/records/21890974/files/whitepaper.md/content) | 167,013 bytes | `6e0d60cca24852fd38f857dfe106daa3` | link only: content: contains a real Windows home folder; left on Zenodo, not copied here |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/21890974 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
