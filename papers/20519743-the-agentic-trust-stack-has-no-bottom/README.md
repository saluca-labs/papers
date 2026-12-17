# The Agentic Trust Stack Has No Bottom: Why Every Layer From PRNG to Payment Rail Is a First-Class Attack Surface

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20519743.svg)](https://doi.org/10.5281/zenodo.20519743)

> [!IMPORTANT]
> **Corrected.** The latest version (3) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 3 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** 3, published 2026-09-26  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20519743 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20519743](https://doi.org/10.5281/zenodo.20519743). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**This version corrects a citation error found by an automated check and confirmed by hand. Section 4.5 cited arXiv:2605.29963 (Honeyval, an evaluation framework for LLM-powered HTTP honeypots) for its evidence on inference-system fingerprinting; the passage describes arXiv:2605.29979, "Fingerprinting Inference Systems of Large Language Models", and both citations now point there. The wording of the claims already matched that paper and is unchanged. Typographic dashes are also removed. This version has not had a full claim-by-claim audit. The correction note is at the top of the PDF.**

The dominant framing of agentic AI security treats each threat in isolation: prompt injection here, memory poisoning there, jailbreak somewhere else. This paper argues that framing is structurally wrong. The corpus reveals what we read as a coherent vertical threat surface, what we call the **agentic trust stack**, in which an attacker who compromises any single layer can propagate damage upward and downward through the entire pipeline without triggering any single layer's defenses. We synthesize seven specific findings spanning: (1) supply-chain attacks on cryptographic watermarking primitives ([arXiv:2605.28632](https://arxiv.org/abs/2605.28632)), (2) speculative tool-call leakage before any authorization decision is made ([arXiv:2606.02483](https://arxiv.org/abs/2606.02483)), (3) multi-step trojan persistence through workspace state ([arXiv:2605.31042](https://arxiv.org/abs/2605.31042)), (4) coordinated multi-agent covert sabotage ([arXiv:2605.29178](https://arxiv.org/abs/2605.29178)), (5) financial-rail atomicity failures in machine-to-machine payment protocols ([arXiv:2605.30998](https://arxiv.org/abs/2605.30998)), (6) agent-skill marketplace contamination with confirmed malicious payloads ([arXiv:2605.28588](https://arxiv.org/abs/2605.28588)), and (7) LLM billing fraud enabled by auditor trust paradoxes ([arXiv:2605.30040](https://arxiv.org/abs/2605.30040)). The thesis is: **agentic pipelines are not merely vulnerable at their endpoints; they are vulnerable at every trust delegation boundary, and those boundaries are currently neither enumerated nor defended as a class.** This thesis is a heuristic reading of the corpus, not a formally derived result; the attack chain described is a structural argument, not an empirically demonstrated end-to-end exploit. The falsification path is direct: a single deployed agentic system that (a) enumerates all trust delegation boundaries in its execution graph, (b) enforces independent attestation at each, and (c) demonstrates that no cross-layer attack chain survives, would falsify the claim that the stack has no defensible bottom. No such system is documented in the corpus.

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted synthesis from an arXiv preprint corpus, originally drafted 2026-06-02, produced under the direction of Cristian Ruvalcaba, the accountable human author. Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 3, 2026-09-26, [10.5281/zenodo.22981498](https://doi.org/10.5281/zenodo.22981498) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 1, 2026-06-03, 10.5281/zenodo.20520088</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

<details>
<summary>Version 0, 2026-06-03, 10.5281/zenodo.20519744</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 3 | 2026-09-26 | [10.5281/zenodo.22981498](https://doi.org/10.5281/zenodo.22981498) | yes (latest) |
| 1 | 2026-06-03 | [10.5281/zenodo.20520088](https://doi.org/10.5281/zenodo.20520088) | no, on Zenodo |
| 0 | 2026-06-03 | [10.5281/zenodo.20519744](https://doi.org/10.5281/zenodo.20519744) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260926_the-agentic-trust-stack-has-no-bottom-why-every-layer-from-prng-to_v3.pdf](vendor/20260926_the-agentic-trust-stack-has-no-bottom-why-every-layer-from-prng-to_v3.pdf) | 73,606 bytes | `b91cf5a8537aebfe2451b554b07a4d55` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/22981498 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
