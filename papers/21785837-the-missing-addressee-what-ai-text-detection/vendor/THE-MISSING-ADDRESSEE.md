# The Missing Addressee: What AI-Text Detection Actually Measures

**Audience determines the strongest machine marker. Perspective is the invariant.**

*Saluca Labs. Working paper, drafted 2026-08-04.*

> **Scope and provenance.** Builds on the StoryScope corpus study (University of Maryland and
> Google DeepMind, 2026), which we did not run and have not replicated. Our contribution is an
> interpretation of its markers plus an original measurement over a **589,304-word, five-author,
> fourteen-register dataset** assembled for this paper. All marker measurements are regex proxies,
> not classifiers; nothing here is a detector and no verdict is computed.
>
> **On method.** An earlier single-author version of this paper reported a 240-fold register effect
> and proposed that structural markers fall into two families. Extending the measurement to four
> more writers confirmed the first claim in weakened form and **falsified the second.** Both
> outcomes are reported below. We would rather publish the correction than the tidier draft.

---

## 1. The finding this starts from

StoryScope compared 61,000 stories: 10,000 prompts, each answered by a human author and five models
from five companies across two countries. Then it discarded the prose. No vocabulary, no
punctuation, no rhythm. A classifier seeing only narrative structure separated human from machine at
**93.2%**, against 96% with style included, so **over 97% of the classification power survived with
every stylistic signal removed.** Running machine stories through a scrubber that removed AI
artefacts across seven categories moved structural accuracy from 95.5% to 93.9%, a drop of 1.5
points. In the authors' framing, style is a cheap edit and structure is not.

Four markers separated the populations:

| Marker | Machine | Human |
|---|---|---|
| Narrator states what the story meant | 77% | 52% |
| Stories with no subplot at all | 79% | 57% |
| Emotion rendered as physical sensation | 81% | 38% |
| Breaks the fourth wall, addresses the reader, names real things | rare | common |

The summary line was that **AI writes as if no one is watching.**

## 2. The reinterpretation

The four markers are usually read as a list of quirks. We think they are one property observed four
ways, and that reading is the paper's first claim.

Over-explaining a theme is what a writer does when not trusting a reader to arrive. Having no
subplot is what a text looks like when nothing exists except the errand. Rendering feeling as
physiology is what happens when there is no interior to report from. Never addressing the reader is
the same absence stated without disguise.

Each describes **the absence of somebody aiming something at somebody else.** On this reading the
classifier is not detecting a machine at all. It is detecting that no perspective is being
transmitted, and that absence leaves a measurable structural shape.

If that is right, a prediction follows immediately, and it is testable: **the markers should track
communicative situation rather than authorship.** Change the situation, hold the author constant,
and the markers should move. We tested it, then tested whether the result held for anyone else.

## 3. Dataset

**589,304 words, 328 documents, five authors, fourteen registers.** Each register is tagged by
*audience tier* - who the writing is aimed at - which is the axis the design turns on.

| Author | Registers | Words |
|---|---|---|
| Cory Doctorow | fiction, essay collections, newsletter | 191,996 |
| Terence Tao | arXiv abstracts, research blog | 131,530 |
| Scott Aaronson | arXiv abstracts, personal blog | 112,709 |
| Bruce Schneier | academic papers, general-audience essays | 92,551 |
| Cristian Ruvalcaba | screenplay (dialogue, action), MFA thesis and treatment, practitioner blogs, certification paper and academic chapter | 60,518 |

Tiers: **specialist** (peer-facing, where addressing the reader is proscribed by convention),
**general** (broad readership), **creative** (narrative, where a reader is addressed through a
persona).

Authors were selected for genuinely disparate published registers and open availability. Sources are
public: personal blogs, author-distributed texts, and the arXiv API. Doctorow's material is Creative
Commons licensed; the rest is measured but not redistributed.

**Contrast corpus.** A separate 134,871-word body of 81 articles from one publication, 2026,
human-directed and model-assisted throughout. It is not a control - it is neither purely human nor
purely machine, which is the condition most real text is now in.

