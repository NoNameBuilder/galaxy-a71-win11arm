#!/usr/bin/env python3
"""test-shafix90.py — stdlib harness for SHAFIX90-AUDIT.md.

default   validate SHAFIX90-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH219 hangsynth163 rc1 FAILs verbatim, HEADs, sizes)
          + run scripts/test-hangsynth163.py live expecting rc0 RESULT PASS.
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
    "`scripts/test-hangsynth163.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth163.py",
    "acpi/HANGSYNTH163-AUDIT.md",
    "HEALTH219-AUDIT.md",
    "RESULT FAIL: 2 checks failed",
    "FAIL MISSING token: 7726 B",
    "FAIL MISSING token: 11583 B",
    "b87a07d649c86db12d5c660d68a6fdccafe02101",
    "a46b3071d168a57264537c157d3ee805ef354f69",
    "69877 B",
    "259 lines",
    "2026-12-12 09:56:04",
    "14694 B",
    "128 lines",
    "logs/phase-health219-test-hangsynth163.py.log",
    "logs/phase-shafix90-repro.log",
    "logs/phase-shafix90-stat.log",
    "logs/phase-shafix90-hangsynth163-seed.log",
    "logs/phase-shafix90-seed.log",
    "logs/phase-shafix90-test-shafix90.py.log",
    "logs/phase-shafix90-postcleanup.log",
    "logs/phase-shafix90-cleanup.log",
    "RESULT PASS",
    "SEED flip PASS-L5->PASS-L9 in tmp copy; production sha unchanged=True",
    "RESULT FAIL (expected seed): 4 checks failed",
    "rc=0",
    "rc=1",
    "ok  live hangsynth163 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "tmp/phase-shafix90/",
    "SHAFIX90-AUDIT.md",
    "scripts/test-shafix90.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX90-AUDIT.md"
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
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "test-hangsynth163.py")],
                           capture_output=True, text=True, timeout=60, cwd=str(ROOT))
        live_ok = r.returncode == 0 and "RESULT PASS" in r.stdout
        print(f"{'ok  ' if live_ok else 'FAIL'} live hangsynth163 PASS-live rc={r.returncode} PASS={'RESULT PASS' in r.stdout}")
        if not live_ok:
            fails.append("live-hangsynth163")
            print(r.stdout[-2000:])
            print(r.stderr[-2000:])
    except Exception as e:
        print(f"FAIL live hangsynth163 ({e})")
        fails.append("live-hangsynth163")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
