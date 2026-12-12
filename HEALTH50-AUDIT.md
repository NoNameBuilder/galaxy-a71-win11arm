# HEALTH50-AUDIT — harness health snapshot #50 (health49, health48, push112, push113, stocksess1, devsess2, hangsynth29, release25, assets28, tmpimage16, status33, guide42; 12 of 12 listed present at run turns, 0 ABSENT-SKIP, substitute safety1 not run)

Lane HEALTH50 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health50/`, removed at end). Evidence:
`logs/phase-health50-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

## HEAD (start/end)

- HEAD start: `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`
  (`logs/phase-health50-prerun.log`, 2026-12-12T02:39:41+02:00). Brief
  expected start `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` (PUSH112
  commit) — does NOT match: HEAD start is already one commit ahead at
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` (the PUSH113 commit per
  test-push113.py `COMMIT=379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`).
- HEAD end: `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`
  (`logs/phase-health50-excluded-end.log`, 2026-12-12T02:39:54+02:00).
  HEAD unchanged start → sweep-end. PUSH113 may land: noted — its script
  was absent at the initial probe, present at prerun, run PASS at its
  run turn, and its audit present at sweep-end (see ABSENT-SKIP below);
  no HEAD move during the sweep verifies a further landing here.
  `remote-eq-HEAD` PASS for push112 and push113 at HEAD `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` (lines below).
- ABSENT-SKIP: 0 — all 12 listed scripts PRESENT at their run turns.
  `scripts/test-push113.py` was absent at the initial probe (before
  prerun) but PRESENT (9518 B) at prerun, at its run turn, and at end;
  substitute `scripts/test-safety1.py` therefore NOT run (present
  10359 B at prerun and end; run only on absence). No retry (>1 cap
  respected; each harness run once).

## Results (12 table rows: 12 listed executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health49.py | 0 | (none) | logs/phase-health50-test-health49.py.log |
| scripts/test-health48.py | 0 | (none) | logs/phase-health50-test-health48.py.log |
| scripts/test-push112.py | 0 | (none) | logs/phase-health50-test-push112.py.log |
| scripts/test-push113.py | 0 | (none) | logs/phase-health50-test-push113.py.log |
| scripts/test-stocksess1.py | 0 | (none) | logs/phase-health50-test-stocksess1.py.log |
| scripts/test-devsess2.py | 0 | (none) | logs/phase-health50-test-devsess2.py.log |
| scripts/test-hangsynth29.py | 0 | (none) | logs/phase-health50-test-hangsynth29.py.log |
| scripts/test-release25.py | 0 | (none) | logs/phase-health50-test-release25.py.log |
| scripts/test-assets28.py | 0 | (none) | logs/phase-health50-test-assets28.py.log |
| scripts/test-tmpimage16.py | 0 | (none) | logs/phase-health50-test-tmpimage16.py.log |
| scripts/test-status33.py | 0 | (none) | logs/phase-health50-test-status33.py.log |
| scripts/test-guide42.py | 0 | (none) | logs/phase-health50-test-guide42.py.log |

Per-log overall lines: health49 `PASS`; health48 `PASS`; push112
`OVERALL PASS (0 fail)`; push113 `OVERALL PASS (0 fail)`; stocksess1
`PASS`; devsess2 `RESULT PASS: 0 failure(s), 37 checks`; hangsynth29
`RESULT PASS`; release25 `RESULT PASS`; assets28 `RESULT PASS 183/183`;
tmpimage16
`PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status33 `RESULT PASS`; guide42 `RESULT PASS: 0 failure(s), 26 checks`.

FAIL classification:

- None. Zero FAIL asserts in all executed logs (`grep ^FAIL` empty),
  zero ENV (no rc 124/timeout), one run each, no retry (>1 cap respected).
- `scripts/test-push113.py` — PASS rc0 at run turn (was ABSENT-SKIP in
  HEALTH49, now present): absent at initial probe, PRESENT 9518 B at
  prerun, run turn and end; `PUSH113-AUDIT.md` ABSENT at prerun and run
  turn, PRESENT 6639 B at end.
  `remote-eq-HEAD remote=379080ff2e25b7c17c1b809ffc3fecaefa3c7af5 HEAD=379080ff2e25b7c17c1b809ffc3fecaefa3c7af5 COMMIT=379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`.
  Substitute `scripts/test-safety1.py` present but NOT run (no absence).
