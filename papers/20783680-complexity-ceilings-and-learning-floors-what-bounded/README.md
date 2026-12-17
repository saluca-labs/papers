# Complexity Ceilings and Learning Floors: What Bounded Arithmetic, Metaheuristic Convergence, and Distributed SGD Actually Share, and What They Do Not

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20783680.svg)](https://doi.org/10.5281/zenodo.20783680)

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-21  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20783680 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20783680](https://doi.org/10.5281/zenodo.20783680). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Recent work across computational complexity theory, metaheuristic optimization, and distributed machine learning has independently encountered a recurring structural tension: the limits of what can be formally proved, efficiently searched, or reliably communicated constrain what can be learned or optimized. This paper attempts a cautious cross-domain synthesis, asking whether these limits share a common logical or architectural structure. The connections identified below are **heuristic readings** of structural resemblance across formalisms, not derivations from a shared formal framework; they are offered as disciplined conjectures, not theorems. Drawing on four preprint sources selected by the explicit process described in §1.1, we identify three defensible, hedged connections. First, the unprovability of strong complexity lower bounds within bounded arithmetic theories such as APC1 [corpus:arxiv:2305.15235v1#chunk10] implies that formal verification of certain algorithmic guarantees faces foundational proof-theoretic limits within those same frameworks, a constraint that is logically independent of, but conceptually parallel to, the practical convergence limits facing distributed SGD [corpus:arxiv:2005.07866v1#chunk1]. Second, the Student-Teacher game proof technique in bounded arithmetic [corpus:arxiv:2305.15235v1#chunk25] bears a surface resemblance to supervised learning paradigms, but the available sources do not establish structural isomorphism. Third, PSO's intensification/diversification tradeoff [corpus:arxiv:1003.1599v2#chunk17] and distributed SGD's master-worker broadcast architecture [corpus:arxiv:2005.07866v1#chunk1] share a functional topology, global-best propagation versus gradient aggregation, but the cited sources do not establish communication-complexity bounds for either, and the analogy is not formally quantified. We are explicit about what the sources support, what they do not, and where genuine cross-domain synthesis ends and speculation begins. All sources are preprints and are treated accordingly throughout. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 0911.3482v5, 1003.1599v2, 1308.5369v2, 2005.07866v1, 2305.15235v1, 2407.02419v4, 2503.12687v1, 2504.04416v1

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 0, 2026-06-21, [10.5281/zenodo.20783681](https://doi.org/10.5281/zenodo.20783681) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-06-21 | [10.5281/zenodo.20783681](https://doi.org/10.5281/zenodo.20783681) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260621_complexity-ceilings-and-learning-floors-what-bounded-arithme_v2.pdf](vendor/20260621_complexity-ceilings-and-learning-floors-what-bounded-arithme_v2.pdf) | 77,690 bytes | `d2d1c060205857677bcb94a4aa207751` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20783681 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
