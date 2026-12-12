#!/usr/bin/env python3
"""test-shafix95.py — stdlib harness for SHAFIX95-AUDIT.md.

default   validate SHAFIX95-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH240 hangsynth178/status192 rc1 FAIL lines verbatim, HEAD, sizes)
          + run scripts/test-hangsynth178.py and scripts/test-status192.py
          live expecting rc0 PASS.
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
    "`scripts/test-hangsynth178.py`: TRANSIENT-RACE-STOP-no-edit",
    "`scripts/test-status192.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth178.py",
    "scripts/test-status192.py",
    "HEALTH240-AUDIT.md",
    "STATUS192-AUDIT.md",
    "acpi/HANGSYNTH178-AUDIT.md",
    "RESULT FAIL: 9 checks failed",
    "FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a",
    "FAIL MISSING token: b8ef0e6",
    "FAIL MISSING token: 093a3aec29c966d0f660da13fcca2df228e27078",
    "FAIL MISSING token: 093a3ae",
    "FAIL MISSING token: 812d238c0b2a8b1291003bcd96236df9684fac51",
    "FAIL MISSING token: 812d238",
    "FAIL MISSING token: out/Mu-a71-boot12-fd12.img",
    "FAIL MISSING token: MemoryProtectionSupport.c(529)",
    "FAIL MISSING token: Gcd.c(2791)",
    "FAIL audit token missing: 'scripts/test-phoneready45.py'",
    "FAIL audit token missing: 'scripts/test-push287.py'",
    "FAIL audit token missing: 'scripts/test-tmpimage258.py'",
    "RESULT FAIL (3 fails)",
    "c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c",
    "15353 B",
    "17479 B",
    "58058 B",
    "70750 B",
    "15994 B",
    "logs/phase-health240-test-test-hangsynth178.py.log",
    "logs/phase-health240-test-test-status192.py.log",
    "logs/phase-shafix95-repro.log",
    "logs/phase-shafix95-stat.log",
    "logs/phase-shafix95-seed.log",
    "logs/phase-shafix95-test-shafix95.py.log",
    "logs/phase-shafix95-postcleanup.log",
    "logs/phase-shafix95-cleanup.log",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live hangsynth178 PASS-live rc=0 PASS=True",
    "ok  live status192 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "tmp/phase-shafix95/",
    "SHAFIX95-AUDIT.md",
    "scripts/test-shafix95.py",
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
    path = Path(arg) if arg else ROOT / "SHAFIX95-AUDIT.md"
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
    live("scripts/test-hangsynth178.py", "hangsynth178", fails)
    live("scripts/test-status192.py", "status192", fails)
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
