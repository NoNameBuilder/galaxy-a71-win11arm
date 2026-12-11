# HEALTH26-AUDIT — harness health snapshot #26 (safety1, status12, health25, push93, guide38, status15, tmpimage7, assets9, release13, hangsynth15, health24, shafix45 ABSENT-SKIP, stockready substitute; 11 of 12 listed present at run turns, 1 ABSENT-SKIP + substitute)

Lane HEALTH26 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health26/`, removed at end). Evidence:
`logs/phase-health26-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. They are excluded/not run
here (see Excluded) and contribute 0 to the executed counts below.

## HEAD (start/end, landing noted)

- HEAD start: `240ce0004e26efe61e7883767b38ca3c11e7f55e`
  (`logs/phase-health26-head-start.log`, 2026-12-12T01:52:50+02:00;
  same SHA at pre-run, `logs/phase-health26-prerun.log`; PUSH93 landed
  before this snapshot, per HEALTH25 baseline note).
- HEAD end: `5e6dd2632961290f9612cbd513736c1de51dea1e`
  (`logs/phase-health26-excluded-end.log` 01:53:51 and
  `logs/phase-health26-head-end.log` 01:53:52).
- HEAD landing after the runs, not during them: every executed run
  (11 listed present + 1 substitute = 12 runs, 01:53:07–01:53:09)
  appends `HEAD-at-end=240ce0004e26efe61e7883767b38ca3c11e7f55e`,
  stable start→runs; HEAD then moved to
  `5e6dd2632961290f9612cbd513736c1de51dea1e` by the end capture
  (PUSH94 may land after this snapshot per lane prompt — noted; at end
  capture `scripts/test-push94.py` and `PUSH94-AUDIT.md` still ABSENT,
  HEAD-move identity beyond rev-parse not claimed; no re-run after it,
  one run each, no retry >1). No harness failed on `remote==HEAD`
  (push93 PASSed its internal `remote-eq-HEAD` at
  `240ce0004e26efe61e7883767b38ca3c11e7f55e`, COMMIT same SHA), so
  TRANSIENT-RACE: 0. No timeout (rc 124) and no env error in any run:
  zero ENV.
