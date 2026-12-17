# Checking a Machine-Scale Proof Claim with Curated, Provenance-Bound Context: A Static Audit of the November 2026 Lean Release Claiming the Riemann Hypothesis

Cristian Ruvalcaba and the Saluca Agentic AI Research Team, Saluca Labs. Research note, version 0.1, prepared 20 November 2026 (Pacific). Status of the external verification checked at 2026-11-21 03:41 UTC. Not peer reviewed.

## Abstract

On 20 November 2026 a four-page note announced a proof of the Riemann Hypothesis (RH) and of the Generalized Riemann Hypothesis, released only as a Lean 4 development of 175,187 files and 17,374,215 lines. We report a static audit of that release and, as our main contribution, the method we used to keep the audit honest at that scale: a curated context pack in which every item carries its origin and SHA-256, a hash-chained retrieval store built from it, and a rule that a claim counts as supported only when a quote is found at the cited lines of a hashed primary item. Without building or kernel-checking anything, we find that the formal target is Mathlib's own `RiemannHypothesis` plus GRH for Dirichlet L-functions only, that the source contains no `sorry`, `admit`, `axiom`, `native_decide`, `extern`, `unsafe`, `opaque` or kernel-skipping option, and that three metaprograms bypass elaboration-time checks while leaving kernel checking in place. The decisive independent check, a comparator run that replays the export in two independent kernel designs, had not reported at our check time, so our grade for the claim is **UNVERIFIED**. On the method, 44 load-bearing claims were each retrieved from the curated pack within the top five passages in 37 cases (32 without identifier splitting), 6 planted false claims and all 132 mutated citations were rejected, and adding our own audit notes to the store made our commentary the top answer for 25 of 44 questions, displacing the primary passage. The same checks caught three errors in our own earlier notes, which we correct here.

## 1. The claim and its status

**What was released.** A note by Levent Alpöge, posted with a Lean archive in 14 parts, states: "I believe I have, working with Claude, discovered a proof of the Riemann Hypothesis" and that the method extends to "the so-called Generalized Riemann Hypothesis" [R1, p. 1]. The note says the author "decided to only present Lean" rather than a human-readable write-up [R1, p. 2], and that generated text "hit 250, 000+ pages" [R1, footnote 2]. Press coverage describes the author as an Anthropic researcher [R14].

**What the Lean states.** `Main.lean` contains five theorems, the first being `theorem riemannHypothesis : RiemannHypothesis := rhOfAll` [R2, `Main.lean:4`]. `Statements.lean` imports only Mathlib and defines the four Dirichlet and zeta statements [R2, `Statements.lean:1-16`]. `RiemannHypothesis` is Mathlib's definition: every zero of `riemannZeta` other than the trivial zeros and the junk value at `s = 1` has real part 1/2 [R4, `RiemannZeta.lean:185-186`]. The Dirichlet statements use Mathlib's `LFunction`, which is the analytic continuation and not the `LSeries`, which Mathlib defines to be 0 for real part at most 1 [R4, `DirichletContinuation.lean:57-61`]. The scope is therefore RH and GRH for Dirichlet L-functions. The independent verifiers record the same reading: "Dedekind zeta functions and other L-functions are not covered" [R3, `NOTES.md:86`]. Coverage that says "GRH" without qualification overstates the formal scope.

**Who is checking it.** A community repository mirrors the archive and adds a challenge file, a comparator configuration and verification notes [R3]. The challenge states the five theorems with `sorry` placeholders against Mathlib's definitions [R3, `Challenge.lean:19-27`]. The configuration permits only the axioms `propext`, `Quot.sound` and `Classical.choice`, and names two external kernels, Lean's own run in paranoid mode and nanoda [R3, `comparator.json:11-15`]. The notes record the joined archive's SHA-256, `9631b4f0...c7fc`, which matches our download [R3, `NOTES.md:12`].

**Status at our check time (2026-11-21 03:41 UTC).** The community repository's head was commit `371a1a26d5e1`, and its notes said: "The build is in progress. The exports' checksums, Comparator's output, the exact command lines and the machine details will be added to this folder" [R3, `NOTES.md:277-278`]. Ten issues and pull requests had been opened (nine still open); none reported a checker verdict, and a web search at the same time found no report of a result (an absence at a point in time, so unverified by citation). The verifiers also state that a pass by the pinned Lean 4.33.1 kernel alone, which is what a successful build is, "counts as limited evidence here" [R3, `NOTES.md:124-125`]. Compilation is not the comparator check.

