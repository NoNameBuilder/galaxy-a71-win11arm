# HEALTH47-AUDIT — harness health snapshot #47 (health46, health45, push110, push111 ABSENT-SKIP, hangsynth25 PASS-after-SHAFIX49, hangsynth27, guide42, stockzip1, release23, status30, assets24, tmpimage12 + safety1 substitute; 11 of 12 listed present at run turns, 1 ABSENT-SKIP, substitute safety1 run once)

Lane HEALTH47 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health47/`, removed at end). Evidence:
`logs/phase-health47-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

SHAFIX49 note (brief): SHAFIX49 may be finishing; hangsynth25 PASS in
HEALTH46. Recorded state: `SHAFIX49-AUDIT.md` PRESENT 5265 B at prerun
and end (ABSENT in HEALTH46; mtime 2026-12-12T02:33:55+02:00, just
before prerun 2026-12-12T02:33:57+02:00). `scripts/test-hangsynth25.py`
PRESENT 17860 B at prerun and end, sha256 before and after its run
identical `fe8cdb478bced5cd3c0b58771a6b0e898f0b4bb26698945518640284f9d054a0`
(same SHA as HEALTH46; `logs/phase-health47-test-hangsynth25.py.log`
sha256_before/after, prerun/end logs). No mid-run edit observed.
Former fail line `FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live`
did not occur here: hangsynth25 PASS rc0 (`RESULT PASS`).

## HEAD (start/end)

- HEAD start: `d70cea05a5043b663fe39578218da6fc434b43ac`
  (`logs/phase-health47-prerun.log`, 2026-12-12T02:33:57+02:00). Brief
  expected start `d70cea05a5043b663fe39578218da6fc434b43ac` (PUSH110
  commit) — matches.
- HEAD end: `b6042383062a6455b8b85cbc05b0f2b918824f1a`
  (`logs/phase-health47-excluded-end.log`, 2026-12-12T02:34:12+02:00).
  HEAD moved start → end between prerun and the first captured run
  (first run headers 2026-12-12T02:34:01+02:00): PUSH111 may land:
  noted — timing is consistent with a landing in that window, but
  `scripts/test-push111.py` and `PUSH111-AUDIT.md` are ABSENT at
  prerun, at its run turn, and at end (see ABSENT-SKIP below), so the
  landing is not verified via its own harness here (not run).
  `HEAD-at-end=b6042383062a6455b8b85cbc05b0f2b918824f1a` in all 13 run
  rows incl. substitute and the ABSENT-SKIP log. `remote-eq-HEAD`
  PASS for push110 at the new HEAD (line below).
