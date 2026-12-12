#!/usr/bin/env python3
"""HEALTH240 harness. Stdlib only, text tokens only.

default   validate HEALTH240-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 5",
    "FAIL-STATE: 2",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 5",
    "TOTAL: 13",
    "c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (2): scripts/test-hangsynth178.py, scripts/test-status192.py",
    "FAIL-STATE harnesses (2): scripts/test-hangsynth178.py, scripts/test-status192.py",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (5): scripts/test-push291.py, scripts/test-push292.py, scripts/test-release222.py, scripts/test-assets249.py, scripts/test-tmpimage260.py",
    "PASS harnesses (5): scripts/test-health239.py, scripts/test-health238.py, scripts/test-shafix94.py, scripts/test-devsess46.py, scripts/test-safety1.py",
    "PASS9 FAIL0 ABSENT3",
    "PASS5 FAIL2 ABSENT5",
    "PASS5/FAIL2/ABSENT5-push291,push292,release222,assets249,tmpimage260",
    "PASS9/FAIL0/ABSENT3-push290,push291,hangsynth178",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH239 HEAD efb36023→c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c PASS9/ABSENT3",
    "BLOCKED phone/audit absent: phone=/home/signalss/galaxy-a71-win11arm/PHONE-READY.md audit=/home/signalss/galaxy-a71-win11arm/PHONEREADY45-AUDIT.md",
    "ok  live phoneready45 PASS-live rc=0 PASS=True",
    "RESULT passes=209 fails=0 scratch_absent=True",
    "RESULT FAIL: 1 checks failed",
    "FAIL MISSING token: e49d1e39c00f724de7ab3d487144a3ec11a6e409",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 100 checks",
    "RESULT PASS",
    "RESULT FAIL: 9 checks failed",
    "FAIL MISSING token: b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a",
    "FAIL MISSING token: out/Mu-a71-boot12-fd12.img",
    "FAIL MISSING token: MemoryProtectionSupport.c(529)",
    "FAIL MISSING token: Gcd.c(2791)",
    "RESULT FAIL (3 fails)",
    "FAIL audit token missing: 'scripts/test-phoneready45.py'",
    "FAIL audit token missing: 'scripts/test-push287.py'",
    "FAIL audit token missing: 'scripts/test-tmpimage258.py'",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push291.py absent at turn",
    "ABSENT-SKIP scripts/test-push292.py absent at turn",
    "ABSENT-SKIP scripts/test-release222.py absent at turn",
    "ABSENT-SKIP scripts/test-assets249.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage260.py absent at turn",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped count PASS: 9->8 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS192/RELEASE222/HANGSYNTH178/ASSETS249/TMPIMAGE260/DEVSESS46/PUSH290",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health239.py",
    "scripts/test-health238.py",
    "scripts/test-push291.py",
    "scripts/test-push292.py",
    "scripts/test-shafix94.py",
    "scripts/test-devsess46.py",
    "scripts/test-hangsynth178.py",
    "scripts/test-release222.py",
    "scripts/test-assets249.py",
    "scripts/test-tmpimage260.py",
    "scripts/test-status192.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH239-AUDIT.md",
    "HEALTH238-AUDIT.md",
    "PUSH291-AUDIT.md",
    "PUSH292-AUDIT.md",
    "SHAFIX94-AUDIT.md",
    "DEVSESS46-AUDIT.md",
    "HANGSYNTH178-AUDIT.md",
    "RELEASE222-AUDIT.md",
    "ASSETS249-AUDIT.md",
    "TMPIMAGE260-AUDIT.md",
    "STATUS192-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH240-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 5", "PASS: 4")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 5->4 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
