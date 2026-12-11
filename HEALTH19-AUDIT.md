# HEALTH19-AUDIT — harness health snapshot #19 (health18, push83, push84, shafix38 ABSENT-SKIP, shafix39 ABSENT-SKIP, guide36, status9, status10, hangsynth12, release10, assets7, fd12build ABSENT-SKIP, safety1 substitute)

Lane HEALTH19 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health19/`, removed at end). Evidence:
`logs/phase-health19-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `e0712727e63d37a92d0b02495f60bb5413ca32ac`
  (`logs/phase-health19-head-start.log`, 2026-12-12T01:39:48+02:00)
- HEAD end: `26d5306df357c7a059ed7aec70574463528b26c0`
  (`logs/phase-health19-head-end.log`)
- Landing-vs-runs: PUSH85 may land mid-lane (noted per lane instruction);
  no HEAD landing during the 10 runs — every per-harness log appends the
  start SHA `e0712727e63d37a92d0b02495f60bb5413ca32ac`; a landing to
  `26d5306df357c7a059ed7aec70574463528b26c0` was observed at the head-end
  capture after the runs (identity beyond rev-parse not claimed here)
  and is the HEAD end; no re-run after it (one run each, no retry >1).
  `scripts/test-status10.py` and `STATUS10-AUDIT.md` appeared
  on disk at 2026-12-12T01:39:47+02:00 / 01:39:39+02:00, just before the
  pre-run check, with no HEAD change; status10 was PRESENT at pre-run
  (`logs/phase-health19-prerun.log`) and run once below. No harness
  failed on `remote==HEAD` (push83/push84 both PASSed `remote-eq-HEAD`
  internally at `e0712727...`), so zero TRANSIENT, zero reruns, no
  retry >1. No timeout (rc 124) and no env error in any run: zero ENV.
  ABSENT-SKIP: `scripts/test-shafix38.py`, `scripts/test-shafix39.py`,
  `scripts/test-fd12build.py` all absent at pre-run check
  (`logs/phase-health19-prerun.log`); `scripts/test-safety1.py` run once
  as the authorised substitute for all three absent slots.

