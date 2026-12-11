# HEALTH8-AUDIT — harness health snapshot #8 (guide26, guide27, guide28, guide29, guide30, guide31, tmprm2, tmprm3, tmpimage2, tmpimage3, triage1, release4)

Lane HEALTH8 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health8/`, removed at end). Evidence:
`logs/phase-health8-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `2e0f16eafe1389e96840382ed7554c31eccbd681`
  (`logs/phase-health8-head-start.log`, 2026-12-12T01:20:10+02:00)
- HEAD end: `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c`
  (`logs/phase-health8-head-end.log`, 2026-12-12T01:20:59+02:00)
- Landing-vs-runs: PUSH73 landed mid-lane (noted). No landing during
  the 12 runs — every per-harness log appends the same pre-landing HEAD
  SHA `2e0f16eafe1389e96840382ed7554c31eccbd681`, and the runs-end
  snapshot (`2026-12-12T01:20:11+02:00`) still carried that SHA. PUSH73
  (`75489cf work: protocol gate+G lines, stock-ready gates, triage1,
  tmp cleanups, feedrestore4+feedhash, push73 record`) landed after
  the 12 runs, during the harness/seed stage, taking lane-end HEAD to
  `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c`. None of the 12 listed
  harnesses is a push harness, and no harness failed, so no TRANSIENT
  rerun triggered: zero TRANSIENT, zero reruns. No timeout (rc 124) and
  no env error in any run: zero ENV. No retry >1 for any harness (one
  run each).

## Results (12 runs, one each; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-guide26.py | 0 | (none) | logs/phase-health8-test-guide26.py.log |
| scripts/test-guide27.py | 0 | (none) | logs/phase-health8-test-guide27.py.log |
| scripts/test-guide28.py | 0 | (none) | logs/phase-health8-test-guide28.py.log |
| scripts/test-guide29.py | 0 | (none) | logs/phase-health8-test-guide29.py.log |
| scripts/test-guide30.py | 0 | (none) | logs/phase-health8-test-guide30.py.log |
| scripts/test-guide31.py | 0 | (none) | logs/phase-health8-test-guide31.py.log |
| scripts/test-tmprm2.py | 0 | (none) | logs/phase-health8-test-tmprm2.py.log |
| scripts/test-tmprm3.py | 0 | (none) | logs/phase-health8-test-tmprm3.py.log |
| scripts/test-tmpimage2.py | 0 | (none) | logs/phase-health8-test-tmpimage2.py.log |
| scripts/test-tmpimage3.py | 0 | (none) | logs/phase-health8-test-tmpimage3.py.log |
| scripts/test-triage1.py | 0 | (none) | logs/phase-health8-test-triage1.py.log |
| scripts/test-release4.py | 0 | (none) | logs/phase-health8-test-release4.py.log |

Per-log overall lines: guide26 `RESULT passes=13 fails=0`; guide27
`RESULT passes=14 fails=0`; guide28 `RESULT passes=32 fails=0`;
guide29 `RESULT passes=17 fails=0`; guide30 `RESULT passes=16 fails=0`;
guide31 `RESULT passes=5 fails=0`; tmprm2 `RESULT PASS 12/12`; tmprm3
`RESULT PASS 12/12`; tmpimage2 `PASS NONZERO_PHASE_DIRS_EXCL_SELF 9
NONZERO_TOTAL_B_EXCL_SELF 8042056 STALE_CANDIDATE_COUNT 3
UNKNOWN_NONZERO_COUNT 6 ZERO_PHASE_DIRS 22 PHASE_IMAGE_ABSENT_OK
STOCKXBL_OK`; tmpimage3 `PASS UNKNOWN_NONZERO_COUNT 6
OWNER_FOUND_STALE_COUNT 2 OWNER_FOUND_ACTIVE_COUNT 2 STILL_UNKNOWN_COUNT
2 ZERO_PHASE_DIRS_LIVE 22`; triage1 `OVERALL PASS (11 pushable, 2 hold,
0 revert-spec, 13 rows)`; release4 `RESULT PASS`. Each log ends with its
`rc=` line and the HEAD SHA observed at log-append time.

