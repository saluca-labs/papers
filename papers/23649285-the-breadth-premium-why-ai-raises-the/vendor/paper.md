---
abstract: |
  Every account of AI and work assumes the same shape. A task becomes cheaper, therefore the person who did that task must adapt. The framing is task-level, and it is wrong at the level where careers are actually decided. What AI changes is not primarily the price of tasks. It is the price of **holding more than one field at once**, and that price is the only thing that kept most capable people specialists.

  The claim, in one sentence: **as the cost of maintaining competence in a field falls, the optimal amount of breadth rises, and the returns accrue to the person who can integrate rather than the person who can produce.** Production was never the binding constraint for a capable person. Specification and verification were, and both are cross-domain acts.
---

# The claim, stated so it can be checked

| Proposition | It says | It fails if |
|:----------------------|:---------------------------------------|:---------------------------------------|
| **1. The prices moved** | AI collapsed the acquisition and maintenance cost of breadth, and the cost of proving competence in a field | Breadth still decays without use at roughly the old rate, so holding several fields costs what it always did |
| **2. The bottleneck moved** | The scarce input in AI-augmented work is verification, not production | Output tracks production capacity with no premium for checking, so more leverage alone wins |
| **3. Verification is cross-domain** | You cannot audit an answer in a field you do not hold, so leverage raises the value of breadth | Narrow experts check out-of-field AI output as reliably as broad ones |
| **4. The credibility tax is falling** | Breadth was punished for being illegible; cheap verifiable artifacts replace legibility, so the punishment weakens | Breadth is still penalized in hiring, funding and publishing after artifacts became cheap and attributable |
| **5. Half of it is teachable** | Systems architecture thinking and seam-auditing train with fast feedback; the portfolio does not, and cannot | Trained students audit cross-domain claims no better than untrained ones at equal domain knowledge, so the composite is a selection effect wearing the costume of a skill |

# Why specialization was the rational default

Specialization was never a preference. It was an optimization under three prices, and all three were high.

**Acquisition.** To be useful in a technical or professional field took years: a degree, an apprenticeship, a body of tacit knowledge that only came from doing the work. A person could afford two or three such entries in a lifetime, and only by starting early.

**Maintenance.** This is the price that mattered and it is the one almost nobody names. Knowledge decays. Every field you hold costs upkeep, and an unmaintained field decays to nothing rather than sitting in reserve. The half-life of an unused technical skill is short, and it is brutal in fast-moving fields. Breadth was therefore not a stock you accumulated. It was a subscription you paid every month, and most people could afford one or two subscriptions.

**Proof.** Standing had to be demonstrated to each field's own arbiters, and demonstrating it in five fields cost five times as much as demonstrating it in one. Worse, the proof was *legibility*: a career-shaped résumé, a publication record, a title. Each field had a format, and a record that was legible to one was usually illegible to the next.

Under those three prices, depth in a single field plus enough adjacent translation to talk to neighbours is not a failure of curiosity. It is the correct answer. The generalist existed as a curiosity, or as a manager whose breadth was purchased with other people's depth. That is the world the advice "pick a lane" was written for, and the advice was right.

# Three prices moved, and one did not

**Acquisition fell, sharply but unevenly.** AI compresses the time to *first competence*: the point at which you can read a field's papers, ask its questions, and produce something defensible. It does not compress the time to mastery, and anyone who claims otherwise has not tried to be wrong in public in a field they just entered. But the entry threshold is where most of the cost sat, and it dropped by a lot.

**Maintenance fell to nearly nothing, and this is the under-discussed shift.** AI does not just help you learn a field. It holds the field for you while you are away: retrieval, summarization, agents that watch a literature, code that remembers an API you last touched two years ago. The subscription price of breadth collapses. What used to decay to nothing now decays to a query.

It is worth being precise about what this does and does not buy. It buys *availability*, not judgement. You will not retain the field the way someone who works in it daily retains it. You will retain access to its current state, which is a different and often more useful thing, because current state is what most decisions actually turn on.