**Grade.** We use three grades: **Established** (a primary source, refereed or independently and fully checked), **Projection** (credible, with real primary support, checks incomplete) and **UNVERIFIED** (claimed, not checked, or not checkable from here). The claim that the development proves RH and GRH for Dirichlet L-functions is **UNVERIFIED**. That the formal target is RH and Dirichlet GRH is **Established** by reading the statements against Mathlib. The note's further remarks (the Extended Riemann Hypothesis, consequences for K-groups) are not formalized in anything we read and are **UNVERIFIED**.

## 2. Method: curated context for reviewing an AI-generated artifact

A 17-million-line machine-generated proof inverts the usual review problem. Nobody reads it; reviewers read a few dozen files, notes about it, and each other's commentary. Three failure modes follow, and each is a context failure rather than a reasoning failure.

1. **Unanchored claims.** A statement such as "the target is RH" is only as good as the passage it rests on, and at this scale it is easy to cite a file and the wrong line, or the right line in the wrong file.
2. **Names that mislead.** In this development a command re-adds theorems under new names with some constants substituted, so a theorem named like X may be about Y (section 3). A reviewer who reasons from names reasons about the wrong objects.
3. **Self-confirming commentary.** Once notes, press and summaries exist, retrieval and memory both prefer them, because they restate the question in the reviewer's own words. A check that consults them checks that the claim was said, not that the record supports it.

**Curated context (CCT).** We treat context as a curated, provenance-bound pack, the approach described in our earlier paper on curated context [R12]. A person chooses the items; each item records its origin URL, its locator inside the archive or repository, its licence, whether it may be redistributed, and its SHA-256 (the manifest is in the bundle). The pack is split into groups that are never mixed: the claimant's note (P), the verifiers' files (V), the Lean source (L), Mathlib's definitions (M), Lean issue reports (K), and our own notes (D). Group D is commentary and is never evidence. The earlier paper's probe result was corrected in its version 0.3 [R12, R13]; this note relies on the method, not on that result.

**The store (TKHR).** The pack is chunked with exact line anchors and loaded into a TKHR store: a single SQLite file of hash-chained passages (each entry hashes the previous head, so any edit breaks the chain) routed by a lexical topic index, with embeddings off. A chunk's score is the sum, over the query topics it shares, of a weight that falls as more chunks carry that topic. Lean identifiers are compound (`zeroFreeAll_of_topG`), so one variant of the store prefixes each chunk with its file path and declared names split into words. The header adds no information that is not in the file.

**The rule.** A claim is supported only when its quote is found, whitespace-normalised, inside the cited lines of a hashed pack item. Anything else is unverified. Every measurement below has a control that can fail.

**What we measured.** We wrote 44 load-bearing claims of this note as English questions, each with its pack item, line range and verbatim quote, and 6 planted false claims with fabricated quotes. We built four stores from the same chunker: the curated pack with raw text (742 passages), the curated pack with identifier headers (742), the same plus a seeded random sample of 2,000 other files of the development (15,690 passages, the 2,000 files being 1.1 percent of the development), and the curated pack plus our own three audit notes (781).

## 3. Static audit results

Everything in this section was read from source text. Nothing was compiled, elaborated or kernel-checked by us.

**Escape hatches.** One ripgrep pass over all 175,187 files, at four threads, with a planted file that holds one instance of every pattern. All 18 patterns fired on the plant. In the development: 0 `sorry`, 0 `admit`, 0 `axiom`, 0 `native_decide`, 0 `ofReduceBool`, 0 `trustCompiler`, 0 `implemented_by`, 0 `extern`, 0 `unsafe`, 0 `opaque`, 0 `skipKernelTC`, 0 `debug.` options, 0 `addAndCompile`, 0 `inductDecl`; 88,139 `set_option` lines, 32 `run_tac`, 2 `addDecl` and 1 `mutual` block. Where the verifiers' own scan reports the same construct, the counts agree: zero for every escape hatch, and 2 for `addDecl`/`addAndCompile` [R3, `static-scan.txt`]. The `set_option` lines change elaborator limits, transparency and hygiene; none disables kernel checking. **Established** for the source text.

