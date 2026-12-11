# HEALTH13-AUDIT — harness health snapshot #13 (shafix34 ABSENT-SKIP, shafix35 ABSENT-SKIP, feedrestore7, tmprm4, diskguard2, release6, status5, health10, health11, push76, push78, safety1, push74 substitute)

Lane HEALTH13 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health13/`, removed at end). Evidence:
`logs/phase-health13-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `4d903151c80664a52c03a27ea4cd289f67d14fad`
  (`logs/phase-health13-head-start.log`, 2026-12-12T01:29:59+02:00)
- HEAD end: `4d903151c80664a52c03a27ea4cd289f67d14fad`
  (`logs/phase-health13-head-end.log`)
- Landing-vs-runs: PUSH79 may land mid-lane (noted). The landing commit
  `4d903151c80664a52c03a27ea4cd289f67d14fad` (`work: shafix34/35 harness
  fixes, feedrestore7 symlink, status5, push78 record`, parent
  `c8772353a42a45680e0e2192825bd9189b33508e`) was observed before the
  formal head-start capture (an initial pre-run probe read
  `c8772353a42a45680e0e2192825bd9189b33508e`); all 11 executed runs are
  at `4d903151c80664a52c03a27ea4cd289f67d14fad` (every per-harness log
  appends that SHA, runs 01:29:59–01:30:05+02:00). No harness failed on
  `remote==HEAD` (all three executed push harnesses PASSed
  `remote-eq-HEAD` internally at `4d903151c80664a52c03a27ea4cd289f67d14fad`),
  so no TRANSIENT rerun triggered: zero TRANSIENT, zero reruns, no
  retry >1. No timeout (rc 124) and no env error in any run: zero ENV.
  ABSENT-SKIP: `scripts/test-shafix34.py` and `scripts/test-shafix35.py`
  both absent at pre-run `ls` (no such files, no `test-shafix*` files);
  their edited harnesses are `scripts/test-safety1.py` (SHAFIX34, listed
  and run here) and `scripts/test-push74.py` (SHAFIX35, run here as the
  authorised substitute). No other substitute used.