- ABSENT-SKIP: 1 — `scripts/test-push111.py` absent at prerun, at its
  run turn, and at end; substitute `scripts/test-safety1.py` run once
  PASS (row below). All other 11 listed scripts PRESENT at run turn.
  No retry (>1 cap respected; checked once at its run turn, no retry).

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health46.py | 0 | (none) | logs/phase-health47-test-health46.py.log |
| scripts/test-health45.py | 0 | (none) | logs/phase-health47-test-health45.py.log |
| scripts/test-push110.py | 0 | (none) | logs/phase-health47-test-push110.py.log |
| scripts/test-push111.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push111.py` absent at prerun, run turn and end; substituted `scripts/test-safety1.py` run once below | logs/phase-health47-test-push111.py.log |
| scripts/test-hangsynth25.py | 0 | (none) | logs/phase-health47-test-hangsynth25.py.log |
| scripts/test-hangsynth27.py | 0 | (none) | logs/phase-health47-test-hangsynth27.py.log |
| scripts/test-guide42.py | 0 | (none) | logs/phase-health47-test-guide42.py.log |
| scripts/test-stockzip1.py | 0 | (none) | logs/phase-health47-test-stockzip1.py.log |
| scripts/test-release23.py | 0 | (none) | logs/phase-health47-test-release23.py.log |
| scripts/test-status30.py | 0 | (none) | logs/phase-health47-test-status30.py.log |
| scripts/test-assets24.py | 0 | (none) | logs/phase-health47-test-assets24.py.log |
| scripts/test-tmpimage12.py | 0 | (none) | logs/phase-health47-test-tmpimage12.py.log |
| scripts/test-safety1.py (substitute for test-push111.py) | 0 | (none) | logs/phase-health47-test-safety1.py.log |

Per-log overall lines: health46 `PASS`; health45 `PASS`; push110
`OVERALL PASS (0 fail)`; push111 ABSENT-SKIP (no run); hangsynth25
`RESULT PASS`; hangsynth27 `RESULT PASS`; guide42
`RESULT PASS: 0 failure(s), 26 checks`; stockzip1 `PASS`; release23
`RESULT PASS`; status30 `RESULT PASS`; assets24 `RESULT PASS 125/125`;
tmpimage12
`PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 substitute `RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- None. Zero FAIL asserts in all executed logs (`grep ^FAIL` empty),
  zero ENV (no rc 124/timeout), one run each, no retry (>1 cap respected).
- `scripts/test-push111.py` — ABSENT-SKIP at run turn (in-flight token
  in brief; HEAD moved, see above): script ABSENT at prerun, run turn
  and end; `PUSH111-AUDIT.md` ABSENT at prerun and end. Not run.
  Substitute `scripts/test-safety1.py` PASS rc0: script PRESENT
  10359 B at prerun and end; `SAFETY1-AUDIT.md` PRESENT (listed tree).
- `scripts/test-push110.py` — PASS rc0 at run turn:
  `remote-eq-HEAD remote=b6042383062a6455b8b85cbc05b0f2b918824f1a HEAD=b6042383062a6455b8b85cbc05b0f2b918824f1a COMMIT=d70cea05a5043b663fe39578218da6fc434b43ac`.
  Script PRESENT 9224 B at prerun and end; `PUSH110-AUDIT.md` PRESENT 5932 B.
- `scripts/test-hangsynth25.py` — PASS rc0 at run turn (PASS in
  HEALTH46, SHAFIX49 note above): former fail
  `FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live` absent
  here, overall `RESULT PASS`. Script PRESENT 17860 B, sha256
  `fe8cdb478bced5cd3c0b58771a6b0e898f0b4bb26698945518640284f9d054a0`
  before/after identical (no mid-run edit).
- `scripts/test-health46.py` — PASS rc0: script PRESENT 2865 B at
  prerun and end; `HEALTH46-AUDIT.md` PRESENT 13870 B.
- `scripts/test-health45.py` — PASS rc0: script PRESENT 2848 B at
  prerun and end; `HEALTH45-AUDIT.md` PRESENT 14231 B.
- `scripts/test-hangsynth27.py` — PASS rc0 (in-flight in HEALTH46, now
  listed): script PRESENT 21043 B at prerun and end;
  `HANGSYNTH27-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH27-AUDIT.md` PRESENT 32348 B at prerun and end.
- `scripts/test-guide42.py` — PASS rc0: script PRESENT 4946 B at
  prerun and end; `GUIDE42-AUDIT.md` PRESENT 4313 B.
- `scripts/test-stockzip1.py` — PASS rc0: script PRESENT 6322 B at
  prerun and end; `STOCKZIP1-AUDIT.md` PRESENT 12219 B.
- `scripts/test-release23.py` — PASS rc0: script PRESENT 20416 B at
  prerun and end; `RELEASE23-AUDIT.md` PRESENT 31093 B.
- `scripts/test-status30.py` — PASS rc0: script PRESENT 13582 B at
  prerun and end; `STATUS30-AUDIT.md` PRESENT 31524 B.
- `scripts/test-assets24.py` — PASS rc0: script PRESENT 10285 B at
  prerun and end; `ASSETS24-AUDIT.md` PRESENT 16044 B.
- `scripts/test-tmpimage12.py` — PASS rc0 (in-flight in HEALTH46, now
  listed): script PRESENT 3321 B at prerun and end;
  `TMPIMAGE12-AUDIT.md` PRESENT 15546 B.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS31 — in flight (listed harness here is status30, run PASS above):
  `scripts/test-status31.py` PRESENT at prerun and end (14908 B;
  ABSENT in HEALTH46 captures, appeared before this prerun);
  `STATUS31-AUDIT.md` PRESENT at prerun and end (35427 B; 35410 B in
  HEALTH46). Not run.
- RELEASE24 — in flight (listed harness here is release23, run PASS above):
  `scripts/test-release24.py` ABSENT at prerun and end;
  `RELEASE24-AUDIT.md` ABSENT at prerun, PRESENT at end (33124 B,
  appeared mid-sweep, mtime 2026-12-12T02:34:06+02:00). Not run.
- HANGSYNTH28 — in flight (listed harness here is hangsynth27, run PASS above):
  `scripts/test-hangsynth28.py` ABSENT at prerun and end;
  `HANGSYNTH28-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH28-AUDIT.md` ABSENT at prerun and end. Not run.
- ASSETS25 — in flight (listed harness here is assets24, run PASS above):
  `scripts/test-assets25.py` PRESENT at prerun and end (11204 B);
  `ASSETS25-AUDIT.md` PRESENT at prerun and end (17176 B). Not run.
- TMPIMAGE13 — in flight (listed harness here is tmpimage12, run PASS above):
  `scripts/test-tmpimage13.py` ABSENT at prerun, PRESENT at end
  (3293 B, mtime 2026-12-12T02:33:59+02:00 — between prerun and end
  capture); `TMPIMAGE13-AUDIT.md` PRESENT at prerun and end (15224 B).
  Not run.
- PUSH111 — in-flight token in brief, HEAD moved between prerun and
  first run (see HEAD above), counted ABSENT-SKIP above:
  `scripts/test-push111.py` ABSENT at prerun, run turn and end;
  `PUSH111-AUDIT.md` ABSENT at prerun and end. Not run.
- SHAFIX49 — in flight in brief (may be finishing; see SHAFIX49 note
  above): `SHAFIX49-AUDIT.md` PRESENT 5265 B at prerun and end;
  `scripts/test-hangsynth25.py` PRESENT 17860 B, sha256
  `fe8cdb478bced5cd3c0b58771a6b0e898f0b4bb26698945518640284f9d054a0`
  unchanged prerun → run → end. No mid-run race observed.

In-flight set per brief: STATUS31/RELEASE24/HANGSYNTH28/ASSETS25/TMPIMAGE13/PUSH111/SHAFIX49 — state above each.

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
(`scripts/test-push111.py`).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH46 (clean 12/12 at d70cea05)

HEALTH46 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12 at HEAD start
`d70cea05a5043b663fe39578218da6fc434b43ac` → end
`d70cea05a5043b663fe39578218da6fc434b43ac` (clean 12/12).
HEALTH47 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 1,
TOTAL: 13, HEAD start `d70cea05a5043b663fe39578218da6fc434b43ac` → end
`b6042383062a6455b8b85cbc05b0f2b918824f1a` (HEAD moved between prerun
and first run; every captured sweep run's HEAD-at-end is the new SHA;
brief-expected start `d70cea05a5043b663fe39578218da6fc434b43ac` matches).
Delta = PASS 0, FAIL-STATE 0, ABSENT +1, TOTAL +1 (TOTAL +1 is the
substitute row; executed runs 12 in both sweeps). PASS count unchanged
in composition terms: push111 newly listed ABSENT-SKIP is offset by
substitute safety1 PASS (present but not run in HEALTH46).

Overlaps PASS→PASS rc0 (both sweeps, executed): `test-health45.py`,
`test-push110.py`, `test-hangsynth25.py`, `test-guide42.py`,
`test-stockzip1.py`, `test-release23.py`, `test-status30.py`,
`test-assets24.py`.
Newly listed here (in-flight in HEALTH46 or new): `test-health46.py`
PASS (new sweep's own predecessor); `test-push111.py` ABSENT-SKIP
(in-flight token in brief; HEAD move noted above, script+audit absent
at prerun/run/end); `test-hangsynth27.py` PASS (was in-flight in
HEALTH46); `test-tmpimage12.py` PASS (was in-flight in HEALTH46);
substitute `test-safety1.py` PASS (for push111 ABSENT-SKIP).
Not in this run list (in HEALTH46, no claim here): `test-health44.py`,
`test-push109.py`, `test-hangsynth26.py`, `test-tmpimage11.py`.

In-flight state changes since HEALTH46 captures: STATUS31/RELEASE24/
HANGSYNTH28/ASSETS25/TMPIMAGE13/PUSH111/SHAFIX49 now the in-flight set
(above); HANGSYNTH27/TMPIMAGE12 no longer in flight as such (scripts
run here PASS); STATUS31 script ABSENT→PRESENT (14908 B) with audit
35410 B→35427 B; RELEASE24 audit ABSENT→PRESENT at end (33124 B) with
script still ABSENT; HANGSYNTH28 script+audit ABSENT; TMPIMAGE13
script ABSENT at prerun→PRESENT at end (3293 B) with audit PRESENT;
PUSH111 script+audit ABSENT at prerun/run/end while HEAD moved
`d70cea05a5043b663fe39578218da6fc434b43ac`→`b6042383062a6455b8b85cbc05b0f2b918824f1a`;
SHAFIX49 audit ABSENT→PRESENT (5265 B) with `scripts/test-hangsynth25.py`
unchanged (17860 B, same sha256); excluded obsolete TRIAGE2 set
unchanged, not run; `remote-eq-HEAD` holds for push110 at HEAD end.

## Harness

- `scripts/test-health47.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`d70cea05a5043b663fe39578218da6fc434b43ac` start, `b6042383062a6455b8b85cbc05b0f2b918824f1a` end),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`, `STOCK-READY.md:40 GUIDE41 L40 verbatim live`,
  every table harness name incl. `scripts/test-safety1.py`,
  each excluded name, and each in-flight name (`scripts/test-status31.py`,
  `STATUS31-AUDIT.md`, `scripts/test-release24.py`, `RELEASE24-AUDIT.md`,
  `scripts/test-hangsynth28.py`, `HANGSYNTH28-AUDIT.md`,
  `acpi/HANGSYNTH28-AUDIT.md`, `scripts/test-assets25.py`, `ASSETS25-AUDIT.md`,
  `scripts/test-tmpimage13.py`, `TMPIMAGE13-AUDIT.md`,
  `scripts/test-push111.py`, `PUSH111-AUDIT.md`, `SHAFIX49-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health47/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health47-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health47-test-health47.py.log`).

## Cleanup

Scratch `tmp/phase-health47/` removed at lane end, verified absent
(`logs/phase-health47-cleanup.log`).
Deliverables only: `HEALTH47-AUDIT.md`, `scripts/test-health47.py`,
`logs/phase-health47-*.log`.
