# HEALTH139-AUDIT — harness health snapshot #139 (health138, health137, push202, push203, stockready22, shafix71, hangsynth103, release111, assets131, tmpimage134, status111, safety1; 12 listed, 12 executed PASS listed, 0 ABSENT at turn, 0 substitute extra run)

Lane HEALTH139 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health139/`, removed at end).
Evidence: `logs/phase-health139-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH138-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins were intentionally
flipped); health sweeps must classify them OBSOLETE-BY-DESIGN, not
FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. The brief
never-run/create instruction for that file was obeyed (short name only here).
Never-run/create instruction for short outcome4 — obeyed.
NEVER run/create instruction for that file — obeyed (short name only here: outcome4).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. Occurred 0 times this sweep:
push202 PASS remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=4481fe66e71a1f7cd4d0548ef80120da930c76ce HEAD=4481fe66e71a1f7cd4d0548ef80120da930c76ce COMMIT=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e`
`OVERALL PASS (0 fail)`.
push203 PASS remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=4481fe66e71a1f7cd4d0548ef80120da930c76ce HEAD=4481fe66e71a1f7cd4d0548ef80120da930c76ce COMMIT=4481fe66e71a1f7cd4d0548ef80120da930c76ce`
`OVERALL PASS (0 fail)`.
Classified TRANSIENT-RACE: 0 this sweep.
Predecessor push201 PASS line from HEALTH138 (quoted, not re-run here):
`PASS remote-eq-HEAD remote=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e HEAD=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e COMMIT=6231dd3d31c28a9bc84118d822d6ab51a1738b3c`
Predecessor push192 TRANSIENT-RACE from HEALTH130 (not in this run list, quoted not re-run):
`FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`
`OVERALL FAIL (1 fail)`.

NOTE predecessor SHAFIX71 disposition quoted verbatim (per brief):
`scripts/test-status110.py`: TRANSIENT-RACE / HEAD-move, no edit (SHAFIX53-70 pattern).
HEALTH138 ran against a pre-final STATUS110 audit tail; final audit landed ~1.2 s after the HEALTH138 test log (mtime_ns below) and the STATUS110 lane post-cleanup PASS rc0 followed. Reruns rc0 twice now on settled files at current HEAD.
`FAIL audit token missing: '329b31ec'`
`FAIL audit token missing: '329b31e'`
`FAIL audit token missing: '329b31ec857478b29510eb0e336f76d547dc5f0b'`
`RESULT FAIL (3 fails)`
`FAIL-STATE: 1 — scripts/test-status110.py rc1, 3 fails verbatim`.
SHAFIX71 disposition summary tokens: rc0×2 TRANSIENT-RACE audit-tail +1.2s; `RESULT PASS` twice (`logs/phase-shafix71-status110-run1.log`, `logs/phase-shafix71-status110-run2.log`, quoted not re-run here as status110).

NOTE predecessor SHAFIX70 disposition tokens carried verbatim:
`audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-69 pattern),`
``scripts/test-status105.py`: TRANSIENT-RACE / HEAD-move, no edit.`
`the HEALTH133 test log. Reruns rc0 twice on settled files.`
``scripts/test-hangsynth97.py`: TRANSIENT-RACE re HEALTH133, no edit.`
`live PITGATE19 present but audit states carried PITGATE18`
`status105 rc0 TRANSIENT`
`hangsynth97 PITGATE19-successor intentional`

NOTE HEALTH139 in-flight state: brief states in-flight
STATUS111/RELEASE111/HANGSYNTH103/ASSETS131/TMPIMAGE134/STOCKREADY22/PUSH203
at HEAD `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` per HEALTH138.
HEAD at this lane first probe: `4481fe66e71a1f7cd4d0548ef80120da930c76ce`
(moved since HEALTH138 end by other lanes, no commit by this lane).

## HEAD (start/prerun/turns/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `4481fe66e71a1f7cd4d0548ef80120da930c76ce`
  (`logs/phase-health139-headstart.log` HEAD-start).