## Results (13 table rows: 12 listed incl. 3 ABSENT-SKIP + 1 substitute = 10 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health18.py | 0 | (none) | logs/phase-health19-test-health18.py.log |
| scripts/test-push83.py | 0 | (none) | logs/phase-health19-test-push83.py.log |
| scripts/test-push84.py | 0 | (none) | logs/phase-health19-test-push84.py.log |
| scripts/test-shafix38.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix38.py` absent at pre-run `ls` (no such file); substituted `scripts/test-safety1.py` run once below | (none — absent, not run) |
| scripts/test-shafix39.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix39.py` absent at pre-run `ls` (no such file); substituted `scripts/test-safety1.py` run once below | (none — absent, not run) |
| scripts/test-guide36.py | 1 | `FAIL audit-exists GUIDE36-AUDIT.md missing` | logs/phase-health19-test-guide36.py.log |
| scripts/test-status9.py | 0 | (none) | logs/phase-health19-test-status9.py.log |
| scripts/test-status10.py | 0 | (none) | logs/phase-health19-test-status10.py.log |
| scripts/test-hangsynth12.py | 0 | (none) | logs/phase-health19-test-hangsynth12.py.log |
| scripts/test-release10.py | 1 | `FAIL  live L5 no fd12-named out file in boot12-fd12 img listdir (L5 token as found)`; `RESULT FAIL: 1 checks failed` | logs/phase-health19-test-release10.py.log |
| scripts/test-assets7.py | 0 | (none) | logs/phase-health19-test-assets7.py.log |
| scripts/test-fd12build.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-fd12build.py` absent at pre-run `ls` (no such file); substituted `scripts/test-safety1.py` run once below | (none — absent, not run) |
| scripts/test-safety1.py (substitute for test-shafix38.py/test-shafix39.py/test-fd12build.py) | 0 | (none) | logs/phase-health19-test-safety1.py.log |

Per-log overall lines: health18 `PASS`; push83 `OVERALL PASS (0 fail)`;
push84 `OVERALL PASS (0 fail)`; guide36 (sole line, see table);
status9 `RESULT PASS`; status10 `RESULT PASS`; hangsynth12 `RESULT PASS`;
release10 `RESULT FAIL: 1 checks failed`; assets7 `RESULT PASS 51/51`;
safety1 (substitute) `RESULT PASS: 0 failure(s), 43 checks`. Each log
ends with its `rc=` line and the HEAD SHA observed at log-append time
(`e0712727e63d37a92d0b02495f60bb5413ca32ac` for all 10 executed runs).

FAIL classification:

- `scripts/test-guide36.py` — FAIL-STATE (rc 1, deterministic): sole
  fail `audit-exists GUIDE36-AUDIT.md missing`; `GUIDE36-AUDIT.md`
  absent at pre-run check (`logs/phase-health19-prerun.log`). GUIDE36
  is in the applied era (script present) but its audit had not landed
  at run time; no re-run after any later landing (one run each).
- `scripts/test-release10.py` — FAIL-STATE (rc 1, live-state pin): sole
  fail is the live L5 pair-less single check above (`RESULT FAIL: 1
  checks failed`). Its own log's info line lists
  `Mu-a71-boot12-fd12.img` live in `out/`, and the following check
  PASSes `live L5 FD12BUILD-AUDIT.md ABSENT snapshot-or-absent
  (pending)`; every other check PASSed. Deterministic live mismatch,
  not TRANSIENT (no `remote==HEAD` failure, no timeout).

## Deliberately excluded (not run, reasons per sibling presence at pre-run)

- FD12BUILD — in flight, audit pending: `scripts/test-fd12build.py`
  ABSENT and `FD12BUILD-AUDIT.md` ABSENT at pre-run; in run list as
  ABSENT-SKIP above, no FD12BUILD result claimed.
- GUIDE36-applied-era — `scripts/test-guide36.py` PRESENT and run above
  (FAIL-STATE, audit missing); `GUIDE36-AUDIT.md` ABSENT at pre-run. No
  GUIDE37/applied-era successor files present or run in this lane.
- RELEASE11 — `scripts/test-release11.py` ABSENT and
  `RELEASE11-AUDIT.md` ABSENT at pre-run: not present to run, no result
  claimed.
- HANGSYNTH12 — `scripts/test-hangsynth12.py` PRESENT and run above
  (PASS rc0; its log notes `FD12BUILD-AUDIT lexists=False`
  snapshot-only); `HANGSYNTH12-AUDIT.md` ABSENT at pre-run. Run-list
  membership governs: executed once, not excluded.
- STATUS10 — `STATUS10-AUDIT.md` PRESENT and `scripts/test-status10.py`
  PRESENT at pre-run (both appeared just before pre-run, see HEAD
  section) and run above (PASS rc0); not excluded despite the
  in-flight note, per run list.
- PUSH85 — `scripts/test-push85.py` ABSENT and `PUSH85-AUDIT.md` ABSENT
  at pre-run: not present to run, no result claimed; PUSH85 may land
  mid-lane per instruction — a HEAD landing to
  `26d5306df357c7a059ed7aec70574463528b26c0` was observed after the runs
  (see HEAD section), no re-run after it.
- `scripts/test-push57.py`, `scripts/test-push58.py` — PRESENT but
  obsolete (prior sweeps); not run in this lane, no result claimed.

## Summary counts

- PASS: 8
- FAIL-STATE: 2
- TRANSIENT: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 10 executed runs (9 listed present + substitute
`scripts/test-safety1.py`, run once for all three absent slots) + 3
ABSENT-SKIP (`scripts/test-shafix38.py`, `scripts/test-shafix39.py`,
`scripts/test-fd12build.py`). PASS 8 + FAIL-STATE 2 + TRANSIENT 0 +
ENV 0 + ABSENT 3 = 13.

FAIL harnesses (2): scripts/test-guide36.py, scripts/test-release10.py.

## Delta vs HEALTH18 (clean baseline hypothesis vs actual)

HEALTH18 was 12 PASS / 0 FAIL-STATE / 0 ABSENT of 12 rows (12 executed;
FAILs: none) — a clean baseline, hypothesis for HEALTH19: all listed
present harnesses PASS again. HEALTH19 is 8 PASS / 2 FAIL-STATE / 3
ABSENT of 13 rows (10 executed; FAILs: `test-guide36.py`,
`test-release10.py`). Counts not directly comparable across sweeps
because name sets differ.

- Clean-baseline hypothesis NOT confirmed for the two new FAILs below;
  confirmed (hold) for the overlapping PASSes.
- `test-guide36.py` — new in this sweep: FAIL-STATE rc1, sole fail
  `audit-exists GUIDE36-AUDIT.md missing` (audit absent at pre-run).
  Not a HEALTH18 overlap; in-flight GUIDE36 audit pending at run time.
- `test-release10.py` — new in this sweep: FAIL-STATE rc1, sole live L5
  fail above, despite `Mu-a71-boot12-fd12.img` listed live in its own
  log. Not a HEALTH18 overlap (HEALTH18 excluded RELEASE10-era files).
- `test-health18.py` — PASS rc0 here, validates HEALTH18-AUDIT.md
  (validate-only; HEALTH18 itself was first executed in HEALTH18 lane).
- `test-status9.py` — PASS rc0 in both HEALTH18 and HEALTH19 (hold).
- New vs HEALTH18 executed set: push83/push84/status10/hangsynth12/
  assets7 (PASS rc0, first HEALTH-sweep executions here), guide36/
  release10 (FAIL-STATE rc1 above), shafix38/shafix39/fd12build
  (ABSENT-SKIP ×3, no own harness files; `SHAFIX38-AUDIT.md`/
  `SHAFIX39-AUDIT.md` PRESENT, `FD12BUILD-AUDIT.md` ABSENT at pre-run;
  safety1 substitute run once, PASS rc0).

## Harness

- `scripts/test-health19.py` (stdlib): asserts the count tokens
  (`PASS: 8`, `FAIL-STATE: 2`, `TRANSIENT: 0`, `ENV: 0`, `ABSENT: 3`,
  `TOTAL: 13`), the HEAD SHAs
  (`e0712727e63d37a92d0b02495f60bb5413ca32ac` at start/all runs,
  `26d5306df357c7a059ed7aec70574463528b26c0` at end),
  the `ABSENT-SKIP` token, every one of the 13 table harness
  names, and each FAIL harness name (test-guide36.py,
  test-release10.py). Optional path arg validates that file instead.
  → PASS rc0 (logs/phase-health19-harness.log).
- Seed: copy of this audit in `tmp/phase-health19/` with count token
  flipped → FAIL rc1 (logs/phase-health19-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health19-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health19/` removed at lane end, verified absent
(`logs/phase-health19-cleanup.log`). Deliverables only:
`HEALTH19-AUDIT.md`, `scripts/test-health19.py`, `logs/phase-health19-*.log`.
