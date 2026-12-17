# Checking a Machine-Scale Proof Claim with Curated, Provenance-Bound Context: A Static Audit of the November 2026 Lean Release Claiming the Riemann Hypothesis

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24411189.svg)](https://doi.org/10.5281/zenodo.24411189)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** 0.1, published 2026-11-21  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.24411189 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.24411189](https://doi.org/10.5281/zenodo.24411189). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

On 20 November 2026 a four-page note announced a proof of the Riemann Hypothesis and of the Generalized Riemann Hypothesis, released only as a Lean 4 development of 175,187 files and 17,374,215 lines. This research note reports a static audit of that release and the method used to keep the audit honest at that scale: a curated context pack in which every item carries its origin and SHA-256, a hash-chained retrieval store (TKHR) built from it, and a rule that a claim counts as supported only when a quote is found at the cited lines of a hashed primary item.

**Status.** The formal target is Mathlib's own RiemannHypothesis plus GRH for Dirichlet L-functions only. The source contains no sorry, admit, axiom, native_decide, extern, unsafe, opaque or kernel-skipping option; three metaprograms bypass elaboration-time checks while leaving kernel checking in place. The independent comparator run (two kernel designs) had not reported at 2026-11-21 03:41 UTC, so the claim is graded **UNVERIFIED**. Compilation is not the comparator check. This note takes no position on whether the claim is true and will be revised by a new version under the same concept DOI when the verifiers report.

**Method results.** Of 44 load-bearing claims asked as English questions, 37 were retrieved from the curated pack within the top five passages (32 without identifier splitting); 6 planted false claims and all 132 mutated citations were rejected; adding uncurated bulk (2,000 files) cost one claim; adding our own audit notes made our commentary the top answer for 25 of 44 questions. The checks caught three errors in our own earlier notes, corrected here, including an overstated reading of Lean issue #16489.

**Bundle.** Code (the checks and the corpus builder), the claim fixture, results, a chunk index without text, the context-pack manifest with SHA-256 per item, and the claims ledger. The Lean development, the claimant's note and the community verification repository state no licence and are not redistributed; they are cited by URL and hash.

Not peer reviewed. Prepared with AI assistance (see Notes).

## Corrections and version notes

**Version 0.1, 2026-11-21, [10.5281/zenodo.24411190](https://doi.org/10.5281/zenodo.24411190) (latest):**

> AI disclosure: drafted, and its checks built and run, by Saluca's agentic research apparatus, which includes large language models from Anthropic, the same family of models named in the claim under review. No model is an author. The named human author reviewed the deposit and is accountable for it. Not peer reviewed. The report text is CC-BY-4.0; the code in the bundle (code/) is Apache-2.0, see code/LICENSE-APACHE-2.0.txt. Third-party material (the Lean archive, the note, the community repository, Lean issue text) is cited by URL and SHA-256 and is not included.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0.1 | 2026-11-21 | [10.5281/zenodo.24411190](https://doi.org/10.5281/zenodo.24411190) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20261120_checking-a-machine-scale-proof-claim-with-curated-provenance-bound-context_v1.pdf](vendor/20261120_checking-a-machine-scale-proof-claim-with-curated-provenance-bound-context_v1.pdf) | 365,351 bytes | `faeb592490c8a3fedf05b29c9a482a5d` | mirrored, md5 verified |
| [paper.md](vendor/paper.md) | 27,297 bytes | `23922126bdede70a1c856325c8cffbca` | mirrored, md5 verified |
| [rh-lean-response-bundle-v0.1.zip](vendor/rh-lean-response-bundle-v0.1.zip) | 1,079,630 bytes | `d5d164b89d3f05ba5b42fea72b3317b7` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/leanprover-community/mathlib4
- https://github.com/leanprover-community/riemann-hypothesis
- https://github.com/leanprover/lean4

Other related identifiers on the record:

- references: https://doi.org/10.5281/zenodo.21247053
- references: https://doi.org/10.5281/zenodo.23125188
- reviews: https://alpo.ge/remark.pdf

## Source

Mirrored from Zenodo record https://zenodo.org/records/24411190 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
