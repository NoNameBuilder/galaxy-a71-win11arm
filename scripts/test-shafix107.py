#!/usr/bin/env python3
"""test-shafix107.py — stdlib harness for SHAFIX107-AUDIT.md.
default validate SHAFIX107-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH282 hangsynth207 rc1 lines verbatim, HEAD, sizes)
+ run scripts/test-hangsynth207.py live expecting rc0 PASS
(or ABSENT-in-flight stated).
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
    "`scripts/test-hangsynth207.py`: TRANSIENT-RACE-STOP-no-edit",
    "scripts/test-hangsynth207.py",
    "HEALTH282-AUDIT.md",
    "HANGSYNTH207-AUDIT.md",
    "acpi/HANGSYNTH207-AUDIT.md",
    "PASS9 FAIL1 ABSENT2",
    "PASS9/FAIL1/ABSENT2",
    "48c32e66559a0783056b7e75e84bec406b473792",
    "f48f69eda5f0bd8bddb9b263b6a54e5e35b54096",
    "Traceback count: 0",
    "RESULT FAIL: 19 checks failed",
    "FAIL MISSING token: PITGATE52-or-absent",
    "FAIL MISSING token: DEVSESS55-or-absent",
    "FAIL MISSING token: STOCKREADY57-or-absent",
    "FAIL MISSING token: STOCKSESS56-or-absent",
    "FAIL MISSING token: versions folded PITGATE52-at-v206+DEVSESS55-at-v206",
    "FAIL MISSING token: version folded PITGATE51 at v203",
    "FAIL MISSING token: version folded DEVSESS54 at v203",
    "FAIL MISSING token: 8097 B",
    "FAIL MISSING token: 6881 B",
    "FAIL MISSING token: mtime_ns=1797012606081462440",
    "FAIL MISSING token: test-stockready57.py",
    "FAIL MISSING token: 6438 B",
    "FAIL MISSING token: RELEASE269-AUDIT.md",
    "FAIL MISSING token: test-release264.py",
    "FAIL MISSING token: 6458 B",
    "FAIL MISSING token: 11709 B",
    "FAIL MISSING token: test-pitgate51.py",
    "FAIL MISSING token: test-devsess54.py",
    "FAIL MISSING token: count 5 `STALE`",
    "logs/phase-health282-test-hangsynth207.log",
    "14706 B",
    "14688 B",
    "67949 B",
    "23701 B",
    "RESULT PASS",
    "rc=0",
    "rc=1",
    "ok  live hangsynth207 PASS-live rc=0 PASS=True",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "successor/status recheck",
    "ABSENT-in-flight",
    "GENUINE-FIX: none",
    "tmp/phase-shafix107/",
    "SHAFIX107-AUDIT.md",
    "scripts/test-shafix107.py",
    "logs/phase-shafix107-repro.log",
    "logs/phase-shafix107-stat.log",
    "logs/phase-shafix107-seed.log",
    "logs/phase-shafix107-test-shafix107.log",
    "logs/phase-shafix107-postcleanup.log",
    "logs/phase-shafix107-cleanup.log",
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
    path = Path(arg) if arg else ROOT / "SHAFIX107-AUDIT.md"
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
    live("scripts/test-hangsynth207.py", "hangsynth207", fails, text)
    print("PASS" if not fails else "FAIL")
    print("RESULT PASS" if not fails else "RESULT FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
