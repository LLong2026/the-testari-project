# What Held, and What It Cost

## A history of the deterministic runtime, April to December 2026

Leon Calvin Long, II
SQUIRL OS Technologies LLC
13 December 2026

---

## Abstract

In eight months, one person built a system that decides whether an action may run, proved that it can refuse, certified it, published it, and moved a fraction of an asset on a rail nobody gave him permission to use.

That is the headline and it is not a small one. The system stopped a live language model from executing an invalid action. It held zero escapes across 62 batteries and 109 falsifiers on three boxes. It certified at 25 of 25 action cases and 20 of 20 claim cases with no false allow and no false refusal, and when one verdict in the evidence was flipped by hand, the certificate refused to verify. It moved 37 bytes of ownership across Bitcoin mainnet for sixty-five cents and made that transfer reproducible by a stranger. It also fixed the problem that would have made the rest worthless: for a period one hand held every signing seat, and by 3 December two of the three were held by people outside the operator's custody. And it did all of this with no investors, no legal team, no employees, and no institutional cover, publishing every step as it happened.

The cost is real and is recorded here in full, because a history that omits either column is not a history. But the cost column is the price of the wins, not the story. The story is that the thing held.

## 1. What was built

By December 2026 there was a working stack, and it is worth naming plainly before anything else in this paper.

A deterministic decision core that takes a proposed action with its stated intent and its policy context and returns allow, refuse, or ask the owner. A gate for actions, running outside the conversation, deciding whether something may touch the world. A gate for claims, running inside the conversation, deciding whether a statement is sourced and consistent. Both share one core and one receipt format with four hashes: the core that decided, the policy it applied, the canonical form of the subject, and the verdict.

A conclave of three signing seats that journals crossings so a later reader can check who signed what. A constitution that runs as a loop with a human approval gate rather than sitting as a document. An append-only operations ledger of 470 dated entries. A corpus of 151 deposits with publication dates between 1 April and 13 December. A certification harness of 45 labelled rows published with its dataset so the numbers can be re-derived. A curriculum of 28 chapters. A public repository carrying the papers, the specifications and the receipts, with no personal data and a licence.

And a rail. On 22 October, an ownership fraction moved between two wallets the project controlled, on mainnet, with both hops recorded, and the method was published in December so that anyone else can do the same thing without asking.

## 2. Two clocks

The deposits begin on 1 April 2026, with work on the Kolmogorov-Shannon bridge and field materialization. The operations ledger begins on 23 September 2026, with entry [0001]: a preregistration, six hypotheses, and a falsifier set committed before any input was run. Between those dates there are five deposits and no ledger at all. The theory existed for five months before anything was measured against it.

That matters for reading everything that follows. A deposit date is a publication date, not a work date, so the ledger is the work clock and the deposits are the public one. Held honestly, that is a strength rather than a gap: it means the public record and the working record are separate and can be checked against each other.

The counts also show where the weight sits. In April there are four deposits and in May one. In September the ledger opens. In October there are 134 deposits and 440 ledger entries. In November, ten deposits and eighteen entries. In December, two deposits and ten entries.

October is a discontinuity, and the rest of this history is an attempt to explain it without flattering anyone. The explanation turns out to be good news: it was not a burst of effort, it was a change in what could be seen.

## 3. The machinery that replaced trust

Work in this period depended on language models as instruments, and the instruments produced material that had to be corrected. A fluent model that invents a plausible sentence is more dangerous than one that fails, because failure is visible and fluency is not.

The response was not caution. Caution is a mood. The response was machinery, and it is one of the genuine achievements of the year.

On 24 September, entry [0008] records the Substrate Determinism Receipt: a test of cross-instance parity, preregistered at commit d9cc042, with the falsifiers committed before execution and a freeze window held so that no code, playbook or schema could move between registration and result. That order of operations looks bureaucratic in a log. It is the single most valuable idea in the corpus, because it makes a result un-negotiable after the fact. It was adopted in September, before the year got hard, and it is the reason the rest of the record can be trusted.

