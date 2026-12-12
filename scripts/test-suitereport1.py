#!/usr/bin/env python3
"""SUITEREPORT1 harness: validate SUITEREPORT1-AUDIT.md and exercise
scripts/suite-report.py on the retained RUNNER1 report (read-only) plus
synthetic scratch reports. Stdlib only, no suite rerun.
Default: live asserts -> PASS rc0 / FAIL rc1; scratch cleaned before exit.
--seed: flip the taxonomy token in a scratch copy of the audit under
tmp/phase-suitereport1/ and validate the copy -> must FAIL rc1 (expected).
Exit: 0=PASS 1=FAIL.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "SUITEREPORT1-AUDIT.md"
TOOL = ROOT / "scripts" / "suite-report.py"
REPORT = ROOT / "tmp" / "phase-runner1" / "full-report.json"
SCRATCH = ROOT / "tmp" / "phase-suitereport1"

TAX_TOK = "973+31+5+6+8+5+35=1063"
SUM_TOK = "1713+1063+17=2793"
TOKENS = (TAX_TOK, SUM_TOK, "FAIL-REAL 5", "TIMEOUT-REAL 1",
          "EXCLUDED snapshot-scoped-by-design 973",
          "timeout-known-slow 11", "timeout-infra-git-stall 5")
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


def run_tool(*args):
    return subprocess.run(
        [sys.executable, str(TOOL), *[str(a) for a in args]],
        cwd=str(ROOT), capture_output=True, text=True, timeout=60)


def check_real(fails):
    if not REPORT.exists():
        fails.append("real report missing (read-only input gone)")
        return
    p = run_tool(REPORT, "--json")
    if p.returncode != 0:
        fails.append(f"real --json rc={p.returncode} err={p.stderr.strip()}")
        return
    print("PASS real --json rc=0")
    try:
        data = json.loads(p.stdout)
    except ValueError as e:
        fails.append(f"real --json unparseable: {e}")
        return
    if data.get("pass") != 1713:
        fails.append(f"real pass={data.get('pass')!r} != 1713")
    if set(data.get("fail_real", [])) != EXP_FAIL_REAL:
        fails.append(f"real fail_real={sorted(data.get('fail_real', []))} "
                     f"!= expected 5 {sorted(EXP_FAIL_REAL)}")
    else:
        print(f"PASS real fail_real set == expected 5 {sorted(EXP_FAIL_REAL)}")
    if data.get("timeout_real") != ["test-guide12.py"]:
        fails.append(f"real timeout_real={data.get('timeout_real')!r} "
                     "!= ['test-guide12.py']")
    else:
        print("PASS real timeout_real == ['test-guide12.py']")
    if data.get("clusters") != EXP_CLUSTERS:
        fails.append(f"real clusters={data.get('clusters')} "
                     f"!= expected {EXP_CLUSTERS}")
    else:
        print("PASS real clusters exact (snapshot 973 = 325+316+289+14+12+11+6)")
    t = data.get("totals", {})
    if (t.get("PASS"), t.get("FAIL"), t.get("TIMEOUT"), t.get("RUN")) \
            != (1713, 1063, 17, 2793):
        fails.append(f"real totals {t} != 1713/1063/17/2793")
    if t.get("PASS", 0) + t.get("FAIL", 0) + t.get("TIMEOUT", 0) != 2793:
        fails.append("real PASS+FAIL+TIMEOUT != 2793")
    if t.get("snapshot_scoped_by_design") != 973:
        fails.append(f"snapshot total {t.get('snapshot_scoped_by_design')} != 973")
    p = run_tool(REPORT, "--include-snapshot")
    if p.returncode != 0 or "snapshot-push 325" not in p.stdout \
            or "test-push100.py" in p.stdout \
            or len(p.stdout.splitlines()) > 40:
        fails.append("real --include-snapshot: grouped counts only, "
                     f"rc={p.returncode} lines={len(p.stdout.splitlines())}")
    else:
        print("PASS real --include-snapshot grouped-only, no member lines")
    # excluded-4 absent from run set (report property, read-only)
    rep = json.loads(REPORT.read_text(encoding="utf-8"))
    names = {r["name"] for r in rep["results"]}
    if set(rep.get("excluded_hardcoded", [])) & names:
        fails.append("excluded-4 present in run set")
    else:
        print("PASS excluded-4 absent from real run set")


def check_synthetic(fails):
    SCRATCH.mkdir(parents=True, exist_ok=True)
    tiny = {
        "complete": True, "timeout_s": 30, "only": [], "wall_s": 1.0,
        "discovered": 5, "excluded_hardcoded": [], "skip_excluded": [],
        "results": [
            {"name": "test-alpha.py", "rc": 0, "status": "PASS",
             "duration_s": 0.1, "fail_head_line": ""},
            {"name": "test-beta.py", "rc": 0, "status": "PASS",
             "duration_s": 0.1, "fail_head_line": ""},
            {"name": "test-chksum2.py", "rc": 1, "status": "FAIL",
             "duration_s": 0.1, "fail_head_line": "FAIL real-synthetic"},
            {"name": "test-push999.py", "rc": 1, "status": "FAIL",
             "duration_s": 0.1,
             "fail_head_line": "PASS commit-exists abc"},
            {"name": "test-mystery-timeout.py", "rc": None,
             "status": "TIMEOUT", "duration_s": 30.0,
             "fail_head_line": "timeout>30s"},
        ],
        "summary": {"PASS": 2, "FAIL": 2, "TIMEOUT": 1,
                    "SKIP-EXCLUDED": 0, "RUN": 5, "DISCOVERED": 5},
    }
    tiny_path = SCRATCH / "tiny.json"
    tiny_path.write_text(json.dumps(tiny), encoding="utf-8")
    p = run_tool(tiny_path)
    for tok in ("PASS 2", "FAIL-REAL 1",
                "- test-chksum2.py : FAIL real-synthetic",
                "TIMEOUT-REAL 1", "- test-mystery-timeout.py : timeout>30s",
                "EXCLUDED snapshot-scoped-by-design 1",
                "TOTALS PASS=2 FAIL=2 TIMEOUT=1 RUN=5 RECONCILED"):
        if tok not in p.stdout:
            fails.append(f"tiny text missing token {tok!r} (rc={p.returncode})")
    if "test-push999.py" in p.stdout:
        fails.append("tiny text lists excluded snapshot member name")
    if p.returncode == 0:
        print("PASS tiny text tokens (2 pass, 1 fail-real, 1 snapshot, "
              "1 timeout-unknown)")
    p = run_tool(tiny_path, "--json")
    try:
        data = json.loads(p.stdout)
        ok = (data["pass"] == 2
              and data["fail_real"] == ["test-chksum2.py"]
              and data["timeout_real"] == ["test-mystery-timeout.py"]
              and data["clusters"] == {"snapshot-push": 1}
              and data["totals"]["RUN"] == 5)
    except (ValueError, KeyError, TypeError):
        ok = False
    if not ok or p.returncode != 0:
        fails.append(f"tiny --json wrong rc={p.returncode} out={p.stdout!r}")
    else:
        print("PASS tiny --json exact")
    p = run_tool(tiny_path, "--include-snapshot")
    if "snapshot-push 1" not in p.stdout or "test-push999.py" in p.stdout:
        fails.append("tiny --include-snapshot grouped-only violated")
    else:
        print("PASS tiny --include-snapshot grouped-only")
    bad = SCRATCH / "malformed.json"
    bad.write_text("{not json", encoding="utf-8")
    p = run_tool(bad)
    if p.returncode != 2 or "ERROR" not in p.stderr \
            or "Traceback" in p.stdout + p.stderr:
        fails.append(f"malformed rc={p.returncode} err={p.stderr.strip()!r}")
    else:
        print("PASS malformed JSON rc2 clean, no Traceback")
    p = run_tool(SCRATCH / "does-not-exist.json")
    if p.returncode != 2 or "ERROR" not in p.stderr \
            or "Traceback" in p.stdout + p.stderr:
        fails.append(f"missing rc={p.returncode} err={p.stderr.strip()!r}")
    else:
        print("PASS missing file rc2 clean, no Traceback")
    mism = json.loads(json.dumps(tiny))
    mism["summary"]["PASS"] = 99
    mism_path = SCRATCH / "mismatch.json"
    mism_path.write_text(json.dumps(mism), encoding="utf-8")
    p = run_tool(mism_path)
    if p.returncode != 2 or "mismatch" not in p.stderr \
            or "Traceback" in p.stdout + p.stderr:
        fails.append(f"summary-mismatch rc={p.returncode} "
                     f"err={p.stderr.strip()!r}")
    else:
        print("PASS summary mismatch rc2 clean, no Traceback")


def main(argv):
    if "--seed" in argv:
        try:
            text = AUDIT.read_text(encoding="utf-8")
        except OSError as e:
            print(f"FAIL seed setup: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped = SCRATCH / "SUITEREPORT1-AUDIT.seed.md"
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
        check_real(fails)
        check_synthetic(fails)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    if SCRATCH.exists():
        fails.append("scratch not cleaned")
    else:
        print("PASS scratch tmp/phase-suitereport1 cleaned/absent")
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        print("RESULT FAIL")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