## Results (13 table rows: 12 listed incl. 2 ABSENT-SKIP + 1 substitute = 11 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-shafix34.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix34.py` absent at pre-run `ls` (no own file; edited harness is `scripts/test-safety1.py`, listed and run below) | (none — absent, not run) |
| scripts/test-shafix35.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix35.py` absent at pre-run `ls` (no own file; edited harness is `scripts/test-push74.py`, run as substitute below) | (none — absent, not run) |
| scripts/test-feedrestore7.py | 1 | `FAIL GenFw bin via expected ABSENT`; `FAIL GenFw bin dir via expected ABSENT`; `RESULT FAIL rc1 (2 failures)` | logs/phase-health13-test-feedrestore7.py.log |
| scripts/test-tmprm4.py | 0 | (none) | logs/phase-health13-test-tmprm4.py.log |
| scripts/test-diskguard2.py | 0 | (none) | logs/phase-health13-test-diskguard2.py.log |
| scripts/test-release6.py | 1 | `FAIL  live L2 GenFw bin ABSENT via expected`; `RESULT FAIL: 1 checks failed` | logs/phase-health13-test-release6.py.log |
| scripts/test-status5.py | 0 | (none) | logs/phase-health13-test-status5.py.log |
| scripts/test-health10.py | 0 | (none) | logs/phase-health13-test-health10.py.log |
| scripts/test-health11.py | 0 | (none) | logs/phase-health13-test-health11.py.log |
| scripts/test-push76.py | 1 | `FAIL excluded-absent-tree bad=['ASSETS5-AUDIT.md', 'FEEDRESTORE6-AUDIT.md', 'GENFW2-AUDIT.md', 'HEALTH10-AUDIT.md', 'RELEASE5-AUDIT.md', 'scripts/test-assets5.py', 'scripts/test-feedrestore6.py', 'scripts/test-genfw2.py', 'scripts/test-health10.py', 'scripts/test-release5.py']`; `OVERALL FAIL (1 fail)` | logs/phase-health13-test-push76.py.log |
| scripts/test-push78.py | 1 | `FAIL excluded-absent-tree bad=['FEEDRESTORE7-AUDIT.md', 'SHAFIX34-AUDIT.md', 'SHAFIX35-AUDIT.md', 'STATUS5-AUDIT.md', 'scripts/test-feedrestore7.py', 'scripts/test-status5.py']`; `OVERALL FAIL (1 fail)` | logs/phase-health13-test-push78.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health13-test-safety1.py.log |
| scripts/test-push74.py (substitute for test-shafix35.py) | 0 | (none) | logs/phase-health13-test-push74.py.log |

Per-log overall lines: feedrestore7 `RESULT FAIL rc1 (2 failures)`;
tmprm4 `RESULT PASS 41/41`; diskguard2 `PASS audit tokens ok (9 feed
names, sizes, margin tokens)`; release6 `RESULT FAIL: 1 checks failed`;
status5 `RESULT PASS`; health10 `PASS`; health11 `PASS`; push76
`OVERALL FAIL (1 fail)`; push78 `OVERALL FAIL (1 fail)`; safety1
`RESULT PASS: 0 failure(s), 43 checks`; push74 (substitute)
`OVERALL PASS (0 fail)`. Each log ends with its `rc=` line and the HEAD
SHA observed at log-append time
(`4d903151c80664a52c03a27ea4cd289f67d14fad` for all 11).

FAIL classification:

- `scripts/test-feedrestore7.py` — FAIL-STATE (rc 1, deterministic
  live-state drift): 2 fails above — GenFw bin and its dir via the
  expected path are present live where the harness expects ABSENT
  (same GenFw-present drift as release6 below). Board/symlink/Gate3A/
  sentinel/disk checks all PASSed. Not transient, not env.
- `scripts/test-release6.py` — FAIL-STATE (rc 1, deterministic
  live-state drift): sole fail `live L2 GenFw bin ABSENT via expected`
  — the same live GenFw bin present where ABSENT is expected; all
  other 92 checks PASSed. Not transient, not env.
- `scripts/test-push76.py` — FAIL-STATE (rc 1, deterministic stale
  HEAD-tree pin): sole fail `excluded-absent-tree` (10 bad paths
  above, entered the HEAD tree in descendants of its commit
  `d5e45c14620f6ece996fe91a160fe3c172698473`; grew from 4 bad in
  HEALTH12). `remote-eq-HEAD` PASSed internally at
  `4d903151c80664a52c03a27ea4cd289f67d14fad` and every other check
  PASSed. Same pattern as push74/push75b FAIL-STATE in HEALTH11
  (push74 since snapshot-scoped by SHAFIX35, see Delta; push76 not
  yet so scoped). Not transient, not env.
- `scripts/test-push78.py` — FAIL-STATE (rc 1, deterministic stale
  HEAD-tree pin): sole fail `excluded-absent-tree` (6 bad paths
  above, entered the HEAD tree in its own landing
  `4d903151c80664a52c03a27ea4cd289f67d14fad`, descendants of its
  COMMIT `c8772353a42a45680e0e2192825bd9189b33508e`). `remote-eq-HEAD`
  PASSed internally at `4d903151c80664a52c03a27ea4cd289f67d14fad` and
  every other check PASSed. Same rotated pattern as push76 above.
  Not transient, not env.

## Deliberately excluded (not run)

- HEALTH12 set — in flight (snapshot #12); not run in this lane beyond
  `test-health10.py`, `test-health11.py`, `test-push76.py`, which were
  listed for HEALTH13 and were run, no result claimed for other
  HEALTH12 set members.
- `scripts/test-genfw3.py`, `scripts/test-hangsynth10.py`,
  `scripts/test-release7.py`, `scripts/test-status6.py`,
  `scripts/test-push79.py` — in flight; not run in this lane, no
  result claimed.
- `scripts/test-push57.py`, `scripts/test-push58.py` — obsolete;
  not run in this lane, no result claimed.

## Summary counts

- PASS: 7
- FAIL-STATE: 4
- TRANSIENT: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 11 executed runs (10 listed present + substitute
`scripts/test-push74.py`) + 2 ABSENT-SKIP (`scripts/test-shafix34.py`,
`scripts/test-shafix35.py`, ABSENT-SKIP tokens above). PASS 7 +
FAIL-STATE 4 + TRANSIENT 0 + ENV 0 + ABSENT 2 = 13.

FAIL harnesses (4): scripts/test-feedrestore7.py, scripts/test-release6.py, scripts/test-push76.py, scripts/test-push78.py.

## Delta vs HEALTH10 / HEALTH11 (safety1 / push74 hypotheses)

HEALTH10 was 11 PASS / 1 FAIL-STATE of 12 (FAIL: `test-safety1.py`
stale census 195→198, 7 fails). HEALTH11 was 10 PASS / 2 FAIL-STATE
of 12 (FAILs: `test-push74.py`, `test-push75b.py`, same
`excluded-absent-tree` shape). HEALTH13 is 7 PASS / 4 FAIL-STATE /
2 ABSENT of 13 rows (11 executed). Counts not directly comparable
across sweeps because the name sets differ.

HEALTH10 run list: test-safety1.py, test-stockready.py,
test-guide32.py, test-runbook5.py, test-guide31.py,
test-feeddecide.py, test-hangsynth8.py, test-release4.py,
test-health8.py, test-health9.py, test-assets4.py,
test-diskguard.py.

HEALTH11 run list: test-push72.py, test-push73.py, test-push74.py,
test-push75b.py, test-guide32.py, test-feedrestore5.py,
test-status3.py, test-health10.py, test-release5.py, test-assets5.py,
test-tmpimage4.py, test-tmprm3.py.

HEALTH13 run list (listed): test-shafix34.py (ABSENT-SKIP),
test-shafix35.py (ABSENT-SKIP), test-feedrestore7.py, test-tmprm4.py,
test-diskguard2.py, test-release6.py, test-status5.py,
test-health10.py, test-health11.py, test-push76.py, test-push78.py,
test-safety1.py; executed substitute: test-push74.py.

Hypothesis vs actual (SHAFIX34 / SHAFIX35, both landed in
`4d903151c80664a52c03a27ea4cd289f67d14fad` before the formal
head-start capture; neither has its own harness file):

- `test-safety1.py` — hypothesis: FAIL in HEALTH10 (rc1, 7 fails,
  stale 195 census) → SHAFIX34 (census 198, edited harness
  `test-safety1.py` itself) → expect PASS in HEALTH13. Actual:
  confirmed — PASS rc0, `RESULT PASS: 0 failure(s), 43 checks`,
  SHAFIX34 census tokens all PASS (`SAFE-CONSISTENT: 198`,
  PHONE-READY.md 17). (Also PASSed as the HEALTH12 substitute.)
- `test-push74.py` — hypothesis: FAIL in HEALTH11 (rc1, sole
  `excluded-absent-tree`, 15 bad) → SHAFIX35 (snapshot-scope to own
  COMMIT tree, edited harness `test-push74.py`) → expect PASS in
  HEALTH13 via substitute. Actual: confirmed — PASS rc0 as
  substitute, `OVERALL PASS (0 fail)`, `excluded-absent-tree` PASS,
  `remote-eq-HEAD` PASS at `4d903151c80664a52c03a27ea4cd289f67d14fad`.

Overlapping vs HEALTH10 (identical executed names): 1 —
`test-safety1.py` (FAIL-STATE rc1 → PASS rc0, hypothesis confirmed
above). All other HEALTH13 names are new vs the HEALTH10 executed
set (diskguard2 is the successor of HEALTH10's diskguard, not the
identical name).

Overlapping vs HEALTH11 (identical executed names): 2 —
`test-push74.py` (FAIL-STATE rc1 → PASS rc0 as substitute,
hypothesis confirmed above) and `test-health10.py` (PASS rc0 →
PASS rc0, `PASS` both sweeps, no delta). All other HEALTH13 names
are new vs the HEALTH11 executed set (feedrestore7/status5/
release6/tmprm4 are successors of HEALTH11's feedrestore5/status3/
release5/tmprm3, not identical names).

New vs both executed sets: feedrestore7 + release6 (FAIL-STATE pair
sharing the live GenFw-bin-present drift, 2 + 1 fails above),
push76 (FAIL-STATE again, bad list grew 4 → 10 since HEALTH12),
push78 (FAIL-STATE, rotated stale pin — first HEALTH-sweep FAIL for
this harness), tmprm4/diskguard2/status5 (PASS, first sweep),
health11 harness (PASS, validates HEALTH11-AUDIT.md here).

## Harness

- `scripts/test-health13.py` (stdlib): asserts the count tokens
  (`PASS: 7`, `FAIL-STATE: 4`, `TRANSIENT: 0`, `ENV: 0`, `ABSENT: 2`,
  `TOTAL: 13`), the HEAD SHA (`4d903151c80664a52c03a27ea4cd289f67d14fad`),
  the `ABSENT-SKIP` token, every one of the 13 table harness names,
  and each FAIL harness name (test-feedrestore7.py, test-release6.py,
  test-push76.py, test-push78.py). Optional path arg validates that
  file instead. → PASS rc0 (logs/phase-health13-harness.log).
- Seed: copy of this audit in `tmp/phase-health13/` with count token
  flipped → FAIL rc1 (logs/phase-health13-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health13-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health13/` removed at lane end, verified absent
(`logs/phase-health13-cleanup.log`). Deliverables only:
`HEALTH13-AUDIT.md`, `scripts/test-health13.py`, `logs/phase-health13-*.log`.
