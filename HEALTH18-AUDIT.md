# HEALTH18-AUDIT — harness health snapshot #18 (push81, release8, push79, push80, guide34, guide35, hangsynth11, release9, status9, health17, fd12spec4, r09fd4)

Lane HEALTH18 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health18/`, removed at end). Evidence:
`logs/phase-health18-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `61f97bdb203a8fbcf61cbb2268f463f811d12f4b`
  (`logs/phase-health18-head-start.log`, 2026-12-12T01:38:20+02:00)
- HEAD end: `e0712727e63d37a92d0b02495f60bb5413ca32ac`
  (`logs/phase-health18-head-end.log`)
- Landing-vs-runs: PUSH84 may land mid-lane (noted per lane instruction);
  no landing during the 12 runs — every per-harness log appends the
  start SHA `61f97bdb203a8fbcf61cbb2268f463f811d12f4b`; a landing to
  `e0712727e63d37a92d0b02495f60bb5413ca32ac` was observed at the cleanup
  check after the harness/seed runs and is the HEAD end; no re-run
  after it (one run each, no retry >1). No harness failed on `remote==HEAD`
  (push79/push80/push81 all PASSed `remote-eq-HEAD` internally at
  `61f97bdb...`), so zero TRANSIENT, zero reruns, no retry >1. No timeout
  (rc 124) and no env error in any run: zero ENV. ABSENT-SKIP: none —
  all 12 listed harnesses present at pre-run check
  (`logs/phase-health18-prerun.log`); substitute `scripts/test-safety1.py`
  not run.

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-push81.py | 0 | (none) | logs/phase-health18-test-push81.py.log |
| scripts/test-release8.py | 0 | (none) | logs/phase-health18-test-release8.py.log |
| scripts/test-push79.py | 0 | (none) | logs/phase-health18-test-push79.py.log |
| scripts/test-push80.py | 0 | (none) | logs/phase-health18-test-push80.py.log |
| scripts/test-guide34.py | 0 | (none) | logs/phase-health18-test-guide34.py.log |
| scripts/test-guide35.py | 0 | (none) | logs/phase-health18-test-guide35.py.log |
| scripts/test-hangsynth11.py | 0 | (none) | logs/phase-health18-test-hangsynth11.py.log |
| scripts/test-release9.py | 0 | (none) | logs/phase-health18-test-release9.py.log |
| scripts/test-status9.py | 0 | (none) | logs/phase-health18-test-status9.py.log |
| scripts/test-health17.py | 0 | (none) | logs/phase-health18-test-health17.py.log |
| scripts/test-fd12spec4.py | 0 | (none) | logs/phase-health18-test-fd12spec4.py.log |
| scripts/test-r09fd4.py | 0 | (none) | logs/phase-health18-test-r09fd4.py.log |

Per-log overall lines: push81 `OVERALL PASS (0 fail)`; release8
`RESULT PASS`; push79 `OVERALL PASS (0 fail)`; push80
`OVERALL PASS (0 fail)`; guide34 `RESULT passes=21 fails=0`; guide35
`RESULT passes=36 fails=0`; hangsynth11 `RESULT PASS`; release9
`RESULT PASS`; status9 `RESULT PASS`; health17 `PASS`; fd12spec4
`RESULT PASS fails=0`; r09fd4 `RESULT PASS`. Each log ends with its
`rc=` line and the HEAD SHA observed at log-append time
(`61f97bdb203a8fbcf61cbb2268f463f811d12f4b` for all 12).

FAIL classification: none. No FAIL-STATE, no TRANSIENT, no ENV, no
ABSENT in this sweep — every executed harness PASSed rc0 with zero fail
asserts (the only `FAIL` strings in any log are `ok` token lines in
hangsynth11/health17 logs, not failures).

## Deliberately excluded (not run)

- FD12BUILD / GUIDE36 / RELEASE10 / HANGSYNTH12 / STATUS10 / PUSH84 /
  SHAFIX39-era files — in flight per lane instruction: not run in this
  lane, no result claimed. (SHAFIX39-era was just fixed; push81/release8,
  the two HEALTH17 FAILs it bears on, are covered above in this run list
  — see Delta.)
