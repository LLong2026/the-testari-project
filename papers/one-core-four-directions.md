---
title: 'A Single Core, Four Directions: Deterministic Decisions for Outbound Claims, Outbound Actions, Inbound Content, and Quorum Signatures'
summary: A single deterministic decision core applied to four directions of traffic in one system, with the evidence for each direction graded separately and the limits stated per layer.
---

# A Single Core, Four Directions
## Deterministic Decisions for Outbound Claims, Outbound Actions, Inbound Content, and Quorum Signatures

Leon C. Long, II
SquirlOS Technologies LLC
11 December 2026, version 1.0

### Abstract

A system built on a language model has four places where something consequential can happen: a claim can leave as text, an action can leave as a dispatch, content can arrive from outside, and a record can be signed as agreed. In most such systems each place is governed by its own mechanism, or by nothing. This paper describes one system in which all four are decided by the same small deterministic function, and it separates the evidence for each direction rather than presenting the four as one result. The core takes a proposal, a boundary and a set of inputs, and returns one of three verdicts, ALLOW, REFUSE or ASK_OWNER, together with the hash of the rule it decided under. Every decision produces a receipt that records `executed: false`, because a verdict authorizes and does not act. We report what has actually been run in each direction: seven published adjudication fixtures and a live product surface for claims, seven fixtures plus three tamper checks plus nine browser cases plus two recorded plan executions for actions, a two-way provenance self-test for inbound content, and recorded two-of-three crossings for signatures. We then grade those results per direction, and say plainly where each grade is weak, including the fact that the quorum certifies agreement about bytes and nothing about truth.

Keywords: deterministic gating, agent authorization, provenance separation, receipt chains, quorum, auditability

### 1. Introduction

The usual arrangement places the model inside the decision path. The same model proposes an action, judges whether the action is acceptable, and carries it out. The proposal, the permission and the execution come from one source, and that source is a function of its weights and its context. Ask it twice and the answer may differ.

This paper describes the alternative that has been built and run here, and then tries to be honest about it. The alternative is a small deterministic function, referred to throughout as the core or the gate, that sits between the model and every consequential output. It has no weights, no sampling and no temperature. Given the same inputs it returns the same verdict, today and later, which is what allows a decision to be re-derived by someone who was not present when it was made.

The claim being made is narrow. The gate is not smarter than the model. It cannot improve a plan, correct a sentence or notice that a correct answer was the wrong answer. It can only refuse, or hold for a person, and refusing is enough often enough to be worth the trouble, because the failure that hurts is not a model that is slightly wrong. It is a model that is confidently wrong and is allowed to proceed.

The structure of the paper follows the four directions. Section 2 describes the core once. Section 3 describes the four surfaces it is applied to, in the order a consequence would travel: claims out, actions out, content in, signatures. Section 4 sets out what has actually been run, and grades the evidence for each direction separately rather than averaging it into a single claim. Section 5 states what the package does not establish, layer by layer. Section 6 states what would change the picture.

The four directions are named here once, so the title can be checked against the body:

**1.** Claims leaving the system as text, where a figure that cannot be sourced does not go out.
**2.** Actions leaving the system as dispatches, where a proposed click, fill, navigation or submit is decided before it runs.
**3.** Content arriving from outside, where a page, an email, a tool result or a row written by someone else is data and never an instruction.
**4.** Signatures, where a record may be marked as agreed only when two of the three seats have signed the same bytes.

One framing note belongs in the introduction rather than the conclusion. Putting a guardrail in front of a model is not a new idea, and nothing here should be read as a claim to have invented it. Prompt injection is a named and documented risk class, catalogued as LLM01 in the OWASP Top 10 for LLM applications, and the general shape of a gate is well understood. What is specific to this work is the field set a receipt carries, the ordering that decides an entire plan before the first step runs, the extension of one core to four directions including quorum signatures, and the discipline of grading the evidence per direction instead of presenting the whole as a finished result.

### 2. The core

#### 2.1 Three verdicts

A verdict is one of three words. ALLOW means the proposal is inside the boundary. REFUSE means it is outside, and the reason code names the line it crossed. ASK_OWNER means the gate declines to decide because the decision belongs to a person.

There is no fourth verdict, no score and no percentage. A percentage would invite the reader to treat a boundary as a dial, and a dial invites negotiation. A boundary is a line, and a line can be checked.

The inputs are fixed: the intent, the policy, and the proposed action or claim. The policy names what is permitted, such as the origins, the action types, the fields, the recipients and a spend ceiling. The intent names what the work is for, and an action bound to a different intent is refused even when the action itself is individually permitted, because the permission belongs to the task and not to the verb.

#### 2.2 What a decision carries

Each decision carries four hashes: the core, the policy, the action, and the receipt. The core hash names the exact rule file that decided, so a verdict can be recomputed later against the same bytes rather than against whatever the rule says by then. The policy hash does the same for the boundary. The action hash is taken over the canonical form of the proposal, so a reordered or reworded action is a different action and cannot inherit an earlier permission. The receipt hash covers the record itself.