**Three metaprograms.** The tactic `kexactB` elaborates a term and assigns it to the goal without checking that its type matches (`g.assign (← instantiateMVars v)`) [R2, `Formalism/LocalToGlobal/IndefiniteReal/HeckeNonvanishing/Imports.lean:5-8`]; the verifiers report it is used "through small macros, in 67 files" [R3, `NOTES.md:56-57`]. The tactic `kcopy` rebuilds a term field by field from raw structure projections (`let p := Expr.proj S i e`) [R2, `Formalism/LocalToGlobal/NumberFieldFamilies/OwnStruct.lean:39`]. The command `cpt_copy_thms` re-adds definitions and theorems with `addDecl` under new names with constants substituted [R2, `Formalism/HermitianCurvature/HermitianCurvatureProofs/CutCptCopy.lean:77-83`], from a substitution list that maps, for example, `pb_formPos` to `module_form_pos_compact_support` [same file, `:16-19`]. In each case the kernel still type-checks the finished declaration, so these bypass elaboration-time errors, not kernel checking. The risk they carry is to meaning: a copied theorem is a real theorem about the substituted objects, and its name may describe something else.

**Shape.** About 70 percent of the lines sit under `Development/` (12,232,663 of 17,374,215, our count), and the verifiers report "There are no comments" [R3, `NOTES.md:26`]. An intermediate "literature" bundle, `OpenLiteratureStatements`, has three fields [R2, `.../EveryCharacterOfLiteratureOfVWin.lean:215-218`], and theorems named `*_of_literature` take the bundle and prove their statement from internal results; `logDerivOne`, for example, is `GlobalTheory.LogDerOneProof.logDerOne_holds` [same file, `:219-220`]. "Literature" in this development means proved elsewhere in it, not assumed.

**Versions.** The toolchain is pinned to `leanprover/lean4:v4.33.1` [R2, `lean-toolchain`] and Mathlib to revision `0df444a360ea` [R2, `lakefile.toml:16`]. The verifiers list the kernel fixes the pinned version includes, among them the fix for wrong-structure projections [R5] and the uniformity check on inductive occurrences [R6] [R3, `NOTES.md:112-117`].

## 4. Proof map summary

The outer chain is short and classical [R2, read at each cited line]:

- `riemannHypothesis := rhOfAll` [`Main.lean:4`], and `rhOfAll := Formalism.VW.rh_of_every allChi` [`Supplements/Kernels/MainTheorems.lean:9`].
- `rh_of_every` specialises to the trivial character and calls `rh_of_right`, which shows that zeta nonvanishing for real part above 1/2 implies RH through the functional equation `riemannZeta_one_sub` [`Formalism/GammaFactorNonvanishing/CritLine.lean:29`, `RhOfRight.lean:5,28`].
- `allChi` is `UpperTheory.FinalTheorems.everyCharacter`, which states nonvanishing of every Dirichlet L-function for real part above 1/2 [`.../CharacterBoxes/MainConclusion.lean:10-11`, `EveryCharacter.lean:13-14`]. This is the real theorem; everything above it is a corollary.
- The endgame is a one-sided bound and Landau's theorem. `Sz x` is the weighted von Mangoldt sum over n up to x of Λ(n)(x/n - 1), and `Gz x = Sz x - x log x + (1 + γ) x` [`Formalism/StatementOC.lean:11,13`], matching the sum named in the note. `landau_family` turns a one-sided bound on a positive combination of these sums into zero-freeness of zeta and the twisted L-functions in real part above θ [`Formalism/SharpRestriction/.../Landau.lean:380-383`].
- Above that sit the family construction, a slope inequality, iterated theta lifts and an Arakelov covolume bound. We located these by file name and read their entry statements; we did not read them for meaning, and the claimed new idea (multiplicity from iterated theta lifts) is the least readable part of the development.

