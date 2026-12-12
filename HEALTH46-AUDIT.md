# HEALTH46-AUDIT — harness health snapshot #46 (health45, health44, push109, push110, guide42, stockzip1, hangsynth25 PASS-after-SHAFIX49, hangsynth26, release23, status30, assets24, tmpimage11; 12 of 12 listed present at prerun and run turns, 0 ABSENT-SKIP, substitute safety1 not run)

Lane HEALTH46 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health46/`, removed at end). Evidence:
`logs/phase-health46-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

SHAFIX49 note (brief): SHAFIX49 in flight may edit
`scripts/test-hangsynth25.py` (HEALTH45 FAIL: GUIDE41 L40 verbatim
superseded by GUIDE42) — recorded state/race verbatim: script PRESENT
17860 B at prerun and end (mtime 2026-12-12T02:32:58+02:00, before
prerun 2026-12-12T02:33:04+02:00; was 17687 B in HEALTH45), sha256
before and after its run identical
`fe8cdb478bced5cd3c0b58771a6b0e898f0b4bb26698945518640284f9d054a0`
(`logs/phase-health46-test-hangsynth25.py.log` sha256_before/after,
prerun/end logs). No mid-run edit observed; the SHAFIX49 edit pre-dates
this sweep. Former fail line
`FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live` did not
occur here: hangsynth25 PASS rc0 (`RESULT PASS`). `SHAFIX49-AUDIT.md`
ABSENT at prerun and end. `STOCK-READY.md` PRESENT 4344 B mtime
2026-12-12T02:29:08+02:00 at prerun and end (unchanged during sweep).

## HEAD (start/end)

- HEAD start: `d70cea05a5043b663fe39578218da6fc434b43ac`
  (`logs/phase-health46-prerun.log`, 2026-12-12T02:33:04+02:00). Brief
  expected start `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd` (PUSH109);
  actual start is already one commit later: PUSH110 commit
  `d70cea05a5043b663fe39578218da6fc434b43ac` (its harness pins
  COMMIT=`d70cea05a5043b663fe39578218da6fc434b43ac`). PUSH110 may land:
  noted — it had landed before prerun, not during this sweep.
- HEAD end: `d70cea05a5043b663fe39578218da6fc434b43ac`
  (`logs/phase-health46-excluded-end.log`, 2026-12-12T02:33:08+02:00).
  HEAD did not move during the sweep: `HEAD-at-end=d70cea05a5043b663fe39578218da6fc434b43ac`
  in all 12 run rows. `remote-eq-HEAD` holds for push109 and push110
  at this SHA (lines below).
- ABSENT-SKIP: 0 — all 12 listed scripts PRESENT at prerun and at run
  turns. Substitute `scripts/test-safety1.py` PRESENT 10359 B at prerun
  and end but NOT run (no absent row to substitute; rule fires only on
  ABSENT-SKIP).

## Results (12 table rows: 12 listed executed runs, 0 substitute; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health45.py | 0 | (none) | logs/phase-health46-test-health45.py.log |
| scripts/test-health44.py | 0 | (none) | logs/phase-health46-test-health44.py.log |
| scripts/test-push109.py | 0 | (none) | logs/phase-health46-test-push109.py.log |
| scripts/test-push110.py | 0 | (none) | logs/phase-health46-test-push110.py.log |
| scripts/test-guide42.py | 0 | (none) | logs/phase-health46-test-guide42.py.log |
| scripts/test-stockzip1.py | 0 | (none) | logs/phase-health46-test-stockzip1.py.log |
| scripts/test-hangsynth25.py | 0 | (none) | logs/phase-health46-test-hangsynth25.py.log |
| scripts/test-hangsynth26.py | 0 | (none) | logs/phase-health46-test-hangsynth26.py.log |
| scripts/test-release23.py | 0 | (none) | logs/phase-health46-test-release23.py.log |
| scripts/test-status30.py | 0 | (none) | logs/phase-health46-test-status30.py.log |
| scripts/test-assets24.py | 0 | (none) | logs/phase-health46-test-assets24.py.log |
| scripts/test-tmpimage11.py | 0 | (none) | logs/phase-health46-test-tmpimage11.py.log |

