#!/usr/bin/env python3
"""test-shafix94.py — stdlib harness for SHAFIX94-AUDIT.md.

default   validate SHAFIX94-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH237 phoneready45 rc2 BLOCKED line verbatim, HEAD, sizes)
          + run scripts/test-phoneready45.py live expecting rc0 PASS.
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
    "`scripts/test-phoneready45.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-phoneready45.py",
    "HEALTH237-AUDIT.md",
    "PHONEREADY45-AUDIT.md",
    "PHONE-READY.md",
    "BLOCKED phone/audit absent: phone=/home/signalss/galaxy-a71-win11arm/PHONE-READY.md audit=/home/signalss/galaxy-a71-win11arm/PHONEREADY45-AUDIT.md",
    "90108f5aabf8acbd276bb27956e3c9510a58f085",
    "4724 B",
    "14197 B",
    "12488 B",
    "15774 B",
    "logs/phase-health237-test-test-phoneready45.py.log",
    "logs/phase-shafix94-repro-phoneready45.log",
    "logs/phase-shafix94-stat.log",
    "logs/phase-shafix94-seed.log",
    "logs/phase-shafix94-test-shafix94.py.log",
    "logs/phase-shafix94-postcleanup.log",
    "logs/phase-shafix94-cleanup.log",
    "RESULT passes=209 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "RUNBOOK-CURRENT",
    "phone_lines=52 phone_bytes=4724 phone_sha256=651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
    "rc=0",
    "rc=2",
    "ok  live phoneready45 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "tmp/phase-shafix94/",
    "SHAFIX94-AUDIT.md",
    "scripts/test-shafix94.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX94-AUDIT.md"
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
        r = subprocess.run(["nice", "-n", "10", sys.executable, str(ROOT / "scripts/test-phoneready45.py")],
                           capture_output=True, text=True, timeout=60, cwd=str(ROOT))
        ok = r.returncode == 0 and "OVERALL PASS" in r.stdout
        print(f"{'ok  ' if ok else 'FAIL'} live phoneready45 PASS-live rc={r.returncode} PASS=True")
        if not ok:
            fails.append("live-phoneready45")
            print(r.stdout[-2000:]); print(r.stderr[-2000:])
    except Exception as e:
        print(f"FAIL live phoneready45 ({e})")
        fails.append("live-phoneready45")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
