# HEALTH7-AUDIT — harness health snapshot #7 (feedweb4, tmprm1, flashdry, safety1, status1, release2, feedtoml, feedtoml2, feedweb3, pitparse5, diskguard, tmpimage)

Lane HEALTH7 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health7/`, removed at end). Evidence:
`logs/phase-health7-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `3d7d7c902f9992bbad4cda6745ff3f12d6797857`
  (`logs/phase-health7-head-start.log`, 2026-12-12T01:13:51+02:00)
- HEAD end: `3d7d7c902f9992bbad4cda6745ff3f12d6797857`
  (`logs/phase-health7-head-end.log`, 2026-12-12T01:13:53+02:00)
- Landing-vs-runs: PUSH70 may land mid-lane (noted). No landing during
  the runs — start and end SHA identical, and every per-harness log
  appends the same HEAD SHA
  `3d7d7c902f9992bbad4cda6745ff3f12d6797857`. None of the 12 listed
  harnesses is a push harness, and no harness failed on `remote==HEAD`,
  so no TRANSIENT rerun triggered: zero TRANSIENT, zero reruns. No
  timeout (rc 124) and no env error in any run: zero ENV. No retry >1
  for any harness (one run each).

## Results (12 runs, one each; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-feedweb4.py | 0 | (none) | logs/phase-health7-test-feedweb4.py.log |
| scripts/test-tmprm1.py | 0 | (none) | logs/phase-health7-test-tmprm1.py.log |
| scripts/test-flashdry.py | 0 | (none) | logs/phase-health7-test-flashdry.py.log |
| scripts/test-safety1.py | 1 | `FAIL audit token 'Census total: 184 lines'`; `FAIL audit token 'SAFE-CONSISTENT: 176'`; `FAIL audit token 'AMBIGUOUS: 8'`; `FAIL audit token 'TEST-GUIDE.md: 78 token lines'`; `FAIL audit token 'BISECT-PROTOCOL.md: 80 token lines'`; `FAIL expected verdict split 155/18/0 :: safe=176 amb=8`; `RESULT FAIL: 6 failure(s), 53 checks` | logs/phase-health7-test-safety1.py.log |
| scripts/test-status1.py | 0 | (none) | logs/phase-health7-test-status1.py.log |
| scripts/test-release2.py | 0 | (none) | logs/phase-health7-test-release2.py.log |
| scripts/test-feedtoml.py | 0 | (none) | logs/phase-health7-test-feedtoml.py.log |
| scripts/test-feedtoml2.py | 0 | (none) | logs/phase-health7-test-feedtoml2.py.log |
| scripts/test-feedweb3.py | 0 | (none) | logs/phase-health7-test-feedweb3.py.log |
| scripts/test-pitparse5.py | 0 | (none) | logs/phase-health7-test-pitparse5.py.log |
| scripts/test-diskguard.py | 0 | (none) | logs/phase-health7-test-diskguard.py.log |
| scripts/test-tmpimage.py | 1 | `FAIL tmp/phase-image present in tmp listdir`; `CENSUS depth<=2 total=-1 expected=540104008`; `FAIL live depth<=2 total == 540104008 :: live=-1`; `RESULT FAIL 11/13` | logs/phase-health7-test-tmpimage.py.log |

Per-log overall lines: feedweb4 `PASS: verdict SWEET-REPO-FOUND, ...`;
tmprm1 `RESULT PASS 7/7`; flashdry `RESULT PASS: 0 failure(s), 32
checks, steps=11`; safety1 `RESULT FAIL: 6 failure(s), 53 checks`;
status1 `RESULT PASS`; release2 `RESULT PASS`; feedtoml `RESULT PASS`;
feedtoml2 `RESULT PASS`; feedweb3 `PASS: 3 queries verbatim, verdict
GENERIC-ONLY, ...`; pitparse5 `RESULT PASS: 0 failure(s), 26 checks`;
diskguard `RESULT PASS 52/52`; tmpimage `RESULT FAIL 11/13`. Each log
ends with its `rc=` line and the HEAD SHA observed at log-append time.

FAIL classification:

