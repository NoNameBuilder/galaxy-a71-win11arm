# HEALTH48-AUDIT — harness health snapshot #48 (health47, health46, push111, push112 ABSENT-SKIP, hangsynth25, release24, assets26, tmpimage13, devsess1, guide42, stockzip1, status31 + safety1 substitute; 11 of 12 listed present at run turns, 1 ABSENT-SKIP, substitute safety1 run once)

Lane HEALTH48 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health48/`, removed at end). Evidence:
`logs/phase-health48-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

## HEAD (start/end)

- HEAD start: `b6042383062a6455b8b85cbc05b0f2b918824f1a`
  (`logs/phase-health48-prerun.log`, 2026-12-12T02:36:09+02:00). Brief
  expected start `b6042383062a6455b8b85cbc05b0f2b918824f1a` (PUSH111
  commit) — matches.
- HEAD end: `b6042383062a6455b8b85cbc05b0f2b918824f1a`
  (`logs/phase-health48-excluded-end.log`, 2026-12-12T02:36:13+02:00).
  HEAD unchanged start → sweep-end. PUSH112 may land: noted — did not
  land during sweep: `scripts/test-push112.py` and `PUSH112-AUDIT.md`
  are ABSENT at prerun, at its run turn, and at sweep-end (see
  ABSENT-SKIP below), so no PUSH112 landing is verified here (not run).
  HEAD moved after sweep-end capture, before post-cleanup rerun:
  post-cleanup `HEAD-at-end=2bc972ca1fc2d0df02424020ba29d56ebafee0e0`
  (`logs/phase-health48-test-health48.py.log`); counts above are
  sweep-time at `b6042383062a6455b8b85cbc05b0f2b918824f1a`.
  `HEAD-at-end=b6042383062a6455b8b85cbc05b0f2b918824f1a` in all 13 run
  rows incl. substitute and the ABSENT-SKIP log. `remote-eq-HEAD`
  PASS for push111 at HEAD (line below).
