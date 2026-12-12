#!/usr/bin/env python3
"""test-shafix110.py — stdlib harness for SHAFIX110-AUDIT.md.
default validate SHAFIX110-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
HEALTH296 FAIL1 repro rc0 now per logs/phase-shafix110-repro-hangsynth218.log;
does NOT rerun test-hangsynth218.py).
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
    "scripts/test-hangsynth218.py",
    "acpi/HANGSYNTH218-AUDIT.md",
    "HEALTH296-AUDIT.md",
    "026ef168f671ea580af0f823b48f5d2f673b2926",
    "5cde681d6c1c01f8625ed87e625ce0d644ead12a",
    "5cde681 work: push331 record, status231, release232, health258, assets245, tmpimage233",
    "026ef16 work: push330 record, status230, release231, health257, assets244, tmpimage232",
    "PASS7 FAIL1 ABSENT4",
    "Traceback count 0",
    "logs/phase-health296-test-hangsynth218.py.log",
    "RESULT FAIL: 2 checks failed",
    "FAIL MISSING token: STOCKREADY60-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: STOCKSESS58-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "10341 B",
    "104473 B",
    "hangsynth218 TRANSIENT-RACE",
    "PERSISTENT-FAIL: none",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "logs/phase-shafix110-stat.log",
    "logs/phase-shafix110-repro-hangsynth218.log",
    "logs/phase-shafix110-evidence.log",
    "logs/phase-shafix110-seed.log",
    "logs/phase-shafix110-test-shafix110.log",
    "logs/phase-shafix110-postcleanup.log",
    "logs/phase-shafix110-cleanup.log",
    "tmp/phase-shafix110/",
    "SHAFIX110-AUDIT.md",
    "scripts/test-shafix110.py",
    "RESULT PASS",
]

REPRO = {
    "logs/phase-shafix110-repro-hangsynth218.log": [
        "snapshot-or-absent PRESENT: FUZZFIX2-AUDIT.md",
        "snapshot-or-absent PRESENT: RELEASE290-AUDIT.md",
        "RESULT PASS",
        "rc=0",
    ],
}

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX110-AUDIT.md"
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
    # repro rc0 as found (recorded log, no rerun of HEALTH296 FAIL harness)
    for rel, needles in REPRO.items():
        try:
            rtext = (ROOT / rel).read_text(errors="replace")
            ok = all(n in rtext for n in needles) and "FAIL" not in rtext
        except Exception as e:
            ok = False; rtext = f"unreadable: {e}"
        print(f"{'ok  ' if ok else 'FAIL'} repro {rel} rc=0-as-found RESULT_PASS={ok}")
        if not ok:
            fails.append(f"repro:{rel}")
            print(rtext[-1000:])
    # now-tokens present live in the completed audit (grep counts in evidence log)
    live = [
        ("acpi/HANGSYNTH218-AUDIT.md", "STOCKREADY60-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED"),
        ("acpi/HANGSYNTH218-AUDIT.md", "STOCKSESS58-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED"),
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
