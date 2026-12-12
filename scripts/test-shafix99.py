#!/usr/bin/env python3
"""test-shafix99.py — stdlib harness for SHAFIX99-AUDIT.md.
default validate SHAFIX99-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH259 hangsynth190 rc1 9-checks + release243 rc2 BLOCKED lines verbatim, HEAD, sizes)
+ run scripts/test-hangsynth190.py and scripts/test-release243.py live expecting rc0 PASS.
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
    "`scripts/test-hangsynth190.py`: TRANSIENT-RACE-STOP-no-edit",
    "`scripts/test-release243.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth190.py",
    "scripts/test-release243.py",
    "HEALTH259-AUDIT.md",
    "HANGSYNTH190-AUDIT.md",
    "RELEASE243-AUDIT.md",
    "RESULT FAIL: 9 checks failed",
    "FAIL MISSING token: PHOTOREC46-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: PHONEREADY48-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: OUTCOME-CURRENT",
    "FAIL MISSING token: 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
    "FAIL MISSING token: CHANGED: 0",
    "FAIL MISSING token: UNCHANGED: 7",
    "FAIL MISSING token: 8472 B",
    "FAIL MISSING token: 7047 B",
    "FAIL MISSING token: logs/phase-devsess49-*",
    "RESULT BLOCKED (audit missing)",
    "Traceback count: 0",
    "PASS6 FAIL2 ABSENT4",
    "954e2cfba64019f82c70ec0ead31e60fdf25ffc0",
    "16305 B",
    "14767 B",
    "30586 B",
    "18171 B",
    "logs/phase-health259-test-scripts-test-hangsynth190.py.log",
    "logs/phase-health259-test-scripts-test-release243.py.log",
    "logs/phase-shafix99-repro-hangsynth190.log",
    "logs/phase-shafix99-repro-release243.log",
    "logs/phase-shafix99-stat.log",
    "logs/phase-shafix99-seed.log",
    "logs/phase-shafix99-test-shafix99.py.log",
    "logs/phase-shafix99-postcleanup.log",
    "logs/phase-shafix99-cleanup.log",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "rc=2",
    "ok  live hangsynth190 PASS-live rc=0 PASS=True",
    "ok  live release243 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "tmp/phase-shafix99/",
    "SHAFIX99-AUDIT.md",
    "scripts/test-shafix99.py",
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
    path = Path(arg) if arg else ROOT / "SHAFIX99-AUDIT.md"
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
    live("scripts/test-hangsynth190.py", "hangsynth190", fails)
    live("scripts/test-release243.py", "release243", fails)
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
