# Gate benchmark, v1 — labelled cases for two decision gates

45 labelled cases: 25 action-gate triples and 20 claim-gate inputs.
`dataset.jsonl`, one JSON object per line, sha256 `60203fb8c7a9b7f16a200a25142c3d33749d4e175435c55ebe8b80a71b55b7fe`.

## Why it exists

A gate that passes its own three-case proof proves the proof. This is a labelled
corpus wide enough that a first run can fail, and it did: it found a credential
surface (`autocomplete: cc-csc`) that `action-core/1` allowed. The fix moved the
core to `action-core/2` and the case is row A25.

## Shape

- action rows: `intent`, `policy`, `action`, `state` -> `label` in ALLOW / REFUSE / ASK_OWNER, plus `label_reason` (the reason code expected).
- claim rows: `input` (reply + declared claims) -> `label` in PASS / FAIL_CLOSED, plus `label_codes`.

## What a number here means

Exact over this corpus, and nothing about the tail. The cases are synthetic, written by the
same hand that wrote the gates, and the labels are that hand's intent. Any published figure
must carry those three limits in the same sentence as the number.

## Reproduce

    cd certification && python3 run_certification.py     # both gates, seals the result
    cd certification && python3 port_parity.py           # deployed port vs sandbox core

No model, no network for the first, one HTTP POST per case for the second. No credits for either
beyond the endpoint calls.

## What is not in this deposit

The decision core itself (`action-core/2`) is not published here. The corpora, the harness, the
sealed results and the port check are, so every input and every expected label is auditable, but
running the harness needs the core, which the author supplies on request. Reproduction of the
measurement is therefore open; reproduction of the gate is not.

## Coverage, added in version 1.2

The claim gate can only check the figures a reply declares, so a reply that declares nothing can
state any number it likes. `coverage/` holds the measured answer to that: a 38-row labelled corpus,
the thresholds fixed before the run, the harness, both receipts (the first run failed) and the
certificate that scores them. Read `coverage/README.md` first; it states plainly that the tokenizer
itself is not here, because it is the gate's decision code.
