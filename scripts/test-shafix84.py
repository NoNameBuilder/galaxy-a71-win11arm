#!/usr/bin/env python3
"""test-shafix84.py — stdlib harness for SHAFIX84-AUDIT.md.

default   validate SHAFIX84-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH192 rc1 FAIL verbatim, stable sha/size/mtime) + run
          scripts/test-release174.py live asserts rc0 RESULT PASS.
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
    "scripts/test-release174.py",
    "FAIL  token 'STATUS157-AUDIT.md' present",
    "FAIL  token 'RELEASE172-AUDIT.md' present",
    "RESULT FAIL: 2 checks failed",
    "Traceback 0",
    "RESULT PASS",
    "rc=1",
    "rc=0",
    "9e44f179874847c369589714d11e4745a37d5726",
    "21bbaf8a2caf9f324c745787262741a194301691",
    "8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e",
    "16611 B",
    "16568 B",
    "32132 B",
    "43 B",
    "c8a3158eaa26c40c69ac0bcccf6e0d58c1744d999bbe73c65719410f35006ba8",
    "c048961c4bf2897dca18aa209e66a916b2ef3cbccafde14fdfe09f6daa8d8fff",
    "903e042ff27fdfa48e3768dadfc4b2ba484e7ebc4c47dddc6a5a0e6097d56d19",
    "5074b2c4c5c890a948fc823e6c4a5b106e9f999d8ddcd488e77ad2b8dcc96997",
    "1797056816496737403",
    "1797056766684352961",
    "1797056812678750237",
    "1797056842338992154",
    "3817987166",
    "49812384442",
    "25842254751",
    "successor to RELEASE173",
    "FAIL-STATE cleared",
    "PRESENT-L1-L5",
    "PASS-live",
    "logs/phase-health192-test-release174.py.log",
    "logs/phase-shafix84-prerun.log",
    "logs/phase-shafix84-rerun.log",
    "logs/phase-shafix84-seed-release174.log",
    "logs/phase-shafix84-seed.log",
    "logs/phase-shafix84-postcleanup.log",
    "logs/phase-shafix84-cleanup.log",
    "tmp/phase-shafix84/",
    "SCRATCH_ABSENT_OK",
    "SHAFIX84-AUDIT.md",
    "scripts/test-shafix84.py",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX84-AUDIT.md"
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
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "test-release174.py")],
                           capture_output=True, text=True, timeout=60, cwd=str(ROOT))
        live_ok = r.returncode == 0 and "RESULT PASS" in r.stdout
        print(f"{'ok  ' if live_ok else 'FAIL'}  live release174 PASS-live rc={r.returncode} RESULT PASS={'RESULT PASS' in r.stdout}")
        if not live_ok:
            fails.append("live-release174")
            print(r.stdout[-2000:])
            print(r.stderr[-2000:])
    except Exception as e:
        print(f"FAIL live release174 ({e})")
        fails.append("live-release174")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
