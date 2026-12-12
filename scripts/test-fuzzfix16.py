#!/usr/bin/env python3
"""FUZZFIX16 harness: validate FUZZFIX16-AUDIT.md and exercise
scripts/suite-report.py live spots (malformed rc2, duplicate-entry
verdict, real-report fail_real set, name-forge single-line,
whitespace-name rc2, DISCOVERED-lie rc2). Stdlib only, no suite rerun.
Default: live asserts -> PASS rc0 / FAIL rc1; scratch cleaned before exit.
--seed: flip taxonomy token in a scratch copy of the audit under
tmp/phase-fuzzfix16/ and validate the copy -> must FAIL rc1 (expected).
Exit: 0=PASS 1=FAIL.
"""
import json
import os
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FUZZFIX16-AUDIT.md"
TOOL = ROOT / "scripts" / "suite-report.py"
REPORT = ROOT / "tmp" / "phase-runner1" / "full-report.json"
SCRATCH = ROOT / "tmp" / "phase-fuzzfix16"

TAX_TOK = "973+31+5+6+8+5+35=1063"
TOKENS = (TAX_TOK, "results=257", "FAIL-REAL 5", "TIMEOUT-REAL 1",
          "duplicate result name", "- test-forge.py PASS 9999",
          "RUN+SKIP-EXCLUDED", "timeout-known-slow 11")
EXP_FAIL_REAL = {"test-chksum2.py", "test-dwc3-hunt.py",
                 "test-hostguide.py", "test-muperfect.py",
                 "test-uke-port2.py"}
EXP_CLUSTERS = {
    "snapshot-push": 325, "snapshot-assets": 316, "snapshot-release": 289,
    "snapshot-status": 14, "snapshot-shafix": 12,
    "snapshot-hangsynth": 11, "snapshot-feed": 6,
    "live-tmp-state": 31, "race-concurrent-edit": 5, "snapshot-sha": 6,
    "missing-artifact": 8, "other-singletons": 35,
    "timeout-known-slow": 11, "timeout-infra-git-stall": 5,
}


def validate_audit(path):
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as e:
        return [f"audit unreadable: {e}"]
    return [f"token missing: {t}" for t in TOKENS if t not in text]


def run_tool(*args, env_extra=None):
    env = dict(os.environ)
    if env_extra:
        env.update(env_extra)
    return subprocess.run(
        [sys.executable, str(TOOL), *[str(a) for a in args]],
        cwd=str(ROOT), capture_output=True, text=True, timeout=60, env=env)


def ent(name, rc, status, dur=0.1, head=""):
    return {"name": name, "rc": rc, "status": status,
            "duration_s": dur, "fail_head_line": head}


def make_report(entries, **summary_over):
    c = Counter(e["status"] for e in entries)
    summary = {"PASS": c.get("PASS", 0), "FAIL": c.get("FAIL", 0),
               "TIMEOUT": c.get("TIMEOUT", 0), "SKIP-EXCLUDED": 0,
               "RUN": len(entries), "DISCOVERED": len(entries)}
    summary.update(summary_over)
    return {"complete": True, "results": entries, "summary": summary}


def clean(p, fails, what):
    if p.returncode != 2 or "ERROR" not in p.stderr \
            or "Traceback" in p.stdout + p.stderr or p.stdout != "":
        fails.append(f"{what} rc={p.returncode} err={p.stderr.strip()!r} "
                     f"outlen={len(p.stdout)}")
    else:
        print(f"PASS {what} rc2 clean, no Traceback, empty stdout")


