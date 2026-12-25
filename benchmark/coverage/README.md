# Version 1.2: the coverage rule

This version adds one measured scope to the gate benchmark: the rule that decides whether a reply states a figure it never declared. It does not replace anything. Every file from version 1.1 is unchanged and still in the record, and version 1.0 remains inside DOI 10.5281/zenodo.25140293.

## What this version adds

| file | what it is | sha256 |
|---|---|---|
| `CERTIFICATE_v1.2.md` | the certificate for the coverage rule, PASS, self-adjudicated | `78957eb07d6de5d343927cad60b577883127f840e297f6e0173b6bbc0416207e` |
| `CERTIFICATE_v1.2_RECEIPT.json` | every hash the certificate rests on | see file |
| `coverage_corpus.jsonl` | 38 labelled replies, four classes | `29c7b6bdfd5e96ced5f2d35cc23db7a446cc2088d5ca1bf45cc49d111f2c641c` |
| `coverage_PREREGISTRATION.md` | thresholds fixed before the run | `d25e1f8ade70ad23b297e03ecf21257119fe014eff6f85fa00ddef7f83815168` |
| `coverage_run.ts` | the harness that scores the corpus | see receipt |
| `coverage_regression.ts` | 31 cases the rule already handled, checked for breakage | `d394b885c17d18b7e37e7d1b37f7a6b480c84b00944bbb0e588f955ef7a1ed1c` |
| `coverage_results.json` | the scored result, byte-identical across two runs | `eef94c213ec23cb75419f44c9c78f2883e7f219a826d0dc01ceb702e5240a0b4` |
| `coverage_RECEIPT_first_run_FAIL.json` | the same corpus failing on the previous rule | see file |
| `coverage_RECEIPT_final_PASS.json` | the sealed passing run | see file |

## The four classes

- **S, 16 rows:** a reply states a figure about the world and declares nothing. Every such figure must be seen.
- **T, 16 rows:** numbers that are identifiers, not quantities (DOIs, hashes, commit ids, record ids, ISO timestamps, versions, written dates, bare years, ticket ids, IP addresses, chapter and lesson numbers, and numbers inside code). None may be read as a claim.
- **C, 3 rows:** no figures at all. Nothing may be reported.
- **W, 3 rows:** figures written as words.

## What the corpus found

Seven defects, all in one layer, the prose tokenizer. Numbers inside inline code and fenced blocks were read as claims. Ticket ids and reference labels were read as quantities. A short hyphen range was dropped entirely. Ratio prose was dropped whenever a nearby word happened to contain a month abbreviation: the month pattern was unanchored, so "caught" matched "aug". Word figures were never counted. All seven are closed in the rule this certificate measures, and the regression set proves the closures did not break what already worked.

The labels were written before the rule was changed and were not edited afterwards. The failing run is in the record beside the passing one.

## Reproduce

The harness runs the real tokenizer, with no model call, no network request and no ledger write:

```
deno run --allow-read --allow-write ./coverage_run.ts
deno run --allow-read ./coverage_regression.ts
```

**The tokenizer itself is not in this deposit.** It is the gate's decision code and stays private, the same rule that keeps the action-gate core out of version 1.0. The harness ships so a reader can see exactly how the score is computed; running it requires the private core, and no claim in the certificate depends on a reader being able to run it unaided. What a reader can check without the core: the corpus, the labels, the preregistration, both receipts, and the arithmetic of the counts.

## Open, and stated as open

1. **Self-adjudicated.** The 38 labels were drafted by the same hand that wrote the rule. Leon is the second key and has ruled on none of the three labels flagged as judgement calls: a bare year, chapter and lesson numbers, and numbers inside inline code. If he overrules any of them, the measured rates change and the certificate is reissued rather than edited.
2. **n = 38, synthetic.** The rates are exact over this corpus and say nothing about the tail. No live-model reply was measured.
3. **Coverage is not truth.** A covered figure can be false and a silent figure can be true.
4. **Non-interference is a code-path result,** not a behavioural test.
5. **Word figures fail toward speech.** A compound such as "one hundred and forty" is reported as three figures with the wrong values rather than staying quiet, which is the direction it should fail in, but it is not value extraction.

## Licence and disclosure

CC BY-NC-ND 4.0. The corpora, certificates and harnesses are the author's own work. This is an AI-assisted research program with an audit-and-correction doctrine: findings are published with the run that produced them, including the runs that failed, and corrections are issued as new versions that leave the earlier bytes intact.
