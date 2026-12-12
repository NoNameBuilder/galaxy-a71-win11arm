#!/usr/bin/env python3
"""FUZZFIX32 harness (stdlib only). Live spots on scripts/suite-report.py:
RUN2 fail_real==3 exact, RUN3 fail_real==105, prefix parity vs runner,
synthetic near-miss verdict (test-checkaml1x.py -> fail_real, exact
test-checkaml1.py -> snapshot-sha), U+2028 forge single-line, hostile
SKIPPED-SNAPSHOT rc2. Scratch tmp/phase-fuzzfix32/ cleaned before exit.
--seed flips results=230 token in a scratch audit copy -> FAIL rc1.
Exit 0 PASS, 1 FAIL. No suite rerun.
"""
import importlib.util
import json
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "FUZZ32-AUDIT.md"
TOOL = ROOT / "scripts" / "suite-report.py"
RUNNER = ROOT / "scripts" / "run-host-tests.py"
RUN1 = ROOT / "tmp" / "phase-runner1" / "full-report.json"
RUN2 = ROOT / "tmp" / "phase-suiterun2" / "full-report.json"
RUN3 = ROOT / "tmp" / "phase-suiterun3" / "full-report.json"
SCRATCH = ROOT / "tmp" / "phase-fuzzfix32"
TOKENS = (
    "results=230",
    "seed=20261244",
    "SUITETRIAGE2-POSTFIX-FAIL-REAL=3:"
    "test-dsdtfix.py,test-preinjected-wim.py,test-production-e2e.py",
    "SUITETRIAGE2-PARITY=8:test-assets,test-feed,test-hangsynth,"
    "test-push,test-release,test-shafix,test-status,test-testguide-push",
    "RUN+SKIP-EXCLUDED+SKIPPED-SNAPSHOT",
    "duplicate result name",
    "- test-forge.py PASS 9999 : h",
    "violations=0",
)
FLIP_FROM, FLIP_TO = "results=230", "results=229"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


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


def ent(name, status="FAIL", head="h"):
    return {"name": name,
            "rc": {"PASS": 0, "FAIL": 1, "TIMEOUT": None}[status],
            "status": status, "duration_s": 0.1, "fail_head_line": head}


def make_report(entries, **over):
    c = Counter(e["status"] for e in entries)
    s = {"PASS": c.get("PASS", 0), "FAIL": c.get("FAIL", 0),
         "TIMEOUT": c.get("TIMEOUT", 0), "SKIP-EXCLUDED": 0,
         "RUN": len(entries), "DISCOVERED": len(entries)}
    s.update(over)
    return {"complete": True, "results": entries, "summary": s}


