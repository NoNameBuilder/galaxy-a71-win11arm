#!/usr/bin/env python3
"""test-shafix86.py — stdlib harness for SHAFIX86-AUDIT.md.

default   validate SHAFIX86-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH201 status167 rc1 FAIL verbatim, HEAD move, sizes) + run
          scripts/test-status167.py live asserts rc0 RESULT PASS.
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
    "scripts/test-status167.py",
    "STATUS167-AUDIT.md",
    "HEALTH201-AUDIT.md",
    "RESULT FAIL (48 fails)",
    "FAIL audit token missing: '12 files changed, 2403 insertions(+)'",
    "FAIL audit token missing: 'brief-expected HEAD token `15b63f70`'",
    "Traceback count: 0",
    "Traceback 0",
    "45cb09838371c3630578f654411dc52fe5c5a62e",
    "fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466",
    "15299 B",
    "15500 B",
    "43436 B",
    "rc=1",
    "rc=0",
    "RESULT PASS",
    "live status167 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "logs/phase-health201-test-status167.py.log",
    "logs/phase-health201-endprobe.log",
    "logs/phase-health201-seed.log",
    "logs/phase-health201-cleanup.log",
    "logs/phase-shafix86-status167-rerun.log",
    "logs/phase-shafix86-seed.log",
    "logs/phase-shafix86-postcleanup.log",
    "logs/phase-shafix86-cleanup.log",
    "tmp/phase-shafix86/",
    "SHAFIX86-AUDIT.md",
    "scripts/test-shafix86.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX86-AUDIT.md"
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
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "test-status167.py")],
                           capture_output=True, text=True, timeout=60, cwd=str(ROOT))
        live_ok = r.returncode == 0 and "RESULT PASS" in r.stdout
        print(f"{'ok  ' if live_ok else 'FAIL'}  live status167 PASS-live rc={r.returncode} PASS={'RESULT PASS' in r.stdout}")
        if not live_ok:
            fails.append("live-status167")
            print(r.stdout[-2000:])
            print(r.stderr[-2000:])
    except Exception as e:
        print(f"FAIL live status167 ({e})")
        fails.append("live-status167")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