**Method.** Regex proxies over two layers, following StoryScope's separation. Style: dash rate,
inflation vocabulary, symmetry constructions, explainer phrases, rule-of-three cadence. Structure:
second-person address, first-person reference, concreteness, aside rate, and **burstiness**, the
coefficient of variation of sentence length.

## 4. Result: reader address tracks audience, across every author

Pooled across all five writers, ignoring who wrote what:

| Tier | Docs | Words | Reader address /1k | Burstiness |
|---|---|---|---|---|
| specialist | 48 | 100,748 | **0.6** | 0.66 |
| general | 267 | 424,618 | **8.2** | 0.62 |
| creative | 13 | 63,938 | **15.4** | 0.71 |

A monotonic 26-fold gradient from specialist to creative, holding across mathematics, complexity
theory, security, fiction and technical practice. **The strongest "machine" marker in the detection
literature is, first and foremost, a measure of who the writing is for.**

Per register:

| Author | Register | Tier | Words | Reader /1k | Burstiness |
|---|---|---|---|---|---|
| Cristian | screenplay dialogue | creative | 3,880 | **48.5** | 0.90 |
| Cristian | practitioner blogs | general | 4,613 | 28.8 | 0.51 |
| Doctorow | newsletter | general | 47,305 | 18.9 | 0.72 |
| Doctorow | essays | general | 97,067 | 14.3 | 0.68 |
| Doctorow | fiction | creative | 47,624 | 13.3 | 0.71 |
| Cristian | screenplay action | creative | 12,434 | 13.0 | 0.65 |
| Aaronson | blog | general | 95,589 | 8.5 | 0.62 |
| Schneier | essays | general | 67,689 | 3.3 | 0.52 |
| Schneier | academic | specialist | 24,862 | 1.6 | 0.64 |
| Cristian | thesis + treatment | specialist | 19,837 | 0.7 | 1.08 |
| Tao | blog | general | 112,355 | 0.4 | 0.58 |
| Cristian | certification paper + chapter | specialist | 19,754 | 0.2 | 0.56 |
| Aaronson | abstracts | specialist | 17,120 | **0.0** | 0.47 |
| Tao | abstracts | specialist | 19,175 | **0.0** | 0.51 |

## 5. The floor is absolute

The specialist end is not merely low. Across **36,303 words of arXiv abstracts by two different
authors in two different fields, there are exactly zero second-person references.** Not a small
rate - zero occurrences, verified against raw text rather than inferred from a rounded average.

This is the paper's sharpest result and it was invisible in single-author data.

A detector keyed to reader address does not flag peer-facing academic writing at some elevated
probability. It flags it **deterministically**, because the marker is structurally absent from the
register by convention. Every author who writes an abstract writes one with no reader in it. That is
what an abstract is.

## 6. Register and author contribute comparably

Here the earlier single-author version overstated its case, and the correction matters.

Decomposing each marker into between-author and within-author-across-register components:

| Marker | Between-author | Within-author | Ratio W/B |
|---|---|---|---|
| reader address | 53.32 | 72.40 | **1.36** |
| burstiness | 0.007 | 0.011 | **1.63** |

Within-author variation exceeds between-author variation for reader address by 36%. That supports
the direction of the claim and **refutes any stronger form of it.** Register does not determine the
marker; register and author contribute at comparable scale.

The mechanism is visible in the per-register table. Within the general tier alone, reader address
runs 3.3 for Schneier, 8.5 for Aaronson, 14.3 and 18.9 for Doctorow, and 28.8 for Cristian - a
nine-fold spread among writers all addressing a broad readership. **Register sets the available
range. The author picks a point inside it.**

The within-author spread also turns out to be badly behaved as a summary statistic:

| Author | Spread (max/min) | High | Low |
|---|---|---|---|
| Aaronson | undefined | blog 8.5 | abstracts 0.0 |
| Tao | undefined | blog 0.4 | abstracts 0.0 |
| Cristian | 319x | screenplay dialogue 48.5 | certification paper 0.15 |
| Schneier | 2.1x | essays 3.3 | academic 1.6 |
| Doctorow | **1.4x** | newsletter 18.9 | fiction 13.3 |

