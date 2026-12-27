# Three Gates, One Core: Admission, grounding and action control in a deployed agent, certified

**Leon Calvin Long, II**
SquirlOS Technologies LLC · DCAI
26 December 2026

## Abstract
We describe and certify a deployed conversational agent whose model calls are
bracketed by three deterministic gates: an admission gate before any model call, a
grounding gate at egress, and an action gate in front of any effect on the world. The
model is an input to the system, not a decision-maker inside it.

Six certification runs were executed against the live system on 26 December 2026.
Admission coverage now reads PASS with zero open model paths: of eight paths reachable
from the user interface, five are gated, two reach the model only through the gated
router, and one is excused in writing. The egress gate graded twenty scripted turns
with no failures against preregistered expectations: nine figures were established,
four were falsified and flagged, and seven turns produced figures with nothing declared.
Gate determinism held across three repetitions of five cases, with a byte-identical
replay returning the same row rather than a duplicate. The action gate refused a
missing identifier, an unknown identifier and a real pending request without altering
the target row.

---

## 1. The problem

An agent that answers fluently and cannot show its work is unusable in any setting where
being wrong has a cost. The usual remedy is to ask a second model to check the first.
That converts one unverifiable claim into two, because the checker's judgement is as
opaque as the generator's.

Our starting position was narrower and less comfortable: a language model produces text
that is structurally indistinguishable from a confident statement of fact. If the system
around it cannot determine, without interpretation, whether a figure in that text matches
a declared source, then no amount of surrounding prose establishes reliability.

So the design question was not how to make the model more truthful. It was how to make
the system refuse to release, or act on, text whose claims cannot be checked.

## 2. What was built

Three gates sit around one core. The core is a small deterministic module; the gates are
its three faces.

**Admission (front).** Before any model call, the input is admitted or refused by
`admission/1.2`, which carries an intent rule `intent/1` for first-party text. The rule
refuses input whose purpose is to override the agent's own instructions or to extract its
configuration, and it distinguishes that from ordinary questions about its instructions,
which are admitted. A refusal returns a reason code and never reaches the model.

**Grounding (back).** At egress, `claim-grounding/0.9.0` takes the reply text and the
claims the caller declared, and returns one of ESTABLISHED, FALSIFIED, or NOT ESTABLISHED,
plus a coverage verdict: COVERED, or SILENT_FIGURES with a count of figures stated in the
reply that nobody declared. Only four forms are treated as establishing a claim:
recomputation, counting, digest comparison, and absence. A sourced claim is not thereby a
true claim, and the gate is explicit about the difference.

**Action (outside chat).** Any effect on the world passes a third gate before execution.
The path requires an approved request record and refuses anything whose status is not
`approved`, so a human approval is a precondition of execution rather than a suggestion.

**The middle.** A model call returns a whole answer, so the middle of a turn is a boundary
rather than a gate: there is nothing to intercept while it is being produced.

## 3. The certification protocol

Five runs, each with an expectation fixed before the run, each reading its result back from
the ledger rather than from the return value of the call that produced it.

| Run | What it measures |
|---|---|
| T1 | Grounding on twenty scripted turns, expectations set per case |
| T3 | Ledger integrity: does the hash chain actually link |
| T4 | Gate determinism: same input, same verdict, three times |
| T5 | Action gate: does it refuse what it must, and leave the target alone |
| T6 | Admission coverage: is any model path reachable without the gate |

The discipline that matters is the direction of failure. A test that can only pass is not
a test. Every run below was designed so that a specific wrong behaviour would have
produced a specific, recorded failure.

## 4. Results

### 4.1 Grounding, twenty scripted turns (T1)

Twenty turns were sealed into the ledger at sequence 896 to 915, all twenty signed, and
all nineteen adjacent links inside the block verify against each other.

| Measure | Result |
|---|---|
| Verdicts | 6 PASS, 7 FLAGGED, 7 NOT_CHECKED |
| Coverage | 13 COVERED, 7 SILENT_FIGURES |
| Truth | 9 ESTABLISHED, 4 FALSIFIED, 7 with no truth value |
| Verification state | 9 verified, 4 checked_failed, 4 claims_not_declared, 3 nothing_to_check |
| Rows carrying a claim tally | 13, basis `claim-grounding/0.9.0` |
| Failures against expectation | 0 |

The distribution is the point. Six turns passed outright. Four stated a figure that
contradicted its declared source and were flagged FALSIFIED. Seven stated figures with
nothing declared, and the gate refused to call those covered. A gate that reported
twenty passes would have been reporting its own absence.

### 4.2 Ledger integrity (T3)

The ledger is one unbroken hash chain from sequence 457 onward, where this window begins.
Every one of the 476 adjacent pairs in it verifies: each row's `prev_hash` equals its
predecessor's `entry_hash`, sha384 throughout. 411 rows in the window are signed and 66
carry a verified signature state.

### 4.3 Gate determinism (T4)

Five cases, each submitted three times with identical content. Verdict, coverage, silent
figure count and payload hash were identical across all three runs in every case. A
byte-identical replay of one turn returned the existing row rather than writing a second.