- HEAD prerun: `4481fe66e71a1f7cd4d0548ef80120da930c76ce`
  (`logs/phase-health139-prerun.log` HEAD).
- HEAD turns: all 12 listed at
  `4481fe66e71a1f7cd4d0548ef80120da930c76ce` (runner HEAD-at-turn captures
  per log; stable turns, no move).
- HEAD end: `4481fe66e71a1f7cd4d0548ef80120da930c76ce`
  (`logs/phase-health139-end.log` HEAD-end-probe). HEAD
  start→prerun→turns→end:
  `4481fe66e71a1f7cd4d0548ef80120da930c76ce` → `4481fe66e71a1f7cd4d0548ef80120da930c76ce`
  (stable throughout this lane; `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e`
  was HEALTH138 end per brief, moved before this lane start).
- ABSENT-SKIP: 0 at turn — none.
  Substitute designated per brief: `scripts/test-shafix71.py`. It is already
  listed row 6, run once PASS rc0 as listed (no duplicate extra run, one run
  each); substitute extra row NOT executed because no listed harness was
  ABSENT at turn.
- Presence churn first-probe→prerun→turn→end: `scripts/test-status111.py`
  ABSENT at first probe/prerun → PRESENT 16274 B at turn/end (landed before
  its turn, run once, PASS);
  `PUSH203-AUDIT.md` ABSENT at prerun → PRESENT 4366 B at end probe
  (`scripts/test-push203.py` PRESENT 10665 B at prerun/turn/end, run once, PASS);
  `STATUS111-AUDIT.md` PRESENT 43666 B at prerun/turn/end probe.
  ABSENT at first probe did not become ABSENT-SKIP (present at turn, run once).

## Results (12 table rows: 12 listed, 0 ABSENT-SKIP at turn, 0 substitute extra; 12 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health138.py | 0 | (none) | logs/phase-health139-test-health138.log |
| scripts/test-health137.py | 0 | (none) | logs/phase-health139-test-health137.log |
| scripts/test-push202.py | 0 | (none) | logs/phase-health139-test-push202.log |
| scripts/test-push203.py | 0 | (none) | logs/phase-health139-test-push203.log |
| scripts/test-stockready22.py | 0 | (none) | logs/phase-health139-test-stockready22.log |
| scripts/test-shafix71.py | 0 | (none) | logs/phase-health139-test-shafix71.log |
| scripts/test-hangsynth103.py | 0 | (none) | logs/phase-health139-test-hangsynth103.log |
| scripts/test-release111.py | 0 | (none) | logs/phase-health139-test-release111.log |
| scripts/test-assets131.py | 0 | (none) | logs/phase-health139-test-assets131.log |
| scripts/test-tmpimage134.py | 0 | (none) | logs/phase-health139-test-tmpimage134.log |
| scripts/test-status111.py | 0 | (none) | logs/phase-health139-test-status111.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health139-test-safety1.log |

