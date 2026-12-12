#!/usr/bin/env python3
"""HEALTH269 harness. Stdlib only, text tokens only.

default   validate HEALTH269-AUDIT.md counts/HEAD/harness names.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "PASS: 5",
    "FAIL: 1",
    "FAIL-STATE: 0",
    "OBSOLETE-BY-DESIGN: 0",
    "TRANSIENT-RACE: 0",
    "ENV: 0",
    "ABSENT: 6",
    "TOTAL: 13",
    "7fe8a5e2a3f1c98255cf861d20526f6ed666fa51",
    "675777aca4a5e95bbbb20a860ea43317ce3c2fcd",
    "084b8602c93b7afb3c05d294901737e15c15b150",
    "b05a20147283bc93b26ea093abdf3135f4655439",
    "954e2cfba64019f82c70ec0ead31e60fdf25ffc0",
    "c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea",
    "23b1aab30056216d645b9d2b0308b74334e4c622",
    "ABSENT-SKIP",
    "OBSOLETE-BY-DESIGN",
    "FAIL-STATE harnesses (0): (none)",
    "TRANSIENT-RACE harnesses (0): (none)",
    "ABSENT harnesses (6): scripts/test-push309.py, scripts/test-push310.py, scripts/test-devsess53.py, scripts/test-release255.py, scripts/test-assets278.py, scripts/test-tmpimage293.py",
    "PASS harnesses (5): scripts/test-health268.py, scripts/test-health267.py, scripts/test-shafix100.py, scripts/test-status210.py, scripts/test-safety1.py",
    "FAIL harnesses (1): scripts/test-hangsynth197.py",
    "PASS7 FAIL0 ABSENT5",
    "PASS5 FAIL1 ABSENT6",
    "PASS10 FAIL0 ABSENT2",
    "PASS7/FAIL0/ABSENT5",
    "PASS7/FAIL0/ABSENT5-push309,hangsynth197,release254,tmpimage292,status210",
    "PASS5/FAIL1/ABSENT6-push309,push310,devsess53,release255,assets278,tmpimage293",
    "PASS7/FAIL0/ABSENT5-push309,hangsynth197,release254,tmpimage292,status210",
    "PASS5/FAIL1/ABSENT6-push309,push310,devsess53,release255,assets278,tmpimage293",
    "push remote-eq-HEAD lag = TRANSIENT-RACE class",
    "Verdict: TRANSIENT-RACE-STOP-no-edit",
    "HEALTH268 HEAD 7fe8a5e2a3f1c98255cf861d20526f6ed666fa51 stable PASS7/ABSENT5; actual start governs",
    "5a3fd42a9b6881da75b1e794daf1f53ade8be223",
    "HEALTH268 HEAD start 7fe8a5e2a3f1c98255cf861d20526f6ed666fa51 sweep-end same, final cleanup same (HEALTH268 PASS7 FAIL0 ABSENT5)",
    "HEALTH267 HEAD start 675777aca4a5e95bbbb20a860ea43317ce3c2fcd",
    "HEALTH266 HEAD 084b8602c93b7afb3c05d294901737e15c15b150 stable PASS7/FAIL1/ABSENT4; actual start governs",
    "HEALTH265 HEAD 084b8602c93b7afb3c05d294901737e15c15b150 stable PASS7/ABSENT5; actual start governs",
    "HEALTH264 HEAD b05a20147283bc93b26ea093abdf3135f4655439 stable PASS9/ABSENT3; actual start governs",
    "HEALTH263 HEAD b05a20147283bc93b26ea093abdf3135f4655439 stable PASS8/ABSENT4; actual start governs",
    "HEALTH262 HEAD 23b1aab30056216d645b9d2b0308b74334e4c622 stable PASS6/ABSENT6; actual start governs",
    "HEALTH261 HEAD start c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea",
    "HEALTH261 HEAD start/sweep-end c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea, final cleanup 23b1aab30056216d645b9d2b0308b74334e4c622 external move PASS8/ABSENT4; actual start governs",
    "ok  live status208 PASS-live rc=0 PASS=True",
    "ok  live hangsynth190 PASS-live rc=0 PASS=True",
    "ok  live release243 PASS-live rc=0 PASS=True",
    "ok  live assets260 PASS-live rc=0 PASS=True",
    "ok  live assets254 PASS-live rc=0 PASS=True",
    "ok  live status194 PASS-live rc=0 PASS=True",
    "RESULT PASS: 0 failure(s), 43 checks",
    "RESULT passes=86 fails=0 scratch_absent=True",
    "OVERALL PASS",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356",
    "PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356",
    "RESULT PASS",
    "PASS remote-eq-HEAD remote=7fe8a5e2a3f1c98255cf861d20526f6ed666fa51 HEAD=7fe8a5e2a3f1c98255cf861d20526f6ed666fa51 COMMIT=7fe8a5e2a3f1c98255cf861d20526f6ed666fa51",
    "PASS remote-eq-HEAD remote=084b8602c93b7afb3c05d294901737e15c15b150 HEAD=084b8602c93b7afb3c05d294901737e15c15b150 COMMIT=084b8602c93b7afb3c05d294901737e15c15b150",
    "PASS remote-eq-HEAD remote=c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea HEAD=c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea COMMIT=c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea",
    "PASS remote-eq-HEAD remote=23b1aab30056216d645b9d2b0308b74334e4c622 HEAD=23b1aab30056216d645b9d2b0308b74334e4c622 COMMIT=23b1aab30056216d645b9d2b0308b74334e4c622",
    "OVERALL PASS (0 fail)",
    "PASS",
    "Traceback count: 0",
    "ABSENT-SKIP scripts/test-push309.py absent at turn",
    "ABSENT-SKIP scripts/test-push310.py absent at turn",
    "ABSENT-SKIP scripts/test-devsess53.py absent at turn",
    "ABSENT-SKIP scripts/test-release255.py absent at turn",
    "ABSENT-SKIP scripts/test-assets278.py absent at turn",
    "ABSENT-SKIP scripts/test-tmpimage293.py absent at turn",
    "FAIL audit token missing: 'v0.1.0-alpha-309-g084b860'",
    "FAIL audit token missing: 'UNCHANGED: 11'",
    "FAIL audit token missing: 'ls-remote origin HEAD = 084b8602c93b7afb3c05d294901737e15c15b150'",
    "FAIL audit token missing: '6472187904'",
    "FAIL audit token missing: '-969732096'",
    "FAIL audit token missing: '-20525056'",
    "FAIL audit token missing: '7838832260'",
    "FAIL audit token missing: '396912260'",
    "FAIL audit token missing: '4533'",
    "FAIL audit token missing: '10592'",
    "FAIL audit token missing: 'token form as found `084b8602`'",
    "RESULT FAIL (11 fails)",
    "RESULT FAIL: 9 checks failed",
    "FAIL MISSING token: PHOTOREC46-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: PHONEREADY48-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
    "FAIL MISSING token: OUTCOME-CURRENT",
    "FAIL MISSING token: 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
    "FAIL MISSING token: CHANGED: 0",
    "FAIL MISSING token: UNCHANGED: 7",
    "FAIL MISSING token: 8472 B",
    "FAIL MISSING token: 7047 B",
    "FAIL MISSING token: logs/phase-devsess49-*",
    "RESULT BLOCKED (audit missing)",
    "IndentationError: expected an indented block after 'for' statement on line 29",
    "ok   seed: flipped count PASS: 7->6 rejected",
    "ok   seed: flipped count PASS: 10->9 rejected",
    "ok   seed: flipped count PASS: 9->8 rejected",
    "ok   seed: flipped count PASS: 8->7 rejected",
    "ok   seed: flipped count PASS: 6->5 rejected",
    "ok   seed: flipped count PASS: 5->4 rejected",
    "ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected",
    "ok   seed: flipped token 329b31ec->329b31XX rejected",
    "STATUS210/RELEASE255/HANGSYNTH197/ASSETS278/TMPIMAGE293/DEVSESS53/PUSH309",
    "RESULT FAIL: 18 checks failed",
    "FAIL D196-01 rows=0 want 1",
    "FAIL D196-02 rows=0 want 1",
    "FAIL MISSING token: PITGATE49-snapshot-or-absent",
    "EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33",
    "scripts/test-health268.py",
    "scripts/test-health267.py",
    "scripts/test-push309.py",
    "scripts/test-push310.py",
    "scripts/test-shafix100.py",
    "scripts/test-devsess53.py",
    "scripts/test-hangsynth197.py",
    "scripts/test-release255.py",
    "scripts/test-assets278.py",
    "scripts/test-tmpimage293.py",
    "scripts/test-status210.py",
    "scripts/test-safety1.py",
    "scripts/test-shafix71.py",
    "scripts/test-guide35.py",
    "outcome4",
    "scripts/test-specx2.py",
    "scripts/test-guide33.py",
    "HEALTH268-AUDIT.md",
    "HEALTH267-AUDIT.md",
    "PUSH309-AUDIT.md",
    "PUSH310-AUDIT.md",
    "SHAFIX100-AUDIT.md",
    "DEVSESS53-AUDIT.md",
    "HANGSYNTH197-AUDIT.md",
    "RELEASE255-AUDIT.md",
    "ASSETS278-AUDIT.md",
    "TMPIMAGE293-AUDIT.md",
    "STATUS210-AUDIT.md",
    "SAFETY1-AUDIT.md",
    "SHAFIX71-AUDIT.md",
    "RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']",
    "RESULT FAIL (3 fails)",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "HEALTH269-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    flipped = text.replace("PASS: 5", "PASS: 6")
    if validate(flipped):
        print("ok   seed: flipped count PASS: 5->4 rejected")
    else:
        print("FAIL seed: flipped count accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
