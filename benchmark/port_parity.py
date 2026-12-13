#!/usr/bin/env python3
"""Port parity: the deployed endpoint must decide exactly like the sandbox core."""
import json, urllib.request, sys

URL = "https://gabriel-603736bc.base44.app/functions/actionGate"
CORE = json.load(open("../action_gate/CORE.json"))
corpus = json.load(open("corpus_action.json"))
base_i, base_p = corpus["base_intent"], corpus["base_policy"]

def build(c):
    intent = None if c.get("intent") is None and "intent" in c else {**base_i, **(c.get("intent") or {})}
    policy = None if c.get("policy") is None and "policy" in c else {**base_p, **(c.get("policy") or {})}
    return intent, policy, c.get("state") or {"acts": 0, "submits": 0}

rows, bad = [], 0
for c in corpus["cases"]:
    intent, policy, state = build(c)
    body = json.dumps({"intent": intent, "action": c["action"], "policy": policy, "state": state}).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            d = json.loads(r.read().decode())
    except Exception as e:
        rows.append((c["name"], "ERROR", str(e)[:80])); bad += 1; continue
    ok = (d.get("verdict") == c["expect"]
          and (not c.get("reason") or d.get("reason_code") == c["reason"])
          and d.get("core_version") == CORE["core_version"]
          and d.get("core_sha256") == CORE["core_sha256"]
          and d.get("executed") is False)
    if not ok: bad += 1
    rows.append((c["name"], "ok" if ok else "MISMATCH",
                 f'{d.get("verdict")}/{d.get("reason_code")} {d.get("core_version")}'))

print(f'endpoint parity: {len(rows)-bad}/{len(rows)} cases match the sandbox core {CORE["core_version"]}')
for r in rows:
    if r[1] != "ok": print("  ", *r)
print("all returned executed:false and", CORE["core_sha256"][:12] + "…" if not bad else "PARITY FAILED")
sys.exit(0 if bad == 0 else 1)