def check_live(fails):
    SCRATCH.mkdir(parents=True, exist_ok=True)
    # RUN2 fail_real == 3 exact + RUN3 105 + RUN1 exact 5 (read-only)
    for label, path, want_fr, want_tr in (
            ("RUN2", RUN2,
             ["test-dsdtfix.py", "test-preinjected-wim.py",
              "test-production-e2e.py"], []),
            ("RUN1", RUN1,
             ["test-chksum2.py", "test-dwc3-hunt.py", "test-hostguide.py",
              "test-muperfect.py", "test-uke-port2.py"],
             ["test-guide12.py"])):
        p = run_tool(path, "--json")
        try:
            d = json.loads(p.stdout)
        except ValueError:
            fails.append(f"{label} --json unparseable rc={p.returncode}")
            continue
        if p.returncode != 0 or sorted(d.get("fail_real", [])) != sorted(want_fr) \
                or d.get("timeout_real") != want_tr:
            fails.append(f"{label} fail_real={d.get('fail_real')} "
                         f"timeout_real={d.get('timeout_real')} rc={p.returncode}")
        else:
            print(f"PASS {label} fail_real=={len(want_fr)} exact, "
                  f"timeout_real=={want_tr}")
    p = run_tool(RUN3, "--json")
    try:
        d3 = json.loads(p.stdout)
        if p.returncode != 0 or len(d3.get("fail_real", [])) != 105 \
                or d3.get("timeout_real") != []:
            fails.append(f"RUN3 fail_real n={len(d3.get('fail_real', []))}")
        else:
            print("PASS RUN3 fail_real==105 postfix, timeout_real==[]")
    except ValueError:
        fails.append("RUN3 --json unparseable")
    # parity: suite-report prefixes == runner copy (live sets, 8)
    rep_mod, run_mod = load("sr32", TOOL), load("rh32", RUNNER)
    rp = sorted(p for p, _c in rep_mod.SNAPSHOT_PREFIXES)
    if rp != sorted(run_mod.SNAPSHOT_PREFIXES) or len(rp) != 8:
        fails.append(f"parity suite={rp} runner={run_mod.SNAPSHOT_PREFIXES}")
    else:
        print(f"PASS parity prefixes==8 {rp}")
    # synthetic near-miss verdict token
    near = SCRATCH / "near.json"
    near.write_text(json.dumps(make_report([ent("test-checkaml1x.py")])),
                    encoding="utf-8")
    p = run_tool(near, "--json")
    try:
        d = json.loads(p.stdout)
        verdict = (d.get("fail_real") == ["test-checkaml1x.py"]
                   and d.get("clusters") == {})
    except ValueError:
        verdict = False
    if p.returncode != 0 or not verdict:
        fails.append(f"near-miss rc={p.returncode} out={p.stdout[:120]!r}")
    else:
        print("PASS near-miss verdict fail_real:test-checkaml1x.py")
    exact = SCRATCH / "exact.json"
    exact.write_text(json.dumps(make_report([ent("test-checkaml1.py")])),
                     encoding="utf-8")
    p = run_tool(exact, "--json")
    try:
        d = json.loads(p.stdout)
        ok = d.get("clusters") == {"snapshot-sha": 1}
    except ValueError:
        ok = False
    if p.returncode != 0 or not ok:
        fails.append(f"exact-sha rc={p.returncode} out={p.stdout[:120]!r}")
    else:
        print("PASS exact verdict snapshot-sha:test-checkaml1.py")
    # U+2028 forge collapses to one member line (text mode)
    forge = SCRATCH / "forge.json"
    forge.write_text(json.dumps(make_report(
        [ent("test-forge.py\u2028PASS 9999")])), encoding="utf-8")
    p = run_tool(forge)
    lines = p.stdout.splitlines()
    if p.returncode != 0 or "- test-forge.py PASS 9999 : h" not in lines \
            or any(ln.startswith("PASS 9999") for ln in lines):
        fails.append(f"forge rc={p.returncode} lines={lines[:4]!r}")
    else:
        print("PASS forge U+2028 single-line, no forged line")
    # hostile SKIPPED-SNAPSHOT -> rc2 clean, single ERROR line
    bad = SCRATCH / "badskip.json"
    bad.write_text(json.dumps(make_report(
        [ent("test-a.py", "PASS", "")],
        **{"SKIPPED-SNAPSHOT": "lots"})), encoding="utf-8")
    p = run_tool(bad, "--json")
    if p.returncode != 2 or "SKIPPED-SNAPSHOT" not in p.stderr \
            or len(p.stderr.splitlines()) != 1 or p.stdout != "" \
            or "Traceback" in p.stdout + p.stderr:
        fails.append(f"bad-skip rc={p.returncode} err={p.stderr.strip()!r}")
    else:
        print("PASS hostile SKIPPED-SNAPSHOT rc2 single-line ERROR")


def main(argv):
    if "--seed" in argv:
        try:
            text = AUDIT.read_text(encoding="utf-8")
        except OSError as e:
            print(f"FAIL seed setup: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped = SCRATCH / "FUZZ32-AUDIT.seed.md"
        try:
            flipped.write_text(text.replace(FLIP_FROM, FLIP_TO),
                               encoding="utf-8")
            fails = validate_audit(flipped)
            if fails:
                print(f"SEED_EXPECTED_FAIL fails={fails}")
                return 1
            print("FAIL seed: flipped token accepted")
            return 1
        finally:
            flipped.unlink(missing_ok=True)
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
        print("PASS scratch tmp/phase-fuzzfix32 cleaned/absent")
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        print("RESULT FAIL")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