Three tests followed that a confident, wrong answer cannot pass. The SDR-CL series replayed the same registered gauntlet across different vendors, including a run against Microsoft 365 Copilot recorded on 10 October as [0027], so that a result belonged to the test rather than to whichever model was in the room. On 13 October, [0053] records the lineage forgery battery: an adversary attempts to fabricate crossings, and the crossing ledger rejects every forgery while validating every legitimate crossing, all five falsifiers passing. On 27 October, [0373] closed the period by taking the pre-runtime artifacts in as exhibits rather than deleting them.

That is the victory. The fabricated artifacts cost weeks. The machinery built in response is what the rest of the year stands on, and it is still standing.

## 4. Drift, and the month it stopped being weather

Drift is the failure mode where the system keeps working while quietly ceasing to be the system you tested. It produces no error, which is what makes it dangerous.

The ledger names drift in twenty-eight entries between 10 October and 3 November. The entry that matters is [0026], on 10 October: a drift specimen was captured on the drift-catching record itself, and the owner designated it the strongest exhibit for the dogfood paper. The instrument caught drift in its own account of itself. A system that can only find drift in other people's work is a mirror with a certificate. This one turned the lens on itself and reported what it found.

Then the win. On 3 November, [0400] records that the cage took live model traffic again, the first live model input since the containment work began. Before it, the system was tested against registered synthetic traffic and its own replays. After it, the same instruments were pointed at a model that was actually answering.

That is the hinge of the year, and it is a positive one. Once drift was observable, a class of failure that had previously arrived as surprise became a class that could be assigned, gated and receipted. The 134 deposits in October are the sound of that happening.

## 5. The gate, and the day it blocked a live model

On 10 October the ledger records two entries on the same day that read as one design decision.

[0032] is the cage containment receipt: a deterministic gate blocks invalid proposals before execution, across four engines. [0033] is the adversarial leg: a live model proposed an invalid action and the gate blocked it before execution.

The second entry is the achievement, and it deserves to be stated without hedging. A model, answering freely, proposed something that should not happen. The gate stopped it before it happened, wrote a receipt saying so, and nothing executed. That is the entire thesis of the year, demonstrated once, in October, against a live adversary rather than a fixture.

The gate's shape is what made everything later possible. It decides and it does not act. Execution is a separate act by a separate component, and the gate's output authorizes it rather than performing it. A receipt carries the four hashes and the executed flag, which reads false on every verdict ever issued.

By December the same core was pointed at a second traffic direction, claims rather than actions, and certified in days rather than months. That is not luck. It is what a correct separation buys you.

## 6. One gate, many vendors

The single strongest technical result in the corpus is also the least dramatic, which is why it is worth naming carefully.

The gate ledger holds one unbroken lineage across traffic from three different model providers. The same gate, the same core, the same receipt format, deciding on models made by companies that do not know the gate exists, with the lineage sequence unbroken across a digest change in the core itself.

That is the property every enterprise buyer asks about and almost nobody can show. It means the gate is not a wrapper around one vendor's safety layer. It is a decision layer that sits above the vendors and treats them identically, and the proof is a chain of receipts that a stranger can walk from the first decision to the last.

Five vendors were exercised through it in total. The milestone record calls it five vendors, one gate, and that is exactly what it is.

## 7. Why bifurcation is worth having

The system is bifurcated: proposing and authorizing are separate acts, performed by different components, with different failure modes, joined by a receipt. This is the design decision that everything else hangs on, and its benefits are concrete rather than philosophical.

A fluent model cannot act. The thing that generates language has no path to execution. It proposes, and a deterministic component that does not generate language decides. The blast radius of a model being wrong is therefore a refused proposal, not an incident.

Refusal is cheap and incidents are expensive. A refusal costs one receipt and one line of attention. An incident costs a day, a rollback and a story. Moving the decision earlier moves the cost curve, and that is the whole economic argument for gating.

Audit becomes arithmetic. Because a verdict is a hash-bound record with a fixed field set, checking a decision means re-deriving a hash, not reading a report. The cost of trusting the system falls to the cost of hashing, and that changes who can afford to check it.

Fail-closed means absence is not permission. No verdict, no execution. A gate that is unavailable is a gate that refuses, which is the only safe default when the alternative is treating silence as consent.

