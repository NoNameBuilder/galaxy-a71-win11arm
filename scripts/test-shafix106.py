#!/usr/bin/env python3
"""test-shafix106.py — stdlib harness for SHAFIX106-AUDIT.md.
default validate SHAFIX106-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH281 hangsynth206 rc1 lines verbatim, HEAD, sizes)
+ run scripts/test-hangsynth206.py live expecting rc0 PASS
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
    "`scripts/test-hangsynth206.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth206.py",
    "HEALTH281-AUDIT.md",
    "HANGSYNTH206-AUDIT.md",
    "acpi/HANGSYNTH206-AUDIT.md",
    "PASS7 FAIL1 ABSENT4",
    "PASS7/FAIL1/ABSENT4",
    "897e79cd00d160359fec77611728cadb8a8714a5",
    "48c32e66559a0783056b7e75e84bec406b473792",
    "Traceback count: 0",
    "RESULT FAIL: 14 checks failed",
    "FAIL MISSING token: versions folded STOCKREADY57-at-v205+STOCKSESS56-at-v205",
    "FAIL MISSING token: 6438 B",
    "FAIL MISSING token: 62d86e9520239bfe2eca67df3c2bf5b4b7cf298c",
    "FAIL MISSING token: 62d86e9",
    "FAIL MISSING token: e3a889c3ea8739e3022764b65fe7e9b6d64bb15f",
    "FAIL MISSING token: 11701 B",
    "FAIL MISSING token: WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN",
    "FAIL MISSING token: WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND",
    "FAIL MISSING token: Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)",
    "FAIL MISSING token: 30070 B",
    "FAIL MISSING token: 14506 B",
    "FAIL MISSING token: 56434 B",
    "FAIL MISSING token: 213 lines",
    "FAIL MISSING token: HANGSYNTH204-AUDIT.md",
    "logs/phase-health281-test-hangsynth206.log",
    "16355 B",
    "14563 B",
    "67127 B",
    "21848 B",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live hangsynth206 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "ABSENT-in-flight",
    "GENUINE-FIX: none",
    "tmp/phase-shafix106/",
    "SHAFIX106-AUDIT.md",
    "scripts/test-shafix106.py",
    "logs/phase-shafix106-test-hangsynth206.log",
    "logs/phase-shafix106-stat.log",
    "logs/phase-shafix106-seed.log",
    "logs/phase-shafix106-test-shafix106.log",
    "logs/phase-shafix106-postcleanup.log",
    "logs/phase-shafix106-cleanup.log",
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
    path = Path(arg) if arg else ROOT / "SHAFIX106-AUDIT.md"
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
    live("scripts/test-hangsynth206.py", "hangsynth206", fails, text)
    print("PASS" if not fails else "FAIL")
    print("RESULT PASS" if not fails else "RESULT FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
