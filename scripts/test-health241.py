#!/usr/bin/env python3
"""HEALTH241 harness. Stdlib only, text tokens only.

default   validate HEALTH241-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 8",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 4",
    "TOTAL: 13",
    "1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5",
    "c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (0): (none)",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (4): scripts/test-push291.py, scripts/test-push292.py, scripts/test-assets251.py, scripts/test-tmpimage262.py",
    "PASS harnesses (8): scripts/test-health240.py, scripts/test-health239.py, scripts/test-shafix95.py, scripts/test-stockready49.py, scripts/test-hangsynth179.py, scripts/test-release223.py, scripts/test-status193.py, scripts/test-safety1.py",
    "PASS5 FAIL2 ABSENT5",
    "PASS8 FAIL0 ABSENT4",
    "PASS8/FAIL0/ABSENT4-push291,push292,assets251,tmpimage262",
    "PASS5/FAIL2/ABSENT5-push291,push292,release222,assets249,tmpimage260",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH240 HEAD c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c→1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5 PASS5/FAIL2/ABSENT5",
    "HEALTH240 hangsynth178+status192 FAILs TRANSIENT-RACE per SHAFIX95 rc0 now",
    "ok  live hangsynth178 PASS-live rc=0 PASS=True",
    "ok  live status192 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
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
    "ABSENT-SKIP scripts/test-assets251.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage262.py absent at turn",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped count PASS: 9->8 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "STATUS193/RELEASE223/HANGSYNTH179/ASSETS251/TMPIMAGE262/STOCKREADY49/PUSH291",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health240.py",
    "scripts/test-health239.py",
    "scripts/test-push291.py",
    "scripts/test-push292.py",
    "scripts/test-shafix95.py",
    "scripts/test-stockready49.py",
    "scripts/test-hangsynth179.py",
    "scripts/test-release223.py",
    "scripts/test-assets251.py",
    "scripts/test-tmpimage262.py",
    "scripts/test-status193.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH240-AUDIT.md",
    "HEALTH239-AUDIT.md",
    "PUSH291-AUDIT.md",
    "PUSH292-AUDIT.md",
    "SHAFIX95-AUDIT.md",
    "STOCKREADY49-AUDIT.md",
    "HANGSYNTH179-AUDIT.md",
    "RELEASE223-AUDIT.md",
    "ASSETS251-AUDIT.md",
    "TMPIMAGE262-AUDIT.md",
    "STATUS193-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH241-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 8", "PASS: 7")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 8->7 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
