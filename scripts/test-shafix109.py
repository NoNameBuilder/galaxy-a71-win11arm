#!/usr/bin/env python3
"""test-shafix109.py — stdlib harness for SHAFIX109-AUDIT.md.
default validate SHAFIX109-AUDIT.md (TRANSIENT-RACE-STOP-no-edit verdict,
both HEALTH295 FAIL2 harnesses repro rc0 now per logs/phase-shafix109-repro-*.log;
does NOT rerun test-hangsynth217.py / test-status230.py).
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
    "scripts/test-hangsynth217.py",
    "scripts/test-status230.py",
    "acpi/HANGSYNTH217-AUDIT.md",
    "STATUS230-AUDIT.md",
    "HEALTH295-AUDIT.md",
    "44ab9709d1d72e7c549d85a1fddbdb107a457a10",
    "026ef168f671ea580af0f823b48f5d2f673b2926",
    "026ef16 work: push330 record, status230, release231, health257, assets244, tmpimage232",
    "PASS8 FAIL2 ABSENT2",
    "Traceback count 0",
    "logs/phase-health295-test-hangsynth217.py.log",
    "logs/phase-health295-test-status230.py.log",
    "RESULT FAIL: 6 checks failed",
    "FAIL MISSING token: snapshot §0 only here, NOT a v217 delta row",
    "FAIL MISSING token: distinct_root_causes=9",
    "FAIL MISSING token: version folded STOCKREADY60 at v214",
    "FAIL MISSING token: version folded STOCKSESS58 at v214",
    "FAIL MISSING token: FUZZ2 effect",
    "FAIL MISSING token: FUZZFIX2 effect",
    "FAIL audit token missing: 'Flash STOP unchanged'",
    "FAIL audit token missing: 'scripts/test-release284.py'",
    "FAIL audit token missing: 'scripts/test-hangsynth215.py'",
    "RESULT FAIL (3 fails)",
    "54990 B",
    "58405 B",
    "17068 B",
    "17208 B",
    "99634 B",
    "hangsynth217 TRANSIENT-RACE",
    "status230 TRANSIENT-RACE",
    "PERSISTENT-FAIL: none",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "logs/phase-shafix109-repro-hangsynth217.log",
    "logs/phase-shafix109-repro-status230.log",
    "logs/phase-shafix109-evidence.log",
    "logs/phase-shafix109-seed.log",
    "logs/phase-shafix109-test-shafix109.log",
    "logs/phase-shafix109-postcleanup.log",
    "logs/phase-shafix109-cleanup.log",
    "tmp/phase-shafix109/",
    "SHAFIX109-AUDIT.md",
    "scripts/test-shafix109.py",
    "RESULT PASS",
]

REPRO = {
    "logs/phase-shafix109-repro-hangsynth217.log": [
        "snapshot-or-absent PRESENT: FUZZ2-AUDIT.md",
        "snapshot-or-absent PRESENT: FUZZFIX2-AUDIT.md",
        "snapshot-or-absent PRESENT: RELEASE288-AUDIT.md",
        "RESULT PASS",
        "rc=0",
    ],
    "logs/phase-shafix109-repro-status230.log": [
        "TESTGUIDE_LIVE stale_absent=1 8388608=3",
        "PHONE_LIVE lines=52 AP_YES=1",
        "BISECT_LIVE lines=543 AP_YES=1 STALE_ABSENT=0 META=1",
        "OUTCOME_LIVE lines=189 DROWS=1 N67108864=0",
        "PHOTO_LIVE lines=48 N67108864=0",
        "DL_CP_CSC_DXB1_COUNT=0",
        "RESULT PASS",
        "rc=0",
    ],
}

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX109-AUDIT.md"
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
    # repro rc0 as found (recorded logs, no rerun of either HEALTH295 FAIL harness)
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
    # now-tokens present live in the completed audits (grep counts in evidence log)
    live = [
        ("acpi/HANGSYNTH217-AUDIT.md", "distinct_root_causes=9"),
        ("acpi/HANGSYNTH217-AUDIT.md", "FUZZFIX2 effect"),
        ("STATUS230-AUDIT.md", "Flash STOP unchanged"),
        ("STATUS230-AUDIT.md", "scripts/test-release284.py"),
        ("STATUS230-AUDIT.md", "scripts/test-hangsynth215.py"),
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
