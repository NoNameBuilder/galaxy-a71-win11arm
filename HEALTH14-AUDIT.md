# HEALTH14-AUDIT — harness health snapshot #14 (push76, genfw2, feedrestore6, genfw3, feedrestore7, tmprm4, diskguard2, health12, push78, shafix34 ABSENT-SKIP, shafix35 ABSENT-SKIP, status5, safety1 substitute)

Lane HEALTH14 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health14/`, removed at end). Evidence:
`logs/phase-health14-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `4d903151c80664a52c03a27ea4cd289f67d14fad`
  (`logs/phase-health14-head-start.log`, 2026-12-12T01:31:41+02:00)
- HEAD end: `d3881cfd61eace21e6a2bb939c3215f6222a7639`
  (`logs/phase-health14-head-end.log`; superseding landing observed
  during harness/cleanup stage, after all 11 runs at `b968953c...`)
- Landing-vs-runs: PUSH79 may land mid-lane (noted); it did land mid-lane.
  Landing `b968953cc8d13b14f8e41f26eef5221f55cf2819` (committerdate
  2026-12-12T01:31:45+02:00, parent `4d903151c80664a52c03a27ea4cd289f67d14fad`,
  subject `work: genfw3 built, tmprm4 feed reclaim, diskguard2, release6/7
  chain states, push79 record`) landed between head-start capture and the
  first run; all 11 executed runs are at that SHA (every per-harness log
  appends it, runs 01:31:46–01:31:51+02:00). Only `test-push76.py` failed
  on `remote-eq-HEAD` (at its 01:31:46 start remote was still
  `4d903151c80664a52c03a27ea4cd289f67d14fad`; by `test-push78.py` at
  01:31:51 remote==HEAD PASSed at `b968953c...`). push76 also failed
  `excluded-absent-tree` deterministically, so it is not
  `remote==HEAD`-only: FAIL-STATE, not TRANSIENT, no rerun (one run each,
  no retry >1). No timeout (rc 124) and no env error in any run: zero
  ENV. ABSENT-SKIP: `scripts/test-shafix34.py` and
  `scripts/test-shafix35.py` both absent at pre-run check (no such files,
  no `scripts/test-shafix*` files); `scripts/test-safety1.py` run once as
  the authorised substitute.

## Results (13 table rows: 12 listed incl. 2 ABSENT-SKIP + 1 substitute = 11 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-push76.py | 1 | `FAIL excluded-absent-tree bad=['ASSETS5-AUDIT.md', 'DISKGUARD2-AUDIT.md', 'FEEDRESTORE6-AUDIT.md', 'GENFW2-AUDIT.md', 'HEALTH10-AUDIT.md', 'RELEASE5-AUDIT.md', 'scripts/test-assets5.py', 'scripts/test-diskguard2.py', 'scripts/test-feedrestore6.py', 'scripts/test-genfw2.py', 'scripts/test-health10.py', 'scripts/test-release5.py']`; `FAIL remote-eq-HEAD remote=4d903151c80664a52c03a27ea4cd289f67d14fad HEAD=b968953cc8d13b14f8e41f26eef5221f55cf2819 COMMIT=d5e45c14620f6ece996fe91a160fe3c172698473`; `OVERALL FAIL (2 fail)` | logs/phase-health14-test-push76.py.log |
| scripts/test-genfw2.py | 1 | `FAIL feed Source/C/bin ABSENT`; `FAIL feed bin/GenFw ABSENT`; `FAIL expected 8f dir ABSENT`; `RESULT FAIL fails=3` | logs/phase-health14-test-genfw2.py.log |
| scripts/test-feedrestore6.py | 1 | `FAIL board sha256 == c9b5e82d (got e2485a67, size 972)`; `FAIL board size 991`; `FAIL board schema_version=2 count 1`; `FAIL mu_basecore-8f10084c ABSENT`; `FAIL found GenFw bin ABSENT`; `RESULT FAIL rc1 (5 failures)` | logs/phase-health14-test-feedrestore6.py.log |
| scripts/test-genfw3.py | 0 | (none) | logs/phase-health14-test-genfw3.py.log |
| scripts/test-feedrestore7.py | 1 | `FAIL GenFw bin via expected ABSENT`; `FAIL GenFw bin dir via expected ABSENT`; `RESULT FAIL rc1 (2 failures)` | logs/phase-health14-test-feedrestore7.py.log |
| scripts/test-tmprm4.py | 0 | (none) | logs/phase-health14-test-tmprm4.py.log |
| scripts/test-diskguard2.py | 0 | (none) | logs/phase-health14-test-diskguard2.py.log |
| scripts/test-health12.py | 0 | (none) | logs/phase-health14-test-health12.py.log |
| scripts/test-push78.py | 1 | `FAIL excluded-absent-tree bad=['DISKGUARD2-AUDIT.md', 'FEEDRESTORE7-AUDIT.md', 'RELEASE6-AUDIT.md', 'SHAFIX34-AUDIT.md', 'SHAFIX35-AUDIT.md', 'STATUS5-AUDIT.md', 'scripts/test-diskguard2.py', 'scripts/test-feedrestore7.py', 'scripts/test-release6.py', 'scripts/test-status5.py']`; `OVERALL FAIL (1 fail)` | logs/phase-health14-test-push78.py.log |
| scripts/test-shafix34.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix34.py` absent at pre-run `ls` (no such file, no `test-shafix*` files); substituted `scripts/test-safety1.py` run once below | (none — absent, not run) |
| scripts/test-shafix35.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix35.py` absent at pre-run `ls` (no such file, no `test-shafix*` files); substituted `scripts/test-safety1.py` run once below | (none — absent, not run) |
| scripts/test-status5.py | 0 | (none) | logs/phase-health14-test-status5.py.log |
| scripts/test-safety1.py (substitute for test-shafix34.py/test-shafix35.py) | 0 | (none) | logs/phase-health14-test-safety1.py.log |