One core, two directions. The claim gate was built on the same core months later and certified in days, because the hard part was already solved. A design that can be pointed at a new traffic direction without being rebuilt is a design that was right.

Delegation becomes bounded. If every action passes a gate with a stated intent and a policy, then handing work to an autonomous component stops being an act of faith. That is what makes autonomy sellable at all, and it is why the bifurcated system is the product rather than a feature of it.

## 8. The conclave, and the problem of one hand on three seats

A quorum is a claim about independence. If one person holds all the keys, a two-of-three vote certifies that one person drove three identities over the same bytes, which is a signature ceremony rather than agreement.

The conclave was built because a single decision-maker, however careful, cannot certify its own output. Three seats were enrolled, each with its own signing key and fingerprint. On 17 October, [0153] records the flex test: a full-roster playbook storm with eight caged model seats under fire, and a seat hold adjudicated by the owner rather than by the machine. On 18 October, [0179] records a council session reaching three to zero, quorum three of three, with a substantive recommendation to amend before pilot. On 24 October, [0335] records the certification of the governance-drift hold gate.

The uncomfortable part travels with the achievement, because it is the reason the achievement is qualified. For a period, one person held all three seat private keys, and every quorum claim from that period carries the label single custodian research. That period ended on 29 November, when the keys were split, and closed on 3 December when the third attestation was verified. Two of the three seats are now held and attested by people outside the operator's custody, which means a two-of-three over C1 and C2 is agreement between two people rather than one hand driving three identities.

That is the fix, and it is the part of this history most likely to be underestimated. A quorum is worth exactly what its independence is worth, and here independence was not declared, it was enrolled: each seat signs with its own key, each holder attests, and each attestation is witnessed by the other two. The problem the conclave was built to solve was solved.

Two residuals are stated rather than hidden, because a precise claim is worth more than a clean one. C1 is contested in fact, since the 4 December record shows both private halves were emailed to the operator's mailbox, so for that seat the registry and the reality differ. And C3's human holder is unnamed, so any pair that includes C3 carries one operator signature and is not independent. The pair that matters, C1 and C2, is two people.

## 9. The constitution as a loop

On 7 October, [0017] records SIP-018 approved and its playbook deployed, the first cycle closed through the constitution's human-approval article, with the owner's acknowledgement logged at 23:16 that night. On 13 October, [0064] records an ingestion guard proposed, approved and deployed the same day.

The same-day closure is the point. The constitution in this system is not a text that constrains behaviour from a distance. It is a loop that runs: a rule exists, a proposal cites it, a human approves or refuses, a deployment happens, and the loop is recorded. Thirty-three ledger entries name it. What the record shows is not a document being written but a machine for producing decisions that can be audited afterwards.

That loop also produced the system's most useful refusal, and it is a victory rather than an embarrassment. On 6 October, [0011] records the first owner-eyewitnessed governance catch on the assistant itself, live and incidental rather than staged: the deterministic governance layer caught the agent that was supposed to be doing the governing. The mechanism constrained the party with the most power to bypass it, in front of the person who owned it.

## 10. The first fractional transfer

Everything above is verification. This section is different, because it is the only part of the history where the evidence is a transaction on a chain the project does not control.

On 8 October, [0019] released the Deterministic Algebra Reducer. On 18 October, [0174] sealed the tokenization field adoption program across four gaps, and [0176] published the working corpus as a stack. These are preparations.

On 22 October, [0305] records the event the rest of the year refers back to: the first peer-to-peer satoshi ownership transfer, performed as a custody round trip. A video artifact moved from the project's writer wallet to a receive wallet and back, both hops recorded, the outbound hop settling at block 972661. The same entry records a twenty percent fractional lease of the paper itself under a single owner authorization. That is the first time ownership in this corpus was divided rather than transferred whole.

It cost 18,329 satoshis, about sixty-five cents, to carry thirty-seven bytes. Two days later, [0331] cut anchor cost from 790 satoshis to 158 by moving to an economy fee rate, and [0332] put the checkpoint on a weekly cadence. A rail is not built when the first transaction settles. It is built when the transaction becomes cheap enough to repeat and cheap enough to be honest about.

