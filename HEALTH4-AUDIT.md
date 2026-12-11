# HEALTH4-AUDIT — recent-harness health snapshot #4 (readme8, outcome3-4, guide20/22, photoform4, winpechk, verify2, heimbin, feedweb, webqaz2, assets3)

Lane HEALTH4 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health4/`, removed at end). Evidence:
`logs/phase-health4-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `f01afbd31759e542d3233267e3cdce2837a1d552`
  (`logs/phase-health4-head-start.log`, 2026-12-12T01:02:20+02:00)
- HEAD end: `f01afbd31759e542d3233267e3cdce2837a1d552`
  (`logs/phase-health4-head-end.log`, 2026-12-12T01:02:24+02:00)
- No landing mid-lane: HEAD unchanged start-to-end; PUSH65 may land
  mid-lane (noted, did not land during these runs). Every per-harness
  log appends the same HEAD SHA
  `f01afbd31759e542d3233267e3cdce2837a1d552`. None of the 12 listed
  harnesses is a push harness, and no harness failed on `remote==HEAD`,
  so no TRANSIENT rerun triggered: zero TRANSIENT, zero reruns. No
  timeout (rc 124) and no env error in any run: zero ENV. No retry >1
  for any harness (one run each).

## Results (12 runs, one each; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-readme8.py | 0 | (none) | logs/phase-health4-test-readme8.py.log |
| scripts/test-outcome3.py | 0 | (none) | logs/phase-health4-test-outcome3.py.log |
| scripts/test-outcome4.py | 0 | (none) | logs/phase-health4-test-outcome4.py.log |
| scripts/test-guide20.py | 0 | (none) | logs/phase-health4-test-guide20.py.log |
| scripts/test-guide22.py | 0 | (none) | logs/phase-health4-test-guide22.py.log |
| scripts/test-photoform4.py | 0 | (none) | logs/phase-health4-test-photoform4.py.log |
| scripts/test-winpechk.py | 0 | (none) | logs/phase-health4-test-winpechk.py.log |
| scripts/test-verify2.py | 0 | (none) | logs/phase-health4-test-verify2.py.log |
| scripts/test-heimbin.py | 0 | (none) | logs/phase-health4-test-heimbin.py.log |
| scripts/test-feedweb.py | 0 | (none) | logs/phase-health4-test-feedweb.py.log |
| scripts/test-webqaz2.py | 0 | (none) | logs/phase-health4-test-webqaz2.py.log |
| scripts/test-assets3.py | 0 | (none) | logs/phase-health4-test-assets3.py.log |

Per-log overall lines: readme8 `RESULT PASS`; outcome3 `RESULT PASS`;
outcome4 `RESULT PASS`; guide20 `RESULT PASS 10/10`; guide22
`RESULT passes=26 fails=0`; photoform4 `RESULT PASS`; winpechk
`ALL PASS`; verify2 `ALL PASS` (internal fixture line
`FAIL  iso-present  WIN11ARM_ISO unset (expected until user supplies ISO)`
is an expected fixture assert inside a passing harness, harness rc 0 —
not a harness fail); heimbin `RESULT PASS: 0 failure(s), 22 checks`;
feedweb `PASS: queries verbatim, verdict RESTORE-SOURCE-FOUND`;
webqaz2 `PASS webqaz2[seed-scratch]: ... FAIL discriminates (base 3)`
(rc 0, seed-discrimination line); assets3 `RESULT PASS 50/50`. Each
log ends with its `rc=` line and the HEAD SHA observed at log-append
time. No `[FAIL]` harness asserts in any run.

## Deliberately excluded (not run)

- `scripts/test-readme6.py`, `scripts/test-readme7.py` — READMEFIX4
  in-flight edits; not run in this lane, no result claimed.
- `scripts/test-guide23.py` — not yet delivered; not run, no result claimed.
- `scripts/test-push57.py`, `scripts/test-push58.py` — obsolete-by-design;
  not run in this lane, no result claimed.
- `scripts/test-winpebuild.py` — timeout class SHAFIX28; not run in
  this lane, no result claimed.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- TRANSIENT: 0
- FAIL-TRANSIENT: 0
- ENV: 0
- TOTAL: 12

FAIL harnesses (0): none. All 12 harnesses PASS (rc 0).

## Delta vs HEALTH3 (PASS 10/FAIL readme6+7)

HEALTH3 was 10 PASS / 2 FAIL-STATE of 12 (readme6 + readme7 FAIL-STATE).

Overlapping harness names that also ran in HEALTH3 (2 of the 12:
guide20 yes, heimbin yes):

| harness | HEALTH3-AUDIT | HEALTH4 |
|---|---|---|
| scripts/test-guide20.py | PASS rc0 | PASS rc0 |
| scripts/test-heimbin.py | PASS rc0 | PASS rc0 |

readme8 special case: `scripts/test-readme8.py` was excluded in
HEALTH3 (listed there as expected FAIL post-README9 in-flight edit,
not run, no result claimed). Hypothesis for HEALTH4: expect PASS,
now fixed-by-READMEFIX3. Actual: PASS rc0 — hypothesis matches.

HEALTH3 FAIL names readme6/readme7 are deliberately excluded here
(READMEFIX4 in-flight edits, above), so they carry no HEALTH4 result
and no delta is claimed for them. The other 9 HEALTH4 harnesses
(outcome3, outcome4, guide22, photoform4, winpechk, verify2, feedweb,
webqaz2, assets3) did not run in HEALTH3-AUDIT and have no delta.
Overall counts are not directly comparable across sweeps because the
12-name sets differ: HEALTH3 was 10 PASS / 2 FAIL-STATE, HEALTH4 is
12 PASS / 0 FAIL-STATE. Overlapping PASS count: 2/2 in HEALTH3 → 2/2
here (no regression on overlaps; readme8 moved from excluded-expected-FAIL
to PASS).

## Harness

- `scripts/test-health4.py` (stdlib): asserts the count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `TRANSIENT: 0`, `ENV: 0`, `TOTAL: 12`),
  the HEAD SHA, every one of the 12 harness names in the table, and
  each FAIL harness name if any (none in HEALTH4).
  Optional path arg validates that file instead.
  → PASS rc0 (`logs/phase-health4-harness.log`).
- Seed: copy of this audit in `tmp/phase-health4/` with count token
  flipped → FAIL rc1 (`logs/phase-health4-seed.log`).
- Post-cleanup rerun: PASS rc0
  (`logs/phase-health4-harness-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-health4/` removed at lane end, verified absent
(`logs/phase-health4-cleanup.log`). Deliverables only:
`HEALTH4-AUDIT.md`, `scripts/test-health4.py`, `logs/phase-health4-*.log`.