- ABSENT-SKIP (1): `scripts/test-shafix45.py` absent at pre-run, at its
  run turn, and at end capture
  (`logs/phase-health26-prerun.log`, per-harness turn log,
  `logs/phase-health26-excluded-end.log`);
  `scripts/test-stockready.py` run once as the authorised substitute
  for the absent slot.

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-safety1.py | 0 | (none) | logs/phase-health26-test-safety1.py.log |
| scripts/test-status12.py | 0 | (none) | logs/phase-health26-test-status12.py.log |
| scripts/test-health25.py | 0 | (none) | logs/phase-health26-test-health25.py.log |
| scripts/test-push93.py | 0 | (none) | logs/phase-health26-test-push93.py.log |
| scripts/test-guide38.py | 0 | (none) | logs/phase-health26-test-guide38.py.log |
| scripts/test-status15.py | 0 | (none) | logs/phase-health26-test-status15.py.log |
| scripts/test-tmpimage7.py | 0 | (none) | logs/phase-health26-test-tmpimage7.py.log |
| scripts/test-assets9.py | 0 | (none) | logs/phase-health26-test-assets9.py.log |
| scripts/test-release13.py | 0 | (none) | logs/phase-health26-test-release13.py.log |
| scripts/test-hangsynth15.py | 0 | (none) | logs/phase-health26-test-hangsynth15.py.log |
| scripts/test-health24.py | 0 | (none) | logs/phase-health26-test-health24.py.log |
| scripts/test-shafix45.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix45.py` absent at pre-run `ls`/`ls` at run turn (no such file); substituted `scripts/test-stockready.py` run once below | (none — absent, not run; turn log logs/phase-health26-test-shafix45.py.log) |
| scripts/test-stockready.py (substitute for test-shafix45.py) | 0 | (none) | logs/phase-health26-test-stockready.py.log |

Per-log overall lines: safety1
`RESULT PASS: 0 failure(s), 43 checks`; status12 `RESULT PASS`;
health25 `PASS`; push93 `OVERALL PASS (0 fail)` (including
`remote-eq-HEAD` PASS at `240ce0004e26efe61e7883767b38ca3c11e7f55e`,
COMMIT same SHA); guide38 `RESULT PASS: 0 failure(s), 18 checks`;
status15 `RESULT PASS`; tmpimage7
`PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0`;
assets9 `RESULT PASS 57/57`; release13 `RESULT PASS`;
hangsynth15 `RESULT PASS`; health24 `PASS`; stockready (substitute)
`PASS`. Each executed log ends with its `rc=` line and the HEAD SHA
observed at log-append time
(`240ce0004e26efe61e7883767b38ca3c11e7f55e` for all 12 executed runs).

FAIL classification: none. Zero FAIL-STATE this sweep (no rc 1, no
`FAIL ` assert line in any executed log; the only `FAIL` grep hits are
health24/health25 token-echo lines for prior HEALTH counts and
hangsynth15's own token-echo lines).

## Deliberately excluded / in-flight (not run or absent, state at pre-run / end capture)

- EXCLUDED obsolete (TRIAGE2, EXPECTED rc1 by design — classify
  OBSOLETE-BY-DESIGN, not FAIL-STATE-regression):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  pre-run and end capture; not run in this lane, no result claimed,
  counted OBSOLETE-BY-DESIGN: 0 in the executed table (excluded rows
  are not executed rows).
- SHAFIX45 — `scripts/test-shafix45.py` ABSENT at pre-run, run turn,
  and end captures; `SHAFIX45-AUDIT.md` (4427 B, mtime 01:50) PRESENT
  at pre-run and end captures (its edited harness is
  `scripts/test-safety1.py`, run here as listed, PASS). ABSENT-SKIP
  above, not run as a separate harness.
- STATUS16 — in flight (not in run list): `scripts/test-status16.py`
  (10509 B, mtime 01:52) and `STATUS16-AUDIT.md` (22686 B, mtime 01:52)
  PRESENT at pre-run and end captures. Not run.
- STATUS17 — in flight (not in run list): `scripts/test-status17.py`
  ABSENT at pre-run, PRESENT (10860 B, mtime 01:53) at end capture;
  `STATUS17-AUDIT.md` ABSENT at pre-run, PRESENT (24304 B, mtime 01:53)
  at end capture. Not run.
- HANGSYNTH16 — in flight (not in run list; listed harness here is
  hangsynth15, run PASS): `scripts/test-hangsynth16.py` (16136 B,
  mtime 01:52) PRESENT at pre-run and end captures;
  `acpi/HANGSYNTH16-AUDIT.md` PRESENT at pre-run and end captures.
  Not run.
- ASSETS10 — in flight (not in run list; listed harness here is
  assets9, run PASS): `scripts/test-assets10.py` (7982 B, mtime 01:52)
  and `ASSETS10-AUDIT.md` (8059 B, mtime 01:52) PRESENT at pre-run and
  end captures. Not run.
- RELEASE14 — in flight (not in run list; listed harness here is
  release13, run PASS): `scripts/test-release14.py` ABSENT at pre-run
  and end captures; `RELEASE14-AUDIT.md` ABSENT at pre-run and end
  captures. Not run.
- PUSH94 — in flight (not in run list; listed harness here is push93,
  run PASS): `scripts/test-push94.py` ABSENT at pre-run and end
  captures; `PUSH94-AUDIT.md` ABSENT at pre-run and end captures.
  PUSH94 may land after this snapshot (noted per lane prompt); HEAD
  moved `240ce0004e26efe61e7883767b38ca3c11e7f55e` →
  `5e6dd2632961290f9612cbd513736c1de51dea1e` between the runs and the
  end capture (identity beyond rev-parse not claimed; push94 files
  still absent at end capture). Not run, no result claimed.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 executed runs (11 listed present + substitute
`scripts/test-stockready.py`, run once for the single absent slot) + 1
ABSENT-SKIP (`scripts/test-shafix45.py`). PASS 12 + FAIL-STATE 0 +
OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 + ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH25 (clean 10 PASS/0 FAIL baseline; 240ce000 PUSH93 landed)

HEALTH25 was 10 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 3 ABSENT of 13 rows (10 executed; at HEAD
start `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`, final end
`240ce0004e26efe61e7883767b38ca3c11e7f55e` PUSH93 landing after its
runs). HEALTH26 is 12 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 1 ABSENT of 13 rows (12 executed; HEAD start
`240ce0004e26efe61e7883767b38ca3c11e7f55e`, end
`5e6dd2632961290f9612cbd513736c1de51dea1e`). Counts not directly
comparable across sweeps because name sets differ; overlaps:

- Holds PASS→PASS rc0: `test-safety1.py` (`43 checks`), `test-status12.py`
  (`RESULT PASS`), `test-guide38.py` (`18 checks`), `test-assets9.py`
  (`57/57`), `test-health24.py` (`PASS`).
- ABSENT-SKIP→PASS (landed before this sweep): `test-status15.py`
  PASS rc0 (`RESULT PASS`) and `test-release13.py` PASS rc0
  (`RESULT PASS`), both ABSENT-SKIP in HEALTH25.
- New in this sweep: `test-health25.py` PASS rc0 (`PASS`, validates
  HEALTH25-AUDIT.md 10 PASS / 0 FAIL-STATE / 3 ABSENT at
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` start, final end
  `240ce0004e26efe61e7883767b38ca3c11e7f55e`); `test-push93.py` PASS
  rc0 (`OVERALL PASS (0 fail)`, `remote-eq-HEAD`/`COMMIT` at
  `240ce0004e26efe61e7883767b38ca3c11e7f55e` — the PUSH93 landing that
  HEALTH25 only noted after its runs); `test-tmpimage7.py` PASS rc0;
  `test-hangsynth15.py` PASS rc0 (`RESULT PASS`; HEALTH25's absent
  hangsynth slot was hangsynth16, in-flight again here).
