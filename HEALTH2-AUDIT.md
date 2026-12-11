# HEALTH2-AUDIT — recent-harness health snapshot #2 (readme6-8, outcome/outcome3, guide16-17, stockready2-3, apentries, push57-58)

Lane HEALTH2 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health2/`, removed at end). Evidence:
`logs/phase-health2-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `cdf131e57fe0677df196d11bda4c353bb37bf728`
  (`logs/phase-health2-head-start.log`, 2026-12-12T00:42:59+02:00)
- HEAD end: `b7b7a7c9de06c6c2cf493e86ade265c43cdbcb89`
  (parent `cdf131e57fe0677df196d11bda4c353bb37bf728`; subject
  `work: protocol r08/r11/boot12 rows, README v8, AP tar entry census, push59 record`;
  commit time 2026-12-12 00:43:07 +0200 — a landing occurred mid-lane,
  during/just after the `test-push58` run, and it is the push59 record,
  not PUSH60)
- Landing-vs-runs evidence: `test-push57` and `test-push58` both record
  internal `HEAD=cdf131e57fe0677df196d11bda4c353bb37bf728` with
  `remote==HEAD` PASS (mode `eq-HEAD`, remote
  `cdf131e57fe0677df196d11bda4c353bb37bf728`) in their logs; the
  `b7b7a7c9...` SHA appears only in the post-run HEAD line appended to
  the `test-push58` log. No harness failed on `remote==HEAD` (the sole
  push fails are `excluded-absent-tree`, see table), so the TRANSIENT
  rule (`remote==HEAD`-only fails during an in-flight landing get 1
  post-landing rerun) never triggered: zero TRANSIENT, zero reruns.
  No timeout (rc 124) and no env error in any run: zero ENV.

## Results (12 runs, one each; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-readme6.py | 1 | [FAIL] README contains 2 per batch '2 per batch' -- missing '2 per batch' | logs/phase-health2-test-readme6.log |
| scripts/test-readme7.py | 0 | (none) | logs/phase-health2-test-readme7.log |
| scripts/test-readme8.py | 0 | (none) | logs/phase-health2-test-readme8.log |
| scripts/test-outcome.py | 0 | (none) | logs/phase-health2-test-outcome.log |
| scripts/test-outcome3.py | 0 | (none) | logs/phase-health2-test-outcome3.log |
| scripts/test-guide16.py | 0 | (none) | logs/phase-health2-test-guide16.log |
| scripts/test-guide17.py | 0 | (none) | logs/phase-health2-test-guide17.log |
| scripts/test-stockready2.py | 0 | (none) | logs/phase-health2-test-stockready2.log |
| scripts/test-stockready3.py | 0 | (none) | logs/phase-health2-test-stockready3.log |
| scripts/test-apentries.py | 0 | (none) | logs/phase-health2-test-apentries.log |
| scripts/test-push57.py | 1 | FAIL excluded-absent-tree bad=['FD12SPEC-AUDIT.md', 'HEALTH-AUDIT.md', 'OUTCOME-AUDIT.md', 'OUTCOME3-AUDIT.md', 'PHOTO-INTAKE.md', 'scripts/test-fd12spec.py', 'scripts/test-health.py', 'scripts/test-outcome3.py'] | logs/phase-health2-test-push57.log |
| scripts/test-push58.py | 1 | FAIL excluded-absent-tree bad=['PHOTOFORM3-AUDIT.md', 'scripts/test-photoform3.py'] | logs/phase-health2-test-push58.log |

Per-log overall lines: readme7/readme8/outcome/outcome3 `RESULT PASS`;
guide16 `RESULT PASS 5/5`; guide17 `RESULT passes=41 fails=0`;
stockready2/stockready3/apentries `PASS`; readme6 `RESULT FAIL`;
push57/push58 `OVERALL FAIL (1 fail)`. Each log ends with its `rc=`
line and the HEAD SHA observed at log-append time.

FAIL-STATE rationale (all three fails are state, not transient/env):
readme6 fails on a missing README token in the worktree file it reads.
push57's `excluded-absent-tree` bad list is exactly the set push58's
whitelist later committed (plus `scripts/test-outcome3.py`), so those
paths are legitimately in the HEAD tree by run time; its
`remote-eq-HEAD-or-descendant` check PASSed. push58's bad paths
(`PHOTOFORM3-AUDIT.md`, `scripts/test-photoform3.py`) were already in
the start-HEAD (`cdf131e57...`) tree before the mid-lane landing
(verified by `git ls-tree` on both start and end HEADs), and its
remote check PASSed as well — neither push fail is `remote==HEAD`-only,
so neither qualifies as TRANSIENT and neither was rerun.

## Summary counts

- PASS: 9
- FAIL-STATE: 3
- TRANSIENT: 0
- FAIL-TRANSIENT: 0
- ENV: 0
- TOTAL: 12

FAIL harnesses (3): `scripts/test-readme6.py`, `scripts/test-push57.py`,
`scripts/test-push58.py`. All other 9 harnesses PASS (rc 0).

## Delta vs HEALTH-AUDIT (13/13 PASS)

Overlapping harness names (4 of the 12 also ran in HEALTH):

| harness | HEALTH-AUDIT | HEALTH2 |
|---|---|---|
| scripts/test-readme6.py | PASS rc0 | FAIL-STATE rc1 |
| scripts/test-readme7.py | PASS rc0 | PASS rc0 |
| scripts/test-outcome.py | PASS rc0 | PASS rc0 |
| scripts/test-stockready2.py | PASS rc0 | PASS rc0 |

Overlapping PASS count: 4/4 in HEALTH-AUDIT → 3/4 here (readme6 is the
sole delta). The other 8 HEALTH2 harnesses (readme8, outcome3,
guide16, guide17, stockready3, apentries, push57, push58) did not run
in HEALTH-AUDIT and have no delta.

## Harness

- `scripts/test-health2.py` (stdlib): asserts the count tokens
  (`PASS: 9`, `FAIL-STATE: 3`, `TRANSIENT: 0`, `ENV: 0`, `TOTAL: 12`),
  both HEAD SHAs, every one of the 12 harness names in the table, and
  each FAIL harness name (`scripts/test-readme6.py`,
  `scripts/test-push57.py`, `scripts/test-push58.py`).
  Optional path arg validates that file instead.
  → PASS rc0 (`logs/phase-health2-harness.log`).
- Seed: copy of this audit in `tmp/phase-health2/` with count token
  `PASS: 9` flipped to `PASS: 8` → FAIL rc1
  (`logs/phase-health2-seed.log`).
- Post-cleanup rerun: PASS rc0
  (`logs/phase-health2-harness-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-health2/` removed at lane end, verified absent
(`logs/phase-health2-cleanup.log`). Deliverables only:
`HEALTH2-AUDIT.md`, `scripts/test-health2.py`, `logs/phase-health2-*.log`.