Per-log overall lines: health138 `PASS`;
health137 `PASS`;
push202 `OVERALL PASS (0 fail)`;
push203 `OVERALL PASS (0 fail)`;
stockready22 `PASS`;
shafix71 `PASS`;
hangsynth103 `PASS hangsynth103: chain PASS-L5, D103-01 PITGATE20-absent PITGATE19-carried flash STOP unchanged, residuals/tree/obsolete confirmed`;
release111 `RESULT PASS`;
assets131 `RESULT PASS 804/804`;
tmpimage134 `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status111 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`.
No Traceback, no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lines this sweep: push202 PASS line verbatim above; push203 PASS line verbatim above.
Predecessor hangsynth102 line from HEALTH138: `PASS hangsynth102: chain PASS-L5, D102-01 STOCKSESS22-folded SPEC-CURRENT 7239865 flash STOP unchanged, residuals/tree/obsolete confirmed`.
Predecessor tmpimage133 line context: `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356` (token in health137 log, quoted).

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no executed TRANSIENT-RACE this sweep; push202/push203 remote-eq-HEAD PASS verbatim above (HEAD stable `4481fe66e71a1f7cd4d0548ef80120da930c76ce` start→prerun→turns→end).
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 0 — none at turn (status111 ABSENT at first probe/prerun, PRESENT at turn, run once PASS).
- `scripts/test-health138.py` — PASS rc0: script PRESENT 5248 B at prerun/turn/end probe; `HEALTH138-AUDIT.md` PRESENT 21948 B at prerun/end probe; `PASS`; seed line `ok   seed: flipped count PASS: 10->8 rejected`.
- `scripts/test-health137.py` — PASS rc0: script PRESENT 7581 B at prerun/turn/end probe; `HEALTH137-AUDIT.md` PRESENT 26569 B at prerun/end probe; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-push202.py` — PASS rc0: script PRESENT 10678 B at prerun/turn/end probe (run once, PASS; ABSENT-SKIP at turn in HEALTH138, landed); `PUSH202-AUDIT.md` PRESENT 4409 B at prerun/end probe; `OVERALL PASS (0 fail)`; remote line verbatim above. Predecessor `scripts/test-push201.py` PRESENT 10462 B and `PUSH201-AUDIT.md` PRESENT 4677 B at prerun/end probe (not in this run list).
- `scripts/test-push203.py` — PASS rc0: script PRESENT 10665 B at prerun/turn/end probe (run once, PASS); `PUSH203-AUDIT.md` ABSENT at prerun → PRESENT 4366 B at end probe; `OVERALL PASS (0 fail)`; remote line verbatim above.
- `scripts/test-stockready22.py` — PASS rc0: script PRESENT 9877 B at prerun/turn/end probe (run once, PASS); `STOCKREADY22-AUDIT.md` PRESENT 10731 B at prerun/end probe; `PASS`. Predecessor `scripts/test-stockready21.py` PRESENT 9818 B and `STOCKREADY21-AUDIT.md` PRESENT 10448 B at prerun/end probe (not in this run list).
- `scripts/test-shafix71.py` — PASS rc0 listed+designated-substitute: script PRESENT 2853 B at prerun/turn/end probe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/end probe; run once only; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`. Disposition quoted verbatim above.
- `scripts/test-hangsynth103.py` — PASS rc0: script PRESENT 9603 B at prerun/turn/end probe (run once, PASS); `HANGSYNTH103-AUDIT.md` ABSENT at prerun/end probe, `acpi/HANGSYNTH103-AUDIT.md` PRESENT 48907 B at prerun/end probe; hangsynth103 line verbatim above. Predecessor `scripts/test-hangsynth102.py` PRESENT 10929 B and `acpi/HANGSYNTH102-AUDIT.md` PRESENT 54278 B at prerun/end probe (not in this run list).
- `scripts/test-release111.py` — PASS rc0: script PRESENT 15371 B at prerun/turn/end probe (run once, PASS); `RELEASE111-AUDIT.md` PRESENT 27646 B at prerun/end probe; `RESULT PASS`. Predecessor `scripts/test-release110.py` PRESENT 15298 B and `RELEASE110-AUDIT.md` PRESENT 27730 B at prerun/end probe (not in this run list).
- `scripts/test-assets131.py` — PASS rc0: script PRESENT 26546 B at prerun/turn/end probe (run once, PASS); `ASSETS131-AUDIT.md` PRESENT 40413 B at prerun/end probe; `RESULT PASS 804/804`. Predecessor `scripts/test-assets130.py` PRESENT 21798 B and `ASSETS130-AUDIT.md` PRESENT 39668 B at prerun/end probe (not in this run list).
- `scripts/test-tmpimage134.py` — PASS rc0: script PRESENT 4838 B at prerun/turn/end probe (run once, PASS); `TMPIMAGE134-AUDIT.md` PRESENT 19373 B at prerun/end probe; tmpimage134 line verbatim above. Predecessor `scripts/test-tmpimage133.py` PRESENT 4809 B and `TMPIMAGE133-AUDIT.md` PRESENT 19600 B at prerun/end probe (not in this run list); `scripts/test-tmpimage131.py` PRESENT 6194 B and `TMPIMAGE131-AUDIT.md` PRESENT 21927 B at prerun/end probe (not in this run list).
- `scripts/test-status111.py` — PASS rc0: script ABSENT at first probe/prerun → PRESENT 16274 B at turn/end probe (landed before turn; run once, no retry); `STATUS111-AUDIT.md` PRESENT 43666 B at prerun/end probe; `RESULT PASS`. Predecessor `scripts/test-status110.py` PRESENT 16430 B and `STATUS110-AUDIT.md` PRESENT 45658 B at prerun/end probe (not in this run list; FAIL-STATE in HEALTH138, TRANSIENT-RACE disposition in SHAFIX71 quoted above).
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end probe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end probe; `RESULT PASS: 0 failure(s), 43 checks`.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS111 — in flight per brief, listed here PASS rc0:
  `scripts/test-status111.py` ABSENT at prerun → PRESENT 16274 B at turn/end probe (run once, PASS); `STATUS111-AUDIT.md` PRESENT 43666 B at prerun/end probe.
