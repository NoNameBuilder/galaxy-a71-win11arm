# HEALTH11-AUDIT — harness health snapshot #11 (push72, push73, push74, push75b, guide32, feedrestore5, status3, health10, release5, assets5, tmpimage4, tmprm3)

Lane HEALTH11 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health11/`, removed at end). Evidence:
`logs/phase-health11-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `d5e45c14620f6ece996fe91a160fe3c172698473`
  (`logs/phase-health11-head-start.log`, 2026-12-12T01:26:24+02:00)
- HEAD end: `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec`
  (`logs/phase-health11-head-end.log`)
- Landing-vs-runs: PUSH76 landed mid-lane (noted). The landing commit
  `165af4d work: push72/73 snapshot-scope harness fixes, release5 chain
  states, assets5 disk snapshot, push76 record` (parent
  `d5e45c14620f6ece996fe91a160fe3c172698473`) arrived after all 12 runs:
  every per-harness log appends HEAD `d5e45c14620f6ece996fe91a160fe3c172698473`
  at log-append time, and the new HEAD was first observed at head-end
  capture. No harness failed on `remote==HEAD` (both FAILs below PASS
  `remote-eq-HEAD` internally at `d5e45c14...`), so no TRANSIENT rerun
  triggered: zero TRANSIENT, zero reruns, no retry >1. No timeout
  (rc 124) and no env error in any run: zero ENV. No ABSENT-SKIP:
  `scripts/test-health10.py` was present at `ls` pre-run and was run
  (no substitute used; `scripts/test-shafix32.py` absent, unused).

## Results (12 runs, one each; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-push72.py | 0 | (none) | logs/phase-health11-test-push72.py.log |
| scripts/test-push73.py | 0 | (none) | logs/phase-health11-test-push73.py.log |
| scripts/test-push74.py | 1 | `FAIL excluded-absent-tree bad=['FEEDDECIDE-AUDIT.md', 'FEEDRESTORE5-AUDIT.md', 'GUIDE32-AUDIT.md', 'HEALTH8-AUDIT.md', 'HEALTH9-AUDIT.md', 'RELEASE4-AUDIT.md', 'SHAFIX32-AUDIT.md', 'acpi/HANGSYNTH8-AUDIT.md', 'scripts/test-feeddecide.py', 'scripts/test-feedrestore5.py', 'scripts/test-guide32.py', 'scripts/test-hangsynth8.py', 'scripts/test-health8.py', 'scripts/test-health9.py', 'scripts/test-release4.py']`; `OVERALL FAIL (1 fail)` | logs/phase-health11-test-push74.py.log |
| scripts/test-push75b.py | 1 | `FAIL excluded-absent-tree bad=['FEEDRESTORE5-AUDIT.md', 'GUIDE32-AUDIT.md', 'HEALTH9-AUDIT.md', 'STATUS3-AUDIT.md', 'scripts/test-feedrestore5.py', 'scripts/test-guide32.py', 'scripts/test-health9.py', 'scripts/test-status3.py']`; `OVERALL FAIL (1 fail)` | logs/phase-health11-test-push75b.py.log |
| scripts/test-guide32.py | 0 | (none) | logs/phase-health11-test-guide32.py.log |
| scripts/test-feedrestore5.py | 0 | (none) | logs/phase-health11-test-feedrestore5.py.log |
| scripts/test-status3.py | 0 | (none) | logs/phase-health11-test-status3.py.log |
| scripts/test-health10.py | 0 | (none) | logs/phase-health11-test-health10.py.log |
| scripts/test-release5.py | 0 | (none) | logs/phase-health11-test-release5.py.log |
| scripts/test-assets5.py | 0 | (none) | logs/phase-health11-test-assets5.py.log |
| scripts/test-tmpimage4.py | 0 | (none) | logs/phase-health11-test-tmpimage4.py.log |
| scripts/test-tmprm3.py | 0 | (none) | logs/phase-health11-test-tmprm3.py.log |

Per-log overall lines: push72 `OVERALL PASS (0 fail)`; push73 `OVERALL
PASS (0 fail)`; push74 `OVERALL FAIL (1 fail)`; push75b `OVERALL FAIL
(1 fail)`; guide32 `RESULT passes=19 fails=0`; feedrestore5 `RESULT
PASS`; status3 `RESULT PASS`; health10 `PASS`; release5 `RESULT PASS`;
assets5 `RESULT PASS 47/47`; tmpimage4 `PASS ZERO_PHASE_DIRS_LIVE 23
NONZERO_PHASE_DIRS_LIVE 6 NONZERO_TOTAL_BYTES 7622662
TMPRM2_TARGETS_ABSENT 3`; tmprm3 `RESULT PASS 12/12`. Each log ends
with its `rc=` line and the HEAD SHA observed at log-append time
(`d5e45c14620f6ece996fe91a160fe3c172698473` for all 12).

FAIL classification:

