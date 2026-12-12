#!/usr/bin/env python3
"""SUITERUN2 meta-harness (stdlib only). Live mode parses the retained
report tmp/phase-suiterun2/full-report.json, reconciles totals, and
checks the fail_real token + per-named verdicts match SUITERUN2-AUDIT.md.
--seed flips the fail_real token in a tmp copy under
tmp/phase-suiterun2/ -> validation must FAIL rc1 (expected); the copy
is removed. Does NOT rerun the suite. Exit 0 PASS, 1 FAIL.
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "tmp" / "phase-suiterun2" / "full-report.json"
AUDIT = ROOT / "SUITERUN2-AUDIT.md"
REPORTER = ROOT / "scripts" / "suite-report.py"
SCRATCH = ROOT / "tmp" / "phase-suiterun2"
NAMED = ("test-muperfect.py", "test-chksum2.py", "test-dwc3-hunt.py",
         "test-hostguide.py", "test-uke-port2.py", "test-guide12.py")


def load_reporter():
    spec = importlib.util.spec_from_file_location("suite_report", REPORTER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def tokens_for(data):
    mod = load_reporter()
    counts, fail_real, timeout_real, clusters = mod.classify(data["results"])
    names = sorted(r["name"] for r in fail_real)
    token = ("SUITERUN2-FAIL-REAL=%d:%s"
             % (len(names), ",".join(names) if names else "NONE"))
    by_name = {r["name"]: r["status"] for r in data["results"]}
    named = ["SUITERUN2-NAMED %s=%s" % (n, by_name.get(n, "ABSENT"))
             for n in NAMED]
    ttoken = ("SUITERUN2-TIMEOUT-REAL=%d:%s"
              % (len(timeout_real),
                 ",".join(sorted(r["name"] for r in timeout_real))
                 if timeout_real else "NONE"))
    return token, named, ttoken, counts, clusters


def validate(data, audit_text):
    fails = []
    try:
        token, named, ttoken, counts, clusters = tokens_for(data)
    except Exception as e:  # malformed report / classifier refusal
        return [f"classify failed: {e}"]
    if token not in audit_text:
        fails.append(f"audit missing token {token}")
    if ttoken not in audit_text:
        fails.append(f"audit missing token {ttoken}")
    for line in named:
        if line not in audit_text:
            fails.append(f"audit missing {line}")
    # totals reconcile against report + suite-report classification
    results = data["results"]
    c = Counter(r["status"] for r in results)
    summary = data.get("summary") or {}
    if data.get("complete") is not True:
        fails.append("report complete != true")
    if c["PASS"] + c["FAIL"] + c["TIMEOUT"] != len(results):
        fails.append("PASS+FAIL+TIMEOUT != len(results)")
    for k in ("PASS", "FAIL", "TIMEOUT"):
        if summary.get(k) != c[k]:
            fails.append(f"summary {k}={summary.get(k)} != counted {c[k]}")
    if summary.get("RUN") != len(results):
        fails.append(f"summary RUN={summary.get('RUN')} != {len(results)}")
    if summary.get("DISCOVERED") != data.get("discovered"):
        fails.append("summary DISCOVERED != report discovered")
    if data.get("discovered") != len(results) + len(data.get("excluded_hardcoded") or []):
        # disclosed at discovery; skip-excluded present may differ if a
        # hardcoded name was absent at discovery time
        present = len(data.get("skip_excluded") or [])
        if data.get("discovered") != len(results) + present:
            fails.append("discovered != RUN + SKIP-EXCLUDED")
    return fails


def main(argv):
    if "--seed" in argv:
        try:
            data = json.loads(REPORT.read_text(encoding="utf-8"))
            audit = AUDIT.read_text(encoding="utf-8")
            token, _n, _t, _c, _cl = tokens_for(data)
        except Exception as e:
            print(f"FAIL seed setup: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped = SCRATCH / "audit-seed-flip.md"
        try:
            flipped.write_text(
                audit.replace(token, "SUITERUN2-FAIL-REAL=0:NONE"),
                encoding="utf-8")
            fails = validate(data, flipped.read_text(encoding="utf-8"))
            if fails:
                print(f"SEED_EXPECTED_FAIL fails={fails}")
                return 1
            print("FAIL seed: flipped token accepted")
            return 1
        finally:
            flipped.unlink(missing_ok=True)
    try:
        data = json.loads(REPORT.read_text(encoding="utf-8"))
    except Exception as e:
        print(f"FAIL report unparsable: {e}")
        return 1
    try:
        audit = AUDIT.read_text(encoding="utf-8")
    except OSError as e:
        print(f"FAIL audit unreadable: {e}")
        return 1
    fails = validate(data, audit)
    for f in fails:
        print(f"FAIL {f}")
    try:
        token, named, ttoken, counts, _cl = tokens_for(data)
        print(token)
        print(ttoken)
        for line in named:
            print(line)
        print(f"COUNTS PASS={counts['PASS']} FAIL={counts['FAIL']} "
              f"TIMEOUT={counts['TIMEOUT']}")
    except Exception:
        pass
    print(f"RESULT {'PASS' if not fails else 'FAIL'}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
