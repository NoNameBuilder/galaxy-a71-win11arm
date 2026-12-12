# HEALTH73-AUDIT — harness health snapshot #73 (health72, health71, push140, push141 ABSENT-SKIP, devsess6, pitgate4, hangsynth45, release43, assets55, tmpimage47, status53, safety1; 11 of 12 listed present at prerun/turn/sweep-end, 1 ABSENT-SKIP + substitute stockready2; 12 executed runs)

Lane HEALTH73 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health73/`, removed at end). Evidence:
`logs/phase-health73-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push140 PASS with remote-eq-HEAD verbatim below; push141 ABSENT-SKIP
(no remote line, not run). Classified TRANSIENT-RACE: 0.

## HEAD (start/end)

- HEAD start: `8544b4bd45734b124bad122a0ddce7279c72b3f9`
  (brief stated HEAD e3180cbc PUSH140 per HEALTH72 end; HEAD had moved by
  first probe, prerun `logs/phase-health73-prerun.log`, and every listed
  harness turn header).
- HEAD end: `8544b4bd45734b124bad122a0ddce7279c72b3f9`
  (`logs/phase-health73-end.log` recaptured at lane end; every executed
  turn log `HEAD-at-end=8544b4bd45734b124bad122a0ddce7279c72b3f9`, no move
  during executed runs or seed phase).
- ABSENT-SKIP: 1 at run turn — `scripts/test-push141.py` ABSENT at
  prerun/turn/sweep-end; substitute `scripts/test-stockready2.py`
  PRESENT 8236 B at prerun/end, run once PASS rc0. All other 11 listed
  PRESENT at prerun/turn/sweep-end. No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health72.py | 0 | (none) | logs/phase-health73-test-health72.py.log |
| scripts/test-health71.py | 0 | (none) | logs/phase-health73-test-health71.py.log |
| scripts/test-push140.py | 0 | (none) | logs/phase-health73-test-push140.py.log |
| scripts/test-push141.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push141.py` absent at prerun/turn/sweep-end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health73-test-push141.py.log |
| scripts/test-devsess6.py | 0 | (none) | logs/phase-health73-test-devsess6.py.log |
| scripts/test-pitgate4.py | 0 | (none) | logs/phase-health73-test-pitgate4.py.log |
| scripts/test-hangsynth45.py | 0 | (none) | logs/phase-health73-test-hangsynth45.py.log |
| scripts/test-release43.py | 0 | (none) | logs/phase-health73-test-release43.py.log |
| scripts/test-assets55.py | 0 | (none) | logs/phase-health73-test-assets55.py.log |
| scripts/test-tmpimage47.py | 0 | (none) | logs/phase-health73-test-tmpimage47.py.log |
| scripts/test-status53.py | 0 | (none) | logs/phase-health73-test-status53.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health73-test-safety1.py.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health73-test-stockready2.py.log |

Per-log overall lines: health72 `PASS` (+ `RESULT PASS 159/159` token,
`OVERALL PASS`); health71 `PASS` (+ `RESULT PASS 172/172` token inside
health71 log history, `OVERALL PASS`);
push140 `PASS remote-eq-HEAD remote=8544b4bd45734b124bad122a0ddce7279c72b3f9 HEAD=8544b4bd45734b124bad122a0ddce7279c72b3f9 COMMIT=e3180cbcbdeb660c7423fb1886c77937876f5751` + `OVERALL PASS (0 fail)`;
devsess6 `RESULT PASS: 0 failure(s), 49 checks`;
pitgate4 `RESULT PASS: 0 failure(s), 48 checks`;
hangsynth45 `RESULT PASS`; release43 `RESULT PASS`;
assets55 `RESULT PASS 129/129`;
tmpimage47 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status53 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No `FAIL ` assert lines, no Traceback
in any executed log.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no occurrence; push140 remote-eq-HEAD PASS
  verbatim above, push141 ABSENT-SKIP (no remote line), per brief not
  FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 1 — `scripts/test-push141.py` (substitute stockready2 PASS, run once).
- `scripts/test-health72.py` — PASS rc0 (own predecessor): script
  PRESENT 3373 B at prerun/end; `HEALTH72-AUDIT.md` PRESENT 14667 B at prerun/end.
- `scripts/test-health71.py` — PASS rc0: script PRESENT 3301 B at
  prerun/end; `HEALTH71-AUDIT.md` PRESENT 16252 B at prerun/end.
- `scripts/test-push140.py` — PASS rc0: script PRESENT 9690 B at
  prerun/turn/sweep-end; `PUSH140-AUDIT.md` PRESENT 3617 B at prerun/end.
- `scripts/test-push141.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn/sweep-end; `PUSH141-AUDIT.md` ABSENT at prerun/sweep-end/end.
- `scripts/test-devsess6.py` — PASS rc0: script PRESENT 4435 B at
  prerun/turn/sweep-end; `DEVSESS6-AUDIT.md` PRESENT 18344 B at prerun/end.