- `scripts/test-safety1.py` — FAIL-STATE (rc 1, deterministic stale
  tokens): SAFETY1-AUDIT census/verdict tokens (`Census total: 184
  lines`, `SAFE-CONSISTENT: 176`, `AMBIGUOUS: 8`, TEST-GUIDE/BISECT
  token-line counts) and expected split `155/18/0` no longer match the
  live audit/guides (`safe=176 amb=8`). Not transient, not env.
- `scripts/test-tmpimage.py` — FAIL-STATE (rc 1, deterministic stale
  live state): harness expects `tmp/phase-image` present with depth<=2
  total `540104008`; live total is `-1` (path absent, consistent with
  tmprm1 `path absent assert ... ==False` PASS in this same run list).
  Not transient, not env.

## Deliberately excluded (not run)

- `scripts/test-guide26.py`, `scripts/test-guide27.py`,
  `scripts/test-guide28.py` — PUSH70-era guide harnesses in flight;
  not run in this lane, no result claimed.
- `scripts/test-feedrestore3.py` — heavy lane running; not run in this
  lane, no result claimed.
- `scripts/test-push57.py`, `scripts/test-push58.py` —
  obsolete-by-design; not run in this lane, no result claimed.
- `scripts/test-winpebuild.py` — timeout-class (≤120s cost, exceeds
  this lane's ≤60s cap); not run in this lane, no result claimed.

## Summary counts

- PASS: 10
- FAIL-STATE: 2
- TRANSIENT: 0
- ENV: 0
- TOTAL: 12

FAIL harnesses (2): scripts/test-safety1.py, scripts/test-tmpimage.py.

## Delta vs HEALTH6

HEALTH6 was 12 PASS / 0 FAIL-STATE of 12. HEALTH7 is
10 PASS / 2 FAIL-STATE of 12 (both FAIL-STATE named above).

HEALTH6 run list: test-winpeploy.py, test-wlanwin.py, test-guide23.py,
test-guide25.py, test-feedrestore2.py, test-feedweb2.py,
test-webhakios4.py, test-webhakios5.py, test-hangsynth7.py,
test-fd12spec3.py, test-outcome3.py, test-bisectproto.py.

HEALTH7 run list: test-feedweb4.py, test-tmprm1.py, test-flashdry.py,
test-safety1.py, test-status1.py, test-release2.py, test-feedtoml.py,
test-feedtoml2.py, test-feedweb3.py, test-pitparse5.py,
test-diskguard.py, test-tmpimage.py.

Overlapping vs HEALTH6: 0 identical names (12/12 different set; no
overlapping names, none expected). So no per-harness HEALTH6→HEALTH7
delta is claimed. Overall counts are not directly comparable across
sweeps because the 12-name sets are disjoint: HEALTH6
12 PASS / 0 FAIL-STATE, HEALTH7 10 PASS / 2 FAIL-STATE.

Note on prior exclusions: HEALTH6 excluded in-flight `diskguard`,
`feedtoml`, `feedweb3`, `release2`, `safety1` (and `pitparse4`, whose
successor `pitparse5` is in this list). Those are now delivered and run
here: diskguard PASS rc0, feedtoml PASS rc0, feedweb3 PASS rc0,
release2 PASS rc0, pitparse5 PASS rc0, safety1 FAIL-STATE rc1.

## Harness

- `scripts/test-health7.py` (stdlib): asserts the count tokens
  (`PASS: 10`, `FAIL-STATE: 2`, `TRANSIENT: 0`, `ENV: 0`, `TOTAL: 12`),
  the HEAD SHA (`3d7d7c90...`), every one of the 12 harness names in
  the table, and each FAIL harness name (test-safety1.py,
  test-tmpimage.py). Optional path arg validates that file instead.
  → PASS rc0 (logs/phase-health7-harness.log).
- Seed: copy of this audit in `tmp/phase-health7/` with count token
  flipped → FAIL rc1 (logs/phase-health7-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health7-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health7/` removed at lane end, verified absent
(`logs/phase-health7-cleanup.log`). Deliverables only:
`HEALTH7-AUDIT.md`, `scripts/test-health7.py`, `logs/phase-health7-*.log`.