Doctorow ranges across fiction, essay collections and a newsletter and moves by 1.4x. Schneier by
2.1x. The ratio is not a measure of an author's range; it is a measure of **whether that range
happens to include a peer-facing register**, where the denominator collapses toward zero and the
ratio explodes or ceases to exist. A single-author sample that spanned screenplay dialogue to
certification papers produced a 319-fold figure that is real for that author and representative of
nobody.

## 7. What did not survive

The earlier version proposed that the structural markers form **two families**: reader address
tracking the form a perspective travels in, burstiness tracking something closer to the presence of
a person. That required burstiness to be more author-stable than reader address.

**It is less.** Burstiness W/B is 1.63 against reader address's 1.36. Relative to how much it varies
between authors, burstiness varies *more* across an author's registers than the marker we called
genre-determined.

Nor is burstiness explained by audience: pooled by tier it is nearly flat at 0.66, 0.62 and 0.71.
It moves by register in ways that do not align with tier at all - Cristian's thesis at 1.08 against
his blogs at 0.51, Aaronson's abstracts at 0.47 against his blog at 0.62.

Something real remains: the two markers behave differently, and no single explanation covers both.
But the specific two-families story is not what the data shows, and we withdraw it. What replaces it
is narrower and better supported: **reader address is a measure of audience with a hard floor at the
specialist end. Burstiness is measuring something we have not identified.**

A second casualty is a punctuation result. The earlier version reported the contrast corpus carrying
em dashes at 125 times the rate of the author corpus, and built an argument on the asymmetry. **That
measure counted only U+2014.** Writers use three characters for the same rhetorical move, and which
one appears is a function of tool, era and file format rather than of writing. Counting all three:

| Corpus | Combined dash /1k |
|---|---|
| Doctorow essays | 6.13 |
| Schneier essays | 5.63 |
| Aaronson blog | 5.50 |
| Doctorow fiction | 5.44 |
| Doctorow newsletter | 5.24 |
| Schneier academic | 3.14 |
| Author corpus, all registers | **2.56** |
| Tao blog | 1.79 |
| Contrast corpus | **10.23** |

The author's certification paper uses dashes at 6.33 per thousand, typed as en dashes; his
practitioner blogs at 4.08, typed as double hyphens. The 0.08 figure described a keyboard, not a
prose style. The real gap is roughly fourfold, and professional general-audience writers cluster at
5 to 6 per thousand - so the contrast corpus sits at under twice the professional norm rather than
at an inhuman extreme.

We report this in detail because it is the exact failure the paper warns about: **a surface marker
that appears decisive, is trivially confounded, and would have been quoted as evidence.**

## 8. What this predicts about who gets accused

If reader address is primarily a measure of audience with an absolute floor in peer-facing writing,
then a detector keyed to it does not identify machines. It identifies **writing in forms where
addressing the reader is proscribed** - which is most academic and technical writing, by convention
rather than by deficiency.

This is not speculative. The same failure has already been measured in a different guise: three
years before this writing, seven detectors flagged **61% of essays by second-language writers** as
machine-generated while flagging almost none by native speakers. A recent replication found no
systematic bias across three detector families, so the tools improved; in a sixteen-system study,
English-language learners were still flagged more often. The bias shrank and did not vanish.

The mechanism is identical. **Penalise a form and you penalise whoever writes in that form**,
repeatedly, with the same people caught each time. Our measurement adds that for the strongest
structural marker, the penalty against specialist register is not statistical but categorical. The
accessibility case follows directly: anyone whose difficulty lies in the expected *form* rather than
in the thought - the ordinary situation for many neurodivergent writers - is exposed twice, once for
the form and once for using a tool to bridge it.

The reliability figures make this worse. Expert human annotators score **45-53%** on a two-way
human-machine choice, a coin flip. Sixteen commercial detectors over the same 192 texts disagreed by
fifty points, one catching 83% and another 29%. Fine-tuning a model on human style drops detection
from 97% to 3%. An unreliable instrument applied to an audience-correlated signal produces
confident, repeatable, wrong accusations against an identifiable group.

## 9. Perspective as the invariant

