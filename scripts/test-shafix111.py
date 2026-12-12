#!/usr/bin/env python3
"""test-shafix111.py — stdlib harness for SHAFIX111-AUDIT.md.
default validate SHAFIX111-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH298 FAIL1 repro rc0 now per logs/phase-shafix111-repro-status232.log;
does NOT rerun test-status232.py).
<path> validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERDICT = "TRANSIENT-RACE-STOP-no-edit"
NEEDLES = [
    VERDICT,
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "GENUINE-FIX: none",
    "scripts/test-status232.py",
    "STATUS232-AUDIT.md",
    "HEALTH298-AUDIT.md",
    "5cde681d6c1c01f8625ed87e625ce0d644ead12a",
    "45f930a234a6776dfc14f185b738e604ccb5483a",
    "45f930a work: push332 record, status232, release233, health259, assets246, tmpimage234",
    "5cde681 work: push331 record, status231, release232, health258, assets245, tmpimage233",
    "PASS5 FAIL1 ABSENT6",
    "Traceback count 0",
    "logs/phase-health298-test-status232.py.log",
    "RESULT FAIL (50 fails)",
    "FAIL audit token missing: 'b66290756450194eda76a20b304e438bd7e4caad'",
    "FAIL audit token missing: 'work: push328 record, status228, release229, health255, assets242, tmpimage230'",
    "FAIL audit token missing: '89212'",
    "16728 B",
    "16831 B",
    "53336 B",
    "status232 TRANSIENT-RACE",
    "PERSISTENT-FAIL: none",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "logs/phase-shafix111-evidence.log",
    "logs/phase-shafix111-repro-status232.log",
    "logs/phase-shafix111-seed.log",
    "logs/phase-shafix111-test-shafix111.log",
    "logs/phase-shafix111-postcleanup.log",
    "logs/phase-shafix111-cleanup.log",
    "tmp/phase-shafix111/",
    "SHAFIX111-AUDIT.md",
    "scripts/test-shafix111.py",
    "RESULT PASS",
]

REPRO = {
    "logs/phase-shafix111-repro-status232.log": [
        "HEAD-at-turn 45f930a234a6776dfc14f185b738e604ccb5483a",
        "RESULT PASS",
        "rc=0",
    ],
}

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX111-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    if validate(text.replace(VERDICT, "TRANSIENT-RACE-STOP-no-ediX")):
        print("ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected")
    else:
        print("FAIL seed: flipped token accepted")
        fails.append("seed")
    for rel, needles in REPRO.items():
        try:
            rtext = (ROOT / rel).read_text(errors="replace")
            ok = all(n in rtext for n in needles) and "FAIL" not in rtext and "RESULT FAIL" not in rtext
        except Exception as e:
            ok = False; rtext = f"unreadable: {e}"
        print(f"{'ok  ' if ok else 'FAIL'} repro {rel} rc=0-as-found RESULT_PASS={ok}")
        if not ok:
            fails.append(f"repro:{rel}")
            print(rtext[-1000:])
    live = [
        ("STATUS232-AUDIT.md", "5cde681d6c1c01f8625ed87e625ce0d644ead12a"),
        ("STATUS232-AUDIT.md", "CLAIMS: 13"),
    ]
    for rel, tok in live:
        try:
            ok = tok in (ROOT / rel).read_text(errors="replace")
        except Exception:
            ok = False
        print(f"{'ok  ' if ok else 'FAIL'} live token {tok[:40]} in {rel} = {ok}")
        if not ok:
            fails.append(f"live:{rel}:{tok}")
    print("PASS" if not fails else "FAIL")
    print("RESULT PASS" if not fails else "RESULT FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
