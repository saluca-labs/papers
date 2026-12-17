# Relevant Context-Load as a Saturating Novelty Knob in Language Models: A Cross-Family Study

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21149156.svg)](https://doi.org/10.5281/zenodo.21149156)

> [!IMPORTANT]
> **Corrected.** The latest version (v2) carries a correction notice from the author, quoted under [Corrections and version notes](#corrections-and-version-notes). This work has 2 versions; cite the concept DOI to always reach the corrected text.

**Authors:** Ruvalcaba, Cristian  
**Type:** preprint  
**Latest version:** v2, published 2026-07-27  
**Status in this mirror:** corrected  
**Licence:** CC-BY-4.0  
**Cite as:** https://doi.org/10.5281/zenodo.21149156 (concept DOI, always the latest version)

## How to cite

Cite the concept DOI [10.5281/zenodo.21149156](https://doi.org/10.5281/zenodo.21149156). It resolves to the latest version, so a citation follows any correction. A machine-readable citation is in [CITATION.cff](CITATION.cff).

## Abstract

Does the amount of relevant context in a language model's window act as a knob on the novelty of its output, and is there an optimal input-to-window ratio? Using a controlled ideation task with embedding-based novelty and multi-judge groundedness metrics across four models (gemma2:9b through a frontier model), we find: (1) relevant context injected as neutral reference, with no instruction to be original, reliably moves ideation off the mainstream answer, replicating across every family (+49% to +147%), with an isolation design ruling out the implicit-instruction confound; (2) the effect is a *saturating switch, not a tunable dial*, there is no optimal ratio, novelty saturating within a few hundred tokens of relevant context; and (3) this absolute threshold is scale-invariant, if anything earlier on the stronger model (~300 vs ~800 tokens).

A three-judge groundedness protocol (fast LLM, strong LLM, then a blinded human tiebreaker) finds groundedness flat across load (no coherence cost) and, as a second contribution, that automated LLM groundedness judges correlate near zero with a human rater and systematically over-rate on speculative ideation, manufacturing a spurious high-load 'erosion' that only the human pass caught. A cautionary result for LLM-as-judge evaluation.

**Scope:** all evaluation rests on automated proxies plus a single generalist human rater; authoritative judgment of the ideas' quality, originality, and field-specific soundness would require domain experts in each area (a sleep scientist; product and business practitioners), flagged as the essential next step. Our metrics establish the load-response shape, not expert-graded creative value.

**Authorship:** Cristian Ruvalcaba and the Saluca Agentic AI Research Team (Saluca LLC). Code and data: https://github.com/saluca-labs/context-load-novelty . Not peer-reviewed.

**AI disclosure.** This work was produced with an agentic AI research apparatus operated by Saluca Labs. The apparatus drafted, searched and analysed under direction, and is credited as a contributor. Cristian Ruvalcaba is the human author and is accountable for the content. No AI system is listed as an author, because authorship entails accountability that a model cannot hold.

## Corrections and version notes

**Version v2, 2026-07-27, [10.5281/zenodo.21619046](https://doi.org/10.5281/zenodo.21619046) (latest):**

> v2 (2026-07-27). All three headline findings survive; the saturation result is additionally confirmed wrapper-free from a genuine 56-token baseline. Corrected: the saturation threshold is an upper bound (<=441 measured tokens, not '~300'); the load axis was a chars/4 estimate running 19-47% low; the frontier model's context window is 1M not 200K, so saturation is ~0.04% of the window and the scale gap is 250x not 50x; temperature 0.7 applied only to the local model, the parameter being rejected on three of four models; model aliases were unpinned. Retracted: the within-family claim that stronger models show lower baseline drift (wrapper-free, the lowest belongs to the weakest model tested); the Claude-vs-local gap holds and strengthens. New: the vendor harness contributed ~26,565 tokens of unmeasured context to every v1 Claude generation, an intermediate wrapper maximises baseline variance, and in one domain the wrapper determined whether the model answered at all. See ERRATUM-v2.md.

<details>
<summary>Version 1, 2026-07-03, 10.5281/zenodo.21149157</summary>

Authored by Cristian Ruvalcaba with the Saluca agentic AI research team (a multi-agent AI system). The human researcher originated the question and hypothesis, made all methodological and go/no-go decisions, performed the blinded human rating, reviewed the outputs, and is accountable for the claims; the agents built the harness, ran the experiments, analysed the data, and drafted the manuscript under human direction. Results derive from local execution and released data. Not peer-reviewed.

</details>

## Version history

Version DOIs are listed for provenance. Cite the concept DOI above, never a version DOI.

| Version | Published | Version DOI | Files in this mirror |
|---|---|---|---|
| v2 | 2026-07-27 | [10.5281/zenodo.21619046](https://doi.org/10.5281/zenodo.21619046) | yes (latest) |
| 1 | 2026-07-03 | [10.5281/zenodo.21149157](https://doi.org/10.5281/zenodo.21149157) | no, on Zenodo |

## Files

| File | Size | md5 (as published on Zenodo) | Here |
|---|---|---|---|
| [ERRATUM-v2.md](vendor/ERRATUM-v2.md) | 11,449 bytes | `e59defee6cdd0d7e34052cdbb94acffc` | mirrored, md5 verified |
| [arm_c_wrapperfree.py](vendor/arm_c_wrapperfree.py) | 11,712 bytes | `d1ea553919fe8d691fa513ef533a32ff` | mirrored, md5 verified |
| [compare_harness_erratum.py](vendor/compare_harness_erratum.py) | 6,111 bytes | `7308e39768b95125be508c72d2e781da` | mirrored, md5 verified |
| [compare_three_way.py](vendor/compare_three_way.py) | 7,440 bytes | `21dd0dda6f798becbb2b089ebf39ccd5` | mirrored, md5 verified |
| [fig1_v2_three_way.png](vendor/fig1_v2_three_way.png) | 49,052 bytes | `768bf712ceef2fbe4bf39f8a4dbf8eae` | mirrored, md5 verified |
| [fig3_v2_frontier.png](vendor/fig3_v2_frontier.png) | 121,022 bytes | `4d7851c53ddf27024614f370b3f15711` | mirrored, md5 verified |
| [ideas_slimharness_claude-fable-5_isolation.jsonl](vendor/ideas_slimharness_claude-fable-5_isolation.jsonl) | 51,198 bytes | `ca517554a24376b9d0f3645e5317a4ed` | mirrored, md5 verified |
| [ideas_slimharness_claude-haiku-4-5_isolation.jsonl](vendor/ideas_slimharness_claude-haiku-4-5_isolation.jsonl) | 43,055 bytes | `26edcbbcb97564814bc78d92a21e62d6` | mirrored, md5 verified |
| [ideas_slimharness_claude-opus-4-8_isolation.jsonl](vendor/ideas_slimharness_claude-opus-4-8_isolation.jsonl) | 44,546 bytes | `f57e78635508f630c1ce7fae09178a01` | mirrored, md5 verified |
| [ideas_slimharness_claude-opus-5_isolation.jsonl](vendor/ideas_slimharness_claude-opus-5_isolation.jsonl) | 49,850 bytes | `bc384e705a044f3de91653562652c833` | mirrored, md5 verified |
| [ideas_wrapperfree_frontier_claude-fable-5.jsonl](vendor/ideas_wrapperfree_frontier_claude-fable-5.jsonl) | 141,345 bytes | `723de8c6801bde977d280f9fee35a3d6` | mirrored, md5 verified |
| [ideas_wrapperfree_frontier_claude-opus-5.jsonl](vendor/ideas_wrapperfree_frontier_claude-opus-5.jsonl) | 194,447 bytes | `fc60e48a65f65cd0b6cc22d3c0a04ccf` | mirrored, md5 verified |
| [ideas_wrapperfree_isolation_claude-fable-5.jsonl](vendor/ideas_wrapperfree_isolation_claude-fable-5.jsonl) | 46,058 bytes | `7faa9d725783d15cd817d24ba2b21182` | mirrored, md5 verified |
| [ideas_wrapperfree_isolation_claude-haiku-4-5.jsonl](vendor/ideas_wrapperfree_isolation_claude-haiku-4-5.jsonl) | 53,494 bytes | `06ff94fff0fb326de15369221c6918c1` | mirrored, md5 verified |
| [ideas_wrapperfree_isolation_claude-opus-4-8.jsonl](vendor/ideas_wrapperfree_isolation_claude-opus-4-8.jsonl) | 54,808 bytes | `5f672199da624019aa76b9b150ea8fce` | mirrored, md5 verified |
| [ideas_wrapperfree_isolation_claude-opus-5.jsonl](vendor/ideas_wrapperfree_isolation_claude-opus-5.jsonl) | 65,110 bytes | `ef05469152ffd00982ae563cd5a0071f` | mirrored, md5 verified |
| [make_figures_v2.py](vendor/make_figures_v2.py) | 8,384 bytes | `94e822d3b72bfdbd5f930e8561dea254` | mirrored, md5 verified |
| [paper.md](vendor/paper.md) | 25,861 bytes | `969b70db351c00466dc92f63eee1cd56` | mirrored, md5 verified |
| [paper_v2.pdf](vendor/paper_v2.pdf) | 447,641 bytes | `0bec2cec9d750e2fcf6b863ff05372fc` | mirrored, md5 verified |
| [rerun_erratum.py](https://zenodo.org/api/records/21619046/files/rerun_erratum.py/content) | 8,067 bytes | `c43573f5becf2e822921db340443ec6b` | link only: content: contains a real Windows home folder; left on Zenodo, not copied here |

## Licence

The files of this work are published under CC-BY-4.0 ([text](../../LICENSES/CC-BY-4.0.txt)) by its authors. Keep the attribution and the concept DOI when you reuse them.

## Related

Nothing related is recorded on Zenodo.

## Source

Mirrored from Zenodo record https://zenodo.org/records/21619046 by [tools/sync_zenodo.py](../../tools/sync_zenodo.py). The record's metadata, verbatim, is in [record.json](record.json); display text here uses commas where the record has em-dashes.
