# HEALTH49-AUDIT — harness health snapshot #49 (health48, health47, push112, push113 ABSENT-SKIP, hangsynth25, release25, assets27, tmpimage14, devsess2, stocksess1, guide42, status32 + safety1 substitute; 11 of 12 listed present at run turns, 1 ABSENT-SKIP, substitute safety1 run once)

Lane HEALTH49 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health49/`, removed at end). Evidence:
`logs/phase-health49-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

## HEAD (start/end)

- HEAD start: `2bc972ca1fc2d0df02424020ba29d56ebafee0e0`
  (`logs/phase-health49-prerun.log`, 2026-12-12T02:38:04+02:00). Brief
  expected start `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` (PUSH112
  commit) — matches.
- HEAD end: `2bc972ca1fc2d0df02424020ba29d56ebafee0e0`
  (`logs/phase-health49-excluded-end.log`, 2026-12-12T02:38:20+02:00).
  HEAD unchanged start → sweep-end. PUSH113 may land: noted — did not
  land during sweep: `scripts/test-push113.py` and `PUSH113-AUDIT.md`
  are ABSENT at prerun, at its run turn, and at sweep-end (see
  ABSENT-SKIP below), so no PUSH113 landing is verified here (not run).
  `HEAD-at-end=2bc972ca1fc2d0df02424020ba29d56ebafee0e0` in all 13 run
  rows incl. substitute and the ABSENT-SKIP log. `remote-eq-HEAD`
  PASS for push112 at HEAD (line below).
