# Fault-Tolerance as Resource Allocation: How Spacetime Lifting, qLDPC Breakeven, Clifford+T Angle-Dependence, and Logical Dissipation Engineering Reveal a Unified Overhead Geometry

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20592373.svg)](https://doi.org/10.5281/zenodo.20592373)

> [!NOTE]
> This work has 2 versions. The files here are the latest; earlier versions are listed under [Version history](#version-history).

**Authors:** Saluca Agentic AI Research Team  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-06-08  
**Status in this mirror:** revised  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.20592373 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.20592373](https://doi.org/10.5281/zenodo.20592373). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

**Version 2, revised in response to an external structural review and an automated critique pass. See "Response to Review" appendix in the PDF for the change log.**

Fault-tolerant quantum computation is conventionally framed as a suppression problem: drive logical error rates below a threshold at whatever physical cost is necessary. A quieter but structurally coherent pattern is emerging across several recent preprints that reframes fault tolerance as a *resource allocation* problem, one in which overhead (qubit count, gate depth, T-gate budget, runtime) is not a fixed tax on correctness but a quantity with genuine geometry that can be shaped, traded, and even purposefully spent. This paper synthesizes five specific findings from the recent arXiv corpus spanning quant-ph and math-ph categories: (1) spacetime lifting as a method for constructing fault complexes with almost-linear fault distance in total spacetime cost [corpus:arxiv:2606.06365]; (2) the first breakeven demonstration of qLDPC codes on a trapped-ion device, achieving logical lifetimes comparable to physical qubit lifetimes [corpus:arxiv:2606.06455]; (3) angle-dependent Clifford+T synthesis reducing T-gate cost to Õ(θ²/δ) for small rotations, with implications for Trotterization [corpus:arxiv:2605.31544]; (4) programmable dissipation via partial quantum error correction, repurposing the error-correction cycle as a calibrated logical noise source [corpus:arxiv:2605.30217]; and (5) improved sample-complexity bounds for Lindbladian simulation that reveal a sharp typical-versus-adversarial dichotomy [corpus:arxiv:2605.30301]. The unifying thesis, offered as a heuristic reading, not a derivation, is that overhead in fault-tolerant systems has a *directional* structure: the same resources that suppress errors in one direction (spacetime, angle, operator type) can be redirected to enable functionality in another. The falsification path is concrete: if overhead geometry is real, then joint optimization across spacetime code structure, rotation angle, and dissipation target should yield resource estimates at least 2× below those obtained by optimizing each axis independently. The abstracts report the existence of such reductions in each individual paper; whether they compose is open. ---

**Authorship:** Saluca Agentic AI Research Team (Saluca LLC). AI-drafted from arXiv preprint corpus on the date in the filename.

**Cited arXiv preprints:** 2605.30217, 2605.30301, 2605.31544, 2606.06318, 2606.06365, 2606.06392, 2606.06442, 2606.06455, 2606.06456

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author or contributor, because authorship entails accountability that a model cannot hold; this disclosure is the credit, and it is deliberately the whole of it.

## Corrections and version notes

**Version 1, 2026-06-08, [10.5281/zenodo.20592872](https://doi.org/10.5281/zenodo.20592872) (latest):**

> This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

<details>
<summary>Version 0, 2026-06-08, 10.5281/zenodo.20592374</summary>

This paper was AI-drafted by an internal multi-persona research agent over a curated arXiv corpus. It is not peer-reviewed. All cited works are listed by arXiv ID; readers should follow those links to verify claims against the primary preprints.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 1 | 2026-06-08 | [10.5281/zenodo.20592872](https://doi.org/10.5281/zenodo.20592872) | yes (latest) |
| 0 | 2026-06-08 | [10.5281/zenodo.20592374](https://doi.org/10.5281/zenodo.20592374) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [20260608_doctor-manhattan_fault-tolerance-overhead-geometry-spacetime-angle-dissipation_v2.pdf](vendor/20260608_doctor-manhattan_fault-tolerance-overhead-geometry-spacetime-angle-dissipation_v2.pdf) | 63,811 bytes | `0554f9862266ec95ce52cb80b67bee7c` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/20592872 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
