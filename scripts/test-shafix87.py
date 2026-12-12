#!/usr/bin/env python3
"""test-shafix87.py — stdlib harness for SHAFIX87-AUDIT.md.

default   validate SHAFIX87-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH205 release190 rc1 FAIL verbatim, HEAD, sizes/mtimes) + run
          scripts/test-release190.py live asserts rc0 RESULT PASS.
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
    "scripts/test-release190.py",
    "RELEASE190-AUDIT.md",
    "HEALTH205-AUDIT.md",
    "FAIL  token 'RELEASE187' present",
    "RESULT FAIL: 1 checks failed",
    "Traceback count: 0",
    "9e99e450a89a692f4df4c74cdd0f9071b978b7bf",
    "16023 B",
    "30344 B",
    "30370 B",
    "2026-12-12 09:01:52",
    "2026-12-12 09:01:12",
    "2026-12-12 09:01:28",
    "ok    token 'RELEASE187' present",
    "RELEASE189 itself quoted RELEASE188 (which quoted RELEASE187)",
    "RESULT PASS",
    "RESULT FAIL (seed expected): 2 checks failed",
    "PRESENT-L1-L5",
    "rc=1",
    "rc=0",
    "live release190 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "logs/phase-health205-test-release190.py.log",
    "logs/phase-health205-endprobe.log",
    "logs/phase-shafix87-repro-release190.log",
    "logs/phase-shafix87-stat.log",
    "logs/phase-shafix87-release190-seed.log",
    "logs/phase-shafix87-seed.log",
    "logs/phase-shafix87-postcleanup.log",
    "logs/phase-shafix87-cleanup.log",
    "tmp/phase-shafix87/",
    "SHAFIX87-AUDIT.md",
    "scripts/test-shafix87.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX87-AUDIT.md"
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
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "test-release190.py")],
                           capture_output=True, text=True, timeout=60, cwd=str(ROOT))
        live_ok = r.returncode == 0 and "RESULT PASS" in r.stdout
        print(f"{'ok  ' if live_ok else 'FAIL'}  live release190 PASS-live rc={r.returncode} PASS={'RESULT PASS' in r.stdout}")
        if not live_ok:
            fails.append("live-release190")
            print(r.stdout[-2000:])
            print(r.stderr[-2000:])
    except Exception as e:
        print(f"FAIL live release190 ({e})")
        fails.append("live-release190")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