- `test-shafix45.py` — ABSENT-SKIP here (single absent slot, down from
  3 in HEALTH25); no executed result, safety1 (its edited harness)
  PASS holds. Substitute `scripts/test-stockready.py` PASS rc0 here
  (HEALTH25 substitute was also stockready, PASS there).
- `test-guide35.py`/`test-outcome4.py`/`test-specx2.py`/`test-guide33.py`
  — OBSOLETE-BY-DESIGN per TRIAGE2, excluded here as in HEALTH25: no
  executed result this sweep, so no flip-back/regression claim.
- Not in this run list (in HEALTH25, no claim here): `test-pitgate1.py`,
  `test-push91.py`, `test-push92.py`, `test-status14.py`,
  `test-hangsynth16.py`.

## Harness

- `scripts/test-health26.py` (stdlib): asserts the count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), the HEAD
  SHAs (`240ce0004e26efe61e7883767b38ca3c11e7f55e` at start/every run;
  `5e6dd2632961290f9612cbd513736c1de51dea1e` at end capture, both
  asserted), the `ABSENT-SKIP` and `OBSOLETE-BY-DESIGN` tokens, the
  `FAIL harnesses (0): (none)` line, every one of the 13 table harness
  names, each obsolete-set name (test-guide35.py, test-outcome4.py,
  test-specx2.py, test-guide33.py), and each in-flight harness name
  (scripts/test-status16.py, scripts/test-status17.py,
  scripts/test-hangsynth16.py, scripts/test-assets10.py,
  scripts/test-release14.py, scripts/test-push94.py). Optional path
  arg validates that file instead. → PASS rc0
  (logs/phase-health26-harness.log).
- Seed: copy of this audit in `tmp/phase-health26/` with count token
  flipped (`PASS: 12` → `PASS: 11`) → FAIL rc1
  (logs/phase-health26-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health26-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health26/` removed at lane end, verified absent
(`logs/phase-health26-cleanup.log`). Deliverables only:
`HEALTH26-AUDIT.md`, `scripts/test-health26.py`,
`logs/phase-health26-*.log`.
