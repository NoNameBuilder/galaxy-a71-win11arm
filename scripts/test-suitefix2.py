#!/usr/bin/env python3
"""SUITEFIX2 meta-harness (stdlib only). Live mode reruns the 3 fixed
harnesses (test-dsdtfix.py, test-preinjected-wim.py,
test-production-e2e.py) as subprocesses (per-test timeout 120s, nice 10),
asserts rc0 + "ALL PASS" for each, and asserts the per-case tokens in
SUITEFIX2-AUDIT.md. --seed flips one case token in a tmp copy of the audit
under tmp/phase-suitefix2/ -> validation must FAIL rc1 (expected); copy
removed. Post-cleanup live rerun PASS. Exit 0 PASS, 1 FAIL.
"""
import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "SUITEFIX2-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-suitefix2"
FIXED = ("test-dsdtfix.py", "test-preinjected-wim.py", "test-production-e2e.py")
TIMEOUT_S = 120


def nice10():
    os.nice(10)


def run_one(name):
    cmd = [sys.executable, str(ROOT / "scripts" / name)]
    print(f"+ {' '.join(cmd)} timeout={TIMEOUT_S}s", flush=True)
    t0 = time.monotonic()
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=str(ROOT),
                           timeout=TIMEOUT_S, preexec_fn=nice10)
        rc, out = r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired as e:
        rc, out = -1, "TIMEOUT suitefix2"
        if isinstance(e.stdout, bytes):
            out += e.stdout.decode(errors="replace")
        elif e.stdout:
            out += e.stdout
    dur = time.monotonic() - t0
    for ln in out.splitlines():
        if ln.startswith("FAIL") or "ALL PASS" in ln or "FAILURES" in ln:
            print(f"  | {ln}", flush=True)
    ok = rc == 0 and "ALL PASS" in out and "FAILURES:" not in out.split("ALL PASS")[-1]
    print(f"RESULT {name} rc={rc} dur={dur:.1f}s {'PASS' if ok else 'FAIL'}", flush=True)
    return {"name": name, "rc": rc, "ok": ok, "dur": dur}


def validate(audit_text, results):
    fails = []
    by_name = {r["name"]: r for r in results}
    for name in FIXED:
        r = by_name.get(name)
        if r is None or not r["ok"]:
            fails.append(f"{name} live rerun not PASS: {r}")
        token = f"SUITEFIX2-CASE {name}=PASS"
        if token not in audit_text:
            fails.append(f"audit missing token {token}")
    fixed_token = f"SUITEFIX2-FIXED=3:{','.join(FIXED)}"
    if fixed_token not in audit_text:
        fails.append(f"audit missing token {fixed_token}")
    return fails


def main(argv):
    try:
        audit = AUDIT.read_text(encoding="utf-8")
    except Exception as e:
        print(f"FAIL setup: cannot read audit {AUDIT}: {e}")
        return 1
    if "--seed" in argv:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        flipped_path = SCRATCH / "audit-seed-flip.md"
        try:
            flipped_path.write_text(
                audit.replace("SUITEFIX2-CASE test-production-e2e.py=PASS",
                              "SUITEFIX2-CASE test-production-e2e.py=FAIL"),
                encoding="utf-8")
            fake = [{"name": n, "rc": 0, "ok": True, "dur": 0.0} for n in FIXED]
            fails = validate(flipped_path.read_text(encoding="utf-8"), fake)
            if fails:
                print(f"SEED_EXPECTED_FAIL fails={fails}")
                return 1
            print("FAIL seed: flipped token accepted")
            return 1
        finally:
            flipped_path.unlink(missing_ok=True)
    results = [run_one(n) for n in FIXED]
    fails = validate(audit, results)
    for f in fails:
        print(f"FAIL {f}")
    for name in FIXED:
        print(f"SUITEFIX2-CASE {name}={'PASS' if by_ok(results, name) else 'FAIL'}")
    print(f"SUITEFIX2-FIXED=3:{','.join(FIXED)}")
    print(f"RESULT {'PASS' if not fails else 'FAIL'}")
    return 0 if not fails else 1


def by_ok(results, name):
    return any(r["name"] == name and r["ok"] for r in results)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
