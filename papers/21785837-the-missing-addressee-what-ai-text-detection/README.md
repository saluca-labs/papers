# The Missing Addressee: What AI-Text Detection Actually Measures

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21785837.svg)](https://doi.org/10.5281/zenodo.21785837)

> [!IMPORTANT]
> **Corrected.** The latest version (latest) carries a correction notice from the author, quoted under [Corrections and version notes](#corrections-and-version-notes). This work has 1 version; cite the concept DOI to always reach the corrected text.

**Authors:** Ruvalcaba, Cristian  
**Type:** workingpaper  
**Latest version:** not stated, published 2026-08-04  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.21785837 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.21785837](https://doi.org/10.5281/zenodo.21785837). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

*Working paper. Saluca Labs.*

The StoryScope corpus study (Maryland and Google DeepMind, 2026) found that narrative structure
separates human from machine writing while retaining over 97 percent of classification performance
with every stylistic signal removed. This paper offers an interpretation of that result and an
original measurement testing it across five authors.

**Interpretation.** The four structural markers StoryScope identifies - narrators
who over-explain the theme, an absence of subplots, emotion rendered as physical sensation, and
never addressing the reader - are not four properties. They are one property observed four ways:
the absence of somebody aiming something at somebody else. On this reading the classifier is not
detecting a machine, it is detecting that no perspective is being transmitted.

**Measurement.** That reading predicts the markers should track communicative
situation rather than authorship. Over a 589,304-word, five-author, fourteen-register
dataset, reader address follows a monotonic gradient by audience: 0.6 per thousand
words in peer-facing specialist writing, 8.2 in general-audience writing, 15.4 in creative
work - a 26-fold spread holding across mathematics, complexity theory, security, fiction
and technical practice.

**The floor is absolute.** Across 36,303 words of arXiv abstracts by two different
authors in two different fields there are **exactly zero second-person references**.
A detector keyed to this marker does not flag peer-facing academic writing at some elevated
probability; it flags it deterministically, because the marker is absent from the register by
convention.

**What the data refused.** An earlier single-author version of this work reported a
240-fold register effect and proposed that structural markers form two families. Extending to four
more writers weakened the first claim and falsified the second. A variance decomposition puts
within-author variation only 36 percent above between-author variation, so register and author
contribute at comparable scale; and burstiness proves *less* author-stable than reader
address, not more. A reported 125-fold difference in em-dash frequency turned out to be a
character-encoding artefact - the measure counted only U+2014, while the same author typed dashes
as en dashes and double hyphens elsewhere. All three corrections are reported in the paper rather
than quietly dropped.

**Consequence.** A detector keyed to the strongest marker identifies writing in
forms where addressing the reader is proscribed, which is most academic and technical writing. This
is the same mechanism that saw seven detectors flag 61 percent of second-language student essays;
our measurement suggests the penalty against specialist register is categorical rather than
statistical, and that anyone whose difficulty lies in the expected form rather than in the thought
is exposed twice.

Limits are stated per-section rather than once: five authors is a small sample, registers are
not matched across authors, abstracts are not full papers and may overstate the floor, the measures
are regex proxies rather than classifiers, StoryScope measured fiction, and no verdict about any
text is computed here. Falsification conditions are given explicitly.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction, and is credited as a contributor. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author, because authorship entails accountability that a model cannot hold.

## Corrections and version notes

**Version 0, 2026-08-04, [10.5281/zenodo.21785838](https://doi.org/10.5281/zenodo.21785838) (latest):**

> Builds on the StoryScope corpus study, which the authors did not run and have not replicated. Revised from a single-author draft after cross-author replication: the register effect holds in weakened form, the two-families claim is withdrawn, and an em-dash result was found to be a character-encoding artefact. All markers are regex proxies, not classifiers; no detection verdict is computed.

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| 0 | 2026-08-04 | [10.5281/zenodo.21785838](https://doi.org/10.5281/zenodo.21785838) | yes (latest) |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [THE-MISSING-ADDRESSEE.md](vendor/THE-MISSING-ADDRESSEE.md) | 18,774 bytes | `6b9f5b4f080db895de4ee53ba659c9a8` | mirrored, md5 verified |
| [THE-MISSING-ADDRESSEE.pdf](vendor/THE-MISSING-ADDRESSEE.pdf) | 286,400 bytes | `05d84005ae5466aefbc8d84b3bc6f346` | mirrored, md5 verified |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/21785838 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