**Coverage of our own map.** We resolved every file:line reference in our proof map and static audit against the archive. Of 76 references, 33 were confirmed (the file resolves, the line exists, and an identifier named beside the reference occurs within three lines), 36 were located with no identifier beside them to test, and 5 were flagged by the heuristic; on reading (a human judgement the mechanical check does not verify), all 5 are correct citations whose neighbouring identifier belongs to a different reference. Two are defects in our notes: a bare `Landau.lean:380` that is ambiguous (two files carry that name) and `.../HironakaTheorem.lean:69`, whose ellipsis implies the wrong directory. The control, every line shifted by 100, confirmed 2.

## 5. What the method found, including our own errors

**Retrieval.** Results for the 44 true claims, asked as English questions:

| Store | Passages | Located at 1 | Located at 5 | Located at 10 | MRR at 10 | False claims accepted | Shuffled gold at 5 | Random chunks at 5 (expected) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Curated, raw text | 742 | 27 | 32 | 33 | 0.653 | 0 of 6 | 3 | 0.30 |
| Curated, identifier headers | 742 | 28 | 37 | 39 | 0.720 | 0 of 6 | 2 | 0.18 |
| Curated plus 2,000 bulk files | 15,690 | 29 | 36 | 38 | 0.720 | 0 of 6 | 2 | 0.00 |
| Curated plus our own notes | 781 | 13 | 35 | 37 | 0.490 | 0 of 6 | 1 | 0.30 |

"Located" means a returned passage comes from the cited item and overlaps the cited lines. In every located case the passage also contained the quote. The controls behave as they should: chance retrieval of the right passage is below one claim in 44, and scoring each question against another claim's citation finds 1 to 3.

- **Identifier headers** recovered 5 claims at rank 5 or better that raw text missed, and lost none (exact McNemar p = 0.0625, so suggestive at this sample size, not significant).
- **Uncurated bulk** cost one claim at rank 5 (p = 1.0). For questions that carry a distinctive identifier, lexical routing is robust to noise at this ratio. We sampled 1.1 percent of the development, so this does not show what the full 175,187 files would do.
- **Our own notes** are the strongest effect we measured. With the three audit notes in the store, our commentary was the top answer for 25 of 44 questions and appeared in the top five for all 44, and the primary passage at rank 1 fell from 28 to 13. A reviewer, human or model, that consults its own notes alongside the sources will mostly read itself.
- **Persistent misses** (7 of 44 in the best store) have causes we can name: generic phrasings ("imports only Mathlib"), short Lean names below the index's three-character token floor (`Sz`, `Gz`), notation that does not tokenise (Λ), and definition passages outranked by long verifier notes that mention the same names.

