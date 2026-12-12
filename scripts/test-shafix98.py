#!/usr/bin/env python3
"""test-shafix98.py — stdlib harness for SHAFIX98-AUDIT.md.
default validate SHAFIX98-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH252 assets260 rc1 IndentationError lines verbatim, HEAD, sizes)
+ run scripts/test-assets260.py live expecting rc0 PASS.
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
    "`scripts/test-assets260.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-assets260.py",
    "HEALTH252-AUDIT.md",
    "ASSETS260-AUDIT.md",
    "IndentationError: expected an indented block after 'for' statement on line 29",
    'pp=ROOT/si; print(f"SIBLING_LIVE {si} present={pp.exists()} size={pp.stat().st_size if pp.exists() else None}")',
    "Traceback count: 0",
    "PASS7 FAIL1 ABSENT4",
    "78804753edcc5090b748c4ad85ee2f88d1893a62",
    "10428 B",
    "10381 B",
    "22106 B",
    "22209 B",
    "15665 B",
    "line 30 indent 2",
    "logs/phase-health252-test-test-assets260.py.log",
    "logs/phase-shafix98-repro-assets260.log",
    "logs/phase-shafix98-stat.log",
    "logs/phase-shafix98-seed.log",
    "logs/phase-shafix98-test-shafix98.py.log",
    "logs/phase-shafix98-postcleanup.log",
    "logs/phase-shafix98-cleanup.log",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live assets260 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "tmp/phase-shafix98/",
    "SHAFIX98-AUDIT.md",
    "scripts/test-shafix98.py",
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
    path = Path(arg) if arg else ROOT / "SHAFIX98-AUDIT.md"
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
    live("scripts/test-assets260.py", "assets260", fails)
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
