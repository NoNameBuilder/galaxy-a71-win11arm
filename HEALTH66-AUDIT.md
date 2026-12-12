# HEALTH66-AUDIT — harness health snapshot #66 (health65, health64, push134, push135, pitgate3, stocksess4, hangsynth41, release37, assets47, tmpimage38, status46, safety1; 12 of 12 listed present at turn, 0 ABSENT-SKIP, substitute stockready2 not needed)

Lane HEALTH66 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health66/`, removed at end). Evidence:
`logs/phase-health66-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push134 PASS rc0 with verbatim
`PASS remote-eq-HEAD remote=21f52228c47fe68576884334584304d372cc4968 HEAD=21f52228c47fe68576884334584304d372cc4968 COMMIT=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`;
push135 PASS rc0 with verbatim
`PASS remote-eq-HEAD remote=21f52228c47fe68576884334584304d372cc4968 HEAD=21f52228c47fe68576884334584304d372cc4968 COMMIT=21f52228c47fe68576884334584304d372cc4968`.
Classified TRANSIENT-RACE: 0, below.

## HEAD (start/end)

- HEAD start (first probe this turn): `21f52228c47fe68576884334584304d372cc4968`
  (= HEAD 21f52228 per HEALTH65 cleanup `logs/phase-health65-cleanup.log`).
  HEAD unchanged start/prerun/turns/end: prerun
  (`logs/phase-health66-prerun.log`, 2026-12-12T03:27:06+02:00), every
  listed harness turn (headers in each log), and end capture
  (`logs/phase-health66-end.log`, 2026-12-12T03:27:46+02:00) all
  `21f52228c47fe68576884334584304d372cc4968`. HEAD start/end are rev-parse
  only, no claim about commit contents.
- Concurrent mid-sweep changes observed: `scripts/test-status47.py`
  18419 B at prerun → 18843 B at end; `scripts/test-devsess5.py` ABSENT at
  prerun → PRESENT 4458 B at end; `DEVSESS5-AUDIT.md` ABSENT at prerun →
  PRESENT 19707 B at end. No retry (>1 cap respected; each harness run
  once). In-flight lanes not run (see below).
- Prior HEADs `67ce7cfc66987afd50232f12793205ddcb69a432` (HEALTH65 start)
  and `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` (HEALTH65 prerun/turns/end)
  recorded for delta only.
- ABSENT-SKIP: 0 at run turn — all 12 listed scripts PRESENT at
  prerun/turn/end; substitute `scripts/test-stockready2.py` PRESENT
  8236 B at prerun/end but NOT run (no absent slot; HEALTH63 precedent of
  one substitute run only for absent slots does not apply). No retry.

## Results (12 table rows: 12 listed; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health65.py | 0 | (none) | logs/phase-health66-test-health65.py.log |
| scripts/test-health64.py | 0 | (none) | logs/phase-health66-test-health64.py.log |
| scripts/test-push134.py | 0 | (none) | logs/phase-health66-test-push134.py.log |
| scripts/test-push135.py | 0 | (none) | logs/phase-health66-test-push135.py.log |
| scripts/test-pitgate3.py | 0 | (none) | logs/phase-health66-test-pitgate3.py.log |
| scripts/test-stocksess4.py | 0 | (none) | logs/phase-health66-test-stocksess4.py.log |
| scripts/test-hangsynth41.py | 0 | (none) | logs/phase-health66-test-hangsynth41.py.log |
| scripts/test-release37.py | 0 | (none) | logs/phase-health66-test-release37.py.log |
| scripts/test-assets47.py | 0 | (none) | logs/phase-health66-test-assets47.py.log |
| scripts/test-tmpimage38.py | 0 | (none) | logs/phase-health66-test-tmpimage38.py.log |
| scripts/test-status46.py | 0 | (none) | logs/phase-health66-test-status46.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health66-test-safety1.py.log |

