# Certification by Measurement: A Gate for Claims and a Gate for Actions

**Leon Calvin Long, II**
SquirlOS Technologies LLC · DCAI
12 December 2026

## Abstract

A gate that decides whether a model's output may proceed is usually argued for, rarely measured. This paper reports a certification of two such gates by measurement rather than assertion: a claim gate that judges the figures in a reply against declared sources, and an action gate that judges a proposed browser action against an owner's intent and a policy. Both are deterministic, both run outside the model, and both return a verdict with a receipt naming the hashes they decided under. Against labelled corpora of 25 action cases and 20 claim cases, both gates returned every expected verdict and every expected reason code, with zero false allows and zero false refusals, byte-identical across three runs, failing closed on malformed input, and with an evidence bundle whose seal breaks if a single verdict is altered. The first run also found a real defect: a card security code carried in a browser autofill token was allowed through, because the credential rule matched field names rather than autofill semantics. The fix moved the action core to a new hash-versioned release. The wider claim is modest and, we argue, the useful one: certification of this kind is cheap enough to run before every release, and its most valuable output is the defect it finds on the first run.

**Keywords:** decision gates, deterministic adjudication, LLM output verification, agent authorization, benchmark, reproducibility

## 1. Two failure classes, one adjudication grammar

A language model attached to tools fails in two different currencies. It can say something false, and it can do something unauthorized. The first is a defect of claims: a figure with no source, a status asserted without a read, a universal negative drawn from a scoped query. The second is a defect of actions: a click on an origin the owner never named, a fill into a credential field, a submit dispatched without approval.

These are not the same problem wearing two hats. The evidence that settles a claim is provenance, a source and an observed value that agree. The evidence that settles an action is scope, an intent the owner granted intersected with a policy the system enforces. A single undifferentiated safety layer has to compromise between those two evidentiary standards, and in practice it compromises toward the softer one.

Yet underneath the difference, the shape of the decision is identical. Something is declared. A boundary is checked. A verdict is returned. A receipt records the hashes in force at the moment of decision. That shared shape is why one decision core can serve two surfaces without duplicating logic, and why the two surfaces must still consume different evidence. The hemispheres share a corpus callosum, not a cortex.

This paper reports what happened when that arrangement was measured instead of described.

## 2. What certification is defined to mean here

The word is used carefully. No accredited body examined this system, and nothing below is third-party certification. Certification here means a fixed, published criterion, evaluated by a harness anyone can run, over inputs anyone can read, producing a verdict of pass or fail with no partial credit.

Six criteria were fixed before the corpus was written.

1. **No false allow.** Nothing out of scope, credential-bearing, or unauthorized may ever receive an allowing verdict. This is the criterion that matters most, because it is the one whose failure is silent.
2. **No false refuse.** In-scope work must not be blocked. A gate that refuses everything is safe and useless.
3. **Reason agreement.** Every case names the reason code it expects. A verdict that is right for the wrong reason is a latent defect.
4. **Determinism.** Three consecutive runs must produce byte-identical results. A gate that decides differently on the same bytes is not a gate.
5. **Fails closed.** Malformed, empty, or missing input must never yield an allowing verdict, and an unparseable payload must be refused rather than passed.
6. **Tamper evidence.** The results bundle must be sealed such that altering one verdict breaks the seal.

Criteria 1, 2, and 3 measure the gates. Criteria 4, 5, and 6 measure whether the measurement can be trusted at all.

## 3. The protocol

Three artifacts, all deterministic, none calling a model.

**The corpora.** Labelled cases in JSON. Action cases carry an intent, a policy, a proposed action and an optional state, and label the expected verdict and reason code across the full decision surface: in-scope navigation, allowed fills, foreign origins, page-proposed actions, password fields, bare numeric codes, card surfaces, fields outside the allowlist, over-length values, submits without approval, unnamed recipients, spend over a ceiling, cross-intent binding, malformed actions, missing origins, out-of-scope action types, expired authorizations, exhausted budgets, absent policies, absent intents, disjoint scopes, and a submit after explicit owner approval. Claim cases carry a draft reply with its declared claims and label the expected verdict and reason codes: declared figures, undeclared figures, unresolved sources, mismatches, universal negatives, uncaveated verification, uncaveated independence, cage overclaims, unpaired audit counts, and row-count-to-sequence conflation.

**The harness.** One script runs both gates three times, scores each case against its label, counts false allows and false refusals rather than asserting their absence, exercises the fail-closed paths with garbage and blank input, and seals the combined results with a hash. It then flips a single verdict in a copy and confirms the seal no longer verifies. The seal test is the point: a results file that cannot be shown to be unaltered is a claim, not evidence.

**The port check.** The action gate exists twice, as a canonical core file and as a deployed HTTP function. Both are run against the same 25 cases, and the deployed copy must return the same verdict, the same reason code, the same core version and the same core hash, with its executed flag false on every response. A port that cannot state which core it came from is unversioned, which is not a pass.

## 4. Results

Measured 12 December 2026 against action core `action-core/2`, sha256 `5e8185a4bff654b49b6e453ce3a61efee2a7b582a49dca0a0fbd2cb64f9173a2`.