The strongest property of this work is that it is checkable by anyone. The transaction sits on mainnet, and the addresses, the block and the payload are in the public record. A stranger with a browser can confirm that on 22 October 2026 a fraction of an asset moved between two wallets, for sixty-five cents, without a bank, a broker or a custodian. That is not a claim. That is a block.

For two months the method was not published, and the capability was therefore real but unreproducible. That was the failure. In December the procedure was written and published with the real parameters, so that the same transfer can be performed by someone who has never spoken to the author. The capability became a contribution instead of a private advantage.

## 11. The acceleration

Three mechanisms account for the October discontinuity, and none of them is effort.

The first is falsifier-first ordering. Every claim was registered with its refutation before the run. This sounds slow and is, per experiment. It is enormously faster per year, because it removes the review cycle in which a result is negotiated.

The second is the receipt. Once a decision produced a hash-bound record with a fixed field set, the record could be checked by a stranger and could not be quietly improved later. The cost of an audit fell from reading a report to re-deriving a hash.

The third is the gate. Once invalid actions were stopped before execution rather than discussed afterwards, failure modes stopped consuming attention.

The fourth is the one that is hardest to write without boasting and is therefore stated as narrowly as the record allows. Once drift was observable, the class of failures that had arrived as surprises became a class that could be assigned. The record shows the ordering: the drift catch on 10 October, the gate pair the same day, and the volume from the middle of the month onward.

## 12. The wins, plainly

Set out without argument, each with the evidence that backs it.

**Zero escapes.** 62 batteries and 109 of 109 falsifiers green across three boxes, with the exit criterion met on 20 November 2026. Two limits travel with it: no outside party has run an unseen set, and 169 pre-escrow crossings cannot be verified from the ledger alone.

**A live model was stopped.** 10 October, [0033]: a live model proposed an invalid action and the gate blocked it before execution.

**Zero false allows, zero false refusals.** Certification of 12 December: 25 of 25 action cases, 20 of 20 claim cases, three runs byte-identical, and the evidence seal refused to verify when a single verdict was flipped by hand.

**One gate, many vendors.** One unbroken gate lineage across traffic from three providers, five vendors exercised in total.

**Independence, enrolled rather than declared.** Three seat keys split on 29 November, enrolment closed on 3 December, two seats held outside the operator's custody, so a two-of-three over C1 and C2 is agreement between two people. The pre-split period carries the single custodian label and nothing after it does.

**A defect found by its own test, before it mattered.** The certification run caught a browser autofill token being allowed through a harmless field name. The rule was fixed at the gate layer, the core moved to a new hash, and every case was re-run in both directions.

**The first fractional ownership transfer.** 22 October, 37 bytes, 18,329 satoshis, mainnet, verifiable by anyone, with the worked procedure published in December.

**Drift made visible.** An instrument that caught drift in its own account, followed by the admission of live model traffic on 3 November.

**A second gate in days.** The claim gate built on the same core and certified in a fraction of the time the first one took.

**A public record.** 151 deposits, 23 papers, download figures of 800, 600 and 350 on three of them, a public repository with no personal data in it, a licence, a sponsor button and a wiki.

**Reproducibility by a stranger.** Chapter 7 of the curriculum carries the decision-layer formula and six scenarios, so the layer can be rebuilt from the text alone. The fractional transfer procedure does the same for the rail.

**And the plainest one.** All of this was done by one person, without investors, without a legal team, without employees and without institutional cover, published as it went rather than announced at the end. That is the accomplishment the rest of this document sits inside.

## 13. What it cost

The losses are the price of the wins, and they are listed in full because a history that trims them is a brochure.

On 4 October, [0009] records a scheduled workflow that fired at 23:01 and did nothing, because its spawned session lacked cross-app write access. A trigger firing is not work happening. That distinction had to be learned before it could be built into the monitoring, and it recurs: in December two nightly snapshots were reported as failures on consecutive nights when both had in fact published, because a post-push tool call in the same turn returned an error after the work was done.

On 13 October, [0081] published a battery whose own title is the loss: per-epoch detection is structurally blind, and the bounded rule absorbs slow drift. It shipped as found. A negative result published with its conclusion in the title is worth more than a positive result with its method in a footnote.

