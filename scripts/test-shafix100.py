#!/usr/bin/env python3
"""test-shafix100.py — stdlib harness for SHAFIX100-AUDIT.md.
default validate SHAFIX100-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH266 status208 rc1 11-fails lines verbatim, HEAD, sizes)
+ run scripts/test-status208.py live expecting rc0 PASS (or ABSENT-in-flight stated).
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
    "`scripts/test-status208.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-status208.py",
    "HEALTH266-AUDIT.md",
    "STATUS208-AUDIT.md",
    "PASS7 FAIL1 ABSENT4",
    "PASS7/FAIL1/ABSENT4",
    "084b8602c93b7afb3c05d294901737e15c15b150",
    "675777aca4a5e95bbbb20a860ea43317ce3c2fcd",
    "Traceback count: 0",
    "FAIL audit token missing: 'v0.1.0-alpha-309-g084b860'",
    "FAIL audit token missing: 'UNCHANGED: 11'",
    "FAIL audit token missing: 'ls-remote origin HEAD = 084b8602c93b7afb3c05d294901737e15c15b150'",
    "FAIL audit token missing: '6472187904'",
    "FAIL audit token missing: '-969732096'",
    "FAIL audit token missing: '-20525056'",
    "FAIL audit token missing: '7838832260'",
    "FAIL audit token missing: '396912260'",
    "FAIL audit token missing: '4533'",
    "FAIL audit token missing: '10592'",
    "FAIL audit token missing: 'token form as found `084b8602`'",
    "RESULT FAIL (11 fails)",
    "logs/phase-health266-test-scripts-test-status208.py.log",
    "19581 B",
    "56919 B",
    "19552 B",
    "59010 B",
    "21117 B",
    "logs/phase-shafix100-repro-status208.log",
    "logs/phase-shafix100-stat.log",
    "logs/phase-shafix100-seed.log",
    "logs/phase-shafix100-test-shafix100.py.log",
    "logs/phase-shafix100-postcleanup.log",
    "logs/phase-shafix100-cleanup.log",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live status208 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "ABSENT-in-flight",
    "GENUINE-FIX: none",
    "tmp/phase-shafix100/",
    "SHAFIX100-AUDIT.md",
    "scripts/test-shafix100.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def live(script, label, fails, text):
    p = ROOT / script
    if not p.exists():
        ok = "ABSENT-in-flight" in text
        print(f"{'ok  ' if ok else 'FAIL'} live {label} ABSENT-in-flight stated={ok}")
        if not ok:
            fails.append(f"live-{label}")
        return
    try:
        r = subprocess.run(["nice", "-n", "10", sys.executable, str(p)],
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
    path = Path(arg) if arg else ROOT / "SHAFIX100-AUDIT.md"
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
    live("scripts/test-status208.py", "status208", fails, text)
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
