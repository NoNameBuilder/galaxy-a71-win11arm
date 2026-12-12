#!/usr/bin/env python3
"""test-shafix101.py — stdlib harness for SHAFIX101-AUDIT.md.
default validate SHAFIX101-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH269 hangsynth197 rc1 18-checks lines verbatim, HEAD, sizes)
+ run scripts/test-hangsynth197.py live expecting rc0 PASS (or ABSENT-in-flight stated).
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
    "`scripts/test-hangsynth197.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth197.py",
    "HEALTH269-AUDIT.md",
    "HANGSYNTH197-AUDIT.md",
    "acpi/HANGSYNTH197-AUDIT.md",
    "PASS5 FAIL1 ABSENT6",
    "PASS5/FAIL1/ABSENT6",
    "7fe8a5e2a3f1c98255cf861d20526f6ed666fa51",
    "5a3fd42a9b6881da75b1e794daf1f53ade8be223",
    "Traceback count: 0",
    "FAIL MISSING token: Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)",
    "FAIL MISSING token: 30163 B",
    "FAIL MISSING token: 14407 B",
    "FAIL MISSING token: 7501 B",
    "FAIL MISSING token: 11524 B",
    "FAIL MISSING token: 84644 B",
    "FAIL MISSING token: 248 lines",
    "FAIL MISSING token: 15725 B",
    "FAIL MISSING token: HANGSYNTH195-AUDIT.md",
    "FAIL MISSING token: test-hangsynth195.py",
    "FAIL MISSING token: logs/phase-hangsynth196-*.log",
    "FAIL MISSING token: logs/phase-hangsynth196-probe.log",
    "FAIL MISSING token: STOCKREADY54-folded effect",
    "FAIL MISSING token: STOCKSESS53-folded effect",
    "FAIL MISSING token: RELEASE250 effect",
    "FAIL MISSING token: PITGATE49-snapshot-or-absent",
    "FAIL D196-01 rows=0 want 1",
    "FAIL D196-02 rows=0 want 1",
    "RESULT FAIL: 18 checks failed",
    "logs/phase-health269-test-scripts-test-hangsynth197.py.log",
    "18243 B",
    "20502 B",
    "102241 B",
    "23646 B",
    "logs/phase-shafix101-repro-hangsynth197.log",
    "logs/phase-shafix101-stat.log",
    "logs/phase-shafix101-seed.log",
    "logs/phase-shafix101-test-shafix101.log",
    "logs/phase-shafix101-postcleanup.log",
    "logs/phase-shafix101-cleanup.log",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live hangsynth197 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "ABSENT-in-flight",
    "GENUINE-FIX: none",
    "tmp/phase-shafix101/",
    "SHAFIX101-AUDIT.md",
    "scripts/test-shafix101.py",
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
    path = Path(arg) if arg else ROOT / "SHAFIX101-AUDIT.md"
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
    live("scripts/test-hangsynth197.py", "hangsynth197", fails, text)
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