Per-log overall lines: health65 `PASS`; health64 `PASS`; push134
`OVERALL PASS (0 fail)`; push135 `OVERALL PASS (0 fail)`; pitgate3
`RESULT PASS: 0 failure(s), 46 checks`; stocksess4 `PASS`; hangsynth41
`RESULT PASS`; release37 `RESULT PASS`; assets47 `RESULT PASS 121/121`;
tmpimage38 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status46 `RESULT PASS`; safety1 `RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no occurrence; push134/push135 remote-eq-HEAD PASS
  verbatim above (remote=HEAD=21f52228), per brief not FAIL-STATE in any case.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT-SKIP: 0 — none; `scripts/test-stockready2.py` substitute not run.
- `scripts/test-health65.py` — PASS rc0 (own predecessor): script
  PRESENT 3453 B at prerun and end; `HEALTH65-AUDIT.md` PRESENT
  15046 B at prerun/end.
- `scripts/test-health64.py` — PASS rc0: script PRESENT 3540 B at
  prerun and end; `HEALTH64-AUDIT.md` PRESENT 14797 B at prerun/end.
- `scripts/test-push134.py` — PASS rc0: script PRESENT 9938 B at
  prerun/turn/end; `PUSH134-AUDIT.md` PRESENT 3953 B at prerun/end.
- `scripts/test-push135.py` — PASS rc0: script PRESENT 9742 B at
  prerun/turn/end; `PUSH135-AUDIT.md` PRESENT 3890 B at prerun/end.
- `scripts/test-pitgate3.py` — PASS rc0: script PRESENT 7527 B at
  prerun/turn/end; `PITGATE3-AUDIT.md` PRESENT 8155 B at prerun/end.
- `scripts/test-stocksess4.py` — PASS rc0: script PRESENT 8511 B at
  prerun/turn/end; `STOCKSESS4-AUDIT.md` PRESENT 9835 B at prerun/end.
- `scripts/test-hangsynth41.py` — PASS rc0: script PRESENT 19885 B at
  prerun/turn/end; `acpi/HANGSYNTH41-AUDIT.md` PRESENT 62572 B at
  prerun/end; root `HANGSYNTH41-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release37.py` — PASS rc0: script PRESENT 26687 B at
  prerun/turn/end; `RELEASE37-AUDIT.md` PRESENT 36183 B at prerun/end.
- `scripts/test-assets47.py` — PASS rc0: script PRESENT 10171 B at
  prerun/turn/end; `ASSETS47-AUDIT.md` PRESENT 15474 B at prerun/end.
- `scripts/test-tmpimage38.py` — PASS rc0: script PRESENT 4388 B at
  prerun/turn/end; `TMPIMAGE38-AUDIT.md` PRESENT 18103 B at prerun/end.
- `scripts/test-status46.py` — PASS rc0: script PRESENT 17426 B at
  prerun/turn/end; `STATUS46-AUDIT.md` PRESENT 40355 B at prerun/end.
- `scripts/test-safety1.py` — PASS rc0 (listed here): script PRESENT
  10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at
  prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, sizes unchanged vs
  prerun); counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded,
  not executed).
- STATUS47 — in flight per brief, not listed/run here:
  `scripts/test-status47.py` PRESENT 18419 B at prerun → 18843 B at end;
  `STATUS47-AUDIT.md` PRESENT 44156 B at prerun/end. Not run.
- RELEASE38 — in flight per brief, not listed/run here:
  `scripts/test-release38.py` ABSENT at prerun/end;
  `RELEASE38-AUDIT.md` ABSENT at prerun/end. Not run.
- HANGSYNTH42 — in flight per brief, not listed/run here (hangsynth41
  listed PASS): `scripts/test-hangsynth42.py` ABSENT at prerun/end;
  `acpi/HANGSYNTH42-AUDIT.md` ABSENT at prerun/end;
  `HANGSYNTH42-AUDIT.md` ABSENT at prerun/end. Not run.
- ASSETS48 — in flight per brief, not listed/run here (assets47 listed
  PASS): `scripts/test-assets48.py` PRESENT 10708 B at prerun/end;
  `ASSETS48-AUDIT.md` PRESENT 16291 B at prerun/end. Not run.
- TMPIMAGE39 — in flight per brief, not listed/run here (tmpimage38
  listed PASS): `scripts/test-tmpimage39.py` PRESENT 4145 B at prerun/end;
  `TMPIMAGE39-AUDIT.md` PRESENT 18181 B at prerun/end. Not run.
- DEVSESS5 — in flight per brief, not listed/run here:
  `scripts/test-devsess5.py` ABSENT at prerun → PRESENT 4458 B at end;
  `DEVSESS5-AUDIT.md` ABSENT at prerun → PRESENT 19707 B at end. Not run.
- PUSH135-landing — in flight per brief, listed here executed PASS:
  `scripts/test-push135.py` PRESENT 9742 B at prerun/turn/end;
  `PUSH135-AUDIT.md` PRESENT 3890 B at prerun/end. Executed above.

In-flight set per brief: STATUS47/RELEASE38/HANGSYNTH42/ASSETS48/TMPIMAGE39/DEVSESS5/PUSH135-landing (HEAD 21f52228 per HEALTH65 cleanup) — state above each.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 table rows: 12 listed (12 PASS + 0 FAIL-STATE +
0 TRANSIENT-RACE + 0 ENV + 0 ABSENT-SKIP); substitute stockready2 not run.
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 0 = 12.

FAIL harnesses (0): (none)

## Delta vs HEALTH65 (PASS12/ABSENT1-shafix54-skip)

HEALTH65 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start
`67ce7cfc66987afd50232f12793205ddcb69a432`, prerun/turns/end
`ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` (shafix54 ABSENT-SKIP at
turn, substitute safety1 PASS once; push133/push134 PASS remote-eq-HEAD
verbatim there; status45 PASS rc0).
HEALTH66 is PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12, HEAD start/prerun/turns/end
`21f52228c47fe68576884334584304d372cc4968` (no ABSENT-SKIP; safety1 listed
PASS rc0; push134/push135 PASS remote-eq-HEAD verbatim above).
Delta = PASS 0, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT -1, TOTAL -1
(shafix54 ABSENT-SKIP slot gone from run list — safety1 now listed PASS
directly, no substitute needed; listed passes 11→12 offset by total
drop; health65 newly listed PASS replacing health63 slot not in this
run list).

Overlap PASS→PASS rc0 (both sweeps, executed): `test-health64.py`,
`test-push134.py`, `test-stocksess4.py` (plus `test-safety1.py` as
substitute in HEALTH65, listed in HEALTH66, PASS rc0 both).
Newly listed PASS here: `test-health65.py` (own predecessor),
`test-push135.py`, `test-pitgate3.py`, `test-hangsynth41.py`,
`test-release37.py`, `test-assets47.py`, `test-tmpimage38.py`,
`test-status46.py`.
Newly listed FAIL-STATE here: (none).
New ABSENT-SKIP here: (none).
Not in this run list (in HEALTH65, no claim here): `test-health63.py`,
`test-push133.py`, `test-status45.py`, `test-shafix54.py`,
`test-statusrc2.py`, `test-phoneready4.py`, `test-stockready2.py`,
`test-hangsynth40.py`, `test-release36.py`.

In-flight state changes since HEALTH65 brief captures: STATUS47 landed
(script PRESENT grew mid-sweep 18419→18843 B, audit PRESENT, not run;
was ABSENT in HEALTH65); RELEASE38 still in flight (script+audit ABSENT
at end, not run; release37 listed PASS, was in flight in HEALTH65);
HANGSYNTH42 still in flight (script+audit ABSENT at end, not run;
hangsynth41 listed PASS, was in flight in HEALTH65); ASSETS48 landed
(script+audit PRESENT, not run; assets47 listed PASS, was in flight in
HEALTH65); TMPIMAGE39 landed (script+audit PRESENT, not run; tmpimage38
listed PASS, was in flight in HEALTH65); DEVSESS5 landed mid-sweep
(script+audit ABSENT→PRESENT at end, not run); PUSH135 landed and
executed PASS (script+audit PRESENT at turn); HEAD start
`21f52228c47fe68576884334584304d372cc4968` (was
`67ce7cfc66987afd50232f12793205ddcb69a432` HEALTH65 start; HEALTH65
cleanup HEAD also `21f52228c47fe68576884334584304d372cc4968`); excluded
obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health66.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHAs
  (`21f52228c47fe68576884334584304d372cc4968` start/prerun/turns/end,
  `67ce7cfc66987afd50232f12793205ddcb69a432` HEALTH65 start,
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` HEALTH65 prerun/turns/end),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `PASS remote-eq-HEAD remote=21f52228c47fe68576884334584304d372cc4968 HEAD=21f52228c47fe68576884334584304d372cc4968 COMMIT=ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`,
  `PASS remote-eq-HEAD remote=21f52228c47fe68576884334584304d372cc4968 HEAD=21f52228c47fe68576884334584304d372cc4968 COMMIT=21f52228c47fe68576884334584304d372cc4968`,
  `RESULT PASS: 0 failure(s), 46 checks`,
  `RESULT PASS 121/121`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute not run statement),
  each excluded name, and each in-flight name (`scripts/test-status47.py`,
  `STATUS47-AUDIT.md`, `scripts/test-release38.py`, `RELEASE38-AUDIT.md`,
  `scripts/test-hangsynth42.py`, `acpi/HANGSYNTH42-AUDIT.md`,
  `HANGSYNTH42-AUDIT.md`, `scripts/test-assets48.py`, `ASSETS48-AUDIT.md`,
  `scripts/test-tmpimage39.py`, `TMPIMAGE39-AUDIT.md`,
  `scripts/test-devsess5.py`, `DEVSESS5-AUDIT.md`,
  `scripts/test-push135.py`, `PUSH135-AUDIT.md`,
  `scripts/test-push134.py`, `PUSH134-AUDIT.md`,
  `scripts/test-pitgate3.py`, `PITGATE3-AUDIT.md`,
  `scripts/test-stocksess4.py`, `STOCKSESS4-AUDIT.md`,
  `scripts/test-hangsynth41.py`, `acpi/HANGSYNTH41-AUDIT.md`,
  `HANGSYNTH41-AUDIT.md`, `scripts/test-release37.py`, `RELEASE37-AUDIT.md`,
  `scripts/test-assets47.py`, `ASSETS47-AUDIT.md`,
  `scripts/test-tmpimage38.py`, `TMPIMAGE38-AUDIT.md`,
  `scripts/test-status46.py`, `STATUS46-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `HEALTH65-AUDIT.md`, `HEALTH64-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health66/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health66-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health66-test-health66.py.log`).

## Cleanup

Scratch `tmp/phase-health66/` removed at lane end, verified absent
(`logs/phase-health66-cleanup.log`).
Deliverables only: `HEALTH66-AUDIT.md`, `scripts/test-health66.py`,
`logs/phase-health66-*.log`.