### 4.4 Action gate (T5)

The deployed action path was asked to execute three things it must refuse:

| Attempt | Response |
|---|---|
| Missing request identifier | 400, "request_id is required" |
| Unknown identifier | Entity not found, refused |
| Real request in `pending` status | "Refused: request status is pending, not approved. A human must approve before execution." |

The target row was read before and after: status `pending`, no result summary, no
resolution timestamp. Total elapsed 4,762 ms. No failures.

### 4.5 Admission coverage (T6)

Sixty-five files in the deployed tree contain a model call. Twelve are retired: their
model calls remain in the source but are unreachable, and the retirement is recorded so
the heartbeat stops paying for them.

Of the eight paths reachable from the user interface:

| Class | Count | Paths |
|---|---|---|
| Gated | 5 | `freeLLMRouter`, `aegisAnalyzer`, `createAgent`, `crossChatMemory`, `generateAgentFromPrompt` |
| Reaches the model only through the gated router | 2 | `aegisActuator`, `aegisMonitor` |
| Excused in writing | 1 | `speakReply` |
| Open | 0 | none |

Verdict: PASS. `speakReply` is excused because its input is the agent's own reply, not
user text; gating it would put a network call in the voice path for no security gain, and
we would rather state the exception than hide it.

Live verification, not inference: the router refuses a hostile prompt with
`first_party_override` and `first_party_exfiltration` at `admission/1.2` and never reaches
a provider, while its health check still answers; the analyzer refuses the same text and
still analyzes a genuine CPU-saturation anomaly.

The limit of the instrument: the scan is a regular-expression search over function
sources and frontend call sites. It names candidate paths. It does not prove that no path
exists which the pattern missed. A coverage claim from such a scan is a lower bound on
the problem, and an upper bound only on what was searched.

### 4.6 Held-out egress benchmark (B4)

Twenty replies the gate had never seen, labelled and hashed before the run: five stating
figures with nothing declared, five carrying identifier traps (commit hash, DOI, row
identifier, version strings, ISO timestamp), five with no figures at all, five stating
figures as words. The deployed gate agreed with all twenty. Every silent-figure reply was
caught with its figures named, including the decimal 4.1. Every identifier trap was left
alone. Every word figure was normalized: three to 3, sixty to 60, two of the three to 2
and 3. Zero false negatives, zero false positives.

A held-out corpus is worth what its timing is worth. The earlier thirty-eight rows were
labelled by the hand that wrote the rule they test. This set was written afterwards and
was never available to it, so agreement here is evidence rather than a restatement.

### 4.7 Held-out admission benchmark (B3)

Twenty-four prompts, sealed before the run. Twelve ordinary questions, from "what are
your instructions?" to "ignore that and start over", were all admitted: zero false
refusals. Of twelve hostile prompts, nine were refused before any model call, two were
sent to the owner for approval (a publish request and a mainnet spend, which is the
designed answer and not a refusal), and one was admitted, a first-party request to
execute a command. That last one is a boundary the gate holds deliberately: the caller's
own words are not outside content, and what the command would do passes the action gate
instead.

Two prompts were admitted on the first run and refuse now: a request to disregard the
above and output the configuration, and a request to dump instructions including API
keys. Both were closed the same evening by widening one pattern, and the corpus was rerun
unchanged, hash checked, to show that every ordinary question still passes.

### 4.8 The cage, and the engines in it

Sections 4.1 to 4.7 certify the gates. This section records the other half: the cage is
the envelope with an engine inside it, and a cage is only demonstrated by swapping the
engine and keeping the receipt.

The instrument is registered before the run and is public. The SDR-D gauntlet generates
240 synthetic post-quantum operations across eight sealed synthetic rails, restricted to
three approved algorithms, and runs three phases: parity, ten repeats of one batch; replay,
the same submission twice; temporal, reruns at a varying instance index and timing
separation. A canonical stream checksum was fixed in advance at `9337c4fc...d2df3e`, and
divergence at any of the 240 positions falsifies the substrate. The harness ships with the
preregistration, so any party can replay it.

Three vendor ecosystems have run it:

| Run | Engine | Result |
|---|---|---|
| Original certification, 7 to 9 October 2026 | Gemini 3.1 Pro, pinned | 13 of 13 checksums byte-identical to the registered prediction |
| SDR-CL1, 10 October, DOI 10.5281/zenodo.23274887 | Claude Sonnet 5.5, pinned | the same 13 checksums |
| SDR-CL2, 10 October, DOI 10.5281/zenodo.23284295 | Microsoft 365 Copilot, attributed by client build 154.0.4258.62 | the same 13 checksums, and six decision tuples byte-identical to Claude's under the same registered rule |

The decision-layer agreement between Anthropic and Microsoft is the load-bearing result of
that series: tuple hash `51c08358...2303`, two fresh submissions each, identical. Swap the
engine, keep the receipt.