Per-log overall lines: health45 `PASS`; health44 `PASS`; push109
`OVERALL PASS (0 fail)`; push110 `OVERALL PASS (0 fail)`; guide42
`RESULT PASS: 0 failure(s), 26 checks`; stockzip1 `PASS`;
hangsynth25 `RESULT PASS`; hangsynth26 `RESULT PASS`; release23
`RESULT PASS`; status30 `RESULT PASS`; assets24 `RESULT PASS 125/125`;
tmpimage11
`PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.

FAIL classification:

- None. Zero FAIL asserts in all 12 logs (`grep ^FAIL` empty), zero
  ENV (no rc 124/timeout), one run each, no retry (>1 cap respected).
- `scripts/test-push109.py` — PASS rc0 at run turn (ABSENT-SKIP in
  HEALTH45, now present): `remote-eq-HEAD remote=d70cea05a5043b663fe39578218da6fc434b43ac HEAD=d70cea05a5043b663fe39578218da6fc434b43ac COMMIT=cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`.
  Script PRESENT 9222 B at prerun and end; `PUSH109-AUDIT.md` PRESENT 6038 B.
- `scripts/test-push110.py` — PASS rc0 at run turn (in-flight token in
  brief; landed before prerun, see HEAD above):
  `remote-eq-HEAD remote=d70cea05a5043b663fe39578218da6fc434b43ac HEAD=d70cea05a5043b663fe39578218da6fc434b43ac COMMIT=d70cea05a5043b663fe39578218da6fc434b43ac`.
  Script PRESENT 9224 B at prerun and end; `PUSH110-AUDIT.md` PRESENT 5932 B.
- `scripts/test-hangsynth25.py` — PASS rc0 at run turn (FAIL-STATE in
  HEALTH45; SHAFIX49 race recorded above): former fail
  `FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live` absent
  here, overall `RESULT PASS`. Script PRESENT 17860 B, sha256
  `fe8cdb478bced5cd3c0b58771a6b0e898f0b4bb26698945518640284f9d054a0`
  before/after identical (no mid-run edit).
- `scripts/test-health45.py` — PASS rc0: script PRESENT 2848 B at
  prerun and end; `HEALTH45-AUDIT.md` PRESENT 14231 B.
- `scripts/test-guide42.py` — PASS rc0 (substitute-only in HEALTH45,
  now listed): script PRESENT 4946 B at prerun and end;
  `GUIDE42-AUDIT.md` PRESENT 4313 B.
- `scripts/test-hangsynth26.py` — PASS rc0 (in-flight in HEALTH45, now
  listed): script PRESENT 21015 B at prerun and end.
- `scripts/test-release23.py` — PASS rc0 (in-flight in HEALTH45, now
  listed): script PRESENT 20416 B at prerun and end (20415 B at
  HEALTH45 end; changed before this prerun);
  `RELEASE23-AUDIT.md` PRESENT 31093 B at prerun and end.
- `scripts/test-status30.py` — PASS rc0 (in-flight in HEALTH45, now
  listed): script PRESENT 13582 B at prerun and end;
  `STATUS30-AUDIT.md` PRESENT 31524 B.
- `scripts/test-assets24.py` — PASS rc0 (newly listed):
  script PRESENT 10285 B at prerun and end; `ASSETS24-AUDIT.md`
  PRESENT 16044 B.
- `scripts/test-tmpimage11.py` — PASS rc0 (newly listed):
  script PRESENT 3232 B at prerun and end; `TMPIMAGE11-AUDIT.md`
  PRESENT 15724 B.
- `scripts/test-stockzip1.py` — PASS rc0: script PRESENT 6322 B at
  prerun and end; `STOCKZIP1-AUDIT.md` PRESENT 12219 B.

## Deliberately excluded / in-flight (not run, state at prerun / end capture; identical at both)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS31 — in flight (listed harness here is status30, run PASS above):
  `scripts/test-status31.py` ABSENT at prerun and end;
  `STATUS31-AUDIT.md` PRESENT at prerun and end (35410 B). Not run.
- RELEASE24 — in flight (listed harness here is release23, run PASS above):
  `scripts/test-release24.py` ABSENT at prerun and end;
  `RELEASE24-AUDIT.md` ABSENT at prerun and end. Not run.
- HANGSYNTH27 — in flight (listed harness here is hangsynth26, run PASS above):
  `scripts/test-hangsynth27.py` PRESENT at prerun and end (21043 B);
  `HANGSYNTH27-AUDIT.md` ABSENT at prerun and end;
  `acpi/HANGSYNTH27-AUDIT.md` PRESENT at prerun and end (32348 B). Not run.
- ASSETS25 — in flight (listed harness here is assets24, run PASS above):
  `scripts/test-assets25.py` PRESENT at prerun and end (11204 B);
  `ASSETS25-AUDIT.md` PRESENT at prerun and end (17176 B). Not run.
- TMPIMAGE12 — in flight (listed harness here is tmpimage11, run PASS above):
  `scripts/test-tmpimage12.py` PRESENT at prerun and end (3321 B);
  `TMPIMAGE12-AUDIT.md` PRESENT at prerun and end (15546 B). Not run.
- PUSH110 — in-flight token in brief, landed before prerun (see HEAD
  above); counted listed PASS above, not in-flight here:
  `scripts/test-push110.py` PRESENT 9224 B at prerun and end;
  `PUSH110-AUDIT.md` PRESENT 5932 B at prerun and end;
  push110 commit `d70cea05a5043b663fe39578218da6fc434b43ac` is HEAD start and end.
- SHAFIX49 — in flight (brief flag; presumed hangsynth25 editor, see
  SHAFIX49 note above): `SHAFIX49-AUDIT.md` ABSENT at prerun and end;
  `scripts/test-hangsynth25.py` PRESENT 17860 B, sha256
  `fe8cdb478bced5cd3c0b58771a6b0e898f0b4bb26698945518640284f9d054a0`
  unchanged prerun → run → end. No mid-run race observed.

In-flight set per brief: STATUS31/RELEASE24/HANGSYNTH27/ASSETS25/TMPIMAGE12/PUSH110/SHAFIX49 — state above each.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 table rows: 12 executed runs, all PASS rc0, no
substitute row (no ABSENT-SKIP).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 0 = 12.

FAIL harnesses (0): (none)

## Delta vs HEALTH45 (PASS11/FAIL1-hangsynth25/ABSENT1 at cf0de379 sweep → clean 12/12)

HEALTH45 was PASS: 11, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start
`a44c0df1e006649f9793c61c4b75dedd2299fe07` → sweep end
`cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd` (PUSH109 commit).
HEALTH46 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 0,
TOTAL: 12, HEAD start `d70cea05a5043b663fe39578218da6fc434b43ac` → end
`d70cea05a5043b663fe39578218da6fc434b43ac` (HEAD unmoved during sweep;
PUSH110 commit `d70cea05a5043b663fe39578218da6fc434b43ac` had already
landed before prerun, after the brief-expected `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd` start).
Delta = PASS +1, FAIL-STATE −1, ABSENT −1, TOTAL −1 (TOTAL −1 is the
HEALTH45 substitute row disappearing — no absent here to substitute;
executed runs 12 in both sweeps). PASS gain explained: hangsynth25
FAIL-STATE→PASS (SHAFIX49 edit pre-prerun, above) and push109
ABSENT-SKIP→PASS (present since HEALTH45 end).

Overlaps PASS→PASS rc0 (both sweeps, executed): `test-health44.py`,
`test-stockzip1.py`, `test-guide42.py` (substitute in HEALTH45 → listed here).
Overlaps changed: `test-hangsynth25.py` FAIL-STATE rc1 in HEALTH45
(`FAIL  live: STOCK-READY.md:40 GUIDE41 L40 verbatim live`) → PASS rc0
here; `test-push109.py` ABSENT-SKIP in HEALTH45 → PASS rc0 here.
Newly listed here (in-flight in HEALTH45 or new): `test-health45.py` PASS
(new sweep's own predecessor); `test-push110.py` PASS (landed before prerun);
`test-hangsynth26.py` PASS (was in-flight in HEALTH45);
`test-release23.py` PASS (was in-flight in HEALTH45);
`test-status30.py` PASS (was in-flight in HEALTH45);
`test-assets24.py` PASS (new); `test-tmpimage11.py` PASS (new).
Not in this run list (in HEALTH45, no claim here): `test-health43.py`,
`test-push108.py`, `test-status29.py`, `test-assets22.py`,
`test-devsess1.py`, `test-guide41.py`, `test-safety1.py` (present,
not run — substitute rule did not fire), `test-stockready.py`.

In-flight state changes since HEALTH45 captures: STATUS31/RELEASE24/
HANGSYNTH27/ASSETS25/TMPIMAGE12/PUSH110/SHAFIX49 now the in-flight set
(above); STATUS30/RELEASE23/HANGSYNTH26/GUIDE42 no longer in flight as
such (scripts run here PASS); PUSH110 script+audit PRESENT with its
commit as HEAD start/end; SHAFIX49 presumed edit present in
`scripts/test-hangsynth25.py` (17687 B → 17860 B, mtime pre-prerun)
with `SHAFIX49-AUDIT.md` still ABSENT; STATUS31 script still ABSENT
with audit PRESENT; RELEASE24 script+audit ABSENT; HANGSYNTH27 script
present, root audit ABSENT, `acpi/HANGSYNTH27-AUDIT.md` PRESENT;
ASSETS25/TMPIMAGE12 script+audit PRESENT; excluded obsolete TRIAGE2
set unchanged, not run; `remote-eq-HEAD` holds for push109 and
push110 at HEAD end.

## Harness

- `scripts/test-health46.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHAs
  (`d70cea05a5043b663fe39578218da6fc434b43ac` start/end, expected-start
  `cf0de37932b7994cd2f2f56567ccb8eaa2ecd8cd`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`, `STOCK-READY.md:40 GUIDE41 L40 verbatim live`,
  every table harness name incl. `scripts/test-safety1.py`,
  each excluded name, and each in-flight name (`scripts/test-status31.py`,
  `STATUS31-AUDIT.md`, `scripts/test-release24.py`, `RELEASE24-AUDIT.md`,
  `scripts/test-hangsynth27.py`, `HANGSYNTH27-AUDIT.md`,
  `acpi/HANGSYNTH27-AUDIT.md`, `scripts/test-assets25.py`, `ASSETS25-AUDIT.md`,
  `scripts/test-tmpimage12.py`, `TMPIMAGE12-AUDIT.md`,
  `scripts/test-push110.py`, `PUSH110-AUDIT.md`, `SHAFIX49-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health46/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health46-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health46-test-health46.py.log`).

## Cleanup

Scratch `tmp/phase-health46/` removed at lane end, verified absent
(`logs/phase-health46-cleanup.log`).
Deliverables only: `HEALTH46-AUDIT.md`, `scripts/test-health46.py`,
`logs/phase-health46-*.log`.
