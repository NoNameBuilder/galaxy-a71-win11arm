#!/usr/bin/env python3
"""test-shafix104.py — stdlib harness for SHAFIX104-AUDIT.md.
default validate SHAFIX104-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdicts,
HEALTH278 stockready58/hangsynth204 rc1 lines verbatim, HEAD, sizes)
+ run scripts/test-stockready58.py and scripts/test-hangsynth204.py live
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
    "`scripts/test-stockready58.py`: TRANSIENT-RACE-STOP-no-edit",
    "`scripts/test-hangsynth204.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-stockready58.py",
    "scripts/test-hangsynth204.py",
    "HEALTH278-AUDIT.md",
    "STOCKREADY58-AUDIT.md",
    "acpi/HANGSYNTH204-AUDIT.md",
    "HANGSYNTH204-AUDIT.md",
    "PASS7 FAIL2 ABSENT3",
    "PASS7/FAIL2/ABSENT3",
    "7564aa7ec437ca04f751583c3fcf84a77c224c98",
    "7dade916729b866e0e002ee50d21e131d666a44c",
    "Traceback count: 0",
    "RESULT FAIL: 59 checks failed",
    "FAIL MISSING token: SPEC-STALE",
    "FAIL MISSING token: PITGATE51-or-absent",
    "FAIL MISSING token: DEVSESS54-or-absent",
    "FAIL MISSING token: RELEASE264-or-absent",
    "FAIL MISSING token: STOCKREADY55-or-absent",
    "FAIL MISSING token: version folded PITGATE47 at v191",
    "logs/phase-health278-test-hangsynth204.log",
    "logs/phase-health278-test-stockready58.log",
    "- audit unreadable: [Errno 2] No such file or directory: '/home/signalss/galaxy-a71-win11arm/STOCKREADY58-AUDIT.md'",
    "8845 B at endprobe",
    "6560 B",
    "8845 B",
    "14017 B",
    "56434 B",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live stockready58 PASS-live rc=0 PASS=True",
    "ok  live hangsynth204 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "ABSENT-in-flight",
    "GENUINE-FIX: none",
    "tmp/phase-shafix104/",
    "SHAFIX104-AUDIT.md",
    "scripts/test-shafix104.py",
    "logs/phase-shafix104-test-stockready58.log",
    "logs/phase-shafix104-test-hangsynth204.log",
    "logs/phase-shafix104-stat.log",
    "logs/phase-shafix104-seed.log",
    "logs/phase-shafix104-test-shafix104.log",
    "logs/phase-shafix104-postcleanup.log",
    "logs/phase-shafix104-cleanup.log",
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
    path = Path(arg) if arg else ROOT / "SHAFIX104-AUDIT.md"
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
    live("scripts/test-stockready58.py", "stockready58", fails, text)
    live("scripts/test-hangsynth204.py", "hangsynth204", fails, text)
    print("PASS" if not fails else "FAIL")
    print("RESULT PASS" if not fails else "RESULT FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