Per-log overall lines: push76 `OVERALL FAIL (2 fail)`; genfw2 `RESULT
FAIL fails=3`; feedrestore6 `RESULT FAIL rc1 (5 failures)`; genfw3
`RESULT PASS fails=0`; feedrestore7 `RESULT FAIL rc1 (2 failures)`;
tmprm4 `RESULT PASS 41/41`; diskguard2 `PASS audit tokens ok (9 feed
names, sizes, margin tokens)`; health12 `PASS`; push78 `OVERALL FAIL (1
fail)`; status5 `RESULT PASS`; safety1 (substitute) `RESULT PASS: 0
failure(s), 43 checks`. Each log ends with its `rc=` line and the HEAD
SHA observed at log-append time
(`b968953cc8d13b14f8e41f26eef5221f55cf2819` for all 11).

FAIL classification:

- `scripts/test-push76.py` — FAIL-STATE (rc 1, deterministic stale
  HEAD-tree pin + mid-landing remote lag): `excluded-absent-tree` sole
  deterministic fail (12 bad paths above, entered the HEAD tree in
  descendants of its commit `d5e45c14620f6ece996fe91a160fe3c172698473`;
  grew from 4 bad in HEALTH12); `remote-eq-HEAD` also failed only
  because PUSH79 landed at 01:31:45 with remote still at
  `4d903151c...` at push76's 01:31:46 start (push78 PASSed
  `remote-eq-HEAD` at `b968953c...` minutes later in-lane). Not
  `remote==HEAD`-only, so not TRANSIENT; not env. Same
  `excluded-absent-tree` class as HEALTH12 — SHAFIX33-pattern
  (snapshot-scope to own COMMIT tree) pending, no fix in this lane.
- `scripts/test-genfw2.py` — FAIL-STATE (rc 1, deterministic live-state
  drift): 3 fails above — the `mu_basecore-8f10084c` dir expected absent
  is present live (same sole fail as HEALTH12), now joined by the two
  GenFw feed paths expected absent but present live after the genfw3
  build landed in `b968953c...`. Every other check PASSed (audit tokens,
  absent feed paths otherwise, in-tree GenFw 335744B sha prefix
  `2055ecdee465e3e4`). Not transient, not env; not the
  `excluded-absent-tree` class.
- `scripts/test-feedrestore6.py` — FAIL-STATE (rc 1, deterministic
  live-state drift): 5 fails above — live board is `e2485a67`/972B
  (harness's own revert-reconstruction check PASSes on exactly that
  sha/size) vs expected `c9b5e82d`/991B + `schema_version=2` count 1,
  plus `mu_basecore-8f10084c ABSENT` expected but present live (same
  8f-dir drift as genfw2/HEALTH12), plus new `found GenFw bin ABSENT`
  expected but present live. All other checks PASSed (audit tokens,
  P1/SUPP censuses, disk/sentinel). Not transient, not env; not the
  `excluded-absent-tree` class.
