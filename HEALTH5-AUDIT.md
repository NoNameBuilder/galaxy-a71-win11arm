# HEALTH5-AUDIT — recent-harness health snapshot #5 (readme6-7, scmdiag, fd12spec2, specx2, runbook5, hangsynth6, web730, lz4web, stockready4, guide16, guide19)

Lane HEALTH5 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health5/`, removed at end). Evidence:
`logs/phase-health5-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `78a3132d3d6293d75abafd00be13c21b53386f35`
  (`logs/phase-health5-head-start.log`, 2026-12-12T01:04:47+02:00)
- HEAD end (initial, after 12 runs): `78a3132d3d6293d75abafd00be13c21b53386f35`
  (2026-12-12T01:04:57+02:00)
- HEAD end: `fab1f9ebcef8130e69492f1f30967b2d0c7d1fbd`
  (`logs/phase-health5-head-end.log`; subject
  `work: readme6/7 harness fix chain, SCMDIAG GenFds ...`, commit time
  2026-12-12 01:05:01 +0200 — PUSH67 landed mid-lane after the 12 runs,
  during audit/harness writing; `78a3132...` is ancestor of
  `fab1f9e...`)
- Landing-vs-runs evidence: every per-harness log appends the same
  HEAD SHA `78a3132d3d6293d75abafd00be13c21b53386f35` (pre-landing);
  the `fab1f9e...` SHA appears only in harness/seed logs appended
  after 01:05:01. None of the 12 listed
  harnesses is a push harness, and no harness failed on `remote==HEAD`,
  so no TRANSIENT rerun triggered: zero TRANSIENT, zero reruns. No
  timeout (rc 124) and no env error in any run: zero ENV. No retry >1
  for any harness (one run each).

## Results (12 runs, one each; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-readme6.py | 0 | (none) | logs/phase-health5-test-readme6.py.log |
| scripts/test-readme7.py | 0 | (none) | logs/phase-health5-test-readme7.py.log |
| scripts/test-scmdiag.py | 0 | (none) | logs/phase-health5-test-scmdiag.py.log |
| scripts/test-fd12spec2.py | 0 | (none) | logs/phase-health5-test-fd12spec2.py.log |
| scripts/test-specx2.py | 0 | (none) | logs/phase-health5-test-specx2.py.log |
| scripts/test-runbook5.py | 0 | (none) | logs/phase-health5-test-runbook5.py.log |
| scripts/test-hangsynth6.py | 0 | (none) | logs/phase-health5-test-hangsynth6.py.log |
| scripts/test-web730.py | 0 | (none) | logs/phase-health5-test-web730.py.log |
| scripts/test-lz4web.py | 0 | (none) | logs/phase-health5-test-lz4web.py.log |
| scripts/test-stockready4.py | 0 | (none) | logs/phase-health5-test-stockready4.py.log |
| scripts/test-guide16.py | 0 | (none) | logs/phase-health5-test-guide16.py.log |
| scripts/test-guide19.py | 0 | (none) | logs/phase-health5-test-guide19.py.log |

Per-log overall lines: readme6 `RESULT PASS`; readme7 `RESULT PASS`;
scmdiag `RESULT PASS`; fd12spec2 `PASS: MODE-A/MODE-B tree, ...`;
specx2 `RESULT passes=212 fails=0`; runbook5 `RESULT passes=11 fails=0`;
hangsynth6 `RESULT PASS`; web730 `PASS web730[seed-scratch]: 4 queries
verbatim, verdict WEB730-VERDICT-NO-NEW-LEAD, seed flip ... FAIL
discriminates (base 2)` (rc 0, seed-discrimination line); lz4web `PASS`
(with internal seed-reject line); stockready4 `PASS` (with internal
seed-reject line); guide16 `RESULT PASS 5/5`; guide19
`RESULT PASS 14/14`. Each log ends with its `rc=` line and the HEAD SHA
observed at log-append time. No `[FAIL]` harness asserts in any run.

## Deliberately excluded (not run)

- `scripts/test-readme8.py`, `scripts/test-outcome3.py`,
  `scripts/test-guide20.py` — HEALTH4 PASS set; not run in this lane,
  no result claimed.
