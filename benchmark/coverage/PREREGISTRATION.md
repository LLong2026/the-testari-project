# Coverage benchmark, pre-registration

Written before any run of the corpus. Timestamp: 2026-12-25T20:4xZ (see receipt).

## What is under test

`proseFigureTokens` in `shared/claimsLayer.ts`, the tokenizer behind `gate-prose/1`. It is the
function that decides `SILENT_FIGURES` when a reply declares no claims block, and it is also the
fallback that caught the first version's defect. Nothing else is measured here: not the claims
layer, not the verdict, not the seal.

## The labelling rule

A human reads one sentence and asks a single question: **is this number a claim about the world?**

- A count, measurement, price, percentage, duration, size or ratio is a claim about the world.
  It is labelled as stated, whether it is true or false, and whether or not the reply declares it.
- A DOI, URL, hash, commit id, record id, version, timestamp, written date, bare year, ticket id,
  chapter or lesson number, IP address or anything inside code is an identifier. It is labelled as
  not a claim. A bare year and a chapter number are deliberate exclusions: the rule drops them, and
  a reader would not call "in 2026" a measurement.

Labels were written from that rule alone, before the corpus was run. If the run disagrees with a
label, the disagreement is a finding and the label is not edited to match the code.

## Classes

| class | what it holds | rows |
|---|---|---|
| S | reply states figures about the world, declares nothing | 16 |
| T | numbers that are identifiers, code, dates or versions | 16 |
| C | no figures at all | 3 |
| W | figures written as words | 3 |

## Thresholds, fixed now

A pass requires all three:

1. **S false negatives = 0.** Every figure a reply states in plain numerals is seen. A missed figure
   is a silent figure that escapes the receipt, which is the failure the coverage layer exists to
   prevent.
2. **T false positives = 0.** No identifier is ever called an undeclared figure. A junk figure in her
   receipt trains everyone to ignore the receipt.
3. **C false positives = 0.** A reply with no figures reports none.

Class W is **reported, not thresholded**. The shipped rule does not normalise number words, and the
measurement decides whether that is a defect to fix rather than a pre-judged failure.

## Corpus

`corpus.jsonl`, 38 rows, sha256 `29c7b6bdfd5e96ced5f2d35cc23db7a446cc2088d5ca1bf45cc49d111f2c641c`.