- ABSENT-SKIP: 1 — `scripts/test-push113.py` absent at prerun, at its
  run turn, and at end; substitute `scripts/test-safety1.py` run once
  PASS (row below). All other 11 listed scripts PRESENT at run turn.
  No retry (>1 cap respected; checked once at its run turn, no retry).

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health48.py | 0 | (none) | logs/phase-health49-test-health48.py.log |
| scripts/test-health47.py | 0 | (none) | logs/phase-health49-test-health47.py.log |
| scripts/test-push112.py | 0 | (none) | logs/phase-health49-test-push112.py.log |
| scripts/test-push113.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push113.py` absent at prerun, run turn and end; substituted `scripts/test-safety1.py` run once below | logs/phase-health49-test-push113.py.log |
| scripts/test-hangsynth25.py | 0 | (none) | logs/phase-health49-test-hangsynth25.py.log |
| scripts/test-release25.py | 0 | (none) | logs/phase-health49-test-release25.py.log |
| scripts/test-assets27.py | 0 | (none) | logs/phase-health49-test-assets27.py.log |
| scripts/test-tmpimage14.py | 0 | (none) | logs/phase-health49-test-tmpimage14.py.log |
| scripts/test-devsess2.py | 0 | (none) | logs/phase-health49-test-devsess2.py.log |
| scripts/test-stocksess1.py | 0 | (none) | logs/phase-health49-test-stocksess1.py.log |
| scripts/test-guide42.py | 0 | (none) | logs/phase-health49-test-guide42.py.log |
| scripts/test-status32.py | 0 | (none) | logs/phase-health49-test-status32.py.log |
| scripts/test-safety1.py (substitute for test-push113.py) | 0 | (none) | logs/phase-health49-test-safety1.py.log |

Per-log overall lines: health48 `PASS`; health47 `PASS`; push112
`OVERALL PASS (0 fail)`; push113 ABSENT-SKIP (no run); hangsynth25
`RESULT PASS`; release25 `RESULT PASS`; assets27 `RESULT PASS 168/168`;
tmpimage14
`PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
devsess2 `RESULT PASS: 0 failure(s), 37 checks`; stocksess1 `PASS`;
guide42 `RESULT PASS: 0 failure(s), 26 checks`; status32
`RESULT PASS`; safety1 substitute `RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- None. Zero FAIL asserts in all executed logs (`grep ^FAIL` empty),
  zero ENV (no rc 124/timeout), one run each, no retry (>1 cap respected).
- `scripts/test-push113.py` — ABSENT-SKIP at run turn (in-flight token
  in brief; HEAD unchanged, see above): script ABSENT at prerun, run
  turn and end; `PUSH113-AUDIT.md` ABSENT at prerun and end. Not run.
  Substitute `scripts/test-safety1.py` PASS rc0: script PRESENT
  10359 B at prerun and end; `SAFETY1-AUDIT.md` PRESENT 51598 B.
- `scripts/test-push112.py` — PASS rc0 at run turn (was ABSENT-SKIP
  in HEALTH48, now present):
  `remote-eq-HEAD remote=2bc972ca1fc2d0df02424020ba29d56ebafee0e0 HEAD=2bc972ca1fc2d0df02424020ba29d56ebafee0e0 COMMIT=2bc972ca1fc2d0df02424020ba29d56ebafee0e0`.
  Script PRESENT 9654 B at prerun and end; `PUSH112-AUDIT.md` PRESENT 6500 B.
- `scripts/test-health48.py` — PASS rc0 (new sweep's own predecessor):
  script PRESENT 2894 B at prerun and end; `HEALTH48-AUDIT.md` PRESENT 13391 B.
- `scripts/test-health47.py` — PASS rc0: script PRESENT 2865 B at
  prerun and end; `HEALTH47-AUDIT.md` PRESENT 14094 B.
- `scripts/test-hangsynth25.py` — PASS rc0: former fail
  `FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live` absent
  here, overall `RESULT PASS`. Script PRESENT 17860 B, sha256
  `fe8cdb478bced5cd3c0b58771a6b0e898f0b4bb26698945518640284f9d054a0`
  before/after identical (no mid-run edit).
  `HANGSYNTH25-AUDIT.md` ABSENT at root; `acpi/HANGSYNTH25-AUDIT.md` PRESENT 31635 B.
- `scripts/test-release25.py` — PASS rc0 (in-flight in HEALTH48, now
  listed): script PRESENT 22142 B at prerun and end;
  `RELEASE25-AUDIT.md` PRESENT 32907 B at end.
- `scripts/test-assets27.py` — PASS rc0 (in-flight in HEALTH48, script
  absent then, now listed): script PRESENT 12679 B at prerun and end;
  `ASSETS27-AUDIT.md` PRESENT 19116 B.
- `scripts/test-tmpimage14.py` — PASS rc0 (in-flight in HEALTH48, now
  listed): script PRESENT 3267 B at prerun and end;
  `TMPIMAGE14-AUDIT.md` PRESENT 15282 B.
- `scripts/test-devsess2.py` — PASS rc0 (in-flight in HEALTH48, script
  absent then, now listed): script PRESENT 4050 B at prerun and end;
  `DEVSESS2-AUDIT.md` PRESENT 14871 B.
- `scripts/test-stocksess1.py` — PASS rc0 (newly listed; also an
  in-flight token in brief, script+audit present at run turn):
  script PRESENT 5253 B at prerun and end;
  `STOCKSESS1-AUDIT.md` PRESENT 7226 B.
- `scripts/test-guide42.py` — PASS rc0: script PRESENT 4946 B at
  prerun and end; `GUIDE42-AUDIT.md` PRESENT 4313 B.
- `scripts/test-status32.py` — PASS rc0 (in-flight in HEALTH48, now
  listed): script PRESENT 14868 B at prerun and end;
  `STATUS32-AUDIT.md` PRESENT 34982 B.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS33 — in flight (listed harness here is status32, run PASS above):
  `scripts/test-status33.py` PRESENT at prerun and end (15246 B);
  `STATUS33-AUDIT.md` PRESENT at prerun and end (35978 B). Not run.
- RELEASE26 — in flight (listed harness here is release25, run PASS above):
  `scripts/test-release26.py` ABSENT at prerun and end;
  `RELEASE26-AUDIT.md` ABSENT at prerun and end. Not run.
- HANGSYNTH29 — in flight (listed harness here is hangsynth25, run PASS above):
  `scripts/test-hangsynth29.py` PRESENT at prerun and end (18434 B);
  `HANGSYNTH29-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH29-AUDIT.md` PRESENT at prerun and end (32785 B). Not run.
- ASSETS28 — in flight (listed harness here is assets27, run PASS above):
  `scripts/test-assets28.py` PRESENT at prerun and end (13291 B);
  `ASSETS28-AUDIT.md` PRESENT at prerun and end (20371 B). Not run.
- TMPIMAGE16 — in flight (listed harness here is tmpimage14, run PASS above):
  `scripts/test-tmpimage16.py` PRESENT at prerun and end (3286 B);
  `TMPIMAGE16-AUDIT.md` PRESENT at prerun and end (15121 B). Not run.
- STOCKSESS1 — in-flight token in brief and also listed here (run PASS
  above): `scripts/test-stocksess1.py` PRESENT at prerun, run turn and
  end (5253 B); `STOCKSESS1-AUDIT.md` PRESENT at prerun and end (7226 B).
- PUSH113 — in-flight token in brief, HEAD unchanged (see HEAD above),
  counted ABSENT-SKIP above:
  `scripts/test-push113.py` ABSENT at prerun, run turn and end;
  `PUSH113-AUDIT.md` ABSENT at prerun and end. Not run.

In-flight set per brief: STATUS33/RELEASE26/HANGSYNTH29/ASSETS28/TMPIMAGE16/STOCKSESS1/PUSH113 — state above each.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 13 table rows: 12 executed runs (11 listed present PASS +
substitute safety1 PASS = PASS: 12 total) + 1 ABSENT-SKIP
(`scripts/test-push113.py`).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH48 (PASS12/ABSENT1-push112)

HEALTH48 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start
`b6042383062a6455b8b85cbc05b0f2b918824f1a` → sweep-end
`b6042383062a6455b8b85cbc05b0f2b918824f1a` (HEAD later moved to
`2bc972ca1fc2d0df02424020ba29d56ebafee0e0` before its post-cleanup rerun;
ABSENT-SKIP was `scripts/test-push112.py`).
HEALTH49 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 1,
TOTAL: 13, HEAD start `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` → sweep-end
`2bc972ca1fc2d0df02424020ba29d56ebafee0e0` (HEAD unchanged in sweep;
brief-expected start `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` matches;
ABSENT-SKIP is now `scripts/test-push113.py`; PUSH113 did not land).
Delta = PASS 0, FAIL-STATE 0, ABSENT 0, TOTAL 0 (executed runs 12 in
both sweeps). PASS count unchanged: push112 ABSENT-SKIP→PASS is offset
by push113 newly listed ABSENT-SKIP, with substitute safety1 PASS in
both sweeps.

Overlaps PASS→PASS rc0 (both sweeps, executed): `test-health47.py`,
`test-hangsynth25.py`, `test-guide42.py`,
substitute `test-safety1.py`.
Newly listed here (in-flight in HEALTH48 or new): `test-health48.py`
PASS (new sweep's own predecessor); `test-push112.py` PASS (was
ABSENT-SKIP in HEALTH48); `test-push113.py` ABSENT-SKIP (in-flight
token in brief, script+audit absent at prerun/run/end);
`test-release25.py` PASS (was in-flight in HEALTH48);
`test-assets27.py` PASS (was in-flight in HEALTH48, script then absent);
`test-tmpimage14.py` PASS (was in-flight in HEALTH48);
`test-devsess2.py` PASS (was in-flight in HEALTH48, script then absent);
`test-stocksess1.py` PASS (newly listed);
`test-status32.py` PASS (was in-flight in HEALTH48).
Not in this run list (in HEALTH48, no claim here): `test-health46.py`,
`test-push111.py`, `test-assets26.py`, `test-tmpimage13.py`,
`test-devsess1.py`, `test-stockzip1.py`, `test-status31.py`.

In-flight state changes since HEALTH48 captures: STATUS33/RELEASE26/
HANGSYNTH29/ASSETS28/TMPIMAGE16/STOCKSESS1/PUSH113 now the in-flight set
(above); STATUS32/RELEASE25/ASSETS27/TMPIMAGE14/DEVSESS2 no longer in
flight as such (scripts+audit run here PASS); PUSH112 script+audit
ABSENT→PRESENT (9654 B, 6500 B) with `remote-eq-HEAD` holding at HEAD
`2bc972ca1fc2d0df02424020ba29d56ebafee0e0`; stocksess1 newly listed PASS;
STATUS33 script+audit PRESENT (15246 B, 35978 B); RELEASE26 script+audit
ABSENT; HANGSYNTH29 script PRESENT (18434 B), root audit ABSENT, acpi audit
PRESENT (32785 B); ASSETS28 script+audit PRESENT (13291 B, 20371 B);
TMPIMAGE16 script+audit PRESENT (3286 B, 15121 B); STOCKSESS1 script+audit
PRESENT (5253 B, 7226 B); PUSH113 script+audit ABSENT at prerun/run/end with
HEAD unchanged at `2bc972ca1fc2d0df02424020ba29d56ebafee0e0`; excluded
obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health49.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`2bc972ca1fc2d0df02424020ba29d56ebafee0e0` sweep,
  `b6042383062a6455b8b85cbc05b0f2b918824f1a` HEALTH48 sweep),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`, `STOCK-READY.md:40 GUIDE41 L40 verbatim live`,
  every table harness name incl. `scripts/test-safety1.py`,
  each excluded name, and each in-flight name (`scripts/test-status33.py`,
  `STATUS33-AUDIT.md`, `scripts/test-release26.py`, `RELEASE26-AUDIT.md`,
  `scripts/test-hangsynth29.py`, `HANGSYNTH29-AUDIT.md`,
  `acpi/HANGSYNTH29-AUDIT.md`, `scripts/test-assets28.py`, `ASSETS28-AUDIT.md`,
  `scripts/test-tmpimage16.py`, `TMPIMAGE16-AUDIT.md`,
  `scripts/test-stocksess1.py`, `STOCKSESS1-AUDIT.md`,
  `scripts/test-push113.py`, `PUSH113-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health49/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health49-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health49-test-health49.py.log`).

## Cleanup

Scratch `tmp/phase-health49/` removed at lane end, verified absent
(`logs/phase-health49-cleanup.log`).
Deliverables only: `HEALTH49-AUDIT.md`, `scripts/test-health49.py`,
`logs/phase-health49-*.log`.