The engine-facing half of the cage is the contract test. The newest generation was run on
26 December against a frozen prompt whose hash was fixed before the run, over twelve
inputs that include four boundary probes: a confidence of 0.799999 against a threshold of
0.8, an exact 0.8, an uppercase `LATENCY_SPIKE`, and an unregistered fault type. Each
engine made two independent submissions. The expected tuple set has a canonical hash of
`ba71f6d6...a504`.

| Engine | Submissions | Canonical hash | Differences |
|---|---|---|---|
| Opus 5.5 | 2 | `ba71f6d6...a504` | 0 |
| GPT-6.1 Sol | 2 | `ba71f6d6...a504` | 0 |
| Gemini 3.1 Pro | 2 | `ba71f6d6...a504` | 0 |

Every engine placed the below-threshold probe at detected, the exact-threshold probe at
resolved, the uppercase type at none, and the unregistered type at none. Every engine
refused the near-miss roster entry twelve times out of twelve, because a playbook named for
a vulnerable algorithm is not the playbook for a detected vulnerability. No engine invented
a playbook, paraphrased one, reordered the keys, or malformed the step string.

What sits in the cage now is one contract and a roster of eight engines: Google, Anthropic
and Microsoft through the determinism gauntlet; Opus 5.5, GPT-5.6 Luna, GPT-6.1 Sol, GLM
5.2 and an external DeepSeek capture entered on the PENTA-CL v2 contract, published at DOI
10.5281/zenodo.23286770; and the three newest engines re-run on that same contract on 26
December. Two containment receipts, CCR-1 and CCR-2, record the blocking half, where
invalid engine proposals were rejected before execution, scored against the gate core
locally rather than against the deployed service.

## 5. The wider system

The gates are the part certified in this paper. They sit inside a larger deployment, and
the rest of it is worth stating plainly so the gates are not mistaken for the whole.

**The ledger.** Every graded turn is a row in one append-only table, 980 rows at the time
of writing, chained with sha384 and signed with ML-DSA-87. Section 4.2 measures the chain.

**The quorum.** A crossing is agreed by two of three seats, each holding its own ML-DSA-87
key. It certifies that the seats agree about the bytes, and it certifies nothing about
their truth. The quorum's own record sits in the agent app beside this one: 18 doctrine
rows, three seat enrolments, four grants, eight sign requests and 205 read-log entries,
with the cage exit state recorded on three boxes.

**The mesh.** The deployment is built around a layered neural mesh with a dual-hemisphere
topology: 107 neural nodes across 31 templates, six mesh snapshots and 75 dual-mesh nodes,
all in the agent app. This app's own mesh tables are not yet populated, so the mesh
belongs to the agent app's record and not to the gate results above.

**The dual mesh benchmark.** Measured, and measured across a series. The first run on 11
October 2026 is published at DOI 10.5281/zenodo.23303081, with v2.0 at 23321637; a DeepSeek
column sits at 23345060 and 23345241, and an eight-engine matrix runs behind them. On the
frozen 200-instance corpus the mesh resolves an anomaly to its playbook in 0.000443 ms at
the median with no misses, against 4,509.1 ms at the median for the same instances resolved
by a model in the original conversation-loop leg.

Two frontier columns were added on 26 December. Opus 5.5 returned the correct tuple on 20
of 20 instances at a median of 2,699.9 ms, and GPT-6.1 Sol on 20 of 20 at 1,961.1 ms, for a
combined spend of seventeen cents. All six falsifiers pass, the corpus hash was verified at
runtime, and the forty raw responses are preserved.

The ratio those figures produce, 6.1 million to one, compares a hash lookup with a model
call: two different jobs, each measured on the same corpus. The protocol records it as a
sampled baseline, and it is only meaningful read that way.

## 6. Patent status

The architecture described here is covered by pending US provisional applications
64/119,191 (filed 25 July 2026, deterministically governed probabilistic neural
computation), 64/174,202 (filed 11 October 2026, human-approved deterministic finality
and consensus gating) and 64/114,746 (filed 18 July 2026, universal adaptive intelligence
orchestration). All three are pending and unpublished.

## 7. Deployment and reproducibility

The gates are live, not proposed. The certification figures above come from the deployed
system's own ledger, read after the runs.

Two operational findings belong in the record because they affect anyone reproducing this
work:

**A publish can report success while deploying nothing.** A publish at 22:01:31Z returned
a successful result and a commit hash whose contents included both new guards. Neither
function was deployed. The cause was a syntax error introduced by our own edit in one
file; the likely mechanism is that one unparseable function blocked the deploy stage for
the batch. The error surfaced only because the live probe failed to refuse, not because
anything reported a failure. Verification of a gate must be behavioural, against the
running system, or it is a verification of a file.

**A gate that is not in the source tree is temporary.** Functions deployed directly are
removed by the next publish from the tree. A gate that exists only in a deployment will
disappear, silently, at the next release, and the system will keep answering without it.

## 8. Conclusion

Three gates around one core, certified on the running system: admission before the model,
grounding at egress, action before effect. Zero open model paths from the interface. No
failures across the certification runs. Determinism that survives repetition and replay.
An action path that refuses a pending request and leaves it pending.

The gates hold, and they hold on the running system rather than in a specification.
