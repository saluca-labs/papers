# Geometric depletion of enstrophy production in the extreme vorticity tail: a Reynolds-number study toward the Navier-Stokes regularity question

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20970675.svg)](https://doi.org/10.5281/zenodo.20970675)

> [!IMPORTANT]
> **Corrected.** The latest version (latest) carries a correction notice from the author, quoted under the [Abstract](#abstract). This work has 5 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** preprint  
**Latest version:** not stated, published 2026-07-02  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20970675 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20970675](https://doi.org/10.5281/zenodo.20970675). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**v5 = paper v0.6 (2026-07-01), a correction-and-extension revision** following an independent adversarial verification pass (every reference checked against its primary record; every derived claim re-derived; analysis code audited) and one new measurement. Corrections: the cross-Reynolds “statistically resolved at top-1%” claim is withdrawn (normal-vs-t interval slip; proper two-sample test now reported); the asserted “conservative” resolution-bias direction is falsified by a new paired coarse-graining experiment (§6.1) that measures the bias directly (−0.018±0.005 on the top-1% ratio) and finds it absorbs most of the observed cross-Reynolds difference; §7 now credits prior art (Lushnikov–Silantyev–Siegel 2021) whose periodic-domain threshold our scan reproduces, and downgrades the a=0.96 classification to inconclusive; two citation errors are fixed ([Yeung32768] author list, [CHH21] DOI). The central result, extreme-tail geometric depletion resolved below unity at both Reynolds numbers, is unchanged and strengthened by the measured systematic. A full change log precedes the references.

A human-led, agentic-AI research study of the geometric depletion of enstrophy production, D = <ω·Sω> / <|ω|²|S|>, in the extreme vorticity tail of three-dimensional turbulence, conducted entirely on consumer hardware (a single RTX 5090/5070 workstation) using a validated pseudospectral DNS and direct analysis of the Johns Hopkins Turbulence Database via a free SciServer container.

**Results (honest status).** At Rλ≈433 the extreme vorticity tail is more geometrically depleted than the bulk (regularizing), a result robust to an independent resample. At higher Reynolds number the extreme-tail ratio is *not resolvable* at ~5×10⁵ points: a data-provenance audit shows the isotropic8192 dataset mixes two Reynolds numbers (snapshots 0-4 at Rλ≈1200-1300, snapshot 5 at Rλ≈610) that must not be pooled, and a convergence audit shows order-unity scatter in the top-0.1% between statistically-identical snapshots. We make no claim of a Reynolds-number trend in the extreme tail. A one-dimensional Okamoto-Sakajo-Wunsch model corroborates the depletion *mechanism* in a decidable setting.

**Methodology and transparency.** The work was produced by an agentic large-language-model system (literature mapping via a Topic-Keyed Hash Routing memory, code authoring, computation, and drafting) under continuous human direction and validation; a human author is solely accountable for all claims. During the study the AI system twice produced confident but incorrect extreme-tail conclusions that a human-prompted audit retracted before they could stand, we report this as the central methodological result: an AI research apparatus built around an accountable human validation layer catches its own overreach. All code, data, and this disclosure are provided so the work is checkable.

This record is a preprint; results are reproducible from the public JHTDB datasets and the archived code.

## Corrections and version notes

**Version 4, 2026-07-02, [10.5281/zenodo.21124292](https://doi.org/10.5281/zenodo.21124292) (latest):**

> AI transparency: an agentic LLM system (Saluca Labs) performed search, coding, computation, and drafting under human direction; the human author validated and is accountable for all claims. No claim should be treated as established solely because an AI produced it.

<details>
<summary>Version 3, 2026-07-01, 10.5281/zenodo.21088279</summary>

AI transparency: an agentic LLM system (Saluca Labs) performed search, coding, computation, and drafting under human direction; the human author validated and is accountable for all claims. No claim should be treated as established solely because an AI produced it.

</details>

<details>
<summary>Version 2, 2026-06-30, 10.5281/zenodo.21084339</summary>

AI transparency: an agentic LLM system (Saluca Labs) performed search, coding, computation, and drafting under human direction; the human author validated and is accountable for all claims. No claim should be treated as established solely because an AI produced it.

</details>

<details>
<summary>Version 1, 2026-06-27, 10.5281/zenodo.20976447</summary>

AI transparency: an agentic LLM system (Saluca Labs) performed search, coding, computation, and drafting under human direction; the human author validated and is accountable for all claims. No claim should be treated as established solely because an AI produced it.

</details>

<details>
<summary>Version 0, 2026-06-27, 10.5281/zenodo.20970676</summary>

AI transparency: an agentic LLM system (Saluca Labs) performed search, coding, computation, and drafting under human direction; the human author validated and is accountable for all claims. No claim should be treated as established solely because an AI produced it.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 4 | 2026-07-02 | [10.5281/zenodo.21124292](https://doi.org/10.5281/zenodo.21124292) | yes (latest) |
| 3 | 2026-07-01 | [10.5281/zenodo.21088279](https://doi.org/10.5281/zenodo.21088279) | no, on Zenodo |
| 2 | 2026-06-30 | [10.5281/zenodo.21084339](https://doi.org/10.5281/zenodo.21084339) | no, on Zenodo |
| 1 | 2026-06-27 | [10.5281/zenodo.20976447](https://doi.org/10.5281/zenodo.20976447) | no, on Zenodo |
| 0 | 2026-06-27 | [10.5281/zenodo.20970676](https://doi.org/10.5281/zenodo.20970676) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [geometric_depletion_paper.pdf](vendor/geometric_depletion_paper.pdf) | 319,645 bytes | `bb23664bd9e1656350312d25acbc41c6` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/navier-stokes

## Source

Mirrored from Zenodo record https://zenodo.org/records/21124292 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
