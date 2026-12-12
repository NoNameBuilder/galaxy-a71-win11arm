#!/usr/bin/env python3
"""test-shafix105.py — stdlib harness for SHAFIX105-AUDIT.md.
default validate SHAFIX105-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH280 hangsynth205 rc1 lines verbatim, HEAD, sizes)
+ run scripts/test-hangsynth205.py live expecting rc0 PASS
(or ABSENT-in-flight stated).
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
    "`scripts/test-hangsynth205.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth205.py",
    "HEALTH280-AUDIT.md",
    "HANGSYNTH205-AUDIT.md",
    "acpi/HANGSYNTH205-AUDIT.md",
    "PASS7 FAIL1 ABSENT4",
    "PASS7/FAIL1/ABSENT4",
    "24345ae1435fedf1264af37af4244d9eeec4c22a",
    "Traceback count: 0",
    "RESULT FAIL: 15 checks failed",
    "FAIL MISSING token: PHOTO-STALE",
    "FAIL MISSING token: PHOTOREC52-or-absent",
    "FAIL MISSING token: PHONEREADY54-or-absent",
    "FAIL MISSING token: 6458 B",
    "FAIL MISSING token: OUTCOME-CURRENT",
    "FAIL MISSING token: 3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb",
    "FAIL MISSING token: gaps-not-stale",
    "FAIL MISSING token: 11709 B",
    "FAIL MISSING token: lines <=52 (got 52)",
    "FAIL MISSING token: 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
    "FAIL MISSING token: test-release266.py",
    "FAIL MISSING token: 30519 B",
    "FAIL MISSING token: 152 lines",
    "FAIL MISSING token: 14592 B",
    "FAIL MISSING token: RELEASE264 effect",
    "logs/phase-health280-test-hangsynth205.log",
    "14698 B",
    "14770 B",
    "62008 B",
    "22408 B",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live hangsynth205 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "ABSENT-in-flight",
    "GENUINE-FIX: none",
    "tmp/phase-shafix105/",
    "SHAFIX105-AUDIT.md",
    "scripts/test-shafix105.py",
    "logs/phase-shafix105-test-hangsynth205.log",
    "logs/phase-shafix105-stat.log",
    "logs/phase-shafix105-seed.log",
    "logs/phase-shafix105-test-shafix105.log",
    "logs/phase-shafix105-postcleanup.log",
    "logs/phase-shafix105-cleanup.log",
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
        ok = r.returncode == 0 and ("PASS" in r.stdout) and ("FAIL" not in r.stdout)
        print(f"{'ok  ' if ok else 'FAIL'} live {label} PASS-live rc={r.returncode} PASS={ok}")
        if not ok:
            fails.append(f"live-{label}")
            print(r.stdout[-2000:]); print(r.stderr[-2000:])
    except Exception as e:
        print(f"FAIL live {label} ({e})")
        fails.append(f"live-{label}")

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX105-AUDIT.md"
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
    live("scripts/test-hangsynth205.py", "hangsynth205", fails, text)
    print("PASS" if not fails else "FAIL")
    print("RESULT PASS" if not fails else "RESULT FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
