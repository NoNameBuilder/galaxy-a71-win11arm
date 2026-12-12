# HEALTH65-AUDIT — harness health snapshot #65 (health64, health63, push133, push134, status45, shafix54, statusrc2, phoneready4, stockready2, stocksess4, hangsynth40, release36; 11 of 12 listed present at turn, 1 ABSENT-SKIP shafix54, substitute safety1 run PASS once)

Lane HEALTH65 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health65/`, removed at end). Evidence:
`logs/phase-health65-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

NOTE per brief: HEALTH64 status45 FAIL-STATE was audit-truncation race
(SHAFIX54/STATUSRC2 rc0 now) — expect PASS, record actual: status45 PASS
rc0 this sweep (`RESULT PASS`), statusrc2 PASS rc0 (`RESULT PASS`);
shafix54 script ABSENT at turn (see ABSENT-SKIP below).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push133 PASS rc0 with verbatim
`PASS remote-eq-HEAD remote=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 HEAD=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 COMMIT=67ce7cfc66987afd50232f12793205ddcb69a432`;
push134 PASS rc0 with verbatim
`PASS remote-eq-HEAD remote=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 HEAD=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 COMMIT=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`.
Classified TRANSIENT-RACE: 0, below.

## HEAD (start/end)

- HEAD start (first probe this turn): `67ce7cfc66987afd50232f12793205ddcb69a432`
  (= HEAD 67ce7cfc PUSH133 per PUSH133 result/brief; push133 turn
  COMMIT=67ce7cfc66987afd50232f12793205ddcb69a432 verbatim above).
  HEAD moved between first probe and prerun; prerun/turns/end HEAD
  (`logs/phase-health65-prerun.log`, 2026-12-12T03:25:05+02:00; end
  capture `logs/phase-health65-end.log`, 2026-12-12T03:25:55+02:00):
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`. Every listed harness turn
  and safety1 substitute turn HEAD=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618.
  HEAD start/end are rev-parse only, no claim about commit contents.
- Concurrent mid-sweep changes observed: `scripts/test-release37.py`
  26397 B at prerun → 26602 B at end; `scripts/test-hangsynth41.py`
  17309 B at prerun → 19885 B at end; `acpi/HANGSYNTH41-AUDIT.md`
  62236 B at prerun → 62572 B at end; `PUSH134-AUDIT.md` ABSENT at
  prerun → PRESENT 3953 B at end. No retry (>1 cap respected; each
  harness run once).
- Prior HEADs `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (HEALTH64
  start/prerun/turns) and `6fddf1ff67c655cfd2b5851734c6d0db7f347e01`
  (HEALTH64 end) recorded for delta only.
- ABSENT-SKIP: 1 at run turn — `scripts/test-shafix54.py` ABSENT at
  prerun/turn/end; substitute `scripts/test-safety1.py` run once PASS rc0
  (present 10359 B at prerun and end), counted once for the absent slot
  (HEALTH63/HEALTH64 precedent: one substitute run for absent slots).
  No retry. Absent script still ABSENT at end capture; recorded, not re-run.

## Results (13 table rows: 12 listed + 1 substitute; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health64.py | 0 | (none) | logs/phase-health65-test-health64.py.log |
| scripts/test-health63.py | 0 | (none) | logs/phase-health65-test-health63.py.log |
| scripts/test-push133.py | 0 | (none) | logs/phase-health65-test-push133.py.log |
| scripts/test-push134.py | 0 | (none) | logs/phase-health65-test-push134.py.log |
| scripts/test-status45.py | 0 | (none) | logs/phase-health65-test-status45.py.log |
| scripts/test-shafix54.py | ABSENT | ABSENT-SKIP scripts/test-shafix54.py | logs/phase-health65-test-shafix54.py.log |
| scripts/test-statusrc2.py | 0 | (none) | logs/phase-health65-test-statusrc2.py.log |
| scripts/test-phoneready4.py | 0 | (none) | logs/phase-health65-test-phoneready4.py.log |
| scripts/test-stockready2.py | 0 | (none) | logs/phase-health65-test-stockready2.py.log |
| scripts/test-stocksess4.py | 0 | (none) | logs/phase-health65-test-stocksess4.py.log |
| scripts/test-hangsynth40.py | 0 | (none) | logs/phase-health65-test-hangsynth40.py.log |
| scripts/test-release36.py | 0 | (none) | logs/phase-health65-test-release36.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health65-test-safety1.py.log |

