#!/usr/bin/env python3
"""test-shafix89.py — stdlib harness for SHAFIX89-AUDIT.md.

default   validate SHAFIX89-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
          HEALTH209 release195/status174 rc1 FAILs verbatim, HEAD, sizes)
          + run scripts/test-release195.py and scripts/test-status174.py
          live expecting rc0 RESULT PASS.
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
    "scripts/test-release195.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-status174.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-release195.py",
    "scripts/test-status174.py",
    "RELEASE195-AUDIT.md",
    "STATUS174-AUDIT.md",
    "HEALTH209-AUDIT.md",
    "FAIL  token '5f90a4accbfacb0f80ce26c36d89a0763f912228' present",
    "FAIL  token '5f90a4a' present",
    "FAIL  token '30265 B 163 lines' present",
    "FAIL  token '11744 B 143 lines' present",
    "FAIL  token '51137 B 471 lines' present",
    "FAIL  token 'PHONEREADY39-AUDIT.md' present",
    "FAIL  token 'HEALTH208' present",
    "FAIL  token 'SHAFIX88' present",
    "FAIL  token 'test-release193.py' present",
    "FAIL  token 'FAIL-STATE' present",
    "FAIL  token 'TRANSIENT-RACE' present",
    "FAIL  token 'PHONEREADY39' present",
    "RESULT FAIL: 12 checks failed",
    "FAIL audit token missing: 'scripts/test-release190.py'",
    "FAIL audit token missing: 'scripts/test-hangsynth155.py'",
    "FAIL audit token missing: 'scripts/test-hangsynth154.py'",
    "FAIL audit token missing: 'scripts/test-hangsynth151.py'",
    "FAIL audit token missing: 'scripts/test-stockready40.py'",
    "FAIL audit token missing: 'scripts/test-push264.py'",
    "FAIL audit token missing: '55272'",
    "FAIL audit token missing: '30370'",
    "FAIL audit token missing: '16023'",
    "FAIL audit token missing: '52336'",
    "FAIL audit token missing: '11111'",
    "FAIL audit token missing: '115591'",
    "FAIL audit token missing: '37231'",
    "FAIL audit token missing: '10266'",
    "FAIL audit token missing: '9827'",
    "FAIL audit token missing: '144'",
    "RESULT FAIL (16 fails)",
    "264f7b626ea32d810e3d61b95503499060a5b7e9",
    "45a46e7e0153881456d57857bda42b5ddef50dfe",
    "30265 B 163 lines",
    "31919 B 170 lines",
    "2026-12-12 09:35:49",
    "18850 B",
    "18593 B",
    "18778 B",
    "52059 B",
    "2026-12-12 09:32:49",
    "2026-12-12 09:32:31",
    "RESULT PASS",
    "RESULT FAIL (seed expected): 2 checks failed",
    "RESULT FAIL (2 fails)",
    "rc=0",
    "rc=1",
    "ok    live release195 PASS-live rc=0 PASS=True",
    "ok    live status174 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "logs/phase-health209-test-release195.py.log",
    "logs/phase-shafix89-test-release195.py.log",
    "logs/phase-shafix89-test-release195-retry.py.log",
    "logs/phase-shafix89-test-status174.py.log",
    "logs/phase-shafix89-stat.log",
    "logs/phase-shafix89-release195-seed.log",
    "logs/phase-shafix89-status174-seed.log",
    "logs/phase-shafix89-seed.log",
    "logs/phase-shafix89-test-shafix89.py.log",
    "logs/phase-shafix89-postcleanup.log",
    "logs/phase-shafix89-cleanup.log",
    "tmp/phase-shafix89/",
    "SHAFIX89-AUDIT.md",
    "scripts/test-shafix89.py",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX89-AUDIT.md"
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
    for name, script in (("release195", "test-release195.py"), ("status174", "test-status174.py")):
        try:
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / script)],
                               capture_output=True, text=True, timeout=60, cwd=str(ROOT))
            live_ok = r.returncode == 0 and "RESULT PASS" in r.stdout
            print(f"{'ok  ' if live_ok else 'FAIL'}  live {name} PASS-live rc={r.returncode} PASS={'RESULT PASS' in r.stdout}")
            if not live_ok:
                fails.append(f"live-{name}")
                print(r.stdout[-2000:])
                print(r.stderr[-2000:])
        except Exception as e:
            print(f"FAIL live {name} ({e})")
            fails.append(f"live-{name}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
