#!/usr/bin/env python3
"""HEALTH277 harness. Stdlib only, text tokens only.

default   validate HEALTH277-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 4",
    "FAIL: 2",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 6",
    "TOTAL: 13",
    "7564aa7ec437ca04f751583c3fcf84a77c224c98",
    "451ba728982b6820e2fc14e4eb093ed23d8ac89c",
    "2dd786ee093cd00cbae83662243f9d1343ab0442",
    "51b5981fc18f32f29436e2dc46e14815040d69a4",
    "62d86e9520239bfe2eca67df3c2bf5b4b7cf298c",
    "e3a889c3ea8739e3022764b65fe7e9b6d64bb15f",
    "5a3fd42a9b6881da75b1e794daf1f53ade8be223",
    "7fe8a5e2a3f1c98255cf861d20526f6ed666fa51",
    "675777aca4a5e95bbbb20a860ea43317ce3c2fcd",
    "084b8602c93b7afb3c05d294901737e15c15b150",
    "b05a20147283bc93b26ea093abdf3135f4655439",
    "954e2cfba64019f82c70ec0ead31e60fdf25ffc0",
    "c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea",
    "23b1aab30056216d645b9d2b0308b74334e4c622",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL harnesses (2): scripts/test-hangsynth203.py, scripts/test-release265.py",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (6): scripts/test-push315.py, scripts/test-push316.py, scripts/test-photorec53.py, scripts/test-assets288.py, scripts/test-tmpimage304.py, scripts/test-status217.py",
    "PASS harnesses (4): scripts/test-health276.py, scripts/test-health275.py, scripts/test-shafix102.py, scripts/test-safety1.py",
    "PASS5 FAIL1 ABSENT6",
    "PASS7 FAIL0 ABSENT5",
    "PASS6 FAIL0 ABSENT6",
    "PASS10 FAIL0 ABSENT2",
    "PASS4 FAIL2 ABSENT6",
    "PASS9 FAIL0 ABSENT3",
    "PASS8 FAIL1 ABSENT3",
    "PASS7/FAIL0/ABSENT5",
    "PASS6/FAIL0/ABSENT6",
    "PASS10/FAIL0/ABSENT2",
    "PASS4/FAIL2/ABSENT6",
    "PASS9/FAIL0/ABSENT3",
    "PASS8/FAIL1/ABSENT3",
    "PASS4/FAIL2/ABSENT6-push315,push316,photorec53,assets288,tmpimage304,status217",
    "PASS10/FAIL0/ABSENT2-push315,tmpimage303",
    "PASS6/FAIL0/ABSENT6-push314,push315,hangsynth202,assets287,tmpimage302,status216",
    "PASS7/FAIL0/ABSENT5-push313,push314,release262,assets285,status215",
    "PASS7/FAIL0/ABSENT5-push311,push312,release257,assets281,status212",
    "PASS5/FAIL1/ABSENT6-push309,push310,devsess53,release255,assets278,tmpimage293",
    "PASS10/FAIL0/ABSENT2-push308,push309",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH276 HEAD 451ba728982b6820e2fc14e4eb093ed23d8ac89c stable PASS10/ABSENT2; actual start governs.",
    "HEALTH275 HEAD 2dd786ee093cd00cbae83662243f9d1343ab0442 stable PASS6/ABSENT6; actual start governs.",
    "HEALTH274 HEAD 2dd786ee093cd00cbae83662243f9d1343ab0442 stable PASS7/ABSENT5; actual start governs.",
    "HEALTH273 HEAD 51b5981fc18f32f29436e2dc46e14815040d69a4 stable PASS8/FAIL1/ABSENT3; actual start governs.",
    "HEALTH272 HEAD 51b5981fc18f32f29436e2dc46e14815040d69a4 stable PASS9/ABSENT3; actual start governs.",
    "HEALTH271 HEAD e3a889c3ea8739e3022764b65fe7e9b6d64bb15f stable PASS7/ABSENT5; actual start governs",
    "HEALTH270 HEAD 5a3fd42a9b6881da75b1e794daf1f53ade8be223 stable PASS7/ABSENT5; actual start governs",
    "HEALTH269 HEAD 7fe8a5e2a3f1c98255cf861d20526f6ed666fa51 stable PASS5/FAIL1/ABSENT6; actual start governs",
    "HEALTH268 HEAD 7fe8a5e2a3f1c98255cf861d20526f6ed666fa51 stable PASS7/ABSENT5; actual start governs",
    "HEALTH267 HEAD 675777aca4a5e95bbbb20a860ea43317ce3c2fcd stable PASS10/ABSENT2; actual start governs.",
    "HEALTH266 HEAD 084b8602c93b7afb3c05d294901737e15c15b150 stable PASS7/FAIL1/ABSENT4; actual start governs.",
    "HEALTH265 HEAD 084b8602c93b7afb3c05d294901737e15c15b150 stable PASS7/ABSENT5; actual start governs.",
    "HEALTH264 HEAD b05a20147283bc93b26ea093abdf3135f4655439 stable PASS9/ABSENT3; actual start governs.",
    "HEALTH263 HEAD b05a20147283bc93b26ea093abdf3135f4655439 stable PASS8/ABSENT4; actual start governs.",
    "HEALTH262 HEAD 23b1aab30056216d645b9d2b0308b74334e4c622 stable PASS6/ABSENT6; actual start governs.",
    "HEALTH261 HEAD start/sweep-end c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea, final cleanup 23b1aab30056216d645b9d2b0308b74334e4c622 external move PASS8/ABSENT4; actual start governs.",
    "ok  live hangsynth200 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT PASS: 0 failure(s), 58 checks",
    "RESULT PASS: 0 failure(s), 63 checks",
    "RESULT PASS: 0 failure(s), 99 checks",
    "RESULT PASS: 0 failure(s), 65 checks",
    "RESULT PASS",
    "PASS remote-eq-HEAD remote=451ba728982b6820e2fc14e4eb093ed23d8ac89c HEAD=451ba728982b6820e2fc14e4eb093ed23d8ac89c COMMIT=451ba728982b6820e2fc14e4eb093ed23d8ac89c",
    "PASS remote-eq-HEAD remote=7fe8a5e2a3f1c98255cf861d20526f6ed666fa51 HEAD=7fe8a5e2a3f1c98255cf861d20526f6ed666fa51 COMMIT=7fe8a5e2a3f1c98255cf861d20526f6ed666fa51",
    "OVERALL PASS (0 fail)",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push315.py absent at turn",
    "ABSENT-SKIP scripts/test-push316.py absent at turn",
    "ABSENT-SKIP scripts/test-photorec53.py absent at turn",
    "ABSENT-SKIP scripts/test-assets288.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage304.py absent at turn",
    "ABSENT-SKIP scripts/test-status217.py absent at turn",
    "FAIL MISSING token: 6320 B",
    "FAIL MISSING token: 11389 B",
    "FAIL MISSING token: 30397 B",
    "FAIL MISSING token: 14532 B",
    "FAIL MISSING token: tmp/phase-hangsynth201",
    "RESULT FAIL: 5 checks failed",
    "FAIL  token 'test-release264' present",
    "FAIL  token 'RELEASE263' present",
    "FAIL  token 'DEVSESS53' present",
    "FAIL  token 'PITGATE51' present",
    "RESULT FAIL: 4 checks failed",
    "FAIL audit token missing: 'v0.1.0-alpha-309-g084b860'",
    "FAIL audit token missing: 'UNCHANGED: 11'",
    "RESULT FAIL (11 fails)",
    "RESULT FAIL: 34 checks failed",
    "FAIL MISSING token: PHOTOREC50-or-absent",
    "ok   seed: flipped count PASS: 4->3 rejected",
    "ok   seed: flipped count PASS: 10->9 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected",
    "ok   seed: flipped CP-PRESENT: NO token rejected",
    "STATUS217/RELEASE265/HANGSYNTH203/ASSETS288/TMPIMAGE304/PHOTOREC53/PUSH315",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health276.py",
    "scripts/test-health275.py",
    "scripts/test-push315.py",
    "scripts/test-push316.py",
    "scripts/test-shafix102.py",
    "scripts/test-photorec53.py",
    "scripts/test-hangsynth203.py",
    "scripts/test-release265.py",
    "scripts/test-assets288.py",
    "scripts/test-tmpimage304.py",
    "scripts/test-status217.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH276-AUDIT.md",
    "HEALTH275-AUDIT.md",
    "PUSH315-AUDIT.md",
    "PUSH316-AUDIT.md",
    "SHAFIX102-AUDIT.md",
    "PHOTOREC53-AUDIT.md",
    "HANGSYNTH203-AUDIT.md",
    "RELEASE265-AUDIT.md",
    "ASSETS288-AUDIT.md",
    "TMPIMAGE304-AUDIT.md",
    "STATUS217-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH277-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 4", "PASS: 3")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 4->3 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
