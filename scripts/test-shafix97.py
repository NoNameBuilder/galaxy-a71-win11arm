#!/usr/bin/env python3
"""test-shafix97.py — stdlib harness for SHAFIX97-AUDIT.md.
default validate SHAFIX97-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH245 assets254 rc1 FAIL lines verbatim, HEAD, sizes)
+ run scripts/test-assets254.py live expecting rc0 PASS.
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
    "`scripts/test-assets254.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-assets254.py",
    "HEALTH245-AUDIT.md",
    "ASSETS254-AUDIT.md",
    "RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']",
    "34848.464/40263.464/34862.464",
    "90108f5aabf8acbd276bb27956e3c9510a58f085",
    "052739acc5e0033be362b0cd9f55ceedf240a307",
    "7669 B",
    "18417 B",
    "18272 B",
    "16984 B",
    "18712 B",
    "7909 B",
    "61286 B",
    "18151 B",
    "logs/phase-health245-test-test-assets254.py.log",
    "logs/phase-shafix97-repro-assets254.log",
    "logs/phase-shafix97-stat.log",
    "logs/phase-shafix97-seed.log",
    "logs/phase-shafix97-test-shafix97.py.log",
    "logs/phase-shafix97-postcleanup.log",
    "logs/phase-shafix97-cleanup.log",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live assets254 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "tmp/phase-shafix97/",
    "SHAFIX97-AUDIT.md",
    "scripts/test-shafix97.py",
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
    path = Path(arg) if arg else ROOT / "SHAFIX97-AUDIT.md"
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
    live("scripts/test-assets254.py", "assets254", fails)
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
