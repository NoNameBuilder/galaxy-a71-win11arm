#!/usr/bin/env python3
"""test-shafix103.py — stdlib harness for SHAFIX103-AUDIT.md.
default validate SHAFIX103-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdicts,
HEALTH277 hangsynth203/release265 rc1 lines verbatim, HEAD, sizes)
+ run scripts/test-hangsynth203.py and scripts/test-release265.py live
expecting rc0 PASS (or ABSENT-in-flight stated).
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
    "`scripts/test-hangsynth203.py`: TRANSIENT-RACE-STOP-no-edit",
    "`scripts/test-release265.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth203.py",
    "scripts/test-release265.py",
    "HEALTH277-AUDIT.md",
    "HANGSYNTH203-AUDIT.md",
    "acpi/HANGSYNTH203-AUDIT.md",
    "RELEASE265-AUDIT.md",
    "PASS4 FAIL2 ABSENT6",
    "PASS4/FAIL2/ABSENT6",
    "7564aa7ec437ca04f751583c3fcf84a77c224c98",
    "Traceback count: 0",
    "RESULT FAIL: 5 checks failed",
    "FAIL MISSING token: 6320 B",
    "FAIL MISSING token: 11389 B",
    "FAIL MISSING token: 30397 B",
    "FAIL MISSING token: 14532 B",
    "FAIL MISSING token: tmp/phase-hangsynth201",
    "logs/phase-health277-test-hangsynth203.log",
    "RESULT FAIL: 4 checks failed",
    "FAIL  token 'test-release264' present",
    "FAIL  token 'RELEASE263' present",
    "FAIL  token 'DEVSESS53' present",
    "FAIL  token 'PITGATE51' present",
    "logs/phase-health277-test-release265.log",
    "20626 B at prerun, 20514 B at endprobe",
    "14532 B at prerun, 14535 B at endprobe",
    "20457 B",
    "97134 B",
    "14535 B",
    "30556 B",
    "20167 B",
    "ok    token 'test-release265' present",
    "ok    token 'RELEASE265' present",
    "ok    token 'DEVSESS54' present",
    "logs/phase-shafix103-test-hangsynth203.log",
    "logs/phase-shafix103-test-release265.log",
    "logs/phase-shafix103-stat.log",
    "logs/phase-shafix103-seed.log",
    "logs/phase-shafix103-test-shafix103.log",
    "logs/phase-shafix103-postcleanup.log",
    "logs/phase-shafix103-cleanup.log",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live hangsynth203 PASS-live rc=0 PASS=True",
    "ok  live release265 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "ABSENT-in-flight",
    "GENUINE-FIX: none",
    "tmp/phase-shafix103/",
    "SHAFIX103-AUDIT.md",
    "scripts/test-shafix103.py",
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
    path = Path(arg) if arg else ROOT / "SHAFIX103-AUDIT.md"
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
    live("scripts/test-hangsynth203.py", "hangsynth203", fails, text)
    live("scripts/test-release265.py", "release265", fails, text)
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