- ABSENT-SKIP: 1 — `scripts/test-push112.py` absent at prerun, at its
  run turn, and at end; substitute `scripts/test-safety1.py` run once
  PASS (row below). All other 11 listed scripts PRESENT at run turn.
  No retry (>1 cap respected; checked once at its run turn, no retry).

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health47.py | 0 | (none) | logs/phase-health48-test-health47.py.log |
| scripts/test-health46.py | 0 | (none) | logs/phase-health48-test-health46.py.log |
| scripts/test-push111.py | 0 | (none) | logs/phase-health48-test-push111.py.log |
| scripts/test-push112.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push112.py` absent at prerun, run turn and end; substituted `scripts/test-safety1.py` run once below | logs/phase-health48-test-push112.py.log |
| scripts/test-hangsynth25.py | 0 | (none) | logs/phase-health48-test-hangsynth25.py.log |
| scripts/test-release24.py | 0 | (none) | logs/phase-health48-test-release24.py.log |
| scripts/test-assets26.py | 0 | (none) | logs/phase-health48-test-assets26.py.log |
| scripts/test-tmpimage13.py | 0 | (none) | logs/phase-health48-test-tmpimage13.py.log |
| scripts/test-devsess1.py | 0 | (none) | logs/phase-health48-test-devsess1.py.log |
| scripts/test-guide42.py | 0 | (none) | logs/phase-health48-test-guide42.py.log |
| scripts/test-stockzip1.py | 0 | (none) | logs/phase-health48-test-stockzip1.py.log |
| scripts/test-status31.py | 0 | (none) | logs/phase-health48-test-status31.py.log |
| scripts/test-safety1.py (substitute for test-push112.py) | 0 | (none) | logs/phase-health48-test-safety1.py.log |

Per-log overall lines: health47 `PASS`; health46 `PASS`; push111
`OVERALL PASS (0 fail)`; push112 ABSENT-SKIP (no run); hangsynth25
`RESULT PASS`; release24 `RESULT PASS`; assets26 `RESULT PASS 148/148`;
tmpimage13
`PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
devsess1 `RESULT PASS: 0 failure(s), 31 checks`; guide42
`RESULT PASS: 0 failure(s), 26 checks`; stockzip1 `PASS`; status31
`RESULT PASS`; safety1 substitute `RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- None. Zero FAIL asserts in all executed logs (`grep ^FAIL` empty),
  zero ENV (no rc 124/timeout), one run each, no retry (>1 cap respected).
- `scripts/test-push112.py` — ABSENT-SKIP at run turn (in-flight token
  in brief; HEAD unchanged, see above): script ABSENT at prerun, run
  turn and end; `PUSH112-AUDIT.md` ABSENT at prerun and end. Not run.
  Substitute `scripts/test-safety1.py` PASS rc0: script PRESENT
  10359 B at prerun and end; `SAFETY1-AUDIT.md` PRESENT 51598 B.
- `scripts/test-push111.py` — PASS rc0 at run turn (was ABSENT-SKIP
  in HEALTH47, now present):
  `remote-eq-HEAD remote=b6042383062a6455b8b85cbc05b0f2b918824f1a HEAD=b6042383062a6455b8b85cbc05b0f2b918824f1a COMMIT=b6042383062a6455b8b85cbc05b0f2b918824f1a`.
  Script PRESENT 9762 B at prerun and end; `PUSH111-AUDIT.md` PRESENT 6275 B.
- `scripts/test-health47.py` — PASS rc0 (new sweep's own predecessor):
  script PRESENT 2865 B at prerun and end; `HEALTH47-AUDIT.md` PRESENT 14094 B.
- `scripts/test-health46.py` — PASS rc0: script PRESENT 2865 B at
  prerun and end; `HEALTH46-AUDIT.md` PRESENT 13870 B.
- `scripts/test-hangsynth25.py` — PASS rc0: former fail
  `FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live` absent
  here, overall `RESULT PASS`. Script PRESENT 17860 B, sha256
  `fe8cdb478bced5cd3c0b58771a6b0e898f0b4bb26698945518640284f9d054a0`
  before/after identical (no mid-run edit).
- `scripts/test-release24.py` — PASS rc0 (in-flight in HEALTH47, now
  listed): script PRESENT 21381 B at prerun and end;
  `RELEASE24-AUDIT.md` PRESENT 33115 B at prerun and end.
- `scripts/test-assets26.py` — PASS rc0: script PRESENT 11731 B at
  prerun and end; `ASSETS26-AUDIT.md` PRESENT 17804 B.
- `scripts/test-tmpimage13.py` — PASS rc0 (in-flight in HEALTH47, now
  listed): script PRESENT 3293 B at prerun and end;
  `TMPIMAGE13-AUDIT.md` PRESENT 15224 B.
- `scripts/test-devsess1.py` — PASS rc0: script PRESENT 3929 B at
  prerun and end; `DEVSESS1-AUDIT.md` PRESENT 14658 B.
- `scripts/test-guide42.py` — PASS rc0: script PRESENT 4946 B at
  prerun and end; `GUIDE42-AUDIT.md` PRESENT 4313 B.
- `scripts/test-stockzip1.py` — PASS rc0: script PRESENT 6322 B at
  prerun and end; `STOCKZIP1-AUDIT.md` PRESENT 12219 B.
- `scripts/test-status31.py` — PASS rc0 (in-flight in HEALTH47, now
  listed): script PRESENT 14908 B at prerun and end;
  `STATUS31-AUDIT.md` PRESENT 35427 B.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS32 — in flight (listed harness here is status31, run PASS above):
  `scripts/test-status32.py` PRESENT at prerun and end (14868 B);
  `STATUS32-AUDIT.md` PRESENT at prerun and end (34982 B). Not run.
- RELEASE25 — in flight (listed harness here is release24, run PASS above):
  `scripts/test-release25.py` PRESENT at prerun and end (21381 B);
  `RELEASE25-AUDIT.md` ABSENT at prerun and end. Not run.
- HANGSYNTH28 — in flight (listed harness here is hangsynth25, run PASS above):
  `scripts/test-hangsynth28.py` PRESENT at prerun and end (22875 B);
  `HANGSYNTH28-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH28-AUDIT.md` PRESENT at prerun and end (33669 B). Not run.
- ASSETS27 — in flight (listed harness here is assets26, run PASS above):
  `scripts/test-assets27.py` ABSENT at prerun and end;
  `ASSETS27-AUDIT.md` ABSENT at prerun and end. Not run.
- TMPIMAGE14 — in flight (listed harness here is tmpimage13, run PASS above):
  `scripts/test-tmpimage14.py` PRESENT at prerun and end (3267 B);
  `TMPIMAGE14-AUDIT.md` PRESENT at prerun and end (15282 B). Not run.
- DEVSESS2 — in flight (listed harness here is devsess1, run PASS above):
  `scripts/test-devsess2.py` ABSENT at prerun and end;
  `DEVSESS2-AUDIT.md` ABSENT at prerun and end. Not run.
- PUSH112 — in-flight token in brief, HEAD unchanged (see HEAD above),
  counted ABSENT-SKIP above:
  `scripts/test-push112.py` ABSENT at prerun, run turn and end;
  `PUSH112-AUDIT.md` ABSENT at prerun and end. Not run.

In-flight set per brief: STATUS32/RELEASE25/HANGSYNTH28/ASSETS27/TMPIMAGE14/DEVSESS2/PUSH112 — state above each.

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
(`scripts/test-push112.py`).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH47 (PASS12/ABSENT1-push111)

HEALTH47 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start
`d70cea05a5043b663fe39578218da6fc434b43ac` → end
`b6042383062a6455b8b85cbc05b0f2b918824f1a` (HEAD moved between prerun
and first run; ABSENT-SKIP was `scripts/test-push111.py`).
HEALTH48 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 1,
TOTAL: 13, HEAD start `b6042383062a6455b8b85cbc05b0f2b918824f1a` → sweep-end
`b6042383062a6455b8b85cbc05b0f2b918824f1a` (HEAD unchanged in sweep;
brief-expected start `b6042383062a6455b8b85cbc05b0f2b918824f1a` matches;
ABSENT-SKIP is now `scripts/test-push112.py`; HEAD later moved to
`2bc972ca1fc2d0df02424020ba29d56ebafee0e0` before post-cleanup rerun).
Delta = PASS 0, FAIL-STATE 0, ABSENT 0, TOTAL 0 (executed runs 12 in
both sweeps). PASS count unchanged: push111 ABSENT-SKIP→PASS is offset
by push112 newly listed ABSENT-SKIP, with substitute safety1 PASS in
both sweeps.

Overlaps PASS→PASS rc0 (both sweeps, executed): `test-health46.py`,
`test-hangsynth25.py`, `test-guide42.py`, `test-stockzip1.py`,
substitute `test-safety1.py`.
Newly listed here (in-flight in HEALTH47 or new): `test-health47.py`
PASS (new sweep's own predecessor); `test-push111.py` PASS (was
ABSENT-SKIP in HEALTH47); `test-push112.py` ABSENT-SKIP (in-flight
token in brief, script+audit absent at prerun/run/end);
`test-release24.py` PASS (was in-flight in HEALTH47);
`test-assets26.py` PASS; `test-tmpimage13.py` PASS (was in-flight in
HEALTH47); `test-devsess1.py` PASS; `test-status31.py` PASS (was
in-flight in HEALTH47).
Not in this run list (in HEALTH47, no claim here): `test-health45.py`,
`test-push110.py`, `test-hangsynth27.py`, `test-release23.py`,
`test-status30.py`, `test-assets24.py`, `test-tmpimage12.py`.

In-flight state changes since HEALTH47 captures: STATUS32/RELEASE25/
HANGSYNTH28/ASSETS27/TMPIMAGE14/DEVSESS2/PUSH112 now the in-flight set
(above); STATUS31/RELEASE24/TMPIMAGE13 no longer in flight as such
(scripts+audit run here PASS); PUSH111 script+audit ABSENT→PRESENT
(9762 B, 6275 B) with HEAD move already landed before this prerun;
devsess1 newly listed PASS; STATUS32 script+audit PRESENT (14868 B,
34982 B); RELEASE25 script PRESENT (21381 B) with audit ABSENT;
HANGSYNTH28 script PRESENT (22875 B), root audit ABSENT, acpi audit
PRESENT (33669 B); ASSETS27 script+audit ABSENT; TMPIMAGE14
script+audit PRESENT (3267 B, 15282 B); DEVSESS2 script+audit ABSENT;
PUSH112 script+audit ABSENT at prerun/run/end with HEAD unchanged at
`b6042383062a6455b8b85cbc05b0f2b918824f1a`; excluded obsolete TRIAGE2
set unchanged, not run; `remote-eq-HEAD` holds for push111 at HEAD.

## Harness

- `scripts/test-health48.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`b6042383062a6455b8b85cbc05b0f2b918824f1a` sweep,
  `2bc972ca1fc2d0df02424020ba29d56ebafee0e0` post-cleanup),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`, `STOCK-READY.md:40 GUIDE41 L40 verbatim live`,
  every table harness name incl. `scripts/test-safety1.py`,
  each excluded name, and each in-flight name (`scripts/test-status32.py`,
  `STATUS32-AUDIT.md`, `scripts/test-release25.py`, `RELEASE25-AUDIT.md`,
  `scripts/test-hangsynth28.py`, `HANGSYNTH28-AUDIT.md`,
  `acpi/HANGSYNTH28-AUDIT.md`, `scripts/test-assets27.py`, `ASSETS27-AUDIT.md`,
  `scripts/test-tmpimage14.py`, `TMPIMAGE14-AUDIT.md`,
  `scripts/test-devsess2.py`, `DEVSESS2-AUDIT.md`,
  `scripts/test-push112.py`, `PUSH112-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health48/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health48-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health48-test-health48.py.log`).

## Cleanup

Scratch `tmp/phase-health48/` removed at lane end, verified absent
(`logs/phase-health48-cleanup.log`).
Deliverables only: `HEALTH48-AUDIT.md`, `scripts/test-health48.py`,
`logs/phase-health48-*.log`.
