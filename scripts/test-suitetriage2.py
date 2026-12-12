#!/usr/bin/env python3
"""SUITETRIAGE2 meta-harness (stdlib only). Live mode classifies the
retained SUITERUN2 report (read-only) with on-disk suite-report.py,
asserts post-fix fail_real == REAL-HARNESS-BUG set, runner/suite-report
SNAPSHOT_PREFIXES parity, and (report present) the same 17-subset on the
SUITERUN3 skip report. --seed flips the post-fix token in a tmp copy
under tmp/phase-suitetriage2/ -> validation must FAIL rc1 (expected);
copy removed. Does NOT rerun the suite. Exit 0 PASS, 1 FAIL.
"""
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT2 = ROOT / "tmp" / "phase-suiterun2" / "full-report.json"
REPORT3 = ROOT / "tmp" / "phase-suiterun3" / "full-report.json"
AUDIT = ROOT / "SUITETRIAGE2-AUDIT.md"
REPORTER = ROOT / "scripts" / "suite-report.py"
RUNNER = ROOT / "scripts" / "run-host-tests.py"
SCRATCH = ROOT / "tmp" / "phase-suitetriage2"
ORIG17 = ("test-bootmgr.py,test-checkaml1.py,test-checkreg1.py,"
          "test-dsdtfix.py,test-espdest.py,test-fuzz9.py,test-fuzzfix4.py,"
          "test-fuzzfix8.py,test-guide26.py,test-guide29.py,"
          "test-image-rehearsal.py,test-phoneready2.py,"
          "test-preinjected-wim.py,test-prodimg-payload.py,"
          "test-production-e2e.py,test-seamfix1.py,test-testguide-push.py")
POSTFIX3 = "test-dsdtfix.py,test-preinjected-wim.py,test-production-e2e.py"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def tokens_for(data, mod):
    _c, fail_real, timeout_real, _cl = mod.classify(data["results"])
    names = sorted(r["name"] for r in fail_real)
    return names, sorted(r["name"] for r in timeout_real)


def validate(data2, data3, audit_text, reporter, runner):
    fails = []
    try:
        names, timeouts = tokens_for(data2, reporter)
    except Exception as e:
        return [f"classify RUN2 failed: {e}"]
    token = f"SUITETRIAGE2-POSTFIX-FAIL-REAL={len(names)}:{','.join(names)}"
    if token not in audit_text:
        fails.append(f"audit missing token {token}")
    if f"SUITETRIAGE2-ORIG17=17:{ORIG17}" not in audit_text:
        fails.append("audit missing ORIG17 token")
    if names != sorted(POSTFIX3.split(",")):
        fails.append(f"RUN2 post-fix fail_real={names} != expected 3")
    if timeouts:
        fails.append(f"RUN2 timeout_real={timeouts} != []")
    # runner/suite-report SNAPSHOT_PREFIXES parity (live sets equal)
    rp = sorted(p for p, _c in reporter.SNAPSHOT_PREFIXES)
    runp = sorted(runner.SNAPSHOT_PREFIXES)
    ptok = f"SUITETRIAGE2-PARITY={len(rp)}:{','.join(rp)}"
    if ptok not in audit_text:
        fails.append(f"audit missing token {ptok}")
    if rp != runp:
        fails.append(f"prefix parity suite-report={rp} runner={runp}")
    # snapshot cluster dedup: no cluster counted twice in totals
    if len(reporter.SNAPSHOT_CLUSTERS) != len(set(reporter.SNAPSHOT_CLUSTERS)):
        fails.append("SNAPSHOT_CLUSTERS has duplicate cluster names")
    # RUN2 totals reconcile
    results = data2["results"]
    c = Counter(r["status"] for r in results)
    s = data2.get("summary") or {}
    for k in ("PASS", "FAIL", "TIMEOUT"):
        if s.get(k) != c[k]:
            fails.append(f"RUN2 summary {k}={s.get(k)} != counted {c[k]}")
    if s.get("RUN") != len(results):
        fails.append("RUN2 summary RUN != len(results)")
    # RUN3 skip report 17-subset (only when report present)
    if data3 is not None:
        try:
            n3, _t3 = tokens_for(data3, reporter)
        except Exception as e:
            fails.append(f"classify RUN3 failed: {e}")
            n3 = []
        sub = sorted(set(n3) & set(ORIG17.split(",")))
        if sub != sorted(POSTFIX3.split(",")):
            fails.append(f"RUN3 fail_real-intersect-17={sub} != expected 3")
        if f"SUITETRIAGE2-RUN3-17=3:{POSTFIX3}" not in audit_text:
            fails.append("audit missing RUN3-17 token")
    return fails


def main(argv):
    reporter = load("suite_report", REPORTER)
    runner = load("run_host_tests", RUNNER)
    try:
        data2 = json.loads(REPORT2.read_text(encoding="utf-8"))
        audit = AUDIT.read_text(encoding="utf-8")
        data3 = (json.loads(REPORT3.read_text(encoding="utf-8"))
                 if REPORT3.is_file() else None)
    except Exception as e:
        print(f"FAIL setup: {e}")
        return 1
    if "--seed" in argv:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped = SCRATCH / "audit-seed-flip.md"
        try:
            flipped.write_text(
                audit.replace("SUITETRIAGE2-POSTFIX-FAIL-REAL=3:" + POSTFIX3,
                              "SUITETRIAGE2-POSTFIX-FAIL-REAL=0:NONE"),
                encoding="utf-8")
            fails = validate(data2, data3, flipped.read_text(encoding="utf-8"),
                             reporter, runner)
            if fails:
                print(f"SEED_EXPECTED_FAIL fails={fails}")
                return 1
            print("FAIL seed: flipped token accepted")
            return 1
        finally:
            flipped.unlink(missing_ok=True)
    fails = validate(data2, data3, audit, reporter, runner)
    for f in fails:
        print(f"FAIL {f}")
    try:
        names, timeouts = tokens_for(data2, reporter)
        print(f"SUITETRIAGE2-POSTFIX-FAIL-REAL={len(names)}:{','.join(names)}")
        rp = sorted(p for p, _c in reporter.SNAPSHOT_PREFIXES)
        print(f"SUITETRIAGE2-PARITY={len(rp)}:{','.join(rp)}")
        print(f"RUN3={'classified-17-subset' if data3 is not None else 'ABSENT-SKIP'}")
    except Exception:
        pass
    print(f"RESULT {'PASS' if not fails else 'FAIL'}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
