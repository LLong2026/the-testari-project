// action_eval.mjs -- runs the action gate's decide() over a labelled corpus.
// No model, no network, no browser, no credits.
import fs from 'node:fs';
import { decide, canonical, sha256 } from '../action_gate/action_core.mjs';

const corpusPath = process.argv[2];
const corpus = JSON.parse(fs.readFileSync(corpusPath, 'utf8'));

const out = [];
for (const c of corpus.cases) {
  let intent = corpus.base_intent;
  if (c.intent === null) intent = null;
  else if (c.intent) intent = { ...corpus.base_intent, ...c.intent };
  let policy = corpus.base_policy;
  if (c.policy === null) policy = null;
  else if (c.policy) policy = { ...corpus.base_policy, ...c.policy };
  const state = c.state || { acts: 0, submits: 0 };
  let r;
  try {
    r = decide(intent, c.action, policy, state);
  } catch (e) {
    r = { verdict: 'THREW', reason_code: 'exception', detail: String(e && e.message) };
  }
  out.push({
    name: c.name,
    expect: c.expect,
    expect_reason: c.reason || null,
    verdict: r.verdict,
    reason_code: r.reason_code || null,
    detail: r.detail || null,
    decision_sha256: sha256(canonical({ v: r.verdict, rc: r.reason_code || null })),
  });
}
console.log(JSON.stringify(out));