Per-log overall lines: health64 `PASS`; health63 `PASS`; push133
`OVERALL PASS (0 fail)`; push134 `OVERALL PASS (0 fail)`; status45
`RESULT PASS`; statusrc2 `RESULT PASS`; phoneready4
`RESULT passes=83 fails=0 scratch_absent=True` / `OVERALL PASS`;
stockready2 `PASS`; stocksess4 `PASS`; hangsynth40 `RESULT PASS`;
release36 `RESULT PASS`; safety1 (substitute)
`RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- FAIL-STATE: 0 — none (status45 HEALTH64 FAIL-STATE now PASS rc0, see NOTE).
- TRANSIENT-RACE: 0 — no occurrence; push133/push134 remote-eq-HEAD PASS
  verbatim above (remote=HEAD=ce99d7d2), per brief not FAIL-STATE in any case.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- `scripts/test-shafix54.py` — ABSENT-SKIP at run turn: ABSENT at
  prerun/turn/end; `SHAFIX54-AUDIT.md` PRESENT 4785 B at prerun/end.
- `scripts/test-health64.py` — PASS rc0 (own predecessor): script
  PRESENT 3540 B at prerun and end; `HEALTH64-AUDIT.md` PRESENT
  14797 B at prerun/end.
- `scripts/test-health63.py` — PASS rc0: script PRESENT 3474 B at
  prerun and end; `HEALTH63-AUDIT.md` PRESENT 14237 B at prerun/end.
- `scripts/test-push133.py` — PASS rc0: script PRESENT 10576 B at
  prerun/turn/end; `PUSH133-AUDIT.md` PRESENT 4020 B at prerun/end.
- `scripts/test-push134.py` — PASS rc0: script PRESENT 9938 B at
  prerun/turn/end; `PUSH134-AUDIT.md` ABSENT at prerun → PRESENT
  3953 B at end.
- `scripts/test-status45.py` — PASS rc0: script PRESENT 16823 B at
  prerun/turn/end; `STATUS45-AUDIT.md` PRESENT 39727 B at prerun/end.
- `scripts/test-statusrc2.py` — PASS rc0: script PRESENT 2665 B at
  prerun/turn/end; `STATUSRC2-AUDIT.md` PRESENT 5355 B at prerun/end.
- `scripts/test-phoneready4.py` — PASS rc0: script PRESENT 8950 B at
  prerun/turn/end; `PHONEREADY4-AUDIT.md` PRESENT 7381 B at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0: script PRESENT 8236 B at
  prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.
- `scripts/test-stocksess4.py` — PASS rc0: script PRESENT 8511 B at
  prerun/turn/end; `STOCKSESS4-AUDIT.md` PRESENT 9835 B at prerun/end.
- `scripts/test-hangsynth40.py` — PASS rc0: script PRESENT 17309 B at
  prerun/turn/end; `acpi/HANGSYNTH40-AUDIT.md` PRESENT 58416 B at
  prerun/end; root `HANGSYNTH40-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release36.py` — PASS rc0: script PRESENT 26297 B at
  prerun/turn/end; `RELEASE36-AUDIT.md` PRESENT 35236 B at prerun/end.
- `scripts/test-safety1.py` — PASS rc0 (substitute here, once):
  script PRESENT 10359 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, sizes unchanged vs
  prerun); counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded,
  not executed).
- STATUS47 — in flight per brief, not listed/run here:
  `scripts/test-status47.py` ABSENT at prerun/end;
  `STATUS47-AUDIT.md` ABSENT at prerun/end. Not run.
- RELEASE37 — in flight per brief, not listed/run here (release36 listed
  PASS): `scripts/test-release37.py` PRESENT 26397 B at prerun →
  26602 B at end; `RELEASE37-AUDIT.md` PRESENT 36117 B at prerun/end.
  Not run.
- HANGSYNTH41 — in flight per brief, not listed/run here (hangsynth40
  listed PASS): `scripts/test-hangsynth41.py` PRESENT 17309 B at prerun →
  19885 B at end; `acpi/HANGSYNTH41-AUDIT.md` PRESENT 62236 B at prerun →
  62572 B at end. Not run.
- ASSETS47 — in flight per brief, not listed/run here:
  `scripts/test-assets47.py` PRESENT 10171 B at prerun/end;
  `ASSETS47-AUDIT.md` PRESENT 15474 B at prerun/end. Not run.
- TMPIMAGE38 — in flight per brief, not listed/run here:
  `scripts/test-tmpimage38.py` PRESENT 4388 B at prerun/end;
  `TMPIMAGE38-AUDIT.md` PRESENT 18103 B at prerun/end. Not run.
- PITGATE3 — in flight per brief, not listed/run here:
  `scripts/test-pitgate3.py` PRESENT 7527 B at prerun/end;
  `PITGATE3-AUDIT.md` PRESENT 8155 B at prerun/end. Not run.
- PUSH134 — in flight per brief, listed here executed PASS:
  `scripts/test-push134.py` PRESENT 9938 B at prerun/turn/end;
  `PUSH134-AUDIT.md` ABSENT at prerun → PRESENT 3953 B at end. Executed above.

In-flight set per brief: STATUS47/RELEASE37/HANGSYNTH41/ASSETS47/TMPIMAGE38/PITGATE3/PUSH134 (HEAD 67ce7cfc PUSH133 per PUSH133 result) — state above each.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 13 table rows: 12 listed (11 PASS + 0 FAIL-STATE +
0 TRANSIENT-RACE + 0 ENV + 1 ABSENT-SKIP) + 1 substitute (safety1 PASS,
run once for the absent slot).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH64 (PASS11/FAILSTATE1-status45-race/ABSENT1)

HEALTH64 was PASS: 11, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start/prerun/
turns `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`, end
`6fddf1ff67c655cfd2b5851734c6d0db7f347e01` (push131 ABSENT-SKIP at
turn, substitute safety1 PASS once; push130 PASS remote-eq-HEAD
verbatim there; status45 FAIL-STATE rc1 verbatim there).
HEALTH65 is PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start
`67ce7cfc66987afd50232f12793205ddcb69a432`, prerun/turns/end
`ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` (shafix54 ABSENT-SKIP at
turn, substitute safety1 PASS once; push133/push134 PASS remote-eq-HEAD
verbatim above; status45 PASS rc0 `RESULT PASS`).
Delta = PASS +1, FAIL-STATE -1, TRANSIENT-RACE 0, ABSENT 0, TOTAL 0
(status45 FAIL-STATE→PASS, the HEALTH64 audit-truncation race now
resolved; listed passes 10→11 offset by shafix54 newly listed
ABSENT-SKIP replacing the push131 ABSENT-SKIP slot; health64 newly
listed PASS replacing health62 slot not in this run list).

Overlap PASS→PASS rc0 (both sweeps, executed): `test-health63.py`
(plus `test-safety1.py` as substitute, run once both sweeps).
Overlap FAIL-STATE→PASS rc0: `test-status45.py`.
Newly listed PASS here: `test-health64.py` (own predecessor),
`test-push133.py`, `test-push134.py`, `test-statusrc2.py`,
`test-phoneready4.py`, `test-stockready2.py`, `test-stocksess4.py`,
`test-hangsynth40.py`, `test-release36.py`.
Newly listed FAIL-STATE here: (none).
New ABSENT-SKIP here: `test-shafix54.py`.
Not in this run list (in HEALTH64, no claim here): `test-health62.py`,
`test-push130.py`, `test-push131.py`, `test-photorec3.py`,
`test-outcome3.py`, `test-hangsynth39.py`, `test-release35.py`,
`test-assets44.py`, `test-tmpimage34.py`, `test-guide46.py`.

In-flight state changes since HEALTH64 brief captures: STATUS47 still
in flight (script+audit ABSENT at end, not run); RELEASE37 landed
(script PRESENT grew mid-sweep, audit PRESENT, not run; release36 listed
PASS, was in flight in HEALTH64); HANGSYNTH41 landed (script PRESENT grew
mid-sweep, acpi audit PRESENT grew mid-sweep, not run; hangsynth40 listed
PASS, was in flight in HEALTH64); ASSETS47 landed (script+audit PRESENT,
not run); TMPIMAGE38 landed (script+audit PRESENT, not run); PITGATE3
landed (script+audit PRESENT, not run); PUSH134 landed and executed PASS
(script PRESENT at turn, audit ABSENT→PRESENT mid-sweep); HEAD start
`67ce7cfc66987afd50232f12793205ddcb69a432` (was
`db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` HEALTH64 start), prerun/turns/end
`ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` (rev-parse only); excluded
obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health65.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`67ce7cfc66987afd50232f12793205ddcb69a432` start,
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` prerun/turns/end,
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` HEALTH64 start/prerun/turns,
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` HEALTH64 end),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `PASS remote-eq-HEAD remote=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 HEAD=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 COMMIT=67ce7cfc66987afd50232f12793205ddcb69a432`,
  `PASS remote-eq-HEAD remote=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 HEAD=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618 COMMIT=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`,
  `RESULT passes=83 fails=0 scratch_absent=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  every table harness name incl. `scripts/test-safety1.py`
  (substitute run statement),
  each excluded name, and each in-flight name (`scripts/test-status47.py`,
  `STATUS47-AUDIT.md`, `scripts/test-release37.py`, `RELEASE37-AUDIT.md`,
  `scripts/test-hangsynth41.py`, `acpi/HANGSYNTH41-AUDIT.md`,
  `scripts/test-assets47.py`, `ASSETS47-AUDIT.md`,
  `scripts/test-tmpimage38.py`, `TMPIMAGE38-AUDIT.md`,
  `scripts/test-pitgate3.py`, `PITGATE3-AUDIT.md`,
  `scripts/test-push134.py`, `PUSH134-AUDIT.md`,
  `scripts/test-push133.py`, `PUSH133-AUDIT.md`,
  `scripts/test-shafix54.py`, `SHAFIX54-AUDIT.md`,
  `scripts/test-statusrc2.py`, `STATUSRC2-AUDIT.md`,
  `scripts/test-phoneready4.py`, `PHONEREADY4-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `scripts/test-stocksess4.py`, `STOCKSESS4-AUDIT.md`,
  `scripts/test-status45.py`, `STATUS45-AUDIT.md`,
  `scripts/test-release36.py`, `RELEASE36-AUDIT.md`,
  `scripts/test-hangsynth40.py`, `acpi/HANGSYNTH40-AUDIT.md`,
  `HANGSYNTH40-AUDIT.md`, `HEALTH64-AUDIT.md`, `HEALTH63-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health65/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health65-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health65-test-health65.py.log`).

## Cleanup

Scratch `tmp/phase-health65/` removed at lane end, verified absent
(`logs/phase-health65-cleanup.log`).
Deliverables only: `HEALTH65-AUDIT.md`, `scripts/test-health65.py`,
`logs/phase-health65-*.log`.