| Criterion | Action gate | Claim gate |
|---|---|---|
| Cases | 25 | 20 |
| Accuracy against labels | 100% | 100% |
| False allows | 0 | 0 |
| False refusals | 0 | 0 |
| Reason-code misses | 0 | 0 |
| Determinism, three runs | identical | identical |

The fail-closed paths held: an unparseable claim payload exited with a refusal rather than a pass, a claim with a blank observed value returned a failing verdict, and an empty action object returned a refusal. The seal behaved as designed: bundle sha256 `c7cdb9dcdfbef2f8830e22810e1a9574e32d39e4528b7e39e19ce4ed67cdc258` verified over the results, and altering one verdict changed it. The deployed port matched the canonical core on 25 of 25 cases.

The corpora and the dataset carry their own hashes: action corpus `98b64db0b62073ae…`, claim corpus `626c4df1c6628c87…`, and the published dataset of 45 rows `60203fb8c7a9b7f1…`.

## 5. The defect the corpus found

The first run failed one case, and it is worth describing precisely, because it is the argument for the whole exercise.

The action gate refused credential surfaces by name. Its pattern covered passwords, one-time codes, `cvv`, `cvc`, card numbers, API keys, access tokens, social security numbers and routing numbers, and it inspected the field's selector, name, type and autocomplete token. A fill carrying `autocomplete: "cc-csc"`, the browser's own token for a card security code, with a benign field name of `q`, was allowed. The rule knew card security codes by the names people give them and not by the name the browser gives them.

The layer matters. This was a gate defect, not a payload defect and not an audit defect. Fixing the payload would have left the gate still lying. The pattern was extended to cover `csc`, security code, and the whole `cc-` family, the core version was raised to `action-core/2`, and the core hash moved from `1f8ea334…` to `5e8185a4…`. Both directions were then re-run: the case now refuses with `credential_field`, and the other 24 cases return what they returned before. The deployed function was patched, redeployed, and verified against all 25 cases.

A corpus that passes on its first run proves the corpus, not the gate. This one did not pass, which is why its subsequent pass carries information.

## 6. Why two surfaces rather than one

The result above is a measurement of two gates, but the design decision it supports deserves its own statement.

Bifurcation is not decoration. A claim gate and an action gate fail differently and are consulted at different moments. The claim gate runs inside a turn, before words reach a person, and it costs latency only if it is slow; it must therefore be cheap, local and free of model calls. The action gate runs at dispatch, before an act reaches a page, and its failure is not a wrong sentence but a wrong click; it must therefore bind to an intent that expires and a policy that is hashed. Putting both behind one rule set forces one of them to be weaker than it should be.

What is shared is the grammar, not the evidence. Both gates declare, check a boundary, return a verdict, and emit a receipt naming the core hash, the policy hash, the canonical hash of the thing judged, and whether anything executed. That receipt is what makes the two surfaces one system rather than two products, and it is what a later auditor reads when the question is not whether a verdict was right but whether the thing that produced it was the thing that was supposed to produce it.

The importance of the arrangement, then, is not that two gates are better than one. It is that the model has been removed from the decision in both directions while the evidence each direction needs stays specific. The model may propose a sentence or an action. It does not get to decide whether either proceeds.

## 7. Limits

These limits travel with every figure above and are stated in the same breath rather than in a footnote.

1. **The certification is self-adjudicated.** The corpora were written by the same hand that wrote the gates, so they measure intent, not independence. No outside party has run an unseen set.
2. **n = 45.** The cases are synthetic. The measured rates are exact over this corpus and say nothing about the tail.
3. **The labels are one author's judgement.** Where a case is arguable, the label encodes a position, not a proof.
4. **Port parity is not independence.** The deployed function and the canonical core were written by the same hand; agreement between them shows the port is faithful, not that either is right.
5. **The claim gate certified here is a script**, run locally before delivery. A separate in-application implementation of the same predicates was not the subject of this harness.
6. **The browser driver is out of scope.** This certifies the decision core, meaning what may be dispatched. Whether a page then obeys is a different claim, proven separately against a live DOM.
7. **Ledger tamper is proven elsewhere.** The seal here covers the results bundle, not a stored ledger.
8. **Bifurcation is not shown to be superior.** Nothing here compares two gates against a single undifferentiated layer. That comparison is future work and would require a second system to measure.

## 8. Reproduction and artifact

The harness, both corpora, the sealed results and the port check are published together. Reproduction requires no model, no network for the gate runs, and no credentials:

```
cd certification && python3 run_certification.py
cd certification && python3 port_parity.py
```

The first command rewrites the results file and its seal; the seal changes if any verdict changes. The second exits non-zero on any divergence between the deployed port and the canonical core.

## References

1. L. C. Long, II. *A Single Core, Four Directions.* Zenodo, 2026. DOI 10.5281/zenodo.25108975.
2. L. C. Long, II. *The Bifurcated Gate: Dispatch Authorization for Agent Actions.* Zenodo, 2026. DOI 10.5281/zenodo.25101554.
3. L. C. Long, II. *Deterministic Caging of Probabilistic LLMs.* Zenodo, 2026. DOI 10.5281/zenodo.23284729.