**Proof fell, and its half-life lengthened.** Artifacts got cheap: a working system, a repository, a dataset, a dated report, a video. More importantly, artifacts persist and can be inspected by anyone, while a résumé is a claim and a title is an honour. The cost of demonstrating competence in a field fell, and the demonstration now lasts.

**What did not move is judgement about whether the output is right.** That is the residual, and it is the entire thesis. Everything else got cheap, so everything else stopped being scarce.

![Illustrative, not measured. The upper panel is the argument's shape rather than a fitted estimate; the lower panel is why depth still wins at low leverage, and stops winning when the ceiling becomes verification rather than production.](breadth-premium.png){width=100%}

# The amplification is not additive, and it multiplies the wrong term

A useful way to write it, not as a formula but as a reminder of what competes:

> **value $\approx$ breadth × leverage × verification**

- **Leverage** is what AI gives you: production, retrieval, execution, the ability to turn an intention into an artifact in hours instead of months.
- **Breadth** is how many fields you can hold well enough to specify work in and audit the result.
- **Verification** is your capacity to tell a right answer from a confident wrong one.

Most of the public conversation optimizes leverage, because leverage is the term that visibly changed. But leverage is the term that got cheap, and the term that got cheap has the lowest return. A person with high leverage and no verification capacity does not produce more value. They produce more volume at the same error rate, and the errors now arrive faster than anyone can catch them.

The binding constraint has moved to verification, and **verification is inherently cross-domain.** You cannot check a security architecture against a legal claim unless you hold both. You cannot tell whether a benchmark measures what its authors say it measures unless you hold statistics and the domain. You cannot tell whether a model's clinical summary is safe unless you hold the clinical material and the failure modes of summarization. In each case the check is an act of translation, and translation requires standing in two places.

That is the mechanism, and it is worth stating plainly because it is counterintuitive: **AI raises the value of the person who can check, and checking requires breadth.** The specialist can check their own field and must trust everyone else's. Under AI, everyone else's arrives at higher volume and higher fluency, so trusting it becomes more expensive than it has ever been.

# Why this inverts the standard story

The standard story is that AI commoditizes the generalist, because the model already knows a little about everything, and rewards the deep specialist, because the model cannot do frontier work.

Half of that is right. The model does have breadth, and it is cheap and universal. But it has a specific shape that the story ignores: **breadth without stakes.** It cannot tell you which of its own answers are load-bearing, it cannot refuse on the basis of consequences it will bear, and it cannot be held to account for the seam between two fields where the real errors live. It is uniformly wide and uniformly unreliable, which is the worst possible combination for anyone who has to act on it.

A narrow human paired with a wide model is a wide model with no auditor. A broad human paired with a wide model is a system with an auditor. The premium is created by the pairing, and the pairing requires the human half to have breadth too. That is the asymmetry the commodity story misses, and it is the whole basis of the claim.

# The credibility tax, and why it is falling

Here is the part that was true for twenty years and is now false.

Breadth was not merely expensive to maintain. It was **punished**. Not because it was useless, but because it was illegible. A film credit made you look like a hobbyist in a security review. A security certification made you look like a tourist in a film meeting. Each field prices the signals it can read, and a record that spans fields reads as a record that is not serious about any of them.

The rational response to that tax, for anyone with sense, is to keep the names apart. Perform under one, work under another, and use a compound form only in the places where being findable under either is the point. You pay for breadth by being legible to no one field at a time. That is the tax, and it is a real cost, paid in years.

Two things are dissolving it.

First, the résumé is dying as a signal, in both directions. AI can now produce a plausible career, a plausible portfolio, a plausible publication list, for anybody. A cheap signal that anybody can produce stops discriminating, and the market moves to whatever is expensive to fake. What is expensive to fake is an artifact that runs, with a date on it and a chain of custody.

Second, artifacts are exactly the form that breadth can carry. A set of things built across five fields is not a claim about you; it is five facts about the world, each of which can be checked. The cost of carrying breadth moved from *be believed by each field* to *produce verifiable things in each field*, and production is precisely what AI made cheap.

So the two forces compound rather than merely add. AI lowers the maintenance price of breadth, lowers the proof price of breadth, and the credibility tax that used to punish breadth collapses along with the signal that enforced it.

# Systems architecture thinking, and whether this is the same idea under another name

The first objection anyone will make is that this is systems thinking with a longer name, and that "breadth" is a rebranding of a competence that engineering has been hiring for since the 1960s. It deserves a serious answer rather than a dismissal, because if it is right then the thesis is misnamed, the mechanism is different, and the policy conclusion changes completely.

They are not the same thing. The difference is where the useful part is.

**Systems architecture thinking is a method.** Decompose a problem into components, define the contracts between them, state the invariants that must hold, name the failure modes, and trade off competing qualities with the trade-off made explicit. It is domain-general in principle and usually exercised inside a single domain in practice. A person can be an outstanding systems architect and never leave database internals or kernel scheduling, and many are.

**Polymathy is not a method. It is a portfolio**, meaning competence or recognised contribution in two or more unrelated fields. It is an outcome of years, not a way of reasoning, and you cannot do it in an afternoon of intention.

The two compose, and the composition is what this thesis is actually about. Laid out simply:

|  | **One field** | **Several fields** |
|:------------------|:-----------------------------------------|:-----------------------------------------|
| **Systems thinking** | The strong specialist. Enormous value, bounded by the field. This is the person AI augments most efficiently and threatens least. | **The integrator.** The premium sits here. |
| **No systems thinking** | The competent technician. The work is real and the ceiling is visible. | The enthusiastic generalist. Many fields, each entered by feel. This is the person AI impersonates most easily, because fluency without structure is exactly what a model supplies. |

Read the cells and the point becomes obvious: neither ingredient alone produces the integrator, which is why "hire a generalist" and "hire an architect" both fail to find one. The honest formulation is not that breadth is the scarce thing. It is that **breadth supplies the raw material and systems thinking supplies the joinery, and the scarce good is the joined thing.**

Which means the thesis is more accurately named for the composite than for either part. If evidence later shows that systems thinking alone carries all of the effect at any level of breadth, the correct response is to rename this "the systems premium" and drop the word breadth. I would rather rename it than defend a word.

**And this is where the news gets better, because half of it is teachable.**

The portfolio is not teachable. Nobody teaches polymathy. It accumulates at roughly a field per several years, and any programme that claims to deliver it is selling a survey course with a certificate attached.

But systems architecture thinking is teachable, and so are the two habits that convert it into integration. The caveat is important and it is usually skipped: **transfer is the hard part.** The classic finding on analogical transfer is that people do not carry a structure from one domain into another unless the shared schema is taught explicitly and practised on contrasting cases. "Learn to think in systems and apply it everywhere" is precisely the instruction that fails, which is why so much systems-thinking training produces vocabulary and no change in behaviour.

What works is narrower and more mechanical. Name the schema. Put two domains side by side that instantiate it. Make the student identify the schema before they identify the domains. Then make them find a third instance you did not give them.

# The record I have, labelled honestly

I am not going to argue this abstractly, but I am also not going to pretend one person's file is a dataset.

My own record, assembled into a forensic timeline with provenance tiers, runs 105 events across eleven independent sources and twenty-two years. It shows fields entered and then closed: engineering, security, film, teaching, endurance sport, technical writing. The closes are dated and mostly were not chosen: a septic knee ended competition in April 2013, an MFA was conferred in 2021, employment ended in August 2025. The current period, after the last close, holds 173 repositories, more than eighty knowledge corpora running on one shared implementation, a publishing pipeline, a video channel and a set of patent dockets.

The honest reading is not "polymath." It is narrower and more interesting: **this is what one person's output looks like when the carrying costs of breadth drop, and it looks like an institution.** That is the phenomenon that needs explaining, and the three-price argument is the explanation.

But it is n=1, it is self-reported, and the counterfactual does not exist: there is no version of me in 2005 with the same tools to compare against. So this is an illustration of the mechanism, not evidence for it. The evidence, if it comes, will come from populations, and the falsifiers below say what would count.

# Four objections

**01. It may be one competence wearing many hats.** This is the systems-thinking objection, and the section above concedes most of it: breadth alone is not the scarce good, the composite is, and the title is named for the composite rather than for its most visible half. The same move does keep appearing in my own work, a system that refuses to lie to its owner, whether the artifact is a taint analysis, a hash-chained record or a corpus store. What survives the concession is real and sharp. The unit of account is a skill, not a résumé length, and any version of this thesis that counts fields rather than capability is measuring the wrong thing. It also produces the decisive test in the list below: if breadth adds nothing at fixed systems-thinking ability, then the word in the title is wrong and should be replaced.

**02. AI will make specialists superhuman, and integration unnecessary.** True, and it bounds the claim. In fields with a hard empirical frontier where a human must be in the loop for the data, wet lab, hardware, clinical work, fieldwork, the specialist's advantage is not eroded and may grow. The claim is therefore not universal. It holds where the work is judgement over symbolic artifacts, and it weakens as the work requires hands, instruments and physical access. That boundary is real and eliding it would be dishonest.

**03. AI can fake breadth now.** This is the strongest objection and it is the reason verification and provenance stop being details and become the whole game. If breadth becomes the credential, breadth becomes the thing to counterfeit. The defence is not better credentials, which are the thing being faked. It is dated artifacts and a chain of custody, which is a design problem rather than a rhetorical one, and it is why the thesis ends in attribution rather than in advice.

**04. Survivor bias.** The one detailed case is a person who had the wherewithal, the tolerance for ambiguity, and a decade of failures that are not in the record. Nothing here shows that breadth *causes* output rather than that both come from a third thing. Conceded without qualification. The claim is about relative returns across people, not about what any individual should do with their life.

# What would falsify it

A thesis that cannot fail is decoration. These are the tests, and they are mostly observable within three years.

1. **The premium test.** If hiring, compensation and funding premiums move further toward deep specialists in symbolic fields over the next three years, the claim is wrong.
2. **The team test.** If AI-augmented teams of one integrator plus specialists do not outperform all-specialist or all-integrator teams at equal cost, then the premium is a coordination premium and should be priced as management rather than as breadth.
3. **The tax test.** If breadth is still penalized in hiring and funding after artifacts are cheap and attributable, then the second half of the argument fails and only the maintenance-price half stands.
4. **The measurement test.** If the number of distinct fields with a dated artifact stops predicting output in AI-augmented work, the mechanism is wrong.
5. **The breadth test, and it is the decisive one.** Hold systems-thinking ability fixed and vary breadth. If the person with one field audits cross-domain claims as well as the person with four, then breadth is contributing nothing, the premium belongs entirely to the method, and the title of this piece is wrong. That experiment is cheap enough that not running it is a choice.

None of these four is currently measured by anyone, which is itself a finding. The industry is making enormous claims about AI and human value while running no experiment that could refute them.

# What follows for a person

Not "learn more things." Three mechanisms, in order of leverage.

**Build the artifact, not the credential.** The proof price is now dated things. Every field you claim should contain one thing you can hand someone, with a date, that runs or reads. A folder of certificates is worth less than one working system, because the system can be inspected and the certificate can be believed.

**Buy verification capacity before production capacity.** Leverage is cheap and getting cheaper. The person who cannot check is the one who gets buried, and they get buried faster every quarter. One field's worth of statistics and one field's worth of evidence discipline will do more for your output than another tool will.

**Keep the seams visible.** The value of integration is not that you know five fields. It is that you know where two of them disagree. The disagreement is the product. A generalist who smooths over the seams is a worse specialist with worse depth, and that is the failure mode this thesis will be used to justify if nobody says so.

Those three are what one person can start on this month. The same logic taken seriously at the level of a school, a university or a training programme becomes a curriculum rather than advice, and that is worth setting out, because the teachable half is the half that decides whether any of this helps anyone other than its author.

# What it would look like taught

Six modules, each with an output that can be graded. That constraint is deliberate: systems thinking taught without assessable outputs becomes seniority theatre, which is what most corporate versions of it already are. Every module below ends in something a second person can check.

**01. Decomposition and contracts.** Given a working system, name its parts, the contract between each pair, and the invariant that must hold. Output: a one-page interface specification, then a test that either holds or breaks. The feedback is fast and objective, which is what deliberate practice actually requires, and the failure is visible rather than a matter of taste.

**02. Contrasting cases across domains.** The same schema in two fields, taught explicitly rather than left to transfer: backpressure in a queue and triage in an emergency department; a checksum and double-entry bookkeeping; a hash chain and a chain of custody; a rate limiter and a triage score. Output: the student names the schema, then finds a third instance nobody gave them. This is the anti-transfer move, because hoping a student abstracts is the instruction that reliably fails.

**03. Seam finding.** Two artifacts from different fields that disagree with each other. Output: locate the disagreement, say which one is wrong and why. Curated pairs make this gradeable, and it is the single skill this thesis claims is scarce, so it deserves to be taught directly rather than hoped for.

**04. Calibration.** Predict, then check, with a score kept. Forecasts with outcomes attached, so the student learns where their own confidence is unearned. This is the only place in the curriculum where judgement gets a numeric feedback loop, and it is what separates a trained auditor from a confident one.

**05. Specification under AI.** Write the brief a model cannot satisfy ambiguously, then grade the model's output against the brief you wrote. This teaches the half of the work that leverage does not remove, and it has a side effect worth naming: a student who has tried to write an unambiguous brief has learned why most requirements documents fail.

**06. Chain of custody.** Everything produced carries a date and a way to be checked. The point is not bookkeeping. It is that the work becomes proof of itself rather than a claim about the student, which is the same shift the credibility section describes at the level of a career.

Two design rules keep it from degenerating into a survey course.

**Every module carries a domain artifact.** No student graduates as a confident generalist with no field. The breadth is a by-product of doing real work in more than one place, never a subject taught on its own.

**Assessment is the seam, not the recall.** Recall is the thing the machine has already won. A question whose answer a model can produce in one second is not measuring the student, it is measuring the model through the student. Give two disagreeing sources, ask which is wrong, and make them defend it.

The education consequence follows and it is uncomfortable for institutions built on recall. If the assessment is the audit, then the exam changes shape: open sources, contradictory evidence, and a marked answer that says what is wrong and on what authority. That is harder to grade than a multiple-choice test, which is exactly why it is worth more. It also has a civics argument attached, which is the one I would defend hardest: a person who can tell a right answer from a confident wrong one is harder to lie to, and that property is worth more to a society than any single vocational skill in the list above.

# The reversal

The old advice was to pick a lane, and it was correct advice under the old prices. The tax on breadth was real, and the rational response to it was to split yourself into legible pieces and hope nobody joined them up.

AI has moved the three prices that made that rational. Acquisition is cheap. Maintenance is nearly free. Proof has moved from being believed to having built something with a date on it. The tax is being collected less and less by anyone, because the thing that collected it was legibility, and legibility is the first casualty of a machine that can imitate it.

The scarce thing now is not someone who can do a task. It is someone who can hold several fields at once and tell, at the seam, which answer is wrong. That is not a personality trait and it is not a résumé. It is a way of working that has, for the first time, an economic reason to exist.

---

*Saluca Labs, October 2026.*
