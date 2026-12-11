# HEALTH25-AUDIT — harness health snapshot #25 (safety1, status12, guide38, pitgate1, health24, push91, push92, status14, status15 ABSENT-SKIP, hangsynth16 ABSENT-SKIP, assets9, release13 ABSENT-SKIP, stockready substitute; 9 of 12 listed present at run turns, 3 ABSENT-SKIP + substitute)

Lane HEALTH25 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health25/`, removed at end). Evidence:
`logs/phase-health25-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. They are excluded/not run
here (see Excluded) and contribute 0 to the executed counts below.

## HEAD (start/end, landing noted)

- HEAD start: `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`
  (`logs/phase-health25-head-start.log`, 2026-12-12T01:50:51+02:00;
  same SHA at pre-run, `logs/phase-health25-prerun.log`)
- HEAD end: `240ce0004e26efe61e7883767b38ca3c11e7f55e`
  (`logs/phase-health25-head-end.log` and final capture in
  `logs/phase-health25-cleanup.log`; at the earlier end capture,
  01:50:59, HEAD was still
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`,
  `logs/phase-health25-excluded-end.log`)
- HEAD landing after the runs, not during them: every executed run
  (9 listed present + 1 substitute = 10 runs, 01:50:54–01:50:57)
  appends `HEAD-at-end=f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`,
  stable start→runs→first end capture; HEAD then moved to
  `240ce0004e26efe61e7883767b38ca3c11e7f55e` by the final cleanup
  capture (PUSH93 landing after the runs noted; no re-run after it,
  one run each, no retry >1; identity beyond rev-parse not claimed).
  HEAD advanced vs HEALTH24
  (`0953a546e20ed4baebbedf989f2e6b5441884bfb`) before this snapshot
  (`f64ad2c...` = shafix44 status12 fix, pitgate1 spec, tmpimage6,
  health23, status14, push91 record). PUSH92 landed before its run turn
  in this lane (harness ABSENT at first probe, PRESENT 8332 B at
  pre-run, PASSed with `remote-eq-HEAD` at
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`, COMMIT same SHA) — a
  file landing, not a HEAD move during runs. PUSH93 may land after this
  snapshot (noted per lane prompt; `scripts/test-push93.py` and
  `PUSH93-AUDIT.md` ABSENT at first end capture, HEAD moved by final
  cleanup capture — PUSH93 landing after the runs, no re-run;
  identity beyond rev-parse not claimed); no harness failed on
  `remote==HEAD` (push91 and push92 both PASSed their internal
  `remote-eq-HEAD` at `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`), so
  TRANSIENT-RACE: 0. No timeout (rc 124) and no env error in any run:
  zero ENV.
- ABSENT-SKIP (3): `scripts/test-status15.py` absent at pre-run, at its
  run turn, and at end capture; `scripts/test-hangsynth16.py` absent at
  pre-run and at its run turn, PRESENT at end capture (landed after its
  turn; no retry, ABSENT-SKIP stands for this sweep);
  `scripts/test-release13.py` absent at pre-run, at its run turn, and
  at end capture (`logs/phase-health25-prerun.log`, per-harness turn
  logs, `logs/phase-health25-excluded-end.log`);
  `scripts/test-stockready.py` run once as the authorised substitute
  for the three absent slots.