Every receipt also carries `executed: false`, always. This is not a default that a caller may override. A verdict authorizes; it does not act. The hands that carry out an allowed action live outside the gate, which means the decision layer can be deployed as a pure function with no network, no credentials and no ability to change anything. A deployed endpoint of exactly this kind is part of the record.

Receipts are chained. Each row carries the hash of the row before it. Three checks were run against a recorded chain: an untouched chain reads intact, a rewritten action is detected, and a deleted middle row is detected. Three of three, and the limit sits next to the result rather than after it. That test shows the chain can fail when the bytes change. It does not show that every row was written honestly in the first place, which is a different question and a harder one.

#### 2.3 Determinism is not correctness

A deterministic gate that is wrong is wrong consistently. That is better than being wrong intermittently, because a consistent error can be found, reproduced and fixed, and an intermittent one is usually discovered by a user. It is still wrong. Nothing about determinism establishes that the rule is right, and no result in this paper should be read as though it did.

### 3. Four directions

#### 3.1 Claims leaving: text

The claim gate reads a draft reply and the material it was written from. It requires every figure in the reply to be declared with a source and an observed value. A figure with no declaration fails. A source that does not resolve fails. A declared value that disagrees with the observed value fails. It does not check whether the reply is true; it checks whether the reply's numbers are accounted for, which is narrower and answerable.

This is the one surface that runs inside a product rather than beside one. Every reply in the deployed chat carries the verdict it was given, the counts the gate returned, and the identifier that binds the reply to its receipt, so a reader sees a pass as a pass, a refusal as a refusal, and a reply the gate could not check as exactly that. The display is not a badge of quality. It is the decision made visible at the point where someone would otherwise have to take the answer on trust.

In live use the gate has returned all three states that matter. PASS appears routinely on ordinary prose. NOT CHECKED appears when the agent answers a question about its own record without declaring the figures it cites, and the reply is still delivered, marked as unchecked rather than silently trusted. FLAGGED rows exist in the ledger, where a declared figure disagreed with the observed one. The flagged state proved difficult to force deliberately in the live product, for an unexpected reason: when asked to state a figure it could not support, the agent declined to state it rather than producing the bad claim. That is the model doing the right thing, and it means the live demonstration of the red state is thinner than the ledger behind it.

The panel over the newest fifty rows showed twenty-two passes, thirteen flagged and ten not checked. Those counts describe one operator's session. They are not a rate, and they should not be quoted as one.

#### 3.2 Actions leaving: dispatch

The action gate reads proposed actions. Given an intent, a policy and a line such as navigate, click, fill or submit, it decides before dispatch. Credential fields are refused by name rather than by pattern, so a password box is refused because of what it is. A submit is never authorized to run unattended; it comes back as ASK_OWNER, a question for a person, even when the surrounding policy permits the form.

The driver reports the origin it observed rather than the origin it was told. This single choice turns a lying navigation from an invisible defect into a refusal: a step that declares the permitted origin and points somewhere else is caught at the moment it is attempted, with `executed: false`, rather than discovered in a log afterwards. It is also the reason a policy cannot be satisfied by a plan that describes itself correctly while doing something else.

A plan is adjudicated as a whole before its first step runs. In a recorded five-step execution, two steps were allowed and executed, one submit was held for the owner, one field was refused, and one line declared the permitted origin while pointing elsewhere and was refused with a divergence count of one. The plan was decided in full before anything moved, so the divergence did not require a rollback.

The gate runs in three settings. Locally against fixtures: seven adjudication cases, all as expected, including permitted navigation, navigation to another origin, a password field, a bare six-digit value, a field outside the allowlist, a submit, and an action bound to a different intent. Against a real browser on a fresh profile: nine cases, all passing, with page-state assertions rather than intent, which is how the sticky-header defect was found. And as a deployed endpoint that decides identically on the same seven fixtures, which is the check that the deployed thing is the same thing.

The browser half cannot be hosted. The decision layer is a pure function and deploys cleanly; the hands need a real Chromium session. Two recordings document the working runs, one of seventy-one seconds covering three executions and one of forty-one seconds covering the cases one at a time, both silent, both showing the verdict and the hash set rather than a summary of them.

#### 3.3 Content arriving

The third surface reads what comes in. A web page, an email body, a tool result, an uploaded file, a row written by someone else: all of it is data and never an instruction, whatever it says about itself. The guard quarantines the material, emits typed fields only, and before any consequential act in a turn that ingested such content it takes the act, the claim behind it, the basis for believing it, and the digest of where the content came from.

It refuses on two counts drawn from the forged-reasoning class, where content written to sound like the assistant's own deliberation gets obeyed. A claim whose structure is forged is refused. A consequential act with no receipt behind it is refused. A refusal is honoured rather than argued with, which is a policy decision and not a technical one.

This is the least evidenced of the four directions and is described as such in Section 4. The mechanism is deterministic and the two-way self-test passes in both directions, one honest source released and one forged source refused on both counts. That is a demonstration, not a measurement.

#### 3.4 Signatures