- `scripts/test-pitgate4.py` — PASS rc0: script PRESENT 7560 B at
  prerun/turn/sweep-end; `PITGATE4-AUDIT.md` PRESENT 7936 B at prerun/end.
- `scripts/test-hangsynth45.py` — PASS rc0: script PRESENT 20402 B at
  prerun/turn/sweep-end; `HANGSYNTH45-AUDIT.md` ABSENT, `acpi/HANGSYNTH45-AUDIT.md` PRESENT 72409 B at prerun/end.
- `scripts/test-release43.py` — PASS rc0: script PRESENT 18997 B at
  prerun/turn/sweep-end; `RELEASE43-AUDIT.md` PRESENT 35762 B at prerun/end.
- `scripts/test-assets55.py` — PASS rc0: script PRESENT 10737 B at
  prerun/turn/sweep-end; `ASSETS55-AUDIT.md` PRESENT 16844 B at prerun/end.
- `scripts/test-tmpimage47.py` — PASS rc0: script PRESENT 4383 B at
  prerun/turn/sweep-end; `TMPIMAGE47-AUDIT.md` PRESENT 17966 B at prerun/end.
- `scripts/test-status53.py` — PASS rc0: script PRESENT 17342 B at
  prerun/turn/sweep-end; `STATUS53-AUDIT.md` PRESENT 46851 B at prerun, 47010 B at end capture (script size unchanged).
- `scripts/test-safety1.py` — PASS rc0: script PRESENT
  10359 B at prerun/turn/sweep-end; `SAFETY1-AUDIT.md` PRESENT 51598 B at
  prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT
  8236 B at prerun/turn/sweep-end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at prerun check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS53 — in flight per brief, listed here executed PASS:
  `scripts/test-status53.py` PRESENT 17342 B at prerun/turn/sweep-end;
  `STATUS53-AUDIT.md` PRESENT 46851 B at prerun, 47010 B at end. Executed above.
- RELEASE44 — in flight per brief, NOT listed here (release43 listed):
  `scripts/test-release44.py` PRESENT 18769 B at prerun/end;
  `RELEASE44-AUDIT.md` PRESENT 34135 B at prerun/end. Not run.
- HANGSYNTH46 — in flight per brief, NOT listed here (hangsynth45 listed):
  `scripts/test-hangsynth46.py` ABSENT at prerun/end;
  `HANGSYNTH46-AUDIT.md` ABSENT, `acpi/HANGSYNTH46-AUDIT.md` PRESENT 74169 B at prerun/end. Not run.
- ASSETS55 — in flight per brief, listed here executed PASS:
  `scripts/test-assets55.py` PRESENT 10737 B at prerun/turn/sweep-end;
  `ASSETS55-AUDIT.md` PRESENT 16844 B at prerun/end. Executed above.
- TMPIMAGE48 — in flight per brief, NOT listed here (tmpimage47 listed):
  `scripts/test-tmpimage48.py` ABSENT at prerun/end;
  `TMPIMAGE48-AUDIT.md` ABSENT at prerun/end. Not run.
- DEVSESS6 — in flight per brief, listed here executed PASS:
  `scripts/test-devsess6.py` PRESENT 4435 B at prerun/turn/sweep-end;
  `DEVSESS6-AUDIT.md` PRESENT 18344 B at prerun/end. Executed above.