- RELEASE111 — in flight per brief, listed here PASS rc0:
  `scripts/test-release111.py` PRESENT 15371 B at prerun/turn/end probe (run once, PASS); `RELEASE111-AUDIT.md` PRESENT 27646 B at prerun/end probe.
- HANGSYNTH103 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth103.py` PRESENT 9603 B at prerun/turn/end probe (run once, PASS); `HANGSYNTH103-AUDIT.md` ABSENT at end probe, `acpi/HANGSYNTH103-AUDIT.md` PRESENT 48907 B at prerun/end probe.
- ASSETS131 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets131.py` PRESENT 26546 B at prerun/turn/end probe (run once, PASS); `ASSETS131-AUDIT.md` PRESENT 40413 B at prerun/end probe.
- TMPIMAGE134 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage134.py` PRESENT 4838 B at prerun/turn/end probe (run once, PASS); `TMPIMAGE134-AUDIT.md` PRESENT 19373 B at prerun/end probe.
- STOCKREADY22 — in flight per brief, listed here PASS rc0:
  `scripts/test-stockready22.py` PRESENT 9877 B at prerun/turn/end probe (run once, PASS); `STOCKREADY22-AUDIT.md` PRESENT 10731 B at prerun/end probe.
- PUSH203 — in flight per brief, listed here PASS rc0:
  `scripts/test-push203.py` PRESENT 10665 B at prerun/turn/end probe (run once, PASS); `PUSH203-AUDIT.md` ABSENT at prerun → PRESENT 4366 B at end probe.

In-flight set per brief: STATUS111/RELEASE111/HANGSYNTH103/ASSETS131/TMPIMAGE134/STOCKREADY22/PUSH203 — state above each (HEAD `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` per HEALTH138 → HEALTH139 start/prerun/turns/end `4481fe66e71a1f7cd4d0548ef80120da930c76ce`).

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 listed (12 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 0 ABSENT-SKIP at turn, 0 other)
+ 0 substitute extra row (designated substitute `scripts/test-shafix71.py` already listed row 6, run once PASS; no ABSENT at turn to trigger an extra row);
12 executed runs, 0 FAIL-STATE among them.
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 0 = 12.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)

## Delta vs HEALTH138 (PASS10/FAIL-STATE1-status110/ABSENT2)

HEALTH138 counts: PASS: 10, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13. HEALTH139 counts:
PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 0, TOTAL: 12. PASS count 10 → 12, ABSENT 2 → 0, FAIL-STATE 1 → 0 (composition changed; TOTAL 13 incl. substitute extra there → 12 listed only here).

Overlap PASS→PASS both sweeps (listed): `test-health137.py`,
`test-safety1.py`.
Resolved ABSENT there → PASS here (landed): `test-push202.py`.
Resolved FAIL-STATE there → not listed here, disposition TRANSIENT-RACE: `test-status110.py` (SHAFIX71 quoted above; reruns rc0 twice there, not re-run here).
Newly listed PASS here: `test-health138.py` (predecessor harness;
its lane PASS there), `test-push203.py`, `test-stockready22.py`,
`test-shafix71.py`, `test-hangsynth103.py`, `test-release111.py`,
`test-assets131.py`, `test-tmpimage134.py`, `test-status111.py`.
Newly listed ABSENT-SKIP here: (none).
Newly listed FAIL-STATE here: (none).
Not in this run list (in HEALTH138, no claim here): `test-health136.py`,
`test-push201.py`, `test-photorec20.py`, `test-devsess22.py`,
`test-hangsynth102.py`, `test-release110.py`, `test-assets130.py`,
`test-tmpimage133.py`, `test-status110.py`.
Substitute in HEALTH138: `scripts/test-shafix70.py` PASS extra row there.
Substitute designated here: `scripts/test-shafix71.py` listed row 6 PASS run once, no extra row (no ABSENT at turn).

In-flight state changes since HEALTH138: HEAD `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` HEALTH138 end → `4481fe66e71a1f7cd4d0548ef80120da930c76ce` HEALTH139 start/prerun/turns/end stable (moved by other lanes before this lane start);
STATUS111 script PRESENT 16274 B at turn/end now, PASS rc0 (successor to STATUS110 FAIL-STATE-there, predecessor script PRESENT 16430 B + audit PRESENT 45658 B at prerun/end probe; SHAFIX71 TRANSIENT-RACE disposition quoted above);
RELEASE111 script PRESENT 15371 B now, PASS rc0 (successor to RELEASE110 PASS-there, predecessor script PRESENT 15298 B + audit PRESENT 27730 B);
HANGSYNTH103 script PRESENT 9603 B now, PASS rc0 (successor to HANGSYNTH102 PASS-there, predecessor script PRESENT 10929 B + `acpi/HANGSYNTH102-AUDIT.md` PRESENT 54278 B at prerun);
ASSETS131 script PRESENT 26546 B now, PASS rc0 (successor to ASSETS130 PASS-there, predecessor script PRESENT 21798 B + audit PRESENT 39668 B);
TMPIMAGE134 script PRESENT 4838 B now, PASS rc0 (successor to TMPIMAGE133 ABSENT-there at turn, predecessor script PRESENT 4809 B + audit PRESENT 19600 B);
STOCKREADY22 script PRESENT 9877 B now, PASS rc0 (predecessor stockready21 script PRESENT 9818 B + audit PRESENT 10448 B);
PUSH203 script PRESENT 10665 B now, PASS rc0 (successor to PUSH202 ABSENT-there at turn → PASS-here, predecessor push202 script PRESENT 10678 B + audit PRESENT 4409 B, PASS rc0 here);
SHAFIX71 listed here PASS rc0 (predecessor shafix70 script PRESENT 3821 B + audit PRESENT 7601 B, substitute PASS there);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health139.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHAs
  (`4481fe66e71a1f7cd4d0548ef80120da930c76ce`,
  `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e`,
  `6231dd3d31c28a9bc84118d822d6ab51a1738b3c`,
  `67566c6d297be3c4ddb700d1294692d533bcf411`,
  `4eb0bd0302050585f76168a26bdf5b7940336770`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `PASS10/FAIL-STATE1-status110/ABSENT2`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`,
  `PASS remote-eq-HEAD remote=4481fe66e71a1f7cd4d0548ef80120da930c76ce HEAD=4481fe66e71a1f7cd4d0548ef80120da930c76ce COMMIT=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e`,
  `PASS remote-eq-HEAD remote=4481fe66e71a1f7cd4d0548ef80120da930c76ce HEAD=4481fe66e71a1f7cd4d0548ef80120da930c76ce COMMIT=4481fe66e71a1f7cd4d0548ef80120da930c76ce`,
  `PASS remote-eq-HEAD remote=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e HEAD=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e COMMIT=6231dd3d31c28a9bc84118d822d6ab51a1738b3c`,
  `OVERALL FAIL (1 fail)`,
  `OVERALL PASS (0 fail)`,
  `RESULT FAIL (3 fails)`,
  `FAIL audit token missing: '329b31ec'`,
  `FAIL audit token missing: '329b31e'`,
  `FAIL audit token missing: '329b31ec857478b29510eb0e336f76d547dc5f0b'`,
  `RESULT PASS`,
  `RESULT PASS 804/804`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS hangsynth103: chain PASS-L5, D103-01 PITGATE20-absent PITGATE19-carried flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `PASS hangsynth102: chain PASS-L5, D102-01 STOCKSESS22-folded SPEC-CURRENT 7239865 flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  SHAFIX71 disposition tokens (``scripts/test-status110.py`: TRANSIENT-RACE / HEAD-move, no edit (SHAFIX53-70 pattern).`,
  `HEALTH138 ran against a pre-final STATUS110 audit tail; final audit landed ~1.2 s after the HEALTH138 test log (mtime_ns below) and the STATUS110 lane post-cleanup PASS rc0 followed. Reruns rc0 twice now on settled files at current HEAD.`,
  `rc0×2 TRANSIENT-RACE audit-tail +1.2s`),
  SHAFIX70 disposition tokens (`audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-69 pattern),`,
  ``scripts/test-status105.py`: TRANSIENT-RACE / HEAD-move, no edit.`,
  `the HEALTH133 test log. Reruns rc0 twice on settled files.`,
  ``scripts/test-hangsynth97.py`: TRANSIENT-RACE re HEALTH133, no edit.`,
  `live PITGATE19 present but audit states carried PITGATE18`,
  `status105 rc0 TRANSIENT`,
  `hangsynth97 PITGATE19-successor intentional`),
  `seed: flipped count PASS: 12->10 rejected`,
  `seed: flipped count PASS: 10->8 rejected`,
  `seed: flipped count PASS: 8->6 rejected`,
  `seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`,
  `PASS`,
  every table harness name (12 rows, incl. `scripts/test-shafix71.py`
  listed+designated-substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status111.py`,
  `STATUS111-AUDIT.md`, `scripts/test-release111.py`, `RELEASE111-AUDIT.md`,
  `scripts/test-hangsynth103.py`, `HANGSYNTH103-AUDIT.md`, `acpi/HANGSYNTH103-AUDIT.md`,
  `scripts/test-assets131.py`, `ASSETS131-AUDIT.md`,
  `scripts/test-tmpimage134.py`, `TMPIMAGE134-AUDIT.md`,
  `scripts/test-stockready22.py`, `STOCKREADY22-AUDIT.md`,
  `scripts/test-push203.py`, `PUSH203-AUDIT.md`,
  `scripts/test-push202.py`, `PUSH202-AUDIT.md`,
  `scripts/test-health138.py`, `HEALTH138-AUDIT.md`,
  `scripts/test-health137.py`, `HEALTH137-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`,
  `scripts/test-health136.py`,
  `scripts/test-push201.py`, `PUSH201-AUDIT.md`,
  `scripts/test-hangsynth102.py`, `acpi/HANGSYNTH102-AUDIT.md`,
  `scripts/test-release110.py`, `RELEASE110-AUDIT.md`,
  `scripts/test-assets130.py`, `ASSETS130-AUDIT.md`,
  `scripts/test-tmpimage133.py`, `TMPIMAGE133-AUDIT.md`,
  `scripts/test-tmpimage131.py`, `TMPIMAGE131-AUDIT.md`,
  `scripts/test-status110.py`, `STATUS110-AUDIT.md`,
  `scripts/test-stockready21.py`, `STOCKREADY21-AUDIT.md`,
  `scripts/test-shafix70.py`, `SHAFIX70-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health139/` with count token
  flipped (`PASS: 12` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health139-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health139-test-health139.log`).

## Cleanup

Scratch `tmp/phase-health139/` removed at lane end, verified absent
(`logs/phase-health139-cleanup.log`).
Deliverables only: `HEALTH139-AUDIT.md`, `scripts/test-health139.py`,
`logs/phase-health139-*.log`.