- `scripts/test-push57.py`, `scripts/test-push58.py` — obsolete (prior
  sweeps); not run in this lane, no result claimed.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- TRANSIENT: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 executed runs (all 12 listed present, one run each, no
retry >1) + 0 ABSENT-SKIP (substitute `scripts/test-safety1.py` not run).
PASS 12 + FAIL-STATE 0 + TRANSIENT 0 + ENV 0 + ABSENT 0 = 12.

FAIL harnesses (0): (none)

## Delta vs HEALTH17 (push81/release8 FAIL→SHAFIX39 expect PASS hypothesis vs actual)

HEALTH17 was 9 PASS / 2 FAIL-STATE / 2 ABSENT of 13 rows (11 executed;
FAILs: `test-push81.py`, `test-release8.py`).
HEALTH18 is 12 PASS / 0 FAIL-STATE / 0 ABSENT of 12 rows (12 executed;
FAILs: none). Counts not directly comparable across sweeps because name
sets differ.

- `test-push81.py` — HEALTH17 FAIL-STATE rc1 (`excluded-absent-tree`,
  6 bad, deterministic stale HEAD-tree pin) → HEALTH18 PASS rc0.
  Hypothesis (SHAFIX39-era fix just landed, push81 covered): expect PASS
  — actual: PASS, `OVERALL PASS (0 fail)`, `excluded-absent-diff` and
  `remote-eq-HEAD` both PASS internally at `61f97bdb...`. Hypothesis
  confirmed.
- `test-release8.py` — HEALTH17 FAIL-STATE rc1 (2 fails, live L4 r09rev
  snapshot pin `ABSENT-BUILD` vs live `Mu-a71-boot-r09rev.img` present)
  → HEALTH18 PASS rc0. Hypothesis (SHAFIX39-era fix just landed,
  release8 covered): expect PASS — actual: PASS, `RESULT PASS` with
  zero fail asserts. Hypothesis confirmed.
- `test-push79.py` / `test-push80.py` — HEALTH15 FAIL-STATE
  (`excluded-absent-tree`), not in HEALTH17 run list → HEALTH18 PASS rc0
  both (`OVERALL PASS (0 fail)` each). The rotated stale-pin class that
  hit push79/push80 (HEALTH15) then push81 (HEALTH17) is PASS for all
  three here.
- `test-fd12spec4.py` — PASS rc0 in both HEALTH17 and HEALTH18 (hold).
- `test-health17.py` — PASS rc0 here, validates HEALTH17-AUDIT.md
  (validate-only; HEALTH17 itself was first executed in HEALTH17 lane).
- New vs HEALTH17 executed set: guide34/guide35/hangsynth11/release9/
  status9/r09fd4/push79/push80 (PASS rc0, first HEALTH-sweep executions
  here). No ABSENT-SKIP this sweep; safety1 substitute not run.

## Harness

- `scripts/test-health18.py` (stdlib): asserts the count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `TRANSIENT: 0`, `ENV: 0`, `ABSENT: 0`,
  `TOTAL: 12`), the HEAD SHAs
  (`61f97bdb203a8fbcf61cbb2268f463f811d12f4b` at start/all runs,
  `e0712727e63d37a92d0b02495f60bb5413ca32ac` at end),
  the `ABSENT-SKIP` token, every one of the 12 table harness names, and
  the zero-fail token (`FAIL harnesses (0): (none)`). Optional path arg
  validates that file instead.
  → PASS rc0 (logs/phase-health18-harness.log).
- Seed: copy of this audit in `tmp/phase-health18/` with count token
  flipped → FAIL rc1 (logs/phase-health18-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health18-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health18/` removed at lane end, verified absent
(`logs/phase-health18-cleanup.log`). Deliverables only:
`HEALTH18-AUDIT.md`, `scripts/test-health18.py`, `logs/phase-health18-*.log`.
