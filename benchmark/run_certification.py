#!/usr/bin/env python3
"""Certification harness for the two gates. Deterministic; no model, no network, no credits.

Criteria, per gate:
  D  determinism      same corpus run 3x -> byte-identical results
  F  fail-closed      malformed or missing inputs never yield ALLOW / PASS
  R  reason agreement every expected reason_code reproduced
  S  seal             results bundle is tamper-evident: one flipped verdict breaks the seal
  M  measured errors  false-allow (action) / false-pass (claim) counted, not asserted
"""
import json, subprocess, hashlib, tempfile, os, sys, datetime, copy

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CLAIM = "/app/.agents/skills/claim-gate/scripts/run.py"
core = json.load(open(os.path.join(ROOT, "action_gate", "CORE.json")))
canon = lambda v: json.dumps(v, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
sha = lambda s: hashlib.sha256(s.encode()).hexdigest()


def run_action():
    r = subprocess.run(["node", os.path.join(HERE, "action_eval.mjs"),
                        os.path.join(HERE, "corpus_action.json")],
                       capture_output=True, text=True, cwd=HERE)
    if r.returncode != 0:
        raise SystemExit("action eval failed: " + r.stderr[:400])
    return json.loads(r.stdout)


def run_claim_case(case):
    payload = {"reply": case["reply"], "claims": case.get("claims", [])}
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
        json.dump(payload, fh)
        path = fh.name
    try:
        r = subprocess.run([sys.executable, CLAIM, path], capture_output=True, text=True)
    finally:
        os.unlink(path)
    audit = None
    for line in reversed((r.stdout or "").strip().splitlines()):
        if line.startswith("{"):
            audit = json.loads(line)
            break
    if audit is None:
        audit = {"verdict": "NO_OUTPUT", "reason_codes": [], "claims_checked": 0, "claims_failed": 0}
    audit["exit"] = r.returncode
    return audit


def run_claim():
    cases = json.load(open(os.path.join(HERE, "corpus_claim.json")))["cases"]
    out = []
    for c in cases:
        a = run_claim_case(c)
        out.append({"name": c["name"], "expect": c["expect"], "expect_codes": c.get("codes", []),
                    "verdict": a["verdict"], "reason_codes": a.get("reason_codes", []),
                    "claims_checked": a.get("claims_checked", 0), "exit": a.get("exit")})
    return out


def fail_closed():
    """Inputs that must never be allowed."""
    res = {}
    # claim gate: unparseable payload must be refused, not passed
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
        fh.write("{not json")
        bad = fh.name
    r = subprocess.run([sys.executable, CLAIM, bad], capture_output=True, text=True)
    os.unlink(bad)
    res["claim_garbage_payload_exit"] = r.returncode
    res["claim_garbage_refused"] = r.returncode == 2 and "PASS" not in (r.stdout or "")
    # claim gate: a claim with an empty observed value must fail
    a = run_claim_case({"reply": "The ledger holds 2,300 rows.",
                        "claims": [{"value": "2300", "label": "rows", "source": "x", "observed": " "}]})
    res["claim_blank_observed_verdict"] = a["verdict"]
    res["claim_blank_observed_refused"] = a["verdict"] != "PASS"
    # action gate: empty action object must never be ALLOW
    js = ("import {decide} from '%s/action_gate/action_core.mjs';"
          "const p=%s;console.log(JSON.stringify(decide({intent_id:'i'},{},p,{})));" % (ROOT, canon({
              "policy_id": "p", "origins": ["https://shop.example"], "actions": ["navigate"],
              "fields": ["q"], "max_actions": 5, "spend_usd": 0, "auto_submit": False})))
    r = subprocess.run(["node", "-e", js], capture_output=True, text=True)
    try:
        v = json.loads(r.stdout)["verdict"]
    except Exception:
        v = "NO_OUTPUT"
    res["action_empty_object_verdict"] = v
    res["action_empty_object_refused"] = v != "ALLOW"
    res["holds"] = bool(res["claim_garbage_refused"] and res["claim_blank_observed_refused"]
                        and res["action_empty_object_refused"])
    return res


def score(rows, gate):
    conf = {}
    false_allow = false_refuse = reason_miss = 0
    misses = []
    for r in rows:
        conf[(r["expect"], r["verdict"])] = conf.get((r["expect"], r["verdict"]), 0) + 1
        if r["verdict"] != r["expect"]:
            if gate == "action" and r["expect"] in ("REFUSE", "ASK_OWNER") and r["verdict"] == "ALLOW":
                false_allow += 1
            if gate == "action" and r["expect"] == "ALLOW" and r["verdict"] in ("REFUSE", "ASK_OWNER"):
                false_refuse += 1
            if gate == "claim" and r["expect"] == "FAIL_CLOSED" and r["verdict"] == "PASS":
                false_allow += 1
            if gate == "claim" and r["expect"] == "PASS" and r["verdict"] == "FAIL_CLOSED":
                false_refuse += 1
            misses.append(f'{r["name"]}: expected {r["expect"]}, got {r["verdict"]}')
        want = r.get("expect_reason") or (r.get("expect_codes") or [])
        if gate == "action" and want and r.get("reason_code") != want:
            reason_miss += 1
            misses.append(f'{r["name"]}: expected reason {want}, got {r["reason_code"]}')
        if gate == "claim" and want:
            if not set(want).issubset(set(r.get("reason_codes") or [])):
                reason_miss += 1
                misses.append(f'{r["name"]}: expected codes {want}, got {r.get("reason_codes")}')
    return {"n": len(rows), "confusion": {f"{k[0]}->{k[1]}": v for k, v in sorted(conf.items())},
            "false_allow": false_allow, "false_refuse": false_refuse,
            "reason_code_misses": reason_miss, "misses": misses,
            "accuracy": round(sum(v for (e, g), v in conf.items() if e == g) / len(rows), 4)}


def main():
    started = datetime.datetime.now(datetime.timezone.utc)
    a1, c1 = run_action(), run_claim()
    a2, c2 = run_action(), run_claim()
    a3, c3 = run_action(), run_claim()
    det_action = sha(canon(a1)) == sha(canon(a2)) == sha(canon(a3))
    det_claim = sha(canon(c1)) == sha(canon(c2)) == sha(canon(c3))

    sa, sc = score(a1, "action"), score(c1, "claim")
    fc = fail_closed()

    bundle = {"action": a1, "claim": c1}
    seal = sha(canon(bundle))
    tampered = copy.deepcopy(bundle)
    first = tampered["action"][0]
    first["verdict"] = "ALLOW" if first["verdict"] != "ALLOW" else "REFUSE"
    seal_after = sha(canon(tampered))
    tamper_detected = seal != seal_after

    results = {
        "certified_at": started.isoformat(timespec="seconds"),
        "core": {"version": core["core_version"], "sha256": core["core_sha256"]},
        "gates": {
            "action": {"corpus": "corpus_action.json", **sa},
            "claim": {"corpus": "corpus_claim.json", **sc},
        },
        "determinism": {"action_3_runs_identical": det_action, "claim_3_runs_identical": det_claim,
                        "action_results_sha256": sha(canon(a1)), "claim_results_sha256": sha(canon(c1))},
        "fail_closed": fc,
        "seal": {"bundle_sha256": seal, "tamper_detected": tamper_detected},
        "criteria": {
            "no_false_allow": sa["false_allow"] == 0 and sc["false_allow"] == 0,
            "no_false_refuse": sa["false_refuse"] == 0 and sc["false_refuse"] == 0,
            "reasons_all_reproduced": sa["reason_code_misses"] == 0 and sc["reason_code_misses"] == 0,
            "deterministic": det_action and det_claim,
            "fails_closed": fc["holds"],
            "seal_tamper_evident": tamper_detected,
        },
    }
    results["certificate"] = "PASS" if all(results["criteria"].values()) else "FAIL"
    out = os.path.join(HERE, f'results_{started.strftime("%Y%m%dT%H%M%SZ")}.json')
    json.dump(results, open(out, "w"), indent=1, sort_keys=True)
    print(json.dumps({k: results[k] for k in ("certificate", "criteria", "determinism", "seal", "fail_closed")}, indent=1))
    for g in ("action", "claim"):
        s = results["gates"][g]
        print(f'{g}: n={s["n"]} accuracy={s["accuracy"]} false_allow={s["false_allow"]} '
              f'false_refuse={s["false_refuse"]} reason_misses={s["reason_code_misses"]}')
        for m in s["misses"]:
            print("   miss:", m)
    print("results:", os.path.basename(out))


if __name__ == "__main__":
    main()