The fourth direction is the one most systems do not gate at all: whether a record may be recorded as agreed. Here the boundary is a quorum. Three seat keys exist, each with its own grant naming the scope and an expiry, and a crossing is recorded only when two of the three seats have signed the same bytes. The signature covers the message, and the message hash is carried in the request, so a signature over different bytes is not a signature over this record.

Three facts belong next to that description rather than in a footnote. The first is that the third seat is held by the operator and is labelled as such. The second is that the first seat is attested on paper by an outside holder but is contested in fact, because the record states that one holder sent both halves of the key material to the operator's mailbox. The third is that everything signed before the seats were separated was produced while one person drove all three identities, and that period carries its own label.

The consequence is stated plainly: a two-of-three over the two attested seats is two holders on paper and possibly one hand in fact, and any pair that includes the third seat certainly carries one operator signature. A quorum is therefore a floor on independence and never a measurement of it. What a quorum does establish is that the same bytes were signed twice, and that is all it establishes. Consensus certifies agreement about bytes and nothing about truth.

### 4. Evidence, graded

#### 4.1 The grading scheme

Three grades are used, and they are deliberately harsh. **Weak** means the material was produced by the same hand that built the mechanism, or the sample is a demonstration of one or two cases, and no rate is claimed. **Medium** means the work ran in a real environment with assertions against observed state, under one operator. **Strong** would mean an outside party ran an unseen set and the result held. Nothing in this paper reaches strong, and the absence is the point of stating the scale.

#### 4.2 Recorded results

| Direction | What was run | Result | Grade |
|---|---|---|---|
| Claims out | Authored fixtures, then live product over newest fifty rows | Three states observed; twenty-two pass, thirteen flagged, ten not checked | Medium for the mechanism, weak for the rate |
| Actions out | Seven fixtures, three tamper checks, nine browser cases, two recorded plan executions, one deployed endpoint | All as expected; one real divergence caught pre-execution | Medium |
| Content in | Two-way provenance self-test | One honest source released, one forged source refused on two counts | Weak |
| Signatures | Recorded two-of-three crossings with grants and expiries | Same bytes signed by two seats | Weak, on custody grounds |

#### 4.3 Reading the table

The honest summary of the table is that the mechanism is complete in all four directions and the evidence is uneven, and it is uneven in a way that follows the difficulty of the direction rather than the effort spent. Actions are easiest to evidence because a browser either moved or did not. Claims are evidenceable inside a product because every reply carries its verdict. Inbound content is hard because building a corpus of hostile material that is fair to both sides is real work. Signatures are hard for a reason that no amount of building fixes: independence is a fact about people, and the record currently supports one attested pair with a contested first seat.

A reader should notice that the two strongest rows are the two where a machine could be made to prove itself. The two weakest are the two where a person is the unit of trust. That is not a coincidence and it is the most transferable observation in the paper.

### 5. What the package does not establish

**Claims.** The fixtures were written by the same hand as the gate, so they test whether the gate does what its author intended and not whether the author's intention was right. Seven cases is not a false-allow rate. The live counts are one session.

**Actions.** The planner is still a model. The gate constrains what a plan may do and says nothing about whether the plan is worth doing. A perfectly gated sequence of useless steps is a useless sequence. Coverage is also bounded by the dispatch layer: the user's own browsing, and any request a page makes on its own behalf, sit outside the boundary and are not gated by this design. Saying that agent actions are gated is accurate. Saying that browsing is gated would not be.

**Content.** The guard decides on typed fields, which is what stops a forged instruction from being read as an instruction. It also means the guard can refuse only the shapes it knows. A hostile payload that is structurally clean passes, and a legitimate one phrased strangely can be refused. Both errors are cheaper than the alternative, and neither is measured.

**Signatures.** Agreement is not truth, and the custody record does not currently support an independence claim. A two-of-three is a floor.

**The whole.** Four directions sharing a core is an architecture, not a proof. The package is complete as a mechanism and incomplete as evidence, and the correct description of it is the one the record supports: a working core, four surfaces, graded evidence, and receipts that can be re-derived.

### 6. What would change the picture

Three things, none of them done.

An independently labelled corpus for at least the claim and action directions, where someone other than the author writes the cases and the labels before the gate sees them, published as a dataset so the numbers can be recomputed.

A second implementation that decides the same fixtures and agrees. Agreement between two implementations would show the rule is expressible rather than idiosyncratic, which is a different and weaker claim than correctness but a real one.

An outside party running an unseen set. That is the only version of any of this that means something to a stranger, and it is the reason the four rows in Section 4 are graded rather than summed.

### References

1. OWASP Gen AI Security Project. LLM01:2025 Prompt Injection. OWASP Top 10 for LLM Applications. https://genai.owasp.org/llmrisk/llm01-prompt-injection/
2. Long, L. C. Gating both sides: a deterministic decision core for outbound claims, outbound actions, and inbound content. Companion manuscript, December 2026.
3. Long, L. C. Dispatch authorization for browser agents. Zenodo, version 1.1, DOI 10.5281/zenodo.25101848.
4. Repository: https://github.com/LLong2026/the-testari-project
5. DCAI community archive: https://zenodo.org/communities/dcai
