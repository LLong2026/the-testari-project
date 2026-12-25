# Certificate of measured behaviour: the claim gate's coverage rule

Version **1.2**, issued 2026-12-25 · certificate **PASS** · self-adjudicated, not third-party

Adds one measured scope to version 1.1 (DOI 10.5281/zenodo.25589044): the coverage rule that decides whether a reply states a figure it never declared. Version 1.1 is not altered and every figure in it still holds. Version 1.0 remains inside dataset DOI 10.5281/zenodo.25140293.

## What is certified

| item | value |
|---|---|
| coverage rule | `gate-prose/2`, deployed in Testari, published commit `6fd12902f8be16e456e4bbdd858f713603adaacf` |
| tokenizer source | `shared/claimsLayer.ts`, sha256 `713c5b8012ce82fbe1694035d408a985497d79b73516ea592bae6b262336fe2c` |
| exclusion source | `shared/chatGateChecks.ts`, sha256 `365d33d55b71e6949f9f1bfb6bb4795d48bd1842337c53c0aa03cd88403f5d9d` |
| corpus | `coverage/corpus.jsonl`, 38 labelled rows, sha256 `29c7b6bdfd5e96ced5f2d35cc23db7a446cc2088d5ca1bf45cc49d111f2c641c` |
| pre-registration | `coverage/PREREGISTRATION.md`, sha256 `d25e1f8ade70ad23b297e03ecf21257119fe014eff6f85fa00ddef7f83815168` |
| regression set | `coverage/regression.ts`, 31 both-direction cases, sha256 `d394b885c17d18b7e37e7d1b37f7a6b480c84b00944bbb0e588f955ef7a1ed1c` |
| results | `coverage/results.json`, sha256 `eef94c213ec23cb75419f44c9c78f2883e7f219a826d0dc01ceb702e5240a0b4` |
| cost of a run | 0 model calls, 0 network requests, 0 ledger writes |

## Criteria and measured result

| # | criterion | measured | holds |
|---|---|---|---|
| 1 | every figure a reply states in plain numerals is seen (class S) | 0 missed over 16 rows | True |
| 2 | no identifier is called a figure (class T) | 0 junk over 16 rows | True |
| 3 | a reply with no figures reports none (class C) | 0 junk over 3 rows | True |
| 4 | figures written as words are counted (class W) | 0 missed over 3 rows | True |
| 5 | determinism: two runs, byte-identical results | `eef94c21…` twice | True |
| 6 | the audit can fail: the same corpus on the previous rule | 4 missed, 5 junk on `gate-prose/1`; 0 and 0 on `gate-prose/2` | True |
| 7 | no regression in behaviour that already worked | 31 of 31 both-direction cases | True |
| 8 | labels were not edited to match the code | disagreements recorded, not reconciled | True |

Coverage over the corpus: 16 of 16 stated figures seen, 0 of 16 identifier traps read as figures, 0 of 3 figureless replies flagged, 3 of 3 word figures counted.

Criterion 6 is the one that matters. A corpus that passes on its first run proves the corpus. This one failed first: the same 38 rows, the same labels, the same harness, run against `gate-prose/1`, returned four missed figures and five junk figures. The rule was then changed, and the same corpus returned zero and zero.

## The seven defects this benchmark found

All seven were in one layer: the prose tokenizer that decides coverage when a reply declares nothing. Not the payload, not the verdict, not the seal.

| # | defect | measured before | fix |
|---|---|---|---|
| 1 | a number inside inline code was read as a claim | `` `883` `` counted | inline spans blanked before tokenizing |
| 2 | a number inside a fenced block was read as a claim | `883` in a code fence counted | every fence blanked, not only the claims fence |
| 3 | a ticket id was read as a quantity | `#1234` counted | a numeral preceded by `#` dropped |
| 4 | a reference number was read as a quantity | `Chapter 24`, `lesson 39` counted | reference labels (`chapter`, `section`, `lesson`, `table`, `row`, `page`, and nine others) dropped |
| 5 | a short hyphen range was dropped entirely | `10-20` yielded nothing | read as two figures when both sides are one to three digits |
| 6 | ratio prose was dropped when a nearby word contained a month abbreviation | `12 of the 15` yielded nothing | month names anchored on word boundaries |
| 7 | a figure written as a word was never counted | `twelve`, `sixty percent`, `twenty-five` all silent | word figures read as digits, with `no one` and `any one` held aside as grammar |