- `scripts/test-guide23.py`, `scripts/test-hangsynth7.py`,
  `scripts/test-fd12spec3.py` — in-flight lanes; not run in this lane,
  no result claimed.
- `scripts/test-push57.py`, `scripts/test-push58.py` —
  obsolete-by-design; not run in this lane, no result claimed.
- `scripts/test-winpebuild.py` — timeout class; not run in this lane,
  no result claimed.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- TRANSIENT: 0
- FAIL-TRANSIENT: 0
- ENV: 0
- TOTAL: 12

FAIL harnesses (0): none. All 12 harnesses PASS (rc 0).

## Delta vs HEALTH3/HEALTH4

HEALTH3 was 10 PASS / 2 FAIL-STATE of 12 (readme6 + readme7 FAIL-STATE).
HEALTH4 was 12 PASS / 0 FAIL-STATE of 12.

readme6/readme7 hypothesis: FAIL in HEALTH3 pre-READMEFIX4, excluded
in HEALTH4 as READMEFIX4 in-flight edits; expect PASS post-fix.
Actual: both PASS rc0 — hypothesis matches.

| harness | HEALTH3-AUDIT | HEALTH4-AUDIT | HEALTH5 |
|---|---|---|---|
| scripts/test-readme6.py | FAIL-STATE rc1 | excluded (READMEFIX4 in-flight) | PASS rc0 |
| scripts/test-readme7.py | FAIL-STATE rc1 | excluded (READMEFIX4 in-flight) | PASS rc0 |
| scripts/test-hangsynth6.py | PASS rc0 | not run | PASS rc0 |
| scripts/test-guide19.py | PASS rc0 | not run | PASS rc0 |

Overlapping vs HEALTH3: 4 names (readme6, readme7, hangsynth6,
guide19), PASS 2/4 in HEALTH3 → 4/4 here. Overlapping vs HEALTH4:
0 names (HEALTH4's 12 — readme8, outcome3, outcome4, guide20, guide22,
photoform4, winpechk, verify2, heimbin, feedweb, webqaz2, assets3 —
none appear in this 12-name list), so no HEALTH4 delta claimed.
Overall counts are not directly comparable across sweeps because the
12-name sets differ: HEALTH3 10 PASS / 2 FAIL-STATE, HEALTH4
12 PASS / 0 FAIL-STATE, HEALTH5 12 PASS / 0 FAIL-STATE.

HEALTH2/3-era check for remaining names: `scripts/test-guide16.py`
was PASS rc0 in HEALTH2-AUDIT → PASS rc0 here (no regression).
`scripts/test-hangsynth6.py` and `scripts/test-guide19.py` were PASS
rc0 in HEALTH3 (table above). `scripts/test-stockready4.py`,
`scripts/test-lz4web.py`, `scripts/test-web730.py` did not appear in
HEALTH-AUDIT, HEALTH2-AUDIT, HEALTH3-AUDIT, or HEALTH4-AUDIT lists, so
they have no prior-sweep delta; all PASS rc0 here. The other HEALTH5
harnesses (scmdiag, fd12spec2, specx2, runbook5) likewise have no
HEALTH2/3/4 overlap.

## Harness

- `scripts/test-health5.py` (stdlib): asserts the count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `TRANSIENT: 0`, `ENV: 0`, `TOTAL: 12`),
  both HEAD SHAs (start/pre-landing and end/PUSH67), every one of the
  12 harness names in the table, and
  each FAIL harness name if any (none in HEALTH5).
  Optional path arg validates that file instead.
  → PASS rc0 (`logs/phase-health5-harness.log`).
- Seed: copy of this audit in `tmp/phase-health5/` with count token
  flipped → FAIL rc1 (`logs/phase-health5-seed.log`).
- Post-cleanup rerun: PASS rc0
  (`logs/phase-health5-harness-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-health5/` removed at lane end, verified absent
(`logs/phase-health5-cleanup.log`). Deliverables only:
`HEALTH5-AUDIT.md`, `scripts/test-health5.py`, `logs/phase-health5-*.log`.
