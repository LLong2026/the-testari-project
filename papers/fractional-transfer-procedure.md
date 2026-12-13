---
title: "How a fractional transfer is actually performed"
subtitle: "The procedure behind FRACTAL-1, written from the record"
author: "Leon Calvin Long, II"
affiliation: "SQUIRL OS Technologies LLC"
date: "12 December 2026"
license: "CC BY-NC-ND 4.0"
---

## Abstract

On 22 October 2026 a twenty per cent fraction of a paper's satoshi-denominated ownership was
transferred, 18,329 of 91,647 sats, carrying the digest of the paper itself in the transaction
envelope. The paper has been described elsewhere as evidence of what anchoring and custody each
prove. It has not been described as a procedure. This paper sets out the procedure: what is
computed, what is signed, what is written back, what the recipient receives, and the seven
places where the method can fail. Every parameter below is taken from the record of the runs
that happened. Nothing new was executed to write this paper, and no chain was touched, because
the applications that performed these transfers remain under a use freeze.

**Keywords:** fractional ownership, anchoring, custody chain, envelope, deterministic procedure

## 1. What this paper is, and what it is not

It is a procedure paper. It answers the question a reader asks after reading a result: how was
that actually done, in what order, with what numbers.

It is not a new claim. The mechanism, the limits and the demonstration were published on
2 December 2026 as *The other side of tokenization* (DOI 10.5281/zenodo.24756791). That paper
states in the same paragraph as its result that both wallets in the demonstration were
controlled by one operator, and that no arm's-length transfer between independent parties has
ever happened under this method. That limit travels with this paper unchanged.

One further statement belongs here rather than in a footnote. The software that performs these
transfers is a prototype, provided for research and education. It is not a product, not a
security, not a token, and not a custody service.

## 2. What moves, and what does not

A fractional transfer moves a claim, not an artifact. The document stays where it is. What
travels is a satoshi amount whose size is a fraction of a declared holding, and a digest that
names the document the fraction belongs to.

The digest is what makes the transfer specific rather than generic. Without it a recipient holds
a fraction of nothing in particular. With it, the receiving side can recompute the digest of the
document they were given and compare it to the digest inside the transaction. If the two match,
the fraction they received is a fraction of that document and no other.

The artifact's own anchor completes the third leg. The document was anchored separately, so the
transfer and the thing transferred are provably the same object rather than two stories that
happen to agree.

## 3. The procedure

Seven steps. The order matters, and step 3 is the one that is easiest to skip and most expensive
to skip.

**Step 1. Fix the artifact and the fraction.** The document is chosen and its digest computed
over its exact bytes. The fraction is chosen as a whole percentage of the declared holding.

**Step 2. Compute the amount.** The amount is `floor(balance × pct / 100)` sats, computed at
fire time from the live balance of the source wallet, not from a figure cached when the job was
queued. Rounding is down, always, so a fraction can never exceed the holding it is taken from.

**Step 3. Build the envelope.** The transaction carries an ownership-transport envelope, type
`0x12`, whose payload includes the artifact digest. This is the step that binds the money to the
document. A transfer without it moves sats and proves nothing about what they represent.

**Step 4. Sign and bound the fee.** The transaction is signed from the designated writer wallet
with low-S signatures, and the fee is capped at 30 sat/vB. The cap is a cost bound, not a
correctness bound: it can delay inclusion, and a delayed transaction is still the same
transaction.

**Step 5. Broadcast, then sweep.** The transaction is broadcast and then swept until it is
confirmed, recording the block at inclusion. Broadcast alone is not confirmation, and a record
that cites a broadcast as if it were a block is wrong.

**Step 6. Write back.** The confirmed result is written back through the application's own
update path, so the transfer's state in the app is the chain's state and not a parallel story
maintained by hand.

**Step 7. Create the kit card.** On confirmation, a registry card is created for the recipient:
the ownership kit. It is the deliverable, and section 4 describes what is in it.

## 4. What the recipient actually receives

One bundle, not a claim plus a separate assurance about the claim.

- The full custody chain of the sats: every hop, each explorer-linked, so the recipient can walk
  the history back to the point of origin without asking the sender for anything.
