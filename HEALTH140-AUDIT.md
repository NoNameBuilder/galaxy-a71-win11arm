# HEALTH140-AUDIT — harness health snapshot #140 (health139, health138, push203, push204, stocksess23, stockready22, hangsynth104, release112, assets133, tmpimage136, status112, safety1; 12 listed, 10 executed PASS listed, 2 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH140 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health140/`, removed at end).
Evidence: `logs/phase-health140-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH139-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins were intentionally
flipped); health sweeps must classify them OBSOLETE-BY-DESIGN, not
FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane (pre-existing on
disk, untouched here). The brief never-run/create instruction for that
file was obeyed (short name only here).
Never-run/create instruction for short outcome4 — obeyed.
NEVER run/create instruction for that file — obeyed (short name only here: outcome4).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. Occurred 0 times this sweep:
push203 PASS remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=ae81de85c30e2a5265484745f43c100df4dfb82a HEAD=ae81de85c30e2a5265484745f43c100df4dfb82a COMMIT=4481fe66e71a1f7cd4d0548ef80120da930c76ce`
`OVERALL PASS (0 fail)`.
push204 PASS remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=ae81de85c30e2a5265484745f43c100df4dfb82a HEAD=ae81de85c30e2a5265484745f43c100df4dfb82a COMMIT=ae81de85c30e2a5265484745f43c100df4dfb82a`
`OVERALL PASS (0 fail)`.
Classified TRANSIENT-RACE: 0 this sweep.
Predecessor push202 PASS line from HEALTH139 (quoted, not re-run here):
`PASS remote-eq-HEAD remote=4481fe66e71a1f7cd4d0548ef80120da930c76ce HEAD=4481fe66e71a1f7cd4d0548ef80120da930c76ce COMMIT=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e`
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

NOTE HEALTH140 in-flight state: brief states in-flight
STATUS112/RELEASE112/HANGSYNTH104/ASSETS133/TMPIMAGE136/STOCKSESS23/PUSH204
at HEAD `4481fe66e71a1f7cd4d0548ef80120da930c76ce` stable per HEALTH139.
HEAD at this lane first probe: `ae81de85c30e2a5265484745f43c100df4dfb82a`
(moved since HEALTH139 by other lanes, no commit by this lane).

Retry disclosure: first-pass logs overwritten by lane logging bug; re-run once (retry=1) with corrected per-harness logging, rc identical.
First pass rc: health139 0, health138 0, push203 0, push204 0, stocksess23 0,
stockready22 0, hangsynth104 0, release112 0, assets133 ABSENT-SKIP,
tmpimage136 ABSENT-SKIP (absent first pass), status112 ABSENT-SKIP, safety1 0;
substitute shafix71 rc0 first pass, log kept, not re-run. Re-run (retry=1):
tmpimage136 had landed before its re-run turn → PRESENT/PASS; all other rc
identical. No harness retry beyond 1.

## HEAD (start/prerun/turns/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `ae81de85c30e2a5265484745f43c100df4dfb82a`
  (`logs/phase-health140-headstart.log` HEAD-start).
- HEAD prerun: `ae81de85c30e2a5265484745f43c100df4dfb82a`
  (`logs/phase-health140-prerun.log` HEAD).
- HEAD turns: all 12 listed + substitute at
  `ae81de85c30e2a5265484745f43c100df4dfb82a` (runner HEAD-at-turn captures
  per log; stable turns, no move).
- HEAD end: `ae81de85c30e2a5265484745f43c100df4dfb82a`
  (`logs/phase-health140-end.log` HEAD-end). HEAD
  start→prerun→turns→end:
  `ae81de85c30e2a5265484745f43c100df4dfb82a` → `ae81de85c30e2a5265484745f43c100df4dfb82a`
  (stable throughout this lane; `4481fe66e71a1f7cd4d0548ef80120da930c76ce`
  was HEALTH139 end per brief, moved before this lane start).
- ABSENT-SKIP: 2 at turn — `scripts/test-assets133.py`, `scripts/test-status112.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health140-test-shafix71-substitute.log`).
- Presence churn first-probe→prerun→turn→end: `scripts/test-push204.py`
  ABSENT at first probe → PRESENT 10737 B at prerun/turn/end (run once at
  executed turn, PASS); `scripts/test-stocksess23.py` PRESENT 12803 B at
  first probe → PRESENT 12870 B at prerun/turn/end (grew between probes;
  run once, PASS); `scripts/test-tmpimage136.py` ABSENT at first
  probe/prerun/first-pass turn → PRESENT 4971 B at executed (re-run) turn/end
  (landed between passes, run once in executed sweep, PASS);
  `scripts/test-assets133.py` ABSENT at first probe/prerun/turn →
  PRESENT 28136 B at end probe (landed after its turn; ABSENT-SKIP stands,
  not run, no retry);
  `scripts/test-status112.py` ABSENT at first probe/prerun/turn →
  PRESENT 15826 B at end probe (landed after its turn; ABSENT-SKIP stands,
  not run, no retry);
  `PUSH204-AUDIT.md` ABSENT at prerun → PRESENT 4581 B at end probe;
  `ASSETS133-AUDIT.md` PRESENT 38872 B and `STATUS112-AUDIT.md` PRESENT
  44040 B and `TMPIMAGE136-AUDIT.md` PRESENT 19988 B at end probe.

## Results (13 table rows: 12 listed, 2 ABSENT-SKIP at turn, 1 substitute extra; 11 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health139.py | 0 | (none) | logs/phase-health140-test-health139.log |
| scripts/test-health138.py | 0 | (none) | logs/phase-health140-test-health138.log |
| scripts/test-push203.py | 0 | (none) | logs/phase-health140-test-push203.log |
| scripts/test-push204.py | 0 | (none) | logs/phase-health140-test-push204.log |
| scripts/test-stocksess23.py | 0 | (none) | logs/phase-health140-test-stocksess23.log |
| scripts/test-stockready22.py | 0 | (none) | logs/phase-health140-test-stockready22.log |
| scripts/test-hangsynth104.py | 0 | (none) | logs/phase-health140-test-hangsynth104.log |
| scripts/test-release112.py | 0 | (none) | logs/phase-health140-test-release112.log |
| scripts/test-assets133.py | ABSENT-SKIP | (none) | logs/phase-health140-test-assets133.log |
| scripts/test-tmpimage136.py | 0 | (none) | logs/phase-health140-test-tmpimage136.log |
| scripts/test-status112.py | ABSENT-SKIP | (none) | logs/phase-health140-test-status112.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health140-test-safety1.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health140-test-shafix71-substitute.log |

Per-log overall lines: health139 `PASS`;
health138 `PASS`;
push203 `OVERALL PASS (0 fail)`;
push204 `OVERALL PASS (0 fail)`;
stocksess23 `PASS`;
stockready22 `PASS`;
hangsynth104 `PASS hangsynth104: chain PASS-L5, D104-01 DEVSESS23-absent DEVSESS22-folded flash STOP unchanged, residuals/tree/obsolete confirmed`;
release112 `RESULT PASS`;
assets133 `ABSENT-SKIP scripts/test-assets133.py absent at turn`;
tmpimage136 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356`;
status112 `ABSENT-SKIP scripts/test-status112.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback, no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lines this sweep: push203 PASS line verbatim above; push204 PASS line verbatim above.
Predecessor hangsynth103 line from HEALTH139: `PASS hangsynth103: chain PASS-L5, D103-01 PITGATE20-absent PITGATE19-carried flash STOP unchanged, residuals/tree/obsolete confirmed`.
Predecessor tmpimage134 line context: `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356` (from HEALTH139, quoted).
Predecessor assets131 line context: `RESULT PASS 804/804` (from HEALTH139, quoted).

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no executed TRANSIENT-RACE this sweep; push203/push204 remote-eq-HEAD PASS verbatim above (HEAD stable `ae81de85c30e2a5265484745f43c100df4dfb82a` start→prerun→turns→end).
- ENV: 0 (no rc 124/timeout), one executed run each in executed sweep, retry=1 disclosed above.
- ABSENT: 2 — `scripts/test-assets133.py`, `scripts/test-status112.py` absent at turn (both PRESENT at end probe after their turns; ABSENT-SKIP stands, not run).
- `scripts/test-health139.py` — PASS rc0: script PRESENT 5862 B at prerun/turn/end probe; `HEALTH139-AUDIT.md` PRESENT 23660 B at prerun/end probe; `PASS`; seed line `ok   seed: flipped count PASS: 12->10 rejected`.
- `scripts/test-health138.py` — PASS rc0: script PRESENT 5248 B at prerun/turn/end probe; `HEALTH138-AUDIT.md` PRESENT 21948 B at prerun/end probe; `PASS`; seed line `ok   seed: flipped count PASS: 10->8 rejected`.
- `scripts/test-push203.py` — PASS rc0: script PRESENT 10665 B at prerun/turn/end probe; `PUSH203-AUDIT.md` PRESENT 4366 B at prerun/end probe; `OVERALL PASS (0 fail)`; remote line verbatim above. Predecessor `scripts/test-push202.py` PRESENT 10678 B and `PUSH202-AUDIT.md` PRESENT 4409 B at prerun/end probe (not in this run list).
- `scripts/test-push204.py` — PASS rc0: script ABSENT at first probe → PRESENT 10737 B at prerun/turn/end probe (run once in executed sweep, PASS); `PUSH204-AUDIT.md` ABSENT at prerun → PRESENT 4581 B at end probe; `OVERALL PASS (0 fail)`; remote line verbatim above.
- `scripts/test-stocksess23.py` — PASS rc0: script PRESENT 12803 B at first probe → PRESENT 12870 B at prerun/turn/end probe (run once, PASS); `STOCKSESS23-AUDIT.md` PRESENT 14605 B at prerun/end probe; `PASS`. Predecessor `scripts/test-stocksess22.py` PRESENT 11799 B and `STOCKSESS22-AUDIT.md` PRESENT 14218 B at prerun/end probe (not in this run list).
- `scripts/test-stockready22.py` — PASS rc0: script PRESENT 9877 B at prerun/turn/end probe; `STOCKREADY22-AUDIT.md` PRESENT 10731 B at prerun/end probe; `PASS`. Predecessor `scripts/test-stockready21.py` PRESENT 9818 B and `STOCKREADY21-AUDIT.md` PRESENT 10448 B at prerun/end probe (not in this run list).
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B at prerun/turn/end probe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/end probe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`. Disposition quoted verbatim above.
- `scripts/test-hangsynth104.py` — PASS rc0: script PRESENT 10596 B at prerun/turn/end probe; `HANGSYNTH104-AUDIT.md` ABSENT at prerun/end probe, `acpi/HANGSYNTH104-AUDIT.md` PRESENT 58643 B at prerun/end probe; hangsynth104 line verbatim above. Predecessor `scripts/test-hangsynth103.py` PRESENT 9603 B and `acpi/HANGSYNTH103-AUDIT.md` PRESENT 48907 B at prerun/end probe (not in this run list).
- `scripts/test-release112.py` — PASS rc0: script PRESENT 15671 B at prerun/turn/end probe; `RELEASE112-AUDIT.md` PRESENT 27741 B at prerun/end probe; `RESULT PASS`. Predecessor `scripts/test-release111.py` PRESENT 15371 B and `RELEASE111-AUDIT.md` PRESENT 27646 B at prerun/end probe (not in this run list).
- `scripts/test-assets133.py` — ABSENT-SKIP: script ABSENT at first probe/prerun/turn → PRESENT 28136 B at end probe (landed after its turn; not run, no retry); `ASSETS133-AUDIT.md` PRESENT 38872 B at end probe. Predecessor `scripts/test-assets132.py` PRESENT 27310 B and `ASSETS132-AUDIT.md` PRESENT 41093 B at prerun/end probe (not in this run list); `scripts/test-assets131.py` PRESENT 26546 B and `ASSETS131-AUDIT.md` PRESENT 40413 B at prerun/end probe (not in this run list).
- `scripts/test-tmpimage136.py` — PASS rc0: script ABSENT at first probe/prerun/first-pass turn → PRESENT 4971 B at executed turn/end probe (landed between passes; run once in executed sweep, PASS); `TMPIMAGE136-AUDIT.md` PRESENT 19988 B at end probe; tmpimage136 line verbatim above. Predecessor `scripts/test-tmpimage135.py` PRESENT 4829 B and `TMPIMAGE135-AUDIT.md` PRESENT 19442 B at prerun/end probe (not in this run list); `scripts/test-tmpimage134.py` PRESENT 4838 B and `TMPIMAGE134-AUDIT.md` PRESENT 19373 B at prerun/end probe (not in this run list).
- `scripts/test-status112.py` — ABSENT-SKIP: script ABSENT at first probe/prerun/turn → PRESENT 15826 B at end probe (landed after its turn; not run, no retry); `STATUS112-AUDIT.md` PRESENT 44040 B at end probe. Predecessor `scripts/test-status111.py` PRESENT 16274 B and `STATUS111-AUDIT.md` PRESENT 43666 B at prerun/end probe (not in this run list).
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end probe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end probe; `RESULT PASS: 0 failure(s), 43 checks`.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS112 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status112.py` ABSENT at prerun/turn → PRESENT 15826 B at end probe (not run); `STATUS112-AUDIT.md` PRESENT 44040 B at end probe.
- RELEASE112 — in flight per brief, listed here PASS rc0:
  `scripts/test-release112.py` PRESENT 15671 B at prerun/turn/end probe (run once in executed sweep, PASS); `RELEASE112-AUDIT.md` PRESENT 27741 B at prerun/end probe.
- HANGSYNTH104 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth104.py` PRESENT 10596 B at prerun/turn/end probe (run once in executed sweep, PASS); `HANGSYNTH104-AUDIT.md` ABSENT at end probe, `acpi/HANGSYNTH104-AUDIT.md` PRESENT 58643 B at prerun/end probe.
- ASSETS133 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets133.py` ABSENT at prerun/turn → PRESENT 28136 B at end probe (not run); `ASSETS133-AUDIT.md` PRESENT 38872 B at end probe.
- TMPIMAGE136 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage136.py` ABSENT at prerun → PRESENT 4971 B at executed turn/end probe (run once in executed sweep, PASS); `TMPIMAGE136-AUDIT.md` PRESENT 19988 B at end probe.
- STOCKSESS23 — in flight per brief, listed here PASS rc0:
  `scripts/test-stocksess23.py` PRESENT 12870 B at prerun/turn/end probe (run once in executed sweep, PASS); `STOCKSESS23-AUDIT.md` PRESENT 14605 B at prerun/end probe.
