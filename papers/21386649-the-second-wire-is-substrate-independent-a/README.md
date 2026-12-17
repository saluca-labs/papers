# The Second Wire Is Substrate-Independent: A Neuron-Free Testbed for Ephaptic-Axonal Interference

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21386649.svg)](https://doi.org/10.5281/zenodo.21386649)

**Authors:** Ruvalcaba, Cristian; Saluca Agentic AI Research Team  
**Type:** preprint  
**Latest version:** not stated, published 2026-07-16  
**Status in this mirror:** current  
**Licence:** CC-BY-NC-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.21386649 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.21386649](https://doi.org/10.5281/zenodo.21386649). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Rebbin et al. (bioRxiv, 2025) argue that neural self-organization is shaped by interference between two co-propagating channels moving at different speeds: fast axonal spikes (~0.62 mm/ms) and a slow, sub-threshold ephaptic phase advance (~0.08 mm/ms). Their interference produces a non-monotonic, cosinusoidal variation of synchrony with distance whose wavelength scales inversely with oscillation frequency, `lambda = 1/[f(1/v_ep - 1/v_ax)]`. A natural objection, raised in their own Q&A, is that a "Mexican hat" of short-range excitation and long-range inhibition could reproduce the same spatial bump without any ephaptic physics. We approach that identifiability question from an unexpected direction. We build the two-channel, two-speed motif in a substrate with no neurons, no ions, and no ephaptic physics, a mesh of software agents in which the fast channel is directed message passing and the slow channel is a bias diffusing through shared memory, and ask whether the observational signature survives. It does, quantitatively. The neuron-free mesh reproduces the ripple (measured wavelength 2.48 mm vs. 2.30 mm predicted at 40 Hz), its frequency scaling (`lambda ∝ 1/f`, fitted slope 0.0975 vs. 0.0919 predicted, intercept near zero, R² = 0.991), its dependence on the conduction-speed difference, and the field-dependent developmental banding. We argue this cuts both ways: the interference motif is a general, substrate-independent computational primitive of interest to neuromorphic and multi-agent design, and, because a system with no ephaptic physics reproduces the signature and its scaling, observing that signature in cortex does not by itself identify ephaptic causation. This is analogy, not homology: a model organism for a mechanism, one abstraction beyond a cell culture.

**AI disclosure.** Authored by Cristian Ruvalcaba with the Saluca Agentic AI Research Team (a human-directed, multi-agent large-language-model research system). The human researcher originated the question, a substrate-independence reading of Rebbin et al.'s ephaptic-axonal model, made all methodological and go/no-go decisions, reviewed the outputs, and is solely accountable for every claim. The agentic system designed and built the neuron-free testbed, ran the simulations, analysed the results, and drafted the manuscript under continuous human direction and validation. No claim should be treated as established solely because an AI produced it; this preprint is not peer-reviewed.

*This is a preprint; it is not peer-reviewed. It is a model organism for a mechanism, analogy, not homology, and makes no claim about ion channels, astrocytes, or real cortex.*

## Corrections and version notes

**Version 0, 2026-07-16, [10.5281/zenodo.21386650](https://doi.org/10.5281/zenodo.21386650) (latest):**

> Companion code and data (ephaptic_sim.py, run.py, testbed-spec.md, results.json, figures) are included in the deposit and reproduce every figure with `python run.py`. No line of code computes the wavelength law; the wavelength is a measured output.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-07-16 | [10.5281/zenodo.21386650](https://doi.org/10.5281/zenodo.21386650) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [ephaptic-shi-preprint.pdf](vendor/ephaptic-shi-preprint.pdf) | 306,300 bytes | `e4e42c749b7d813546bd3abff3152ce1` | mirrored, md5 verified |
| [ephaptic-shi-testbed.zip](vendor/ephaptic-shi-testbed.zip) | 535,540 bytes | `857fbf49546c02568ac7bb16c5526982` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-NC-4.0 ([text](../../LICENSES/CC-BY-NC-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Code and data:

- https://github.com/saluca-labs/ephaptic-shi-testbed

Other related identifiers on the record:

- references: https://doi.org/10.1101/2025.11.03.686361

## Source

Mirrored from Zenodo record https://zenodo.org/records/21386650 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