- `scripts/test-feedrestore7.py` — FAIL-STATE (rc 1, deterministic
  live-state drift): 2 fails above — GenFw bin and its dir via the
  expected path are present live where the harness expects ABSENT
  (same GenFw-present drift as genfw2/feedrestore6 above).
  Board/symlink/Gate3A/sentinel/disk checks all PASSed. Not transient,
  not env.
- `scripts/test-push78.py` — FAIL-STATE (rc 1, deterministic stale
  HEAD-tree pin): sole fail `excluded-absent-tree` (10 bad paths above,
  entered the HEAD tree in its own landing
  `4d903151c80664a52c03a27ea4cd289f67d14fad`, descendants of its COMMIT
  `c8772353a42a45680e0e2192825bd9189b33508e`). `remote-eq-HEAD` PASSed
  internally at `b968953cc8d13b14f8e41f26eef5221f55cf2819` and every
  other check PASSed. Same rotated `excluded-absent-tree` pattern as
  push76 — SHAFIX33-pattern pending, no fix in this lane.

## Deliberately excluded (not run)

- HEALTH13 set — in flight per lane instruction (snapshot #13); not run
  in this lane beyond the listed `scripts/test-health12.py` itself
  (run, PASS), no result claimed for other HEALTH13 set members.
- r09fd4 / genfw3 heavy — heavy build-era work excluded (no builds in
  this lane); only the listed `scripts/test-genfw3.py` harness was run
  (PASS), no result claimed for r09fd4 or other genfw3 heavy harnesses.
- `scripts/test-push79.py`, `scripts/test-status6.py`,
  `scripts/test-hangsynth10.py`, release7-era harnesses — in flight per
  lane instruction; not run in this lane, no result claimed (the PUSH79
  record landing `b968953c...` mid-lane does not make its harness run
  here).
- `scripts/test-push57.py`, `scripts/test-push58.py` — obsolete (prior
  sweeps); not run in this lane, no result claimed.

## Summary counts

- PASS: 6
- FAIL-STATE: 5
- TRANSIENT: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 11 executed runs (10 listed present + substitute
`scripts/test-safety1.py`, run once for both absent slots) + 2
ABSENT-SKIP (`scripts/test-shafix34.py`, `scripts/test-shafix35.py`,
ABSENT-SKIP tokens above). PASS 6 + FAIL-STATE 5 + TRANSIENT 0 + ENV 0
+ ABSENT 2 = 13.

FAIL harnesses (5): scripts/test-push76.py, scripts/test-genfw2.py,
scripts/test-feedrestore6.py, scripts/test-feedrestore7.py,
scripts/test-push78.py.

## Delta vs HEALTH12 (push76/genfw2/feedrestore6 hypotheses vs actual)

HEALTH12 was 9 PASS / 3 FAIL-STATE / 1 ABSENT of 13 rows (12 executed;
FAILs: `test-push76.py`, `test-genfw2.py`, `test-feedrestore6.py`).
HEALTH14 is 6 PASS / 5 FAIL-STATE / 2 ABSENT of 13 rows (11 executed).
Counts not directly comparable across sweeps because name sets differ.

HEALTH12 run list (listed): test-health10.py, test-health11.py,
test-push76.py, test-push77.py, test-genfw2.py, test-hangsynth9.py,
test-release5.py, test-feedrestore6.py, test-status4.py,
test-guide32.py, test-shafix33.py (ABSENT-SKIP), test-tmpimage4.py;
executed substitute: test-safety1.py.

HEALTH14 run list (listed): test-push76.py, test-genfw2.py,
test-feedrestore6.py, test-genfw3.py, test-feedrestore7.py,
test-tmprm4.py, test-diskguard2.py, test-health12.py, test-push78.py,
test-shafix34.py (ABSENT-SKIP), test-shafix35.py (ABSENT-SKIP),
test-status5.py; executed substitute: test-safety1.py.

Hypothesis vs actual (HEALTH12 FAILs, cause class taken only from
HEALTH12-AUDIT.md text; no fixes in this lane):

- `test-push76.py` — HEALTH12 hypothesis: FAIL-STATE, deterministic
  stale HEAD-tree pin, sole fail `excluded-absent-tree` (4 bad paths
  entered in successor landing `165af4d2...`), same pattern as
  push74/push75b in HEALTH11, push76 not yet snapshot-scoped by
  SHAFIX33. Actual: confirmed same class — FAIL-STATE rc1,
  `excluded-absent-tree` bad list grew 4 → 12 (added DISKGUARD2-AUDIT.md,
  FEEDRESTORE6-AUDIT.md, GENFW2-AUDIT.md, HEALTH10-AUDIT.md,
  scripts/test-diskguard2.py, scripts/test-feedrestore6.py,
  scripts/test-genfw2.py, scripts/test-health10.py), plus a second fail
  `remote-eq-HEAD` caused only by the PUSH79 landing
  `b968953c...` seconds before its start (remote caught up in-lane, as
  push78's PASS shows). Not TRANSIENT (not remote-only). SHAFIX33-pattern
  pending, no fix.
- `test-genfw2.py` — HEALTH12 hypothesis: FAIL-STATE, deterministic
  live-tree drift, sole fail `expected 8f dir ABSENT` (the
  `mu_basecore-8f10084c` dir expected absent is present live). Actual:
  confirmed and expanded — FAIL-STATE rc1, 1 → 3 fails: same 8f-dir fail
  plus `feed Source/C/bin ABSENT` and `feed bin/GenFw ABSENT`, both
  present live after the genfw3 build in landing `b968953c...`. Same
  live-present drift class, not `excluded-absent-tree`.
- `test-feedrestore6.py` — HEALTH12 hypothesis: FAIL-STATE,
  deterministic live-state drift, 4 fails (live board
  `e2485a67`/972B vs expected `c9b5e82d`/991B + `schema_version=2`
  count 1, plus `mu_basecore-8f10084c ABSENT` expected but present live,
  same 8f-dir drift as genfw2). Actual: confirmed and expanded —
  FAIL-STATE rc1, same 4 fails verbatim plus new `FAIL found GenFw bin
  ABSENT` (5 total), the GenFw bin likewise present live after the
  genfw3 build. Same drift class, not `excluded-absent-tree`.

Overlapping vs HEALTH12 (identical executed names): 4 —
`test-push76.py` (FAIL-STATE rc1 → FAIL-STATE rc1, hypothesis above),
`test-genfw2.py` (FAIL-STATE rc1 → FAIL-STATE rc1, hypothesis above),
`test-feedrestore6.py` (FAIL-STATE rc1 → FAIL-STATE rc1, hypothesis
above), `test-safety1.py` (PASS rc0 → PASS rc0 as substitute both
sweeps, `RESULT PASS: 0 failure(s), 43 checks` both). No HEALTH12 PASS
name other than safety1 recurs here.

New vs HEALTH12 executed set: genfw3/tmprm4/diskguard2/status5 (PASS;
in HEALTH12 these successors were in flight/excluded, not run),
feedrestore7 (FAIL-STATE, GenFw-present drift) and push78 (FAIL-STATE,
rotated `excluded-absent-tree` pin — SHAFIX33-pattern pending),
health12 harness (PASS, validates HEALTH12-AUDIT.md here),
shafix34/shafix35 (ABSENT-SKIP ×2, no own harness files; safety1
substitute run once).

## Harness

- `scripts/test-health14.py` (stdlib): asserts the count tokens
  (`PASS: 6`, `FAIL-STATE: 5`, `TRANSIENT: 0`, `ENV: 0`, `ABSENT: 2`,
  `TOTAL: 13`), the HEAD SHAs (`4d903151c80664a52c03a27ea4cd289f67d14fad`,
  `b968953cc8d13b14f8e41f26eef5221f55cf2819`), the `ABSENT-SKIP` token,
  every one of the 13 table harness names, and each FAIL harness name
  (test-push76.py, test-genfw2.py, test-feedrestore6.py,
  test-feedrestore7.py, test-push78.py). Optional path arg validates
  that file instead. → PASS rc0 (logs/phase-health14-harness.log).
- Seed: copy of this audit in `tmp/phase-health14/` with count token
  flipped → FAIL rc1 (logs/phase-health14-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health14-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health14/` removed at lane end, verified absent
(`logs/phase-health14-cleanup.log`). Deliverables only:
`HEALTH14-AUDIT.md`, `scripts/test-health14.py`, `logs/phase-health14-*.log`.