The constructive claim, and the one we hold beyond this dataset.

If the human signal in writing is the residue of a perspective aimed at a reader, then the durable
object was never the prose. It is the perspective, and the form is a carrier that has always been
negotiable: speech, letter, print, broadcast, and now a model. Each carrier has its own conventions,
and those conventions move the surface markers by more than an order of magnitude, as section 4
shows.

**For detection.** The useful question is not whether a machine was involved. It is whether anyone
is in the text - a different question with a different answer, and only one of them bears on whether
the writing is worth reading. Assessment regimes built on the first question are measuring the
carrier and calling it the cargo.

**For tool use.** The four markers name precisely what is lost when a model rewrites prose to sound
professional. It will resolve the unresolved thread, explain the point instead of letting it land,
and cut the tangent because a tangent reads as an error. **The smoothing is the flattening.** The
operative distinction is not tool or no tool; it is which layer the tool may touch. Translating form
while preserving perspective is available and useful. Asking a model to make writing sound normal is
the failure case, because normal is the shape with nobody in it.

## 10. The drift that outruns the argument

One finding deserves to survive everything above. AI-associated vocabulary in news writing was
measured across **34 languages** before and after ChatGPT. It rose in **26** of them, by roughly 15%
on average, while matched ordinary vocabulary fell over the same period. Different alphabets,
different grammars, same direction.

The gap between human and machine writing is closing, and not because machines learned to sound
human. If the measurable signature of a person is the detour, the loose thread and the direct
address, then a culture optimising toward the smooth, resolved and unaddressed default is not being
deceived. It is converging voluntarily, and detection has nothing to say about that at all.

## 11. Limits, and what would falsify this

**Five authors is a small sample.** The variance ratios are estimates from five points. They
establish that within-author variation does not dominate; they do not pin its size.

**Registers are not matched across authors.** Doctorow has no peer-facing register; the two
mathematicians have no creative one. The creative tier draws on three sources, two from one author,
and is the weakest row in the tier table.

**Abstracts are not full papers.** They are the most compressed specialist form available at scale.
Full paper bodies would likely show reader address above zero, so the absolute floor may be a
property of abstracts specifically rather than of specialist writing generally. **This is the most
likely way section 5 is overstated.**

**The contrast corpus is not a control.** It is model-assisted and human-directed, and cannot speak
to what purely generated text does.

**Proxies, not classifiers.** Regexes approximate concepts. "Explainer" catches a few phrasings, not
the act of explaining. Burstiness here is a plain coefficient of variation; published detectors
combine it with model-derived perplexity, which was unavailable.

**StoryScope measured fiction.** Its authors say so. Every extension of its markers to non-fiction,
including ours, is inference.

**What would falsify what remains.** If full-text specialist papers showed reader address
comfortably above zero, the categorical-exposure argument in section 8 weakens to a statistical one.
If a larger author sample pushed the within/between ratio below 1, the audience claim fails outright.
If a detector keyed purely to structural markers achieved high accuracy on formal academic writing
without over-flagging it, the exposure argument fails regardless of our measurements. All three are
directly testable, and we would rather see them tested than believed.

## 12. Data availability

Measurements for all 328 documents are available as structured data. Source texts are not
redistributed, with the exception of the Creative Commons licensed material, which is available from
its author. Collection and analysis code is available on request.

## 13. References

- StoryScope, University of Maryland and Google DeepMind, 2026: arXiv 2604.03136.
- Cross-language drift in AI-associated vocabulary: arXiv 2605.25358.
- Detector bias across systems: ACL 2026, aclanthology.org/2026.acl-long.109.
- Detector-reliability figures, the sixteen-system comparison, and the second-language findings as
  summarised by E. Wang, *What Gives AI-Generated Text Away? Not Em Dashes*, 2026.
- Companion position: *Seen, Not Sorted: Question-Led AI Tutoring for Every Mind*, Ruvalcaba and the
  Saluca Agentic AI Research Team, doi:10.5281/zenodo.21400108.

---

*Saluca Labs. Cristian Ruvalcaba and the Saluca Agentic AI Research Team.*
