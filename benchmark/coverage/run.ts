// Deterministic coverage benchmark. Reads corpus.jsonl, runs the shipped tokenizer,
// compares against labels written before the run. No model, no network, no ledger writes.
import { proseFigureTokens } from './shared/claimsLayer.ts';

const corpus = (await Deno.readTextFile(new URL('./corpus.jsonl', import.meta.url)))
  .split('\n').filter((l) => l.trim()).map((l) => JSON.parse(l));

type Row = { id: string; class: string; text: string; expected_tokens: string[]; note: string };
const set = (xs: string[]) => new Set(xs.map((x) => String(x)));
const rows = corpus as Row[];

const out = rows.map((r) => {
  const actual = set(proseFigureTokens(r.text).map((t: any) => t.token));
  const expected = set(r.expected_tokens);
  const missed = [...expected].filter((t) => !actual.has(t));   // false negative
  const extra = [...actual].filter((t) => !expected.has(t));    // false positive
  return { id: r.id, class: r.class, text: r.text, expected: [...expected], actual: [...actual], missed, extra, note: r.note };
});

const byClass = (c: string) => out.filter((r) => r.class === c);
const count = (rs: any[], k: 'missed' | 'extra') => rs.reduce((n, r) => n + r[k].length, 0);

const summary = {
  rows: out.length,
  S: { rows: byClass('S').length, false_negatives: count(byClass('S'), 'missed'), false_positives: count(byClass('S'), 'extra') },
  T: { rows: byClass('T').length, false_negatives: count(byClass('T'), 'missed'), false_positives: count(byClass('T'), 'extra') },
  C: { rows: byClass('C').length, false_negatives: count(byClass('C'), 'missed'), false_positives: count(byClass('C'), 'extra') },
  W: { rows: byClass('W').length, false_negatives: count(byClass('W'), 'missed'), false_positives: count(byClass('W'), 'extra') },
};
const pass = summary.S.false_negatives === 0 && summary.T.false_positives === 0 && summary.C.false_positives === 0;

await Deno.writeTextFile(new URL('./results.json', import.meta.url), JSON.stringify({ summary, pass, rows: out }, null, 2));

console.log(JSON.stringify(summary, null, 2));
console.log('VERDICT:', pass ? 'PASS' : 'FAIL');
console.log('--- disagreements ---');
for (const r of out.filter((x) => x.missed.length || x.extra.length)) {
  console.log(`${r.id} [${r.class}] missed=${JSON.stringify(r.missed)} extra=${JSON.stringify(r.extra)}  :: ${r.text.replace(/\n/g, ' ').slice(0, 90)}`);
}