## Results (13 table rows: 12 listed incl. 3 ABSENT-SKIP + 1 substitute = 10 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-safety1.py | 0 | (none) | logs/phase-health25-test-safety1.py.log |
| scripts/test-status12.py | 0 | (none) | logs/phase-health25-test-status12.py.log |
| scripts/test-guide38.py | 0 | (none) | logs/phase-health25-test-guide38.py.log |
| scripts/test-pitgate1.py | 0 | (none) | logs/phase-health25-test-pitgate1.py.log |
| scripts/test-health24.py | 0 | (none) | logs/phase-health25-test-health24.py.log |
| scripts/test-push91.py | 0 | (none) | logs/phase-health25-test-push91.py.log |
| scripts/test-push92.py | 0 | (none) | logs/phase-health25-test-push92.py.log |
| scripts/test-status14.py | 0 | (none) | logs/phase-health25-test-status14.py.log |
| scripts/test-status15.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status15.py` absent at pre-run `ls`/`ls` at run turn (no such file); substituted `scripts/test-stockready.py` run once below | (none — absent, not run; turn log logs/phase-health25-test-status15.py.log) |
| scripts/test-hangsynth16.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-hangsynth16.py` absent at pre-run `ls`/`ls` at run turn (no such file; landed by end capture after its turn, no retry); substituted `scripts/test-stockready.py` run once below | (none — absent, not run; turn log logs/phase-health25-test-hangsynth16.py.log) |
| scripts/test-assets9.py | 0 | (none) | logs/phase-health25-test-assets9.py.log |
| scripts/test-release13.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-release13.py` absent at pre-run `ls`/`ls` at run turn (no such file); substituted `scripts/test-stockready.py` run once below | (none — absent, not run; turn log logs/phase-health25-test-release13.py.log) |
| scripts/test-stockready.py (substitute for test-status15.py/test-hangsynth16.py/test-release13.py) | 0 | (none) | logs/phase-health25-test-stockready.py.log |

Per-log overall lines: safety1
`RESULT PASS: 0 failure(s), 43 checks`; status12 `RESULT PASS`;
guide38 `RESULT PASS: 0 failure(s), 18 checks`; pitgate1
`RESULT PASS: 0 failure(s), 22 checks`; health24 `PASS`; push91
`OVERALL PASS (0 fail)` (including `remote-eq-HEAD` PASS at
`f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`, COMMIT
`0953a546e20ed4baebbedf989f2e6b5441884bfb`); push92
`OVERALL PASS (0 fail)` (including `remote-eq-HEAD` PASS at
`f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`, COMMIT
`f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`); status14 `RESULT PASS`;
assets9 `RESULT PASS 57/57`; stockready (substitute) `PASS`. Each
executed log ends with its `rc=` line and the HEAD SHA observed at
log-append time (`f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` for all
10 executed runs).

FAIL classification: none. Zero FAIL-STATE this sweep (no rc 1, no
`FAIL ` assert line in any executed log; the only `FAIL` grep hits are
health24's own token-echo lines for HEALTH24 counts).

- `scripts/test-safety1.py` — PASS rc0 (see Delta: SHAFIX45 census
  hypothesis confirmed, no timeout/env error, HEAD stable).

## Deliberately excluded / in-flight (not run or absent, state at pre-run / end capture)

- SHAFIX45 — in flight (not in run list): `SHAFIX45-AUDIT.md`
  (4427 B, mtime 01:50) PRESENT at pre-run and end captures;
  `scripts/test-shafix45.py` ABSENT at pre-run and end captures (its
  edited harness is `scripts/test-safety1.py`, run here as listed,
  PASS). Not run as a separate harness.
- STATUS15 — in flight: `scripts/test-status15.py` ABSENT at pre-run,
  run turn, and end captures; `STATUS15-AUDIT.md` ABSENT at pre-run
  and end captures. ABSENT-SKIP above, not run.
- HANGSYNTH16 — in flight: `scripts/test-hangsynth16.py` ABSENT at
  pre-run and at run turn, PRESENT at end capture (13971 B, mtime
  01:50 — landed after its turn, no retry); `acpi/HANGSYNTH16-AUDIT.md`
  (33873 B, mtime 01:50) PRESENT at pre-run and end captures.
  ABSENT-SKIP above, not run this sweep.
- ASSETS9 — in flight in HEALTH24, now executed: `scripts/test-assets9.py`
  (7745 B, mtime 01:50) and `ASSETS9-AUDIT.md` (7656 B, mtime 01:49)
  PRESENT at pre-run and end captures. Run here as listed (above),
  PASS rc0.
- RELEASE13 — in flight: `scripts/test-release13.py` ABSENT at
  pre-run, run turn, and end captures; `RELEASE13-AUDIT.md` ABSENT at
  pre-run and end captures. ABSENT-SKIP above, not run.
- PUSH92-landing — landed during this lane's window, before its run
  turn: `scripts/test-push92.py` ABSENT at first probe, PRESENT
  (8332 B, mtime 01:50) at pre-run; `PUSH92-AUDIT.md` (5010 B, mtime
  01:50) PRESENT at end capture. Run here as listed (above), PASS rc0
  (`remote-eq-HEAD` at `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`).
  PUSH93: `scripts/test-push93.py` and `PUSH93-AUDIT.md` ABSENT at
  first end capture; HEAD moved to `240ce0004e26efe61e7883767b38ca3c11e7f55e`
  by final cleanup capture (PUSH93 landing after the runs; noted,
  not re-run, identity beyond rev-parse not claimed).
- OBSOLETE-BY-DESIGN set (per TRIAGE2-AUDIT, EXPECTED rc1 by design —
  classify OBSOLETE-BY-DESIGN, not FAIL-STATE-regression):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  pre-run and end capture; not run in this lane, no result claimed,
  counted OBSOLETE-BY-DESIGN: 0 in the executed table (excluded rows
  are not executed rows).

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 10 executed runs (9 listed present + substitute
`scripts/test-stockready.py`, run once for the three absent slots) + 3
ABSENT-SKIP (`scripts/test-status15.py`, `scripts/test-hangsynth16.py`,
`scripts/test-release13.py`). PASS 10 + FAIL-STATE 0 +
OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 + ENV 0 + ABSENT 3 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH24 (safety1 named expectation; status12 SHAFIX44 confirmed; pitgate1, push91 overlaps)

HEALTH24 was 11 PASS / 1 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 1 ABSENT of 13 rows (12 executed; FAIL:
`test-safety1.py`). HEALTH25 is 10 PASS / 0 FAIL-STATE /
0 OBSOLETE-BY-DESIGN / 0 TRANSIENT-RACE / 0 ENV / 3 ABSENT of 13 rows
(10 executed). Counts not directly comparable across sweeps because
name sets differ; overlaps / named expectations:

- `test-safety1.py` — FAIL→SHAFIX45 expect PASS hypothesis: CONFIRMED
  actual PASS rc0 here (`RESULT PASS: 0 failure(s), 43 checks`).
  HEALTH24 sole fail was live census 202 vs pinned 200 (TEST-GUIDE 84
  vs 82; 7 fails). SHAFIX45 retargeted the census to a superseding
  202 record (`PASS census total 202`, `PASS SHAFIX45 census token
  'Census total: 202 lines'`, `'SAFE-CONSISTENT: 202'`,
  `'TEST-GUIDE.md: 84 token lines'`, `PASS expected verdict split
  202/0/0` in-log). Sole HEALTH24 FAIL flipped to PASS; zero FAIL
  this sweep.
- `test-status12.py` — PASS confirmed SHAFIX44: PASS rc0 in HEALTH24
  (`RESULT PASS`, flip observed via HANGSYNTH14 live size) → PASS rc0
  here (`RESULT PASS`) at HEAD `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`,
  whose lead commit is the shafix44 status12 fix. Holds confirmed,
  no regression.
- `test-pitgate1.py` / `test-push91.py` — PASS rc0 in HEALTH24 →
  PASS rc0 here (holds: `22 checks` / `OVERALL PASS (0 fail)`,
  push91 `remote-eq-HEAD` now at `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`,
  COMMIT pin still `0953a546e20ed4baebbedf989f2e6b5441884bfb`).
- `test-health24.py` — new in this sweep: PASS rc0 (`PASS`), validates
  HEALTH24-AUDIT.md (11 PASS / 1 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
  0 TRANSIENT-RACE / 0 ENV / 1 ABSENT at HEAD
  `0953a546e20ed4baebbedf989f2e6b5441884bfb` start/end).
- New vs HEALTH24 executed set (all excluded/in-flight/absent there,
  now executed PASS): `test-guide38.py` PASS rc0
  (`passes`-style line `RESULT PASS: 0 failure(s), 18 checks`),
  `test-status14.py` PASS rc0 (`RESULT PASS`), `test-assets9.py`
  PASS rc0 (`RESULT PASS 57/57`), `test-push92.py` PASS rc0
  (`OVERALL PASS (0 fail)`, `remote-eq-HEAD` at
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`, COMMIT same SHA).
- `test-status15.py` / `test-hangsynth16.py` / `test-release13.py` —
  ABSENT-SKIP here (3 absent slots, up from 1 in HEALTH24): status15
  and release13 still absent at end; hangsynth16 landed after its
  turn (end capture PRESENT) with no retry per lane rules, so first
  executed result waits for HEALTH26. Substitute
  `scripts/test-stockready.py` PASS rc0 here (HEALTH24 substitute
  was also stockready, PASS there, for the single triage2 slot).
