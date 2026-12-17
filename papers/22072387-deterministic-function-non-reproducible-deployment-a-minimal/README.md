# Deterministic Function, Non-Reproducible Deployment: A Minimal Reproduction of Batch-Dependent Output Variation in a Language Model, and What It Implies for Auditability

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22072387.svg)](https://doi.org/10.5281/zenodo.22072387)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** report  
**Latest version:** not stated, published 2026-08-23  
**Status in this mirror:** current  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.22072387 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.22072387](https://doi.org/10.5281/zenodo.22072387). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Epistemic status: a reproduction and a position note, not a discovery.
Not peer reviewed. The underlying phenomenon was identified, characterised and fixed by
others, and this note says so throughout.

A transformer forward pass is a deterministic function of its weights, its input tokens and its
numeric environment. It is widely believed that setting sampling temperature to zero therefore
restores reproducibility. It does not, because the kernels used to serve the model are not
batch-invariant: the reduction order inside them depends on which other requests share the
batch.

We report a minimal reproduction requiring no GPU, no API key and no cluster. Using greedy
decoding throughout, so that sampling is absent rather than merely disabled, we find that:

- the same configuration run twice is bitwise identical, at every precision and batch size
tested;

- at bfloat16 the identical prompt produces a different answer from generated token 13 onward as
soon as it shares a batch with unrelated requests;

- the operative variable is whether the request is alone, not how large the batch is: batches of
2, 4, 8 and 32 all diverge at the same token and produce text identical to one another;

- at float32 the perturbation is present and extensive, altering 146,797 of 151,936 output
scores, but sits four orders of magnitude below the margin between leading candidates and never
reaches the output.

No padding is used anywhere: filler sequences are truncated to exactly the length of the
sequence under test, so each batch is a clean rectangle and the row under test is mathematically
identical whether computed alone or in company. Every measured difference is floating-point
reduction order.

We argue the practical consequence concerns records rather than model behaviour. Determinism
does not confer predictability; it confers the possibility of reconstruction, and that possibility
is forfeited by serving stacks which do not retain the inputs and numeric conditions under which
an output was produced.

All code, captured output and machine-readable results:
[github.com/saluca-labs/llm-determinism-probe](https://github.com/saluca-labs/llm-determinism-probe)
(Apache-2.0).

## Corrections and version notes

**Version 0, 2026-08-23, [10.5281/zenodo.22072388](https://doi.org/10.5281/zenodo.22072388) (latest):**

> Reproduction and position note. Not peer reviewed. All figures from a single CPU run on 2026-08-23; reproduction code is public under Apache-2.0.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-08-23 | [10.5281/zenodo.22072388](https://doi.org/10.5281/zenodo.22072388) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [Deterministic-Function-Non-Reproducible-Deployment.pdf](vendor/Deterministic-Function-Non-Reproducible-Deployment.pdf) | 228,416 bytes | `de5e6e21be8e69fa0c8798cb5c8e1916` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/llm-determinism-probe
- https://github.com/saluca-labs/velamen

Other related identifiers on the record:

- references: https://www.saluca.com/p/demystifying-ai-an-llm-is-a-function

## Source

Mirrored from Zenodo record https://zenodo.org/records/22072388 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
