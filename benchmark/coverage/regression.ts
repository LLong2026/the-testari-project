// Both directions: the seven faults must now fail, and everything the rule already did right must
// still be right. No model, no network, no ledger.
import { proseFigureTokens } from './shared/claimsLayer.ts';
const tok = (t: string) => proseFigureTokens(t).map((x) => x.token).sort();
const cases: [string, string, string[]][] = [
  // identifiers, dates, versions, specs: unchanged behaviour
  ['doi', 'Published at 10.5281/zenodo.25162258 under a licence.', []],
  ['hash', 'The digest is 6a2abbdd120eccb7f2a7a1b9c0d1e2f3a4b5c6d7.', []],
  ['iso-ts', 'Deployed at 2026-12-25T19:19:10Z with no change after.', []],
  ['version', 'She is on v2.1 of the receipt line.', []],
  ['pkg-version', 'The rule shipped as claim-grounding/0.9.0 this morning.', []],
  ['spec-hyphen', 'ISO 20022-1 is the standard in question.', []],
  ['sha', 'SHA-256 is the digest algorithm.', []],
  ['seat', 'C2 signed it and C3 did not.', []],
  ['epoch', 'E17 was the epoch label.', []],
  ['us-date', 'It was filed on 12/25/2026 without ceremony.', []],
  ['clock', 'She answered at 19:19 and left.', []],
  ['written-date', 'The work happened on December 25, 2026 and nothing else did.', []],
  ['bare-year', 'The corpus doubled in 2026, or so the story goes.', []],
  // the seven faults, now closed
  ['ticket', 'Ticket #1234 is still open.', []],
  ['chapter', 'Chapter 24 lesson 39 covers the theorem audit.', []],
  ['inline-code', 'The field reads `883` in the table.', []],
  ['fence', 'Run this:\n\n```\nconst rows = 883;\nconst caught = 41;\n```', []],
  ['range', 'Between 10-20 rows are still unmarked.', ['10', '20']],
  ['ratio', 'She caught 12 of the 15 claims in that reply.', ['12', '15']],
  ['word-figure', 'Twelve batteries ran green twice.', ['12']],
  ['word-percent', 'Sixty percent of the rows carry coverage.', ['60']],
  ['word-compound', 'Twenty-five checks passed.', ['25']],
  ['grammar-one', 'No one said 5 words about it.', ['5']],
  // figures that must still be caught
  ['money', 'It costs $0.65 per anchor.', ['0.65']],
  ['negative', 'The change moved the balance by -50 sats.', ['-50']],
  ['thousands', 'The table shows 1,247 records.', ['1,247']],
  ['ratio-simple', '3 of the 4 gates are live.', ['3', '4']],
  ['size', 'The file is 1,024 bytes.', ['1,024']],
  ['label-then-figure', 'Section 4 lists 41 rows.', ['41']],
  ['part-only', 'Part 3 of the report is missing.', []],
  ['plain', 'The ledger holds 883 rows and 41 were added today.', ['41', '883']],
];
let fail = 0;
for (const [name, text, expected] of cases) {
  const got = tok(text);
  const want = [...expected].sort();
  const ok = JSON.stringify(got) === JSON.stringify(want);
  if (!ok) { fail += 1; console.log(`FAIL ${name}: got ${JSON.stringify(got)} want ${JSON.stringify(want)}`); }
}
console.log(`${cases.length - fail}/${cases.length} passed`);
console.log('VERDICT:', fail === 0 ? 'PASS' : 'FAIL');
