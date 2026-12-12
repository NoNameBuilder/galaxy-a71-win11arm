#!/usr/bin/env python3
"""test-shafix102.py — stdlib harness for SHAFIX102-AUDIT.md.
default validate SHAFIX102-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH273 hangsynth200 rc1 34-checks lines verbatim, HEAD, sizes)
+ run scripts/test-hangsynth200.py live expecting rc0 PASS (or ABSENT-in-flight stated).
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
    "`scripts/test-hangsynth200.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth200.py",
    "HEALTH273-AUDIT.md",
    "HANGSYNTH200-AUDIT.md",
    "acpi/HANGSYNTH200-AUDIT.md",
    "PASS8 FAIL1 ABSENT3",
    "PASS8/FAIL1/ABSENT3",
    "51b5981fc18f32f29436e2dc46e14815040d69a4",
    "62d86e9520239bfe2eca67df3c2bf5b4b7cf298c",
    "Traceback count: 0",
    "FAIL MISSING token: PHOTOREC50-or-absent",
    "FAIL MISSING token: PHONEREADY52-or-absent",
    "FAIL MISSING token: PITGATE49-or-absent",
    "FAIL MISSING token: DEVSESS52-or-absent",
    "FAIL MISSING token: RELEASE257-or-absent",
    "FAIL MISSING token: PHONEREADY52-FOLDED-V198-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: PITGATE49-FOLDED-V197-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: DEVSESS52-FOLDED-V197-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: version folded STOCKREADY54 at v196",
    "FAIL MISSING token: version folded STOCKSESS53 at v196",
    "FAIL MISSING token: version folded PHOTOREC49 at v195",
    "FAIL MISSING token: version folded PHONEREADY51 at v195",
    "FAIL MISSING token: version folded PITGATE48 at v194",
    "FAIL MISSING token: version folded DEVSESS51 at v194",
    "FAIL MISSING token: version folded STOCKREADY53 at v193",
    "FAIL MISSING token: version folded STOCKSESS52 at v193",
    "FAIL MISSING token: version folded PHOTOREC48 at v192",
    "FAIL MISSING token: version folded PHONEREADY50 at v192",
    "FAIL MISSING token: version folded PITGATE47 at v191",
    "FAIL MISSING token: version folded DEVSESS50 at v191",
    "FAIL MISSING token: 6375 B",
    "FAIL MISSING token: 11291 B",
    "FAIL MISSING token: test-photorec50.py",
    "FAIL MISSING token: 7564 B",
    "FAIL MISSING token: test-phoneready52.py",
    "FAIL MISSING token: 11837 B",
    "FAIL MISSING token: 140 lines",
    "FAIL MISSING token: 11637 B",
    "FAIL MISSING token: lines <=52 (got 52)",
    "FAIL MISSING token: 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
    "FAIL MISSING token: count 3 `stale`",
    "FAIL MISSING token: count 9 `STALE`",
    "FAIL MISSING token: count 6 `STALE`",
    "FAIL MISSING token: count 8 `stale`",
    "RESULT FAIL: 34 checks failed",
    "logs/phase-health273-test-hangsynth200.log",
    "13738 B",
    "78227 B",
    "26738 B",
    "logs/phase-shafix102-repro.log",
    "logs/phase-shafix102-stat.log",
    "logs/phase-shafix102-seed.log",
    "logs/phase-shafix102-test-shafix102.log",
    "logs/phase-shafix102-postcleanup.log",
    "logs/phase-shafix102-cleanup.log",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live hangsynth200 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "ABSENT-in-flight",
    "GENUINE-FIX: none",
    "tmp/phase-shafix102/",
    "SHAFIX102-AUDIT.md",
    "scripts/test-shafix102.py",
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
    path = Path(arg) if arg else ROOT / "SHAFIX102-AUDIT.md"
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
    live("scripts/test-hangsynth200.py", "hangsynth200", fails, text)
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