- `test-guide35.py`/`test-outcome4.py`/`test-specx2.py`/`test-guide33.py`
  — OBSOLETE-BY-DESIGN per TRIAGE2, excluded here as in HEALTH24: no
  executed result this sweep, so no flip-back/regression claim.
- Not in this run list (in HEALTH24, no claim here): `test-health23.py`,
  `test-push90.py`, `test-tmpimage6.py`, `test-status13.py`,
  `test-triage2.py`, `test-guide36.py`, `test-hangsynth15.py`,
  `test-release12.py`.

## Harness

- `scripts/test-health25.py` (stdlib): asserts the count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), the HEAD
  SHA (`f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` at start/every
  run/first end; final end `240ce0004e26efe61e7883767b38ca3c11e7f55e`
  after PUSH93 landing, also asserted), the `ABSENT-SKIP` and
  `OBSOLETE-BY-DESIGN` tokens, the
  `FAIL harnesses (0): (none)` line, every one of the 13 table harness
  names, each obsolete-set name (test-guide35.py, test-outcome4.py,
  test-specx2.py, test-guide33.py). Optional path arg validates that
  file instead. → PASS rc0 (logs/phase-health25-harness.log).
- Seed: copy of this audit in `tmp/phase-health25/` with count token
  flipped (`PASS: 10` → `PASS: 9`) → FAIL rc1
  (logs/phase-health25-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health25-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health25/` removed at lane end, verified absent
(`logs/phase-health25-cleanup.log`). Deliverables only:
`HEALTH25-AUDIT.md`, `scripts/test-health25.py`,
`logs/phase-health25-*.log`.
