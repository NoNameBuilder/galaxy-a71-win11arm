#!/usr/bin/env python3
"""HEALTH291 harness. Stdlib only, text tokens only.

default   validate HEALTH291-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    'PASS: 10',
    'FAIL: 0',
    'FAIL-STATE: 0',
    'OBSOLETE-BY-DESIGN: 0',
    'TRANSIENT-RACE: 0',
    'SUPERSEDED-BY-FUZZFIX1: 0',
    'ENV: 0',
    'ABSENT: 2',
    'TOTAL: 13',
    'a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2',
    '9edaaec91712d04cab09b27cff78703a10d0553f',
    'ae218326a120ab0f988219b8033d9b9945cfd6e2',
    '7e180a82417c24bff539a6f5d1c60d70e83d09c8',
    '6c13e0a8b84fbf0df949b245a05cc0a40f798135',
    '2093a462536e7c0b38b2ed21b71738c9fe4962f7',
    'f48f69eda5f0bd8bddb9b263b6a54e5e35b54096',
    '1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48',
    '6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057',
    'ABSENT-SKIP',
    'OBSOLETE-BY-DESIGN',
    'FAIL harnesses (0): (none)',
    'FAIL-STATE harnesses (0): (none)',
    'TRANSIENT-RACE harnesses (0): (none)',
    'SUPERSEDED-BY-FUZZFIX1 harnesses (0): (none)',
    'ABSENT harnesses (2): scripts/test-push326.py, scripts/test-fuzz2.py',
    'PASS harnesses (10): scripts/test-health290.py, scripts/test-health289.py, scripts/test-push325.py, scripts/test-fuzzfix1.py, scripts/test-hangsynth214.py, scripts/test-release283.py, scripts/test-assets304.py, scripts/test-tmpimage322.py, scripts/test-status226.py, scripts/test-safety1.py',
    'PASS9 FAIL0 ABSENT3',
    'PASS7 FAIL1 ABSENT4',
    'PASS8 FAIL0 ABSENT4',
    'PASS7 FAIL0 ABSENT5',
    'PASS10 FAIL0 ABSENT2',
    'PASS9/FAIL0/ABSENT3',
    'PASS7/FAIL0/ABSENT5',
    'PASS7/FAIL1/ABSENT4',
    'PASS10/FAIL0/ABSENT2-push326,fuzz2',
    'PASS7/FAIL0/ABSENT5-push325,push326,fuzzfix1,release282,assets303',
    'PASS9/FAIL0/ABSENT3-push324,push325,status224',
    'PASS7/FAIL0/ABSENT5-push324,push325,fuzz1,hangsynth212,assets301',
    'PASS9/FAIL0/ABSENT3-push324,assets300,status223',
    'PASS9/FAIL0/ABSENT3-push323,release277,status222',
    'PASS7/FAIL1/ABSENT4-push322,hangsynth210,release276,tmpimage314',
    'PASS8/FAIL0/ABSENT4-push321,push322,hangsynth209,assets296',
    'push remote-eq-HEAD lag = TRANSIENT-RACE class',
    'Push harnesses pinning OLD checker sha 1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48 FAIL after FUZZFIX1 new sha 6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057 = SUPERSEDED-BY-FUZZFIX1 class',
    'Checker-sha pin change from FUZZFIX1 (if landed) = state as SUPERSEDED-BY-FUZZFIX1 class if push harnesses fail on old pin, quote.',
    'SHAFIX verdict expected superseded-no-edit-pin-update',
    'Verdict: SUPERSEDED-BY-CLEANUP-STOP-no-edit',
    'SUPERSEDED-BY-CLEANUP',
    'SHAFIX108 assets297 SUPERSEDED-BY-CLEANUP-STOP-no-edit trio deleted by user order',
    'Verdict: TRANSIENT-RACE-STOP-no-edit',
    'HEALTH290 HEAD ae218326a120ab0f988219b8033d9b9945cfd6e2 endprobe same cleanup a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2 PASS7 FAIL0 ABSENT5; actual start governs.',
    'HEALTH289 HEAD ae218326a120ab0f988219b8033d9b9945cfd6e2 stable PASS7 FAIL0 ABSENT5; actual start governs.',
    'HEALTH288 HEAD start 7e180a82417c24bff539a6f5d1c60d70e83d09c8 end ae218326a120ab0f988219b8033d9b9945cfd6e2 PASS9 FAIL0 ABSENT3; actual start governs.',
    'HEALTH287 HEAD 7e180a82417c24bff539a6f5d1c60d70e83d09c8 stable PASS7 FAIL0 ABSENT5; actual start governs.',
    'HEALTH286 HEAD 7e180a82417c24bff539a6f5d1c60d70e83d09c8 stable PASS9 FAIL0 ABSENT3; actual start governs.',
    'HEALTH285 HEAD 6c13e0a8b84fbf0df949b245a05cc0a40f798135 stable PASS9 FAIL0 ABSENT3; actual start governs.',
    'HEALTH284 HEAD 2093a462536e7c0b38b2ed21b71738c9fe4962f7 stable PASS7 FAIL1 ABSENT4; actual start governs.',
    'HEALTH283 HEAD start f48f69eda5f0bd8bddb9b263b6a54e5e35b54096 sweep-end 2093a462536e7c0b38b2ed21b71738c9fe4962f7 PASS8 FAIL0 ABSENT4; actual start governs.',
    'ok  live hangsynth207 PASS-live rc=0 PASS=True',
    'ok   repro assets297 rc=1-as-found RESULT_FAIL_live=True',
    'ok   seed(internal): flipped pit_cases=120->119 rejected',
    'RESULT PASS: 0 failure(s), 43 checks',
    'RESULT passes=88 fails=0 scratch_absent=True',
    'RESULT PASS',
    'RESULT FAIL live',
    'RESULT FAIL: 19 checks failed',
    'PASS remote-eq-HEAD remote=a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2 HEAD=a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2 COMMIT=a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2',
    'PASS remote-eq-HEAD remote=7e180a82417c24bff539a6f5d1c60d70e83d09c8 HEAD=7e180a82417c24bff539a6f5d1c60d70e83d09c8 COMMIT=7e180a82417c24bff539a6f5d1c60d70e83d09c8',
    'OVERALL PASS (0 fail)',
    'OVERALL PASS',
    'PASS',
    'Traceback count: 0',
    'PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 0 STALE_CANDIDATE_COUNT 0 231431 TRIO_ABSENT True',
    'PASS PHASE_DIRS_EXCL_OWN 1 NONZERO_PHASE_DIRS_LIVE 1 ZERO_PHASE_DIRS_LIVE 0 STALE_CANDIDATE_COUNT 0 11712 TRIO_ABSENT True',
    'PASS checker-sha-git-show-HEAD 6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057',
    'ok   live checker sha256=6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057',
    'ABSENT-SKIP scripts/test-push326.py absent at turn',
    'ABSENT-SKIP scripts/test-fuzz2.py absent at turn',
    'ABSENT-SKIP scripts/test-push325.py absent at turn',
    'ABSENT-SKIP scripts/test-fuzzfix1.py absent at turn',
    'ABSENT-SKIP scripts/test-release282.py absent at turn',
    'ABSENT-SKIP scripts/test-assets303.py absent at turn',
    'ABSENT-SKIP scripts/test-release281.py absent at turn',
    'ABSENT-SKIP scripts/test-hangsynth213.py absent at turn',
    'ABSENT-SKIP scripts/test-push324.py absent at turn',
    'ABSENT-SKIP scripts/test-fuzz1.py absent at turn',
    'ABSENT-SKIP scripts/test-hangsynth212.py absent at turn',
    'ABSENT-SKIP scripts/test-assets301.py absent at turn',
    'ABSENT-SKIP scripts/test-status224.py absent at turn',
    'ABSENT-SKIP scripts/test-push323.py absent at turn',
    'ABSENT-SKIP scripts/test-release277.py absent at turn',
    'ABSENT-SKIP scripts/test-status222.py absent at turn',
    'ok   seed: flipped count PASS: 9->8 rejected',
    'ok   seed: flipped count PASS: 7->6 rejected',
    'ok   seed: flipped count PASS: 8->7 rejected',
    'ok   seed: flipped count PASS: 10->9 rejected',
    'ok   seed: flipped token SUPERSEDED-BY-CLEANUP-STOP-no-edit->SUPERSEDED-BY-CLEANUP-STOP-no-ediX rejected',
    'ok   seed: flipped token 329b31ec->329b31XX rejected',
    'STATUS226/RELEASE283/HANGSYNTH214/ASSETS304/TMPIMAGE322/FUZZ2/PUSH325',
    'EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33',
    'Never run/create test-outcome4.py',
    'scripts/test-health290.py',
    'scripts/test-health289.py',
    'scripts/test-push325.py',
    'scripts/test-push326.py',
    'scripts/test-fuzzfix1.py',
    'scripts/test-fuzz2.py',
    'scripts/test-hangsynth214.py',
    'scripts/test-release283.py',
    'scripts/test-assets304.py',
    'scripts/test-tmpimage322.py',
    'scripts/test-status226.py',
    'scripts/test-safety1.py',
    'scripts/test-shafix71.py',
    'scripts/test-guide35.py',
    'outcome4',
    'scripts/test-specx2.py',
    'scripts/test-guide33.py',
    'HEALTH290-AUDIT.md',
    'HEALTH289-AUDIT.md',
    'PUSH325-AUDIT.md',
    'PUSH326-AUDIT.md',
    'FUZZFIX1-AUDIT.md',
    'FUZZ2-AUDIT.md',
    'HANGSYNTH214-AUDIT.md',
    'RELEASE283-AUDIT.md',
    'ASSETS304-AUDIT.md',
    'TMPIMAGE322-AUDIT.md',
    'STATUS226-AUDIT.md',
    'SAFETY1-AUDIT.md',
    'SHAFIX71-AUDIT.md',
    'FAIL MISSING token: PITGATE52-or-absent',
    'FAIL MISSING token: DEVSESS55-or-absent',
    'FAIL MISSING token: STOCKREADY57-or-absent',
    'FAIL MISSING token: STOCKSESS56-or-absent',
    'FAIL MISSING token: versions folded PITGATE52-at-v206+DEVSESS55-at-v206',
    'FAIL MISSING token: version folded PITGATE51 at v203',
    'FAIL MISSING token: version folded DEVSESS54 at v203',
    'FAIL MISSING token: 8097 B',
    'FAIL MISSING token: 6881 B',
    'FAIL MISSING token: mtime_ns=1797012606081462440',
    'FAIL MISSING token: test-stockready57.py',
    'FAIL MISSING token: 6438 B',
    'FAIL MISSING token: RELEASE269-AUDIT.md',
    'FAIL MISSING token: test-release264.py',
    'FAIL MISSING token: 6458 B',
    'FAIL MISSING token: 11709 B',
    'FAIL MISSING token: test-pitgate51.py',
    'FAIL MISSING token: test-devsess54.py',
    'FAIL MISSING token: count 5 STALE',
    'FAIL MISSING token: PHOTO-STALE',
    'FAIL MISSING token: RELEASE264 effect',
    'FAIL MISSING token: SPEC-STALE',
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH291-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 10", "PASS: 9")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 10->9 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