- The artifact's receipts across the three networks it was stamped on, each naming a ledger or
  block the sender does not control.
- The artifact digest, matching the digest inside the transaction envelope.

A recipient who checks only the balance has checked the least interesting part. The check that
matters is that the digest inside the envelope equals the digest of the document in their hands,
and that every hop they were shown exists on a public explorer.

## 5. The worked instance

FRACTAL-1, executed 22 October 2026.

| Item | Value |
|---|---|
| Fraction | 20% |
| Amount | 18,329 of 91,647 sats |
| Destination | `bc1qrv0tvjz4hham7cyx0cercfajrs4f6cqjjvh5rc` |
| Envelope | `0x12`, carrying the artifact digest |
| Artifact digest | `4344dcba…a4454a` |
| Artifact | *The Full Loop*, DOI 10.5281/zenodo.23456550, ledger entry 0197 |
| BTC inclusion | block 972673 (the paper's own anchor is tx `9276a041`) |
| XLM leg | txid `6dc809ee…9ed62`, ledger 65085166 |
| XRP leg | txid `D4E7AAAE…88CA`, ledger 107837233 |

The same day, the round trip XFER-1 ran writer to receive wallet and back, both hops byte-exact:
`caf3a9a6` at block 972661 and `8e5155d5` at block 972662. The milestone record MILE-TT-1 was
stamped across the triad under envelope `0x11` as DOI 10.5281/zenodo.23581044, with XLM ledger
65085002 and XRP ledger 107837025.

Three records, three chains, one operator. That last clause is the limit, not a detail.

## 6. The automation

The procedure above is manual only in description. The application queues a transfer job from a
composer, and an hourly worker fires it at :45 past the hour, offset from the witness worker at
:15 so the two do not contend.

The worker computes the amount, builds the envelope, signs under the fee cap, broadcasts, sweeps
to confirmation, writes back, and creates the kit card. It is duplicate-guarded: a job whose
transaction id is already set is never fired again. It is silent when the queue is empty, which
is the correct behaviour for a job that has nothing to say.

The lease mechanics that accompany a time-bounded fraction are described in provisional
application 64/181,667, covering fractional lease and keyless byte-exact readback. A pending
application is not a granted right, and nothing in this paper should be read as one.

## 7. Seven ways this can be wrong

1. **Envelope missing or stale.** The transfer moves sats and names the wrong document, or no
   document. Everything downstream verifies and everything downstream is meaningless.
2. **Amount computed from a cached balance.** The fraction is taken from a holding that no
   longer exists, and the transaction fails or overdraws.
3. **Fee cap treated as a target.** The cap is a ceiling. A transaction pinned at the ceiling in
   a quiet mempool is paying for nothing.
4. **Broadcast recorded as confirmation.** A record that cites a mempool acceptance as a block
   inclusion is a false record, and it is the easiest false record to write by accident.
5. **Duplicate fire.** Two transactions for one job. The duplicate guard exists because this is
   a real failure mode, not a theoretical one.
6. **Write-back skipped.** The app's state and the chain's state diverge, and the app becomes a
   story about the chain rather than a view of it.
7. **Custody overstated.** One operator holding both wallets, and a recipient told the transfer
   proves independent custody. It does not. It proves the mechanism.

## 8. What this paper does not claim

It does not claim an independent third party has ever received a fractional claim under this
method, because none has.

It does not claim the transfer creates or conveys legal title. It records custody movement and
binding to a document; title is a question for the jurisdiction the parties are in, not for a
transaction envelope.

It does not claim the method is safe against every threat. It is safer than a token against the
threats named in the published series, and that is a narrower statement than safety.

## References

1. L. C. Long II, *The other side of tokenization*, DOI 10.5281/zenodo.24756791, 2 December 2026.
2. L. C. Long II, *The other side of tokenization, part two*, DOI 10.5281/zenodo.24758379.
3. MILE-TT-1, first P2P satoshi ownership transfer capability, DOI 10.5281/zenodo.23581044.
4. *The Full Loop*, DOI 10.5281/zenodo.23456550, ledger entry 0197.
5. Provisional application 64/181,667, fractional lease and keyless byte-exact readback.