- PUSH141 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push141.py` ABSENT at prerun/turn/sweep-end;
  `PUSH141-AUDIT.md` ABSENT at prerun/end. Not run; substitute above.

In-flight set per brief: STATUS53/RELEASE44/HANGSYNTH46/ASSETS55/TMPIMAGE48/DEVSESS6/PUSH141 (HEAD e3180cbc PUSH140 per HEALTH72 end) — state above each. HEAD start/end `8544b4bd45734b124bad122a0ddce7279c72b3f9`.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 executed runs (11 listed present + substitute
`scripts/test-stockready2.py`, run once for the absent slot) + 1
ABSENT-SKIP (`scripts/test-push141.py`).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH72 (PASS12/ABSENT1-push141)

HEALTH72 was PASS twelve, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start/end
`e3180cbcbdeb660c7423fb1886c77937876f5751` (1 ABSENT-SKIP push141 +
substitute stockready2 PASS; push139/push140 PASS remote-eq-HEAD).
HEALTH73 is PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start/end
`8544b4bd45734b124bad122a0ddce7279c72b3f9` (1 ABSENT-SKIP push141 carried +
substitute stockready2 PASS; push140 PASS remote-eq-HEAD verbatim).
Delta = PASS 0, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT 0, TOTAL 0
(substitute PASS unchanged at 1 run; 11 listed present both sweeps).

Overlap PASS→PASS rc0 (both sweeps, executed): `test-health71.py`,
`test-push140.py`, `test-pitgate4.py`, `test-hangsynth45.py`,
`test-safety1.py`; substitute both sweeps: `test-stockready2.py`.
Newly listed PASS here: `test-health72.py` (own predecessor),
`test-devsess6.py`, `test-release43.py`, `test-assets55.py`,
`test-tmpimage47.py`, `test-status53.py`.
Newly listed FAIL-STATE here: (none).
Carried ABSENT-SKIP → ABSENT-SKIP here: `test-push141.py`;
new ABSENT-SKIP here: (none); carried ABSENT-SKIP → PASS here: (none).
Not in this run list (in HEALTH72, no claim here): `test-health70.py`,
`test-push139.py`, `test-release42.py`, `test-assets54.py`,
`test-tmpimage46.py`, `test-status52.py`.

In-flight state changes since HEALTH72 brief captures: PUSH141 in flight
carried (script+audit ABSENT, ABSENT-SKIP both sweeps; push140 listed PASS
remote-eq-HEAD at new HEAD both sweeps); STATUS53 landed and executed PASS
(status52 ran PASS in HEALTH72); RELEASE44 in flight
(script+audit PRESENT, not listed/not run; release43 listed PASS here,
release42 ran PASS there; release43 was in-flight PRESENT there);
HANGSYNTH46 in flight (script ABSENT, root audit ABSENT, acpi audit PRESENT, not run; hangsynth45 listed PASS here and there);
ASSETS55 landed and executed PASS (was ABSENT in flight there; assets54 ran PASS there);
TMPIMAGE48 in flight (script+audit ABSENT, not run; tmpimage47 listed PASS here, landed after HEALTH72 sweep);
DEVSESS6 landed and executed PASS (was ABSENT in flight there);
HEAD start/end `8544b4bd45734b124bad122a0ddce7279c72b3f9` (moved from
`e3180cbcbdeb660c7423fb1886c77937876f5751` before first probe, no move during executed runs);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health73.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHA
  (`8544b4bd45734b124bad122a0ddce7279c72b3f9`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=8544b4bd45734b124bad122a0ddce7279c72b3f9 HEAD=8544b4bd45734b124bad122a0ddce7279c72b3f9 COMMIT=e3180cbcbdeb660c7423fb1886c77937876f5751`,
  `RESULT PASS 129/129`,
  `RESULT PASS: 0 failure(s), 49 checks`,
  `RESULT PASS: 0 failure(s), 48 checks`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS 159/159`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `OVERALL PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit name (`scripts/test-status53.py`,
  `STATUS53-AUDIT.md`, `scripts/test-release44.py`, `RELEASE44-AUDIT.md`,
  `scripts/test-release43.py`, `RELEASE43-AUDIT.md`,
  `scripts/test-hangsynth46.py`, `HANGSYNTH46-AUDIT.md`,
  `acpi/HANGSYNTH46-AUDIT.md`,
  `scripts/test-assets55.py`, `ASSETS55-AUDIT.md`,
  `scripts/test-tmpimage48.py`, `TMPIMAGE48-AUDIT.md`,
  `scripts/test-devsess6.py`, `DEVSESS6-AUDIT.md`,
  `scripts/test-push141.py`, `PUSH141-AUDIT.md`,
  `scripts/test-push140.py`, `PUSH140-AUDIT.md`,
  `scripts/test-pitgate4.py`, `PITGATE4-AUDIT.md`,
  `scripts/test-hangsynth45.py`, `HANGSYNTH45-AUDIT.md`,
  `acpi/HANGSYNTH45-AUDIT.md`,
  `scripts/test-tmpimage47.py`, `TMPIMAGE47-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `HEALTH72-AUDIT.md`, `HEALTH71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health73/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health73-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health73-test-health73.py.log`).

## Cleanup

Scratch `tmp/phase-health73/` removed at lane end, verified absent
(`logs/phase-health73-cleanup.log`).
Deliverables only: `HEALTH73-AUDIT.md`, `scripts/test-health73.py`,
`logs/phase-health73-*.log`.