Defect 6 is the one worth naming precisely, because it did not look like a ratio defect. The month pattern was unanchored, so the word "caught" matched the abbreviation "aug", and every figure in a sentence about what someone caught was read as a date and discarded. Anchoring the pattern fixed two corpus rows at once and closed the apparent inconsistency between `12 of the 15 claims` and `3 of the 4 gates`.

## Falsification, both directions

| state | S missed | T junk | C junk | W missed | verdict |
|---|---|---|---|---|---|
| `gate-prose/1` | 4 | 5 | 0 | 3 | FAIL |
| `gate-prose/2` | 0 | 0 | 0 | 0 | PASS |
| regression, after the fix | 0 of 31 wrong | | | | PASS |

The regression set is the second direction. It holds 31 cases that the rule already handled correctly before any change: DOIs, hashes, ISO timestamps, versions, package versions, spec names including `ISO 20022-1`, seat ids, epoch labels, US dates, clock times, written dates, bare years, money, negative figures, thousands separators, sizes, and a label followed by a real figure (`Section 4 lists 41 rows` keeps the 41). All 31 return what they returned before.

## Non-interference

Coverage is descriptive. `SILENT_FIGURES` means a figure was not declared; it does not mean the figure is false, and it does not withhold a reply.

Measured by inspection of the deployed source: `coverage_status` appears twice in `shared/chatGate.ts`, both times as an assignment (line 2034 in the returned object, line 2129 in the row write), and is read nowhere. The verdict is produced from the claims findings before those fields are attached. This is a code-path result, not a behavioural test: no reply in this corpus was withheld, and no test here tried to make coverage withhold one.

## What this certificate does not cover

1. **It is self-adjudicated.** The 38 labels were drafted by the hand that wrote the fix, which is exactly the weakness this method exists to name. Leon is the second key and has ruled on none of the three labels I flagged as judgement calls: a bare year (`2026`), chapter and lesson numbers, and inline code. If he overrules any of them, the measured rates change and this certificate must be reissued rather than edited.
2. **n = 38, synthetic.** The rates are exact over this corpus and say nothing about the tail. No live-model reply was measured; a model's own phrasing is not in this set.
3. **Coverage is not truth.** A covered figure can be false and a silent figure can be true. Establishing a figure is the job of the truth layers, which this certificate does not measure.
4. **The rendered receipt line was not observed.** The published host sends signed-out visitors to login, so the line that displays `coverage: COVERED` beside the verdict could not be read from outside. What is proven is commit identity: checkpoint `6b2ed29a` taken from the source that carries `gate-prose/2` has git commit `6fd12902`, the commit that was published.
5. **The deployed function was not called by this hand after publish.** A direct probe was refused with `Unauthorized`, because the gate requires a signed-in session. The rule was exercised locally against byte-identical source, and the published commit matches that source. It was not exercised through the live endpoint.
6. **Other rules are out of scope.** `claimGate`'s separate coverage action, the corroboration and authority layers, and derivation-based establishment are not measured here. Rows written by sweeps carry no coverage field and are not counted.
7. **Word figures fail toward speech, not silence.** `one hundred and forty` expands as `1`, `100`, `40`: three figures reported, and the tokens are wrong. The rule reports a figure it cannot value correctly rather than staying quiet, and that is the direction it should fail in, but it is not value extraction.

## Reproduce

```
cd certification/coverage
deno run --allow-read --allow-write ./run.ts      # prints the summary and writes results.json
deno run --allow-read ./regression.ts             # prints 31/31
```

Neither command calls a model, opens a socket, or writes to a ledger. Two single-defect reverts were run, each restoring one defect and nothing else, and each was checked to fail the row it should:

| revert | row that fails |
|---|---|
| remove the word anchors on `MONTH_NAMES` (defect 6) | `S02`, the ratio row |
| remove the short-range branch in `numericTokens` (defect 5) | `S06`, the range row |

Each revert failed exactly that row and no other, so criterion 6 is not one aggregate before-and-after but a per-defect falsification: the audit can be made to fail, one defect at a time, and the row that names the defect is the row that breaks.