- PUSH204 — in flight per brief, listed here PASS rc0:
  `scripts/test-push204.py` ABSENT at first probe → PRESENT 10737 B at prerun/turn/end probe (run once in executed sweep, PASS); `PUSH204-AUDIT.md` ABSENT at prerun → PRESENT 4581 B at end probe.

In-flight set per brief: STATUS112/RELEASE112/HANGSYNTH104/ASSETS133/TMPIMAGE136/STOCKSESS23/PUSH204 — state above each (HEAD `4481fe66e71a1f7cd4d0548ef80120da930c76ce` stable per HEALTH139 → HEALTH140 start/prerun/turns/end `ae81de85c30e2a5265484745f43c100df4dfb82a`).

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 12 listed (10 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 2 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
11 executed runs, 0 FAIL-STATE among them.
PASS 10 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (2): scripts/test-assets133.py, scripts/test-status112.py

## Delta vs HEALTH139 (PASS12/ABSENT0)

HEALTH139 counts: PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12. HEALTH140 counts:
PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 2, TOTAL: 13. PASS count 12 → 10, ABSENT 0 → 2, FAIL-STATE 0 → 0 (composition changed; TOTAL 12 listed only there → 13 incl. substitute extra here).

Overlap PASS→PASS both sweeps (listed): `test-health138.py`,
`test-stockready22.py`, `test-safety1.py`.
Overlap PASS→not listed here: `test-health137.py`, `test-push202.py`,
`test-shafix71.py` (shafix71 PASS here as substitute extra, not listed),
`test-hangsynth103.py`, `test-release111.py`, `test-assets131.py`,
`test-tmpimage134.py`, `test-status111.py`.
Newly listed PASS here: `test-health139.py` (predecessor harness;
its lane PASS there), `test-push203.py`, `test-push204.py`,
`test-stocksess23.py`, `test-hangsynth104.py`, `test-release112.py`,
`test-tmpimage136.py`.
Newly listed ABSENT-SKIP here: `test-assets133.py`, `test-status112.py`
(both PRESENT at end probe after their turns, not run).
Newly listed FAIL-STATE here: (none).
Not in this run list (in HEALTH139, no claim here): `test-health137.py`,
`test-push202.py`, `test-hangsynth103.py`, `test-release111.py`,
`test-assets131.py`, `test-tmpimage134.py`, `test-status111.py`
(`test-shafix71.py` run here only as substitute extra PASS).
Substitute in HEALTH139: none (designated `scripts/test-shafix71.py`
already listed row 6 PASS there, no extra row).
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 2 ABSENT at turn).

