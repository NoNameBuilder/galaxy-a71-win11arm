#!/usr/bin/env python3
"""test-shafix96.py — stdlib harness for SHAFIX96-AUDIT.md.
default validate SHAFIX96-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH243 status194 rc1 FAIL lines verbatim, HEAD, sizes)
+ run scripts/test-status194.py live expecting rc0 PASS.
<path> validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "TRANSIENT-RACE-STOP-no-edit",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "`scripts/test-status194.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-status194.py",
    "HEALTH243-AUDIT.md",
    "STATUS194-AUDIT.md",
    "FAIL audit token missing: 'RUNBOOK-CURRENT'",
    "FAIL audit token missing: '64a3f6bb3488aabe17a65ede97dee20dfbb6fc82'",
    "FAIL audit token missing: 'tmp/phase-push290'",
    "RESULT FAIL (3 fails)",
    "1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5",
    "2651c077c5e64a976ab8f81b47167e13b2d0c94b",
    "17858 B",
    "61502 B",
    "60934 B",
    "15837 B",
    "logs/phase-health243-test-test-status194.py.log",
    "logs/phase-shafix96-repro-status194.log",
    "logs/phase-shafix96-stat.log",
    "logs/phase-shafix96-seed.log",
    "logs/phase-shafix96-test-shafix96.py.log",
    "logs/phase-shafix96-postcleanup.log",
    "logs/phase-shafix96-cleanup.log",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live status194 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "tmp/phase-shafix96/",
    "SHAFIX96-AUDIT.md",
    "scripts/test-shafix96.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def live(script, label, fails):
    try:
        r = subprocess.run(["nice", "-n", "10", sys.executable, str(ROOT / script)],
                           capture_output=True, text=True, timeout=60, cwd=str(ROOT))
        ok = r.returncode == 0 and "RESULT PASS" in r.stdout
        print(f"{'ok  ' if ok else 'FAIL'} live {label} PASS-live rc={r.returncode} PASS={ok}")
        if not ok:
            fails.append(f"live-{label}")
            print(r.stdout[-2000:]); print(r.stderr[-2000:])
    except Exception as e:
        print(f"FAIL live {label} ({e})")
        fails.append(f"live-{label}")

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX96-AUDIT.md"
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
    live("scripts/test-status194.py", "status194", fails)
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