FAIL classification: none. Zero FAIL-STATE (no rc 1 deterministic stale
tokens), zero TRANSIENT (no rc 1 landing-race rerun), zero ENV (no rc
124 timeout, no missing-module/path env error).

## Deliberately excluded (not run)

- `scripts/test-safety1.py`, `scripts/test-stockready.py` — SHAFIX32 in
  flight; not run in this lane, no result claimed.
- `scripts/test-push73.py` — PUSH73 in flight; not run in this lane, no
  result claimed.
- `scripts/test-feedrestore4.py`, `scripts/test-feedhash.py`,
  `scripts/test-feeddecide.py`, `scripts/test-hangsynth8.py` — in
  flight; not run in this lane, no result claimed.
- `scripts/test-push57.py`, `scripts/test-push58.py` — obsolete; not
  run in this lane, no result claimed.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- TRANSIENT: 0
- ENV: 0
- TOTAL: 12

FAIL harnesses (0): none.

## Delta vs HEALTH7

HEALTH7 was 10 PASS / 2 FAIL-STATE of 12 (FAILs: `test-safety1.py` stale
census tokens, `test-tmpimage.py` stale live-state total -1). HEALTH8 is
12 PASS / 0 FAIL-STATE of 12. Both HEALTH7 FAILs are since fixed:
safety1 by SHAFIX30 and tmpimage lineage by SHAFIX31; both excluded
here as lanes in flight / superseded — safety1 excluded (SHAFIX32 in
flight), tmpimage successors tmpimage2/tmpimage3 run here PASS rc0. No
result claimed for the excluded safety1/stockready harnesses.

HEALTH7 run list: test-feedweb4.py, test-tmprm1.py, test-flashdry.py,
test-safety1.py, test-status1.py, test-release2.py, test-feedtoml.py,
test-feedtoml2.py, test-feedweb3.py, test-pitparse5.py,
test-diskguard.py, test-tmpimage.py.

HEALTH8 run list: test-guide26.py, test-guide27.py, test-guide28.py,
test-guide29.py, test-guide30.py, test-guide31.py, test-tmprm2.py,
test-tmprm3.py, test-tmpimage2.py, test-tmpimage3.py, test-triage1.py,
test-release4.py.

Overlapping vs HEALTH7: 0 identical names (disjoint 12-name sets;
tmprm2/tmprm3 succeed tmprm1, tmpimage2/tmpimage3 succeed tmpimage, but
no identical harness names). So no per-harness HEALTH7→HEALTH8 delta is
claimed for identical names; successors tmprm2 PASS rc0, tmprm3 PASS
rc0, tmpimage2 PASS rc0, tmpimage3 PASS rc0 (cf. tmprm1 PASS rc0,
tmpimage FAIL-STATE rc1 in HEALTH7). Overall counts are not directly
comparable across sweeps because the 12-name sets are disjoint:
HEALTH7 10 PASS / 2 FAIL-STATE, HEALTH8 12 PASS / 0 FAIL-STATE.

## Harness

- `scripts/test-health8.py` (stdlib): asserts the count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `TRANSIENT: 0`, `ENV: 0`, `TOTAL: 12`),
  the HEAD SHA (`2e0f16ea...`), every one of the 12 harness names in
  the table, and each FAIL harness name (none in HEALTH8). Optional
  path arg validates that file instead.
  → PASS rc0 (logs/phase-health8-harness.log).
- Seed: copy of this audit in `tmp/phase-health8/` with count token
  flipped → FAIL rc1 (logs/phase-health8-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health8-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health8/` removed at lane end, verified absent
(`logs/phase-health8-cleanup.log`). Deliverables only:
`HEALTH8-AUDIT.md`, `scripts/test-health8.py`, `logs/phase-health8-*.log`.