- `scripts/test-push74.py` — FAIL-STATE (rc 1, deterministic stale
  HEAD-tree pin): sole fail `excluded-absent-tree` (15 bad paths above,
  entered the HEAD tree in descendants of its commit `75489cf...`);
  `remote-eq-HEAD` PASSed internally at `d5e45c14...` and every other
  check PASSed. Same pattern SHAFIX33 fixed for push72/push73 by
  snapshot-scoping to the COMMIT tree; push74 not yet so scoped. Not
  transient, not env.
- `scripts/test-push75b.py` — FAIL-STATE (rc 1, deterministic stale
  HEAD-tree pin): sole fail `excluded-absent-tree` (8 bad paths above,
  entered the HEAD tree in descendants of its commit `6042023...`);
  `remote-eq-HEAD` PASSed internally at `d5e45c14...` and every other
  check PASSed. Same pattern as push74 above. Not transient, not env.

## Deliberately excluded (not run)

- HEALTH10 set — recent (snapshot #10 just completed; `test-health10.py`
  itself was listed for HEALTH11 and was run); not run in this lane
  beyond that, no result claimed.
- `scripts/test-feedrestore6.py`, `scripts/test-genfw2.py`,
  `scripts/test-hangsynth9.py`, `scripts/test-diskguard2.py`,
  `scripts/test-status4.py` — in flight; not run in this lane, no
  result claimed.
- `scripts/test-push76.py` — PUSH76 harness in flight at lane start
  (it landed mid-lane in HEAD-end `165af4d...`, see above); not run in
  this lane, no result claimed.

## Summary counts

- PASS: 10
- FAIL-STATE: 2
- TRANSIENT: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

FAIL harnesses (2): scripts/test-push74.py, scripts/test-push75b.py.

## Delta vs HEALTH9 (push72/73 hypothesis vs actual)

HEALTH9 was 10 PASS / 2 FAIL-STATE / 1 ABSENT of 13 table rows
(12 executed); its FAILs were `test-push72.py` (sole
`excluded-absent-tree`, 5 bad) and `test-push73.py`
(`excluded-absent-tree`, 18 bad, plus landing-race `remote-eq-HEAD`),
both excluded/not-run in HEALTH10 while SHAFIX33 was in flight.
Hypothesis (SHAFIX33, landed mid-lane here in `165af4d...`):
snapshot-scoping both harnesses to their own COMMIT tree
(`tree = commit_tree`, SHAFIX26 precedent) restores landing-time
semantics → expect PASS in HEALTH11. Actual: confirmed for both —
push72 PASS rc0 `OVERALL PASS (0 fail)` with `excluded-absent-tree`
PASS and `remote-eq-HEAD` PASS at `d5e45c14...`; push73 PASS rc0
`OVERALL PASS (0 fail)` likewise. The FAIL-STATE pair rotated to the
next unscopes push harnesses (push74, push75b), same sole-fail shape.

HEALTH9 run list (listed): test-feedrestore4.py, test-feedhash.py,
test-tmprm1.py, test-shafix31.py (ABSENT-SKIP), test-health6.py,
test-health7.py, test-push72.py, test-push73.py, test-guide28.py,
test-runbook5.py, test-pitparse4.py, test-pitparse5.py; executed
substitute: test-triage1.py.

HEALTH11 run list: test-push72.py, test-push73.py, test-push74.py,
test-push75b.py, test-guide32.py, test-feedrestore5.py,
test-status3.py, test-health10.py, test-release5.py, test-assets5.py,
test-tmpimage4.py, test-tmprm3.py.

Overlapping vs HEALTH9 (identical executed names): 2 — `test-push72.py`
(FAIL-STATE rc1 → PASS rc0, hypothesis confirmed above) and
`test-push73.py` (FAIL-STATE rc1 → PASS rc0, hypothesis confirmed
above). All other HEALTH11 names are new vs the HEALTH9 executed set
(guide32/feedrestore5/status3/release5/assets5/tmpimage4/tmprm3 were
HEALTH10-excluded in-flight or later, now PASS except where noted;
health10 harness validates HEALTH10-AUDIT.md PASS here; push74/push75b
first HEALTH-sweep FAIL-STATE observations). Overall counts are not
directly comparable across sweeps because the name sets differ:
HEALTH9 10 PASS / 2 FAIL-STATE / 1 ABSENT (of 13 rows), HEALTH11
10 PASS / 2 FAIL-STATE of 12.

## Harness

- `scripts/test-health11.py` (stdlib): asserts the count tokens
  (`PASS: 10`, `FAIL-STATE: 2`, `TRANSIENT: 0`, `ENV: 0`, `ABSENT: 0`,
  `TOTAL: 12`), the HEAD-start SHA (`d5e45c14620f6ece996fe91a160fe3c172698473`),
  every one of the 12 table harness names, and each FAIL harness name
  (test-push74.py, test-push75b.py). Optional path arg validates that
  file instead. → PASS rc0 (logs/phase-health11-harness.log).
- Seed: copy of this audit in `tmp/phase-health11/` with count token
  flipped → FAIL rc1 (logs/phase-health11-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health11-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health11/` removed at lane end, verified absent
(`logs/phase-health11-cleanup.log`). Deliverables only:
`HEALTH11-AUDIT.md`, `scripts/test-health11.py`, `logs/phase-health11-*.log`.