**Citation integrity.** All 44 true citations passed, all 6 planted false claims failed, and each of three mutations of every true citation (lines shifted by 40, quote swapped with another claim's, item swapped) failed in 44 of 44 cases.

**Errors this caught in our own work.** The point of a check that can fail is that it sometimes does.

1. *A line-numbering bug in our tooling.* The first run rejected two true claims about the note. Python's `splitlines()` also splits on the form feed that the PDF text layer puts at each page break, which shifted every line number after page 1. The fix splits on newlines only, and a test now guards it.
2. *An overstated kernel risk in our earlier audit.* Our audit called Lean issue #16489, in which `add_inductive` "accepts constructor type with loose bound variable and stores a different type", the live residual risk, because the pinned toolchain and the 4.36.0 judge both predate its fix [R11; R3, `NOTES.md:121-122`]. Retrieving the issue itself narrows that. The report states "Not believed to be a soundness bug: no inconsistency was derived", that the elaborator never produces such a term, that it is reachable "through `addDecl` (as here) or a crafted `.olean`", and that "the stored type is type-checked, so no inconsistency follows" [R11, lines 12-24]. The development's only two `addDecl` calls add a definition and a theorem, not an inductive type [R2, `CutCptCopy.lean:78,82`], and the scan found no `addAndCompile` and no `inductDecl`. On the issue's own account the residual is that the kernel "records something other than what was declared" [R11, line 24], a meaning risk for anyone reading declarations; our reading is that, for this development, it is not a demonstrated route to a false theorem. We withdraw "the live residual" and replace it with this narrower statement.
3. *Two citation defects in our proof map and audit*, listed in section 4.

## 6. Where it could be wrong

These are the places where RH attempts classically fail, and where this release stands.

1. **The statement proved is not RH.** The commonest failure of formal claims. Here the target is Mathlib's own definition, read by hand (section 1). The comparator's job is to confirm that the exported statement is the clean challenge statement. **Established** for the source; pending for the export.
2. **A hidden assumption.** None in the source text (section 3); the configuration permits three standard axioms. Pending the comparator's axiom check.
3. **A kernel or exporter defect.** The verifiers list fixes not in the pinned 4.33.1, including runtime fixes the release notes say "could potentially be turned into a proof of `False`" with deliberately constructed input, and `leanchecker` fixes [R3, `NOTES.md:118-122`; R7-R10]. Two other checkers refuse a reflexive mutual inductive in the dependencies, and one cannot read 4.33.1 exports, which "leaves two independent kernel designs judging the export" [R3, `NOTES.md:168, 181`]. nanoda, an implementation separate from Lean's, is the independent backstop. **UNVERIFIED** until both judges accept.
4. **The positivity or multiplicity step over number fields.** Function-field proofs use a sign or a multiplicity with no known integer analogue. Here the sign enters as a one-sided bound plus Landau (section 4), and the multiplicity is claimed to come from iterated theta lifts, the part of the development that no human has yet explained. Only the kernel check speaks to it.
5. **Meaning drift in the middle layers.** Copied theorems with substituted constants and generated names mean that intermediate names are not evidence of content. This cannot make the final statement false, which mentions only Mathlib objects, but it can make any human description of the proof wrong.
6. **Sound but not understood.** A clean kernel replay would establish the Lean theorem, not the note's side claims, and not an explanation. That is a reason the mathematical community's grade will lag the formal one, and it is not a correctness risk.

## 7. What would change the grade

**To verified in the formal sense** (we would grade the Lean theorem Established): a published comparator run at the pinned challenge and solution in which the statements match, the axioms are a subset of the three permitted, and the export is accepted by Lean 4.36.0's kernel in normal and paranoid modes and by nanoda; with the export checksum, command lines and machine details published, as the verifiers say they will be [R3, `NOTES.md:277-278`]. A second build reproducing the export checksum the verifiers report from an independent run would strengthen it; a judge carrying the fix for #16489 accepting the export would close the residual in section 5.

**To refuted:** any judge rejecting the export for a reason the verifiers attribute to the proof rather than to a checker limitation; a statement mismatch found by the comparator; an axiom outside the three; or a demonstrated derivation of `False` through a defect the development exercises.

**What would change our own audit:** reading the hypothesis bundle that carries the error terms in the slope inequality, which our map names as the most important unread object, and reading the theta-lift layer for meaning rather than by name.

## 8. Limitations

- We built and kernel-checked nothing. Every statement about kernel acceptance is the verifiers' or pending.
- The 44 claims and their questions were written by the same team that wrote the audit, knowing where the answers are. That makes the retrieval numbers optimistic. An independent question set would be a better test.
- One annotator assigned every gold citation. The citation-integrity check verifies quotes, not interpretations: a correctly quoted line can still be misread.
- Retrieval is lexical only; embeddings were off. The store implementation is Saluca's and is not public; the scoring rule is described in section 2 and the bundle holds every chunk identifier, range and hash.
- The bulk sample is 1.1 percent of the development. The note's text layer is extracted by `pdftotext`, which loses mathematical glyphs.
- The work was done within hours of the release, from public material only. The verifiers' discussion forum requires a login and was not read.

## 9. Reproducibility

- **Inputs, by hash.** The note `remark.pdf`, SHA-256 `3fc97784b71ddd44ff8aa0a177e99622a1c61b13cfa843a0989ee4a7a0cfeb8d`; the joined archive `lean.tar.gz`, SHA-256 `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`, with per-part hashes in the bundle; the community repository at commit `371a1a26d5e17f604428e3a8ce6ce341cf517434`; Mathlib at `0df444a360eaa60ab8c11dca51a86af692955474`. The context-pack manifest lists all 54 items with origin, licence and SHA-256.
- **Not redistributed.** The note, the archive and the community repository state no licence, and GitHub issue text belongs to its authors. None of their text is in this deposit; they are cited by URL and hash. Mathlib is Apache-2.0.
- **Commands** (from the bundle's `code/` directory, with three input roots configured): `python -m rhla.build_corpus --distractors 2000`, `python -m rhla.evaluate`, `python -m rhla.proofmap_coverage`, `python -m rhla.scan_escapes`, `python -m pytest -q`. The distractor sample is seeded (20261120). Lexical routing is deterministic, so a rebuild from the same inputs should reproduce every rank.
- **Results.** `results/` holds the build report with each store's hash-chain head, the evaluation, proof-map coverage and scan outputs, and a chunk index (problem, chunk id, entry hash, reference, group) without text.

## 10. Disclosure

This note was drafted, and its checks were built and run, by Saluca's agentic research apparatus, which includes large language models from Anthropic, the same family of models named in the claim under review. The apparatus has no other connection to the claimant or to the verifiers. No model is an author. The named human author is accountable for the deposit. Saluca works on security infrastructure for AI systems; we have no position on whether the claim is true, and the grade above will be revised, by a new version under the same concept DOI, when the verifiers report.

## References

- [R1] L. Alpöge, untitled note (`remark.pdf`), 4 pp., posted 20 November 2026. https://alpo.ge/remark.pdf. SHA-256 `3fc97784...feb8d`. Accessed 2026-11-20.
- [R2] Lean 4 development accompanying [R1], `lean.tar.gz.part01` to `part14`, https://alpo.ge/. Joined SHA-256 `9631b4f0...c7fc`. File paths are relative to `lean/src/` in the archive unless stated.
- [R3] leanprover-community/riemann-hypothesis, commit `371a1a26d5e1` (2026-11-21T02:23:57Z): `verification/NOTES.md`, `src/Challenge.lean`, `comparator.json`. https://github.com/leanprover-community/riemann-hypothesis. Accessed 2026-11-20 and 2026-11-21 03:41 UTC.
- [R4] Mathlib4 at `0df444a360ea`: `Mathlib/NumberTheory/LSeries/RiemannZeta.lean`, `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean`. https://github.com/leanprover-community/mathlib4. Apache-2.0.
- [R5] leanprover/lean4 issue #14576, "Kernel accepts wrong-structure projections, allowing an axiom-free proof of False". https://github.com/leanprover/lean4/issues/14576.
- [R6] leanprover/lean4 pull request #14582, "fix: check uniformity of occurrences of the datatypes being declared". https://github.com/leanprover/lean4/issues/14582.
- [R7] leanprover/lean4 issue #15100, "leanchecker accepts constructor entries whose map key differs from the embedded name". https://github.com/leanprover/lean4/issues/15100.
- [R8] leanprover/lean4 issue #15101, "leanchecker treats arbitrary quotInfo entries as canonical quotient declarations". https://github.com/leanprover/lean4/issues/15101.
- [R9] leanprover/lean4 pull request #15241, "fix: preserve sticky counts in deletion cascades". https://github.com/leanprover/lean4/issues/15241.
- [R10] leanprover/lean4 pull request #15289, "fix: panic instead of wrapping counts in `sharecommon_quick_fn`". https://github.com/leanprover/lean4/issues/15289.
- [R11] leanprover/lean4 issue #16489, "Kernel: `add_inductive` accepts constructor type with loose bound variable and stores a different type". https://github.com/leanprover/lean4/issues/16489. Line numbers refer to the title-and-body rendering described in the bundle.
- [R12] C. Ruvalcaba and Saluca Agentic AI Research Team, "Curated Context, Not Weight Surgery: Reasoning-Shaped Mindsets over MCP as a Safe Stopgap for Task-Scoped Functional Tuning of Small Language Models", Zenodo, concept DOI 10.5281/zenodo.21247053 (version 0.3 carries a correction).
- [R13] C. Ruvalcaba and Saluca Agentic AI Research Team, "A Substring Grader Over Truncated Chain-of-Thought Inverts a Pre-Registered Finding: A Null Result and a Post-Mortem", Zenodo, concept DOI 10.5281/zenodo.23125188.
- [R14] Press reports of the announcement and the author's affiliation, accessed 2026-11-20: SiliconANGLE, https://siliconangle.com/2026/11/20/anthropic-researcher-claims-to-have-proven-riemann-hypothesis-using-claude/ ; Quanta Magazine, https://www.quantamagazine.org/update/168664/ .

Saluca Labs