In-flight state changes since HEALTH139: HEAD `4481fe66e71a1f7cd4d0548ef80120da930c76ce` HEALTH139 start/prerun/turns/end stable → `ae81de85c30e2a5265484745f43c100df4dfb82a` HEALTH140 start/prerun/turns/end stable (moved by other lanes before this lane start);
STATUS112 script ABSENT at turn → PRESENT 15826 B at end probe, ABSENT-SKIP here not run (successor to STATUS111 PASS-there, predecessor script PRESENT 16274 B + audit PRESENT 43666 B at prerun/end probe);
RELEASE112 script PRESENT 15671 B now, PASS rc0 (successor to RELEASE111 PASS-there, predecessor script PRESENT 15371 B + audit PRESENT 27646 B);
HANGSYNTH104 script PRESENT 10596 B now, PASS rc0 (successor to HANGSYNTH103 PASS-there, predecessor script PRESENT 9603 B + `acpi/HANGSYNTH103-AUDIT.md` PRESENT 48907 B at prerun);
ASSETS133 script ABSENT at turn → PRESENT 28136 B at end probe, ABSENT-SKIP here not run (successor to ASSETS131 PASS-there, predecessor assets132 script PRESENT 27310 B + audit PRESENT 41093 B);
TMPIMAGE136 script PRESENT 4971 B at executed turn now, PASS rc0 (successor to TMPIMAGE134 PASS-there, predecessor tmpimage135 script PRESENT 4829 B + audit PRESENT 19442 B);
STOCKSESS23 script PRESENT 12870 B now, PASS rc0 (predecessor stocksess22 script PRESENT 11799 B + audit PRESENT 14218 B);
PUSH204 script PRESENT 10737 B now, PASS rc0 (successor to PUSH203 PASS-there, predecessor push203 script PRESENT 10665 B + audit PRESENT 4366 B, PASS rc0 here);
SHAFIX71 substitute extra PASS here (listed PASS there);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health140.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`ae81de85c30e2a5265484745f43c100df4dfb82a`,
  `4481fe66e71a1f7cd4d0548ef80120da930c76ce`,
  `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e`,
  `6231dd3d31c28a9bc84118d822d6ab51a1738b3c`,
  `67566c6d297be3c4ddb700d1294692d533bcf411`,
  `4eb0bd0302050585f76168a26bdf5b7940336770`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (2): scripts/test-assets133.py, scripts/test-status112.py`,
  `PASS12/ABSENT0`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`,
  `PASS remote-eq-HEAD remote=ae81de85c30e2a5265484745f43c100df4dfb82a HEAD=ae81de85c30e2a5265484745f43c100df4dfb82a COMMIT=4481fe66e71a1f7cd4d0548ef80120da930c76ce`,
  `PASS remote-eq-HEAD remote=ae81de85c30e2a5265484745f43c100df4dfb82a HEAD=ae81de85c30e2a5265484745f43c100df4dfb82a COMMIT=ae81de85c30e2a5265484745f43c100df4dfb82a`,
  `PASS remote-eq-HEAD remote=4481fe66e71a1f7cd4d0548ef80120da930c76ce HEAD=4481fe66e71a1f7cd4d0548ef80120da930c76ce COMMIT=5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e`,
  `OVERALL FAIL (1 fail)`,
  `OVERALL PASS (0 fail)`,
  `RESULT FAIL (3 fails)`,
  `FAIL audit token missing: '329b31ec'`,
  `FAIL audit token missing: '329b31e'`,
  `FAIL audit token missing: '329b31ec857478b29510eb0e336f76d547dc5f0b'`,
  `RESULT PASS`,
  `RESULT PASS 804/804`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS hangsynth104: chain PASS-L5, D104-01 DEVSESS23-absent DEVSESS22-folded flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `PASS hangsynth103: chain PASS-L5, D103-01 PITGATE20-absent PITGATE19-carried flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `ABSENT-SKIP scripts/test-assets133.py absent at turn`,
  `ABSENT-SKIP scripts/test-status112.py absent at turn`,
  `first-pass logs overwritten by lane logging bug; re-run once (retry=1) with corrected per-harness logging, rc identical`,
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
  `seed: flipped count PASS: 10->8 rejected`,
  `seed: flipped count PASS: 12->10 rejected`,
  `seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`,
  `PASS`,
  every table harness name (12 listed rows + substitute extra row, incl. `scripts/test-shafix71.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status112.py`,
  `STATUS112-AUDIT.md`, `scripts/test-release112.py`, `RELEASE112-AUDIT.md`,
  `scripts/test-hangsynth104.py`, `HANGSYNTH104-AUDIT.md`, `acpi/HANGSYNTH104-AUDIT.md`,
  `scripts/test-assets133.py`, `ASSETS133-AUDIT.md`,
  `scripts/test-tmpimage136.py`, `TMPIMAGE136-AUDIT.md`,
  `scripts/test-stocksess23.py`, `STOCKSESS23-AUDIT.md`,
  `scripts/test-push204.py`, `PUSH204-AUDIT.md`,
  `scripts/test-push203.py`, `PUSH203-AUDIT.md`,
  `scripts/test-health139.py`, `HEALTH139-AUDIT.md`,
  `scripts/test-health138.py`, `HEALTH138-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`,
  `scripts/test-health137.py`, `HEALTH137-AUDIT.md`,
  `scripts/test-push202.py`, `PUSH202-AUDIT.md`,
  `scripts/test-stocksess22.py`, `STOCKSESS22-AUDIT.md`,
  `scripts/test-stockready22.py`, `STOCKREADY22-AUDIT.md`,
  `scripts/test-stockready21.py`, `STOCKREADY21-AUDIT.md`,
  `scripts/test-hangsynth103.py`, `acpi/HANGSYNTH103-AUDIT.md`,
  `scripts/test-release111.py`, `RELEASE111-AUDIT.md`,
  `scripts/test-assets132.py`, `ASSETS132-AUDIT.md`,
  `scripts/test-assets131.py`, `ASSETS131-AUDIT.md`,
  `scripts/test-tmpimage135.py`, `TMPIMAGE135-AUDIT.md`,
  `scripts/test-tmpimage134.py`, `TMPIMAGE134-AUDIT.md`,
  `scripts/test-status111.py`, `STATUS111-AUDIT.md`,
  `scripts/test-status110.py`, `STATUS110-AUDIT.md`,
  `scripts/test-shafix70.py`, `SHAFIX70-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health140/` with count token
  flipped (`PASS: 10` → `PASS: 8`) must FAIL rc1
  (`logs/phase-health140-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health140-test-health140.log`).

## Cleanup

Scratch `tmp/phase-health140/` removed at lane end, verified absent
(`logs/phase-health140-cleanup.log`).
Deliverables only: `HEALTH140-AUDIT.md`, `scripts/test-health140.py`,
`logs/phase-health140-*.log`.