def check_live(fails):
    SCRATCH.mkdir(parents=True, exist_ok=True)
    # malformed JSON rc2
    bad = SCRATCH / "malformed.json"
    bad.write_text("{not json", encoding="utf-8")
    clean(run_tool(bad), fails, "malformed JSON")
    # duplicate-entry verdict token
    dup = SCRATCH / "dup.json"
    dup.write_text(json.dumps(make_report(
        [ent("test-alpha.py", 1, "FAIL", 0.1, "h"),
         ent("test-alpha.py", 0, "PASS")])), encoding="utf-8")
    p = run_tool(dup)
    if p.returncode != 2 or "duplicate result name" not in p.stderr \
            or "Traceback" in p.stdout + p.stderr:
        fails.append(f"duplicate-entry rc={p.returncode} "
                     f"err={p.stderr.strip()!r}")
    else:
        print("PASS duplicate-entry rc2 verdict 'duplicate result name'")
    # name-forge single line (text mode)
    forge = SCRATCH / "forge.json"
    forge.write_text(json.dumps(make_report(
        [ent("test-forge.py\nPASS 9999", 1, "FAIL", 0.1, "boom")])),
        encoding="utf-8")
    p = run_tool(forge)
    lines = p.stdout.splitlines()
    if p.returncode != 0 or "- test-forge.py PASS 9999 : boom" not in lines \
            or any(ln.startswith("PASS 9999") for ln in lines):
        fails.append(f"name-forge rc={p.returncode} lines={lines[:4]!r}")
    else:
        print("PASS name-forge collapsed to single line, no forged line")
    # whitespace-only name rc2
    ws = SCRATCH / "ws.json"
    ws.write_text(json.dumps(make_report(
        [ent(" ", 1, "FAIL", 0.1, "h")])), encoding="utf-8")
    clean(run_tool(ws), fails, "whitespace-only name")
    # DISCOVERED lying below RUN+SKIP-EXCLUDED rc2
    lie = SCRATCH / "lie.json"
    lie.write_text(json.dumps(make_report(
        [ent("test-a.py", 0, "PASS"), ent("test-b.py", 0, "PASS"),
         ent("test-c.py", 0, "PASS")], DISCOVERED=1)), encoding="utf-8")
    p = run_tool(lie)
    if p.returncode != 2 or "RUN+SKIP-EXCLUDED" not in p.stderr \
            or "Traceback" in p.stdout + p.stderr:
        fails.append(f"DISCOVERED-lie rc={p.returncode} "
                     f"err={p.stderr.strip()!r}")
    else:
        print("PASS DISCOVERED-lie rc2 (RUN+SKIP-EXCLUDED bound)")
    # ascii stdout: unicode text mode still rc0 complete
    uni = SCRATCH / "uni.json"
    uni.write_text(json.dumps(make_report(
        [ent("test-café.py", 1, "FAIL", 0.1, "héllo")]),
        ensure_ascii=False), encoding="utf-8")
    p = run_tool(uni, env_extra={"PYTHONIOENCODING": "ascii",
                                 "LC_ALL": "C"})
    if p.returncode != 0 or "RECONCILED" not in p.stdout \
            or "Traceback" in p.stdout + p.stderr:
        fails.append(f"ascii-stdout rc={p.returncode} "
                     f"err={p.stderr.strip()!r} out={p.stdout[:80]!r}")
    else:
        print("PASS ascii-stdout text mode rc0 complete (backslashreplace)")
    # real report: fail_real set + clusters exact
    if not REPORT.exists():
        fails.append("real report missing (read-only input gone)")
        return
    p = run_tool(REPORT, "--json")
    try:
        data = json.loads(p.stdout)
    except ValueError as e:
        fails.append(f"real --json unparseable rc={p.returncode}: {e}")
        return
    if p.returncode != 0 or set(data.get("fail_real", [])) != EXP_FAIL_REAL:
        fails.append(f"real fail_real={sorted(data.get('fail_real', []))} "
                     f"!= expected 5 (rc={p.returncode})")
    else:
        print(f"PASS real fail_real set == expected 5 {sorted(EXP_FAIL_REAL)}")
    if data.get("timeout_real") != ["test-guide12.py"] \
            or data.get("clusters") != EXP_CLUSTERS:
        fails.append("real timeout_real/clusters mismatch")
    else:
        print("PASS real timeout_real==[test-guide12.py], clusters exact")


def main(argv):
    if "--seed" in argv:
        try:
            text = AUDIT.read_text(encoding="utf-8")
        except OSError as e:
            print(f"FAIL seed setup: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped = SCRATCH / "FUZZFIX16-AUDIT.seed.md"
        flipped.write_text(text.replace(
            TAX_TOK, "973+31+5+6+8+4+35=1063"), encoding="utf-8")
        fails = validate_audit(flipped)
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("FAIL seed: flipped taxonomy token accepted")
        return 1
    fails = validate_audit(AUDIT)
    if fails:
        for f in fails:
            print(f"FAIL {f}")
    else:
        print("PASS audit tokens present")
    try:
        check_live(fails)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    if SCRATCH.exists():
        fails.append("scratch not cleaned")
    else:
        print("PASS scratch tmp/phase-fuzzfix16 cleaned/absent")
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        print("RESULT FAIL")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