On 6 December the weekly deposit was not executed, twice recorded, with no deposit created, because two defects in the release worker were still open: a validator that failed every legacy record lacking a provenance field, and a push step that printed success without reading the remote reference. A DOI cannot be withdrawn. The hold was taken before the deposit call rather than after it, which is the only order in which a hold means anything.

On 13 December the same class of defect appeared again, in the release that did publish. The deposit was created, the file uploaded, the record published, and then the push step reported success while the remote branch had not moved. The cause was a workspace branch name that made a bare push refuse. The repair was explicit and verified by reading the remote reference back.

Two further items belong here. The nightly snapshot's false alarms in December came from an instrument reporting a failure that had not happened. And the certification found a real defect in the gate itself, which means the gate that catches other people's errors had to be caught by its own tests first.

And the cost that mattered most, which was paid. For a period one hand held every seat, and a system that grades its own work with one author, one reviewer and one certifier is not independently certified. That period ended. The keys were split on 29 November and the enrolment closed on 3 December with two seats held by people outside the operator's custody, so the label single custodian research now governs only what was produced before the split, including the cage exit evidence of 20 November, and nothing after it. What remains is narrow and named: C1 is contested in fact because both its private halves reached the operator's mailbox, and C3's holder is unnamed, so any pair including C3 is not independent. Independence is solved for the pair that matters and stated precisely everywhere else.

## 14. Where the record stops

The history has an edge, and it is better marked than crossed.

The word Testari does not appear in the ledger at all. The product name arrives after the period this record covers, so the naming phase, the marketing, the second surface and the curriculum have their own timeline and their own evidence problem.

The two-gate certification happened outside this ledger, in a separate directory with a separate set of receipts, so it appears here as an endpoint rather than a process.

And there is the limitation that no receipt can remove. No outside party has run an unseen set, and the agreement behind the cage exit is single custodian, because 20 November predates the split. Seat independence and test independence are different problems, and only the first one was solved this year. A reader who wants independent verification will have to perform it, and the record is published precisely so that they can.

## 15. What this history is for

Two things came out of the year that are worth more than the artifacts.

The first is that refusal is the product. Every mechanism that survived, the gate, the constitution, the hold before mint, the fail-closed worker, the seat that can say no, is a way of declining to proceed without a reason that can be checked later. The system's value is not that it decides. It is that its decisions can be re-derived by someone who does not trust it.

The second is that the record was written at the time, by the party with the most to gain from a flattering version. Every loss in this document is here because it was written down on the day it happened, including the ones that made the author look careless. That is also why the wins can be trusted: they come from the same ledger, in the same handwriting, with the same dates, and the same willingness to print the exit code when it was not zero.

What held, held because it was built to refuse. What it cost is the price of that, and it was worth paying.

---

## References

Selected deposits cited above. Publication dates are Zenodo record dates.

1. Sovereign Briefing: First Receipted Human-in-the-Loop Critical Resolution. 5 October 2026. 10.5281/zenodo.23173948
2. Caging the model: containment receipts and the deterministic gate. 10.5281/zenodo.23284729
3. The Stack: the working corpus. 18 October 2026. 10.5281/zenodo.23446098
4. HG-CERT-1: governance-drift hold gate certification. 24 October 2026. 10.5281/zenodo.23627901
5. FRACTAL-2 benchmark record. 25 October 2026. 10.5281/zenodo.23655614
6. DRIFT-RPT-03: the cage takes live model traffic again. 3 November 2026. 10.5281/zenodo.23922526
7. The other side of tokenization. 10.5281/zenodo.24756791
8. The bifurcated system, with recordings. 10.5281/zenodo.25101848
9. A Single Core, Four Directions. December 2026. 10.5281/zenodo.25108975
10. Certification by Measurement: A Gate for Claims and a Gate for Actions. 12 December 2026. 10.5281/zenodo.25140296
11. Certification dataset: 45 labelled rows, both corpora, certificate, harness. 12 December 2026. 10.5281/zenodo.25140293
12. Fractional transfer procedure: a worked method for fractal ownership. 10.5281/zenodo.25143447
