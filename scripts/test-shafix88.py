#!/usr/bin/env python3
"""test-shafix88.py — stdlib harness for SHAFIX88-AUDIT.md.

default   validate SHAFIX88-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH208 release193 rc1 FAIL verbatim, HEAD, sizes/mtimes) + run
          scripts/test-release193.py live asserts rc0 RESULT PASS.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE-STOP-no-edit",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-release193.py",
    "RELEASE193-AUDIT.md",
    "HEALTH208-AUDIT.md",
    "FAIL  token 'f84f38cf356fcb10d8dc0ec121b129b1e02f12b5' present",
    "FAIL  token 'f84f38c' present",
    "RESULT FAIL: 2 checks failed",
    "Traceback count: 0",
    "feb60d108e2e7c20cf703b6fd4b6ed97dd92158b",
    "8aa079a3f3e44afeeba4351f2322b1c39e68e6ea",
    "5f90a4accbfacb0f80ce26c36d89a0763f912228",
    "15746 B",
    "15829 B",
    "29914 B",
    "2026-12-12 09:11:15",
    "2026-12-12 09:11:08",
    "2026-12-12 09:10:32",
    "ok    token '9e99e450a89a692f4df4c74cdd0f9071b978b7bf' present",
    "ok    token '9e99e45' present",
    "RESULT PASS",
    "RESULT FAIL (seed expected): 2 checks failed",
    "PRESENT-L1-L5",
    "rc=0",
    "rc=1",
    "live release193 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "logs/phase-health208-test-release193.py.log",
    "logs/phase-shafix88-repro.log",
    "logs/phase-shafix88-stat.log",
    "logs/phase-shafix88-release193-seed.log",
    "logs/phase-shafix88-seed.log",
    "logs/phase-shafix88-test-shafix88.py.log",
    "logs/phase-shafix88-postcleanup.log",
    "logs/phase-shafix88-cleanup.log",
    "tmp/phase-shafix88/",
    "SHAFIX88-AUDIT.md",
    "scripts/test-shafix88.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX88-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    if validate(text.replace("TRANSIENT-RACE-STOP-no-edit", "TRANSIENT-RACE-STOP-no-ediX")):
        print("ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected")
    else:
        print("FAIL seed: flipped token accepted")
        fails.append("seed")
    try:
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "test-release193.py")],
                           capture_output=True, text=True, timeout=60, cwd=str(ROOT))
        live_ok = r.returncode == 0 and "RESULT PASS" in r.stdout
        print(f"{'ok  ' if live_ok else 'FAIL'}  live release193 PASS-live rc={r.returncode} PASS={'RESULT PASS' in r.stdout}")
        if not live_ok:
            fails.append("live-release193")
            print(r.stdout[-2000:])
            print(r.stderr[-2000:])
    except Exception as e:
        print(f"FAIL live release193 ({e})")
        fails.append("live-release193")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