- `scripts/test-push112.py` — PASS rc0 at run turn:
  `remote-eq-HEAD remote=379080ff2e25b7c17c1b809ffc3fecaefa3c7af5 HEAD=379080ff2e25b7c17c1b809ffc3fecaefa3c7af5 COMMIT=2bc972ca1fc2d0df02424020ba29d56ebafee0e0`.
  Script PRESENT 9654 B at prerun and end; `PUSH112-AUDIT.md` PRESENT 6500 B.
- `scripts/test-health49.py` — PASS rc0 (new sweep's own predecessor):
  script PRESENT 2865 B at prerun and end, sha256
  `bb61539721d3b7f03b1c5d67b5bfe2c1ddeb7d826addd0383c52520a7db7d315`
  before/after identical (no mid-run edit); `HEALTH49-AUDIT.md` PRESENT 13595 B.
- `scripts/test-health48.py` — PASS rc0: script PRESENT 2894 B at
  prerun and end; `HEALTH48-AUDIT.md` PRESENT 13391 B.
- `scripts/test-hangsynth29.py` — PASS rc0: script PRESENT 18434 B,
  sha256 `8397bffa5201fcef41433c1dd5c385421f342d2c0328fa6ddb32e5f5ca373bad`
  before/after identical (no mid-run edit);
  `HANGSYNTH29-AUDIT.md` ABSENT at root; `acpi/HANGSYNTH29-AUDIT.md` PRESENT 32785 B.
- `scripts/test-release25.py` — PASS rc0: script PRESENT 22142 B at
  prerun and end; `RELEASE25-AUDIT.md` PRESENT 32907 B.
- `scripts/test-assets28.py` — PASS rc0: script PRESENT 13291 B at
  prerun and end; `ASSETS28-AUDIT.md` PRESENT 20371 B.
- `scripts/test-tmpimage16.py` — PASS rc0: script PRESENT 3286 B at
  prerun and end; `TMPIMAGE16-AUDIT.md` PRESENT 15121 B.
- `scripts/test-devsess2.py` — PASS rc0: script PRESENT 4050 B at
  prerun and end; `DEVSESS2-AUDIT.md` PRESENT 14871 B.
- `scripts/test-stocksess1.py` — PASS rc0: script PRESENT 5253 B at
  prerun and end; `STOCKSESS1-AUDIT.md` PRESENT 7226 B.
- `scripts/test-guide42.py` — PASS rc0: script PRESENT 4946 B at
  prerun and end; `GUIDE42-AUDIT.md` PRESENT 4313 B.
- `scripts/test-status33.py` — PASS rc0: script PRESENT 15246 B at
  prerun and end; `STATUS33-AUDIT.md` PRESENT 35978 B.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS34 — in flight (listed harness here is status33, run PASS above):
  `scripts/test-status34.py` ABSENT at prerun, PRESENT at end (15818 B);
  `STATUS34-AUDIT.md` PRESENT at prerun and end (39606 B). Not run.
- RELEASE26 — in flight (listed harness here is release25, run PASS above):
  `scripts/test-release26.py` PRESENT at prerun and end (22340 B);
  `RELEASE26-AUDIT.md` PRESENT at prerun (34179 B) and end (34243 B). Not run.
- HANGSYNTH30 — in flight (listed harness here is hangsynth29, run PASS above):
  `scripts/test-hangsynth30.py` ABSENT at prerun and end;
  `HANGSYNTH30-AUDIT.md` ABSENT at root at prerun and end;
  `acpi/HANGSYNTH30-AUDIT.md` ABSENT at prerun, PRESENT at end (34244 B). Not run.
- ASSETS29 — in flight (listed harness here is assets28, run PASS above):
  `scripts/test-assets29.py` ABSENT at prerun and end;
  `ASSETS29-AUDIT.md` ABSENT at prerun, PRESENT at end (18089 B). Not run.
- TMPIMAGE17 — in flight (listed harness here is tmpimage16, run PASS above):
  `scripts/test-tmpimage17.py` ABSENT at prerun and end;
  `TMPIMAGE17-AUDIT.md` ABSENT at prerun and end. Not run.
- STOCKSESS2 — in flight (listed harness here is stocksess1, run PASS above):
  `scripts/test-stocksess2.py` ABSENT at prerun and end;
  `STOCKSESS2-AUDIT.md` ABSENT at prerun, PRESENT at end (10133 B). Not run.
- PUSH113 — in-flight token in brief and also listed here (run PASS
  above): `scripts/test-push113.py` ABSENT at initial probe, PRESENT at
  prerun, run turn and end (9518 B); `PUSH113-AUDIT.md` ABSENT at prerun
  and run turn, PRESENT at end (6639 B). HEAD unchanged during sweep.

In-flight set per brief: STATUS34/RELEASE26/HANGSYNTH30/ASSETS29/TMPIMAGE17/STOCKSESS2/PUSH113 — state above each.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 table rows: 12 executed runs (all 12 listed present PASS;
no substitute run).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 0 = 12.

FAIL harnesses (0): (none)

## Delta vs HEALTH49 (PASS12/ABSENT1-push113 at 2bc972ca)

HEALTH49 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start
`2bc972ca1fc2d0df02424020ba29d56ebafee0e0` → sweep-end
`2bc972ca1fc2d0df02424020ba29d56ebafee0e0` (ABSENT-SKIP was
`scripts/test-push113.py`, substitute safety1 PASS).
HEALTH50 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 0,
TOTAL: 12, HEAD start `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` → sweep-end
`379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` (HEAD unchanged in sweep;
brief-expected start `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` does not
match — HEAD already at the PUSH113 commit; no ABSENT-SKIP, push113 PASS).
Delta = PASS 0, FAIL-STATE 0, ABSENT -1, TOTAL -1 (executed runs 12 in
both sweeps). PASS count unchanged: push113 ABSENT-SKIP→PASS (+1 listed)
is offset by substitute safety1 PASS→not run (no absence).

Overlaps PASS→PASS rc0 (both sweeps, executed): `test-health48.py`,
`test-push112.py`, `test-stocksess1.py`, `test-devsess2.py`,
`test-release25.py`, `test-guide42.py`.
Newly listed here (in-flight in HEALTH49 or new): `test-health49.py`
PASS (new sweep's own predecessor); `test-push113.py` PASS (was
ABSENT-SKIP in HEALTH49); `test-hangsynth29.py` PASS (was in-flight in
HEALTH49); `test-assets28.py` PASS (was in-flight in HEALTH49);
`test-tmpimage16.py` PASS (was in-flight in HEALTH49);
`test-status33.py` PASS (was in-flight in HEALTH49).
Not in this run list (in HEALTH49, no claim here): `test-health47.py`,
`test-hangsynth25.py`, `test-assets27.py`, `test-tmpimage14.py`,
`test-status32.py`; substitute `test-safety1.py` NOT run here (push113 present).

In-flight state changes since HEALTH49 captures: STATUS34/RELEASE26/
HANGSYNTH30/ASSETS29/TMPIMAGE17/STOCKSESS2/PUSH113 now the in-flight set
(above); STATUS33/RELEASE25/ASSETS28/TMPIMAGE16 no longer in flight as
such (scripts+audit run here PASS); PUSH113 script ABSENT→PRESENT
(9518 B) with `remote-eq-HEAD` holding at HEAD
`379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` (push112 `COMMIT=2bc972ca1fc2d0df02424020ba29d56ebafee0e0`);
STATUS34 script ABSENT at prerun→PRESENT at end (15818 B), audit PRESENT
(39606 B); RELEASE26 script+audit PRESENT (22340 B, 34243 B at end);
HANGSYNTH30 script ABSENT, root audit ABSENT, acpi audit ABSENT at
prerun→PRESENT at end (34244 B); ASSETS29 script ABSENT, audit ABSENT
at prerun→PRESENT at end (18089 B); TMPIMAGE17 script+audit ABSENT;
STOCKSESS2 script ABSENT, audit ABSENT at prerun→PRESENT at end
(10133 B); excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health50.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHAs
  (`379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` sweep,
  `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` HEALTH49 sweep/brief-expected),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`, `STOCK-READY.md:40 GUIDE41 L40 verbatim live` is NOT
  asserted here (hangsynth25 not in this run list; no such fail present),
  every table harness name incl. `scripts/test-safety1.py` (substitute
  not run statement),
  each excluded name, and each in-flight name (`scripts/test-status34.py`,
  `STATUS34-AUDIT.md`, `scripts/test-release26.py`, `RELEASE26-AUDIT.md`,
  `scripts/test-hangsynth30.py`, `HANGSYNTH30-AUDIT.md`,
  `acpi/HANGSYNTH30-AUDIT.md`, `scripts/test-assets29.py`, `ASSETS29-AUDIT.md`,
  `scripts/test-tmpimage17.py`, `TMPIMAGE17-AUDIT.md`,
  `scripts/test-stocksess2.py`, `STOCKSESS2-AUDIT.md`,
  `scripts/test-push113.py`, `PUSH113-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health50/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health50-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health50-test-health50.py.log`).

## Cleanup

Scratch `tmp/phase-health50/` removed at lane end, verified absent
(`logs/phase-health50-cleanup.log`).
Deliverables only: `HEALTH50-AUDIT.md`, `scripts/test-health50.py`,
`logs/phase-health50-*.log`.
