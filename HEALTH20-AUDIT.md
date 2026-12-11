# HEALTH20-AUDIT — harness health snapshot #20 (guide22, guide23, guide36, release10, fd12build, push85, hangsynth12, health19, guide35, outcome4, photoform4, specx2; all 12 present, no ABSENT-SKIP)

Lane HEALTH20 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health20/`, removed at end). Evidence:
`logs/phase-health20-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `960ecee87b7b72546361a71f92bdba2f47f404a8`
  (`logs/phase-health20-head-start.log`, 2026-12-12T01:42:37+02:00)
- HEAD end: `960ecee87b7b72546361a71f92bdba2f47f404a8`
  (`logs/phase-health20-head-end.log`, 2026-12-12T01:43:13+02:00)
- No HEAD landing during the 12 runs: every per-harness log appends
  `HEAD-at-end=960ecee87b7b72546361a71f92bdba2f47f404a8` with timestamps
  2026-12-12T01:42:42+02:00 to 01:42:44+02:00. PUSH86 audit+harness
  appeared on disk at 01:42–01:43 (see Excluded) but HEAD was unchanged
  at the end capture; no re-run after any later landing (one run each,
  no retry >1). No timeout (rc 124) and no env error in any run: zero
  ENV. All 12 listed harnesses PRESENT at pre-run check
  (`logs/phase-health20-prerun.log`): zero ABSENT-SKIP, no
  `scripts/test-safety1.py` substitute needed or run.

## GUIDE37 state at run time (race note)

- `GUIDE37-AUDIT.md` and `scripts/test-guide37.py` ABSENT at pre-run
  and at every one of the 12 runs (per-log `ls`/`stat` appends);
  `scripts/test-guide37.py` appeared on disk only after the runs
  (mtime 2026-12-12T01:42:59+02:00, `logs/phase-health20-excluded-end.log`)
  and `GUIDE37-AUDIT.md` was still ABSENT at the HEAD-end capture.
- Living-doc state during all runs (stable, per-log appends):
  `TEST-GUIDE.md` 40858 B mtime 01:42:14, `OUTCOME-AUDIT.md` 29495 B
  mtime 01:42:40, `BISECT-PROTOCOL.md` 37274 B mtime 01:42:17,
  `PHOTO-INTAKE.md` 3329 B mtime 01:38:51.
- Between pre-run and the first run, `OUTCOME-AUDIT.md` grew from
  28644 B (mtime 01:42:34, prerun log) to 29495 B (mtime 01:42:40):
  a GUIDE37 doc edit (R27 fd12 row at `OUTCOME-AUDIT.md:107`,
  `DECISION-ROWS: 26` → `DECISION-ROWS: 27` at line 42) landed
  seconds before the runs, and `OUTCOME-AUDIT.md` was edited again at
  01:42:46 (29547 B) after the runs. GUIDE37 was in flight throughout
  (audit never landed in this lane's window); guide36/release10 are
  under SHAFIX41 in flight per lane instruction. guide36's sole fail
  is this edit's token — classified TRANSIENT-RACE below. release10's
  fails are live `out/`/FD12BUILD pins, not GUIDE37 doc tokens (all
  its doc-token checks PASSed) — classified FAIL-STATE below.

## Results (12 table rows: 12 executed runs, no ABSENT-SKIP; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-guide22.py | 0 | (none) | logs/phase-health20-test-guide22.py.log |
| scripts/test-guide23.py | 0 | (none) | logs/phase-health20-test-guide23.py.log |
| scripts/test-guide36.py | 1 | `FAIL outcome-o1-decision26`; `RESULT passes=27 fails=1` | logs/phase-health20-test-guide36.py.log |
| scripts/test-release10.py | 1 | `FAIL  live L5 no fd12-named out file in boot12-fd12 img listdir (L5 token as found)`; `FAIL  live L5 FD12BUILD-AUDIT.md ABSENT snapshot-or-absent (pending)`; `RESULT FAIL: 2 checks failed` | logs/phase-health20-test-release10.py.log |
| scripts/test-fd12build.py | 0 | (none) | logs/phase-health20-test-fd12build.py.log |
| scripts/test-push85.py | 0 | (none) | logs/phase-health20-test-push85.py.log |
| scripts/test-hangsynth12.py | 0 | (none) | logs/phase-health20-test-hangsynth12.py.log |
| scripts/test-health19.py | 0 | (none) | logs/phase-health20-test-health19.py.log |
| scripts/test-guide35.py | 1 | `FAIL live-oc-r26-pending`; `FAIL live-bi-pending`; `FAIL live-tg-pending count=0`; `FAIL live-ph-pending`; `RESULT passes=32 fails=4` | logs/phase-health20-test-guide35.py.log |
| scripts/test-outcome4.py | 1 | `FAIL  audit: token 'oversize-flag pending-build \`out/Mu-a71-boot-r09rev.img\`' present`; `FAIL  audit: token 'R09FD3-AUDIT.md\` (sibling) \| PRESENT STOP NEGATIVE' present`; `FAIL  audit: token '87 desc' present`; `FAIL  audit: token 'V-R09only expect 87 desc, Heap 2/1' present`; `FAIL  audit: token 'DECISION-ROWS: 26' present`; `FAIL  audit: DECISION-ROWS 26 == R-row count`; `FAIL  audit: R26 line B1-split + sequence + pending-build oversize gate, no invented size`; `FAIL  audit: section-2 r09rev gate row pending-build, no invented size`; `FAIL  audit: no invented present/size claim for r09rev`; `RESULT FAIL: 9 checks failed` | logs/phase-health20-test-outcome4.py.log |
| scripts/test-photoform4.py | 1 | `FAIL  form: token 'pending-build' present`; `FAIL  form: token 'R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed' present`; `RESULT FAIL: 2 checks failed` | logs/phase-health20-test-photoform4.py.log |
| scripts/test-specx2.py | 1 | `FAIL r09rev pending-build line present in BISECT-PROTOCOL`; `FAIL r09rev pending-build line present in OUTCOME`; `FAIL r09rev pending-build line present in PHOTO-INTAKE`; `FAIL BISECT-PROTOCOL:25 r09rev line carries no 64hex sha`; `FAIL BISECT-PROTOCOL:25 r09rev line carries no >=6-digit size token`; `FAIL OUTCOME:34 r09rev line carries no >=6-digit size token`; `FAIL OUTCOME:58 r09rev line carries no 64hex sha`; `FAIL OUTCOME:58 r09rev line carries no >=6-digit size token`; `FAIL OUTCOME:106 r09rev line carries no >=6-digit size token`; `FAIL OUTCOME:141 r09rev line carries no 64hex sha`; `FAIL OUTCOME:141 r09rev line carries no >=6-digit size token`; `FAIL PHOTO-INTAKE:48 r09rev line carries no >=6-digit size token`; `FAIL TEST-GUIDE:644 r09rev line carries no 64hex sha`; `FAIL TEST-GUIDE:644 r09rev line carries no >=6-digit size token`; `FAIL OUTCOME:106 abbrev 10cd638f…99dd0d matches img on line`; `RESULT passes=200 fails=15` | logs/phase-health20-test-specx2.py.log |

Per-log overall lines: guide22 `RESULT passes=38 fails=0`; guide23
`RESULT passes=47 fails=0`; guide36 `RESULT passes=27 fails=1`;
release10 `RESULT FAIL: 2 checks failed`; fd12build `RESULT PASS`;
push85 `OVERALL PASS (0 fail)` (including `remote-eq-HEAD` PASS at
`960ecee87b7b72546361a71f92bdba2f47f404a8`); hangsynth12
`RESULT PASS`; health19 `PASS`; guide35 `RESULT passes=32 fails=4`;
outcome4 `RESULT FAIL: 9 checks failed`; photoform4
`RESULT FAIL: 2 checks failed`; specx2 `RESULT passes=200 fails=15`.
Each log ends with its `rc=` line, the HEAD SHA observed at
log-append time (`960ecee87b7b72546361a71f92bdba2f47f404a8` for all
12 runs), and the GUIDE37/listing-doc `ls`/`stat` appends.

FAIL classification:

- `scripts/test-guide36.py` — TRANSIENT-RACE (rc 1): sole fail
  `FAIL outcome-o1-decision26` (`RESULT passes=27 fails=1`). The
  harness (`scripts/test-guide36.py:40`) requires both
  `DECISION-ROWS stays 26` and `DECISION-ROWS: 26` in
  `OUTCOME-AUDIT.md`; the GUIDE37 edit at 01:42:40 added the R27
  fd12 row and bumped the token to `DECISION-ROWS: 27`
  (`OUTCOME-AUDIT.md:42`, R27 at `:107`) while `GUIDE37-AUDIT.md`/
  `scripts/test-guide37.py` were still absent and the harness was
  under SHAFIX41 in flight. Deterministic against the run-time doc
  state, but the doc state was a mid-flight GUIDE37 edit that
  supersedes the guide36 pin; no re-run after GUIDE37/SHAFIX41 land
  (one run each).
- `scripts/test-release10.py` — FAIL-STATE (rc 1, live-state pins):
  the two L5 fails above. Its own log's info line lists
  `Mu-a71-boot12-fd12.img` live in `out/` (`live out listdir
  r09/boot12/fd12: ['Mu-a71-boot-r09rev.img', 'Mu-a71-boot12.img',
  'Mu-a71-boot12-fd12.img']`), yet the L5 no-fd12-named check FAILs
  as found, and `FD12BUILD-AUDIT.md` is now PRESENT (mtime 01:42,
  fd12build PASS below) so the `ABSENT snapshot-or-absent (pending)`
  check FAILs. All doc-token checks PASSed; not a GUIDE37 doc-edit
  race, no timeout, no `remote==HEAD` failure. SHAFIX41 in flight
  noted; no re-run.
- `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-photoform4.py`, `scripts/test-specx2.py` —
  FAIL-STATE (rc 1, historical pending-token pins): the GUIDE36
  fold-in intentionally replaced the pre-fold-in pending-build state
  these harnesses assert (see GUIDE36 §3 re-run list); each fails
  deterministically on the present-state tokens quoted in the table.
  Confirmed against GUIDE36 §3 in the delta section below.

## Deliberately excluded (not run, state at pre-run / end capture)

- GUIDE37 — in flight: `GUIDE37-AUDIT.md` ABSENT at pre-run, at every
  run, and at the HEAD-end capture; `scripts/test-guide37.py` ABSENT
  at pre-run/every run, appeared after the runs (mtime 01:42:59).
  Excluded, not run, no result claimed. Its doc edit (R27 /
  `DECISION-ROWS: 27`) is the TRANSIENT-RACE above.
- SHAFIX41 — in flight: `SHAFIX41-AUDIT.md` and
  `scripts/test-shafix41.py` ABSENT at pre-run and at end capture.
  Excluded, not run.
- STATUS11 — `STATUS11-AUDIT.md` PRESENT (16380 B, mtime 01:42) and
  `scripts/test-status11.py` PRESENT (9268 B, mtime 01:42) at
  pre-run; in-flight per lane instruction, excluded, not run.
- HANGSYNTH13 — `scripts/test-hangsynth13.py` PRESENT (10956 B,
  mtime 01:42), `HANGSYNTH13-AUDIT.md` ABSENT at pre-run and end
  capture; in-flight, excluded, not run.
- RELEASE11 — `RELEASE11-AUDIT.md` PRESENT (19622 B, mtime 01:42)
  and `scripts/test-release11.py` PRESENT (13658 B, mtime 01:42) at
  pre-run; in-flight, excluded, not run.
- PUSH86 — `PUSH86-AUDIT.md` and `scripts/test-push86.py` ABSENT at
  pre-run; both appeared at 01:42–01:43 before the HEAD-end capture
  (`logs/phase-health20-excluded-end.log`), HEAD unchanged at
  `960ecee87b7b72546361a71f92bdba2f47f404a8`. Excluded, not run.
- HEALTH19-era — `scripts/test-health19.py` is in this lane's run
  list and was run above (PASS rc0); no other HEALTH19-era files run.
- `scripts/test-push57.py`, `scripts/test-push58.py` — PRESENT but
  obsolete (prior sweeps); not run in this lane, no result claimed.

## Summary counts

- PASS: 6
- FAIL-STATE: 5
- TRANSIENT-RACE: 1
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 executed runs (all 12 listed present at pre-run; zero
ABSENT-SKIP; no `scripts/test-safety1.py` substitute run). PASS 6 +
FAIL-STATE 5 + TRANSIENT-RACE 1 + ENV 0 + ABSENT 0 = 12.

FAIL harnesses (6): scripts/test-guide36.py, scripts/test-release10.py, scripts/test-guide35.py, scripts/test-outcome4.py, scripts/test-photoform4.py, scripts/test-specx2.py.

## Delta vs HEALTH19 (and GUIDE36 §3 pending-flip confirmation)

HEALTH19 was 8 PASS / 2 FAIL-STATE / 0 TRANSIENT / 0 ENV / 3 ABSENT
of 13 rows (10 executed incl. one `test-safety1.py` substitute PASS
for 3 ABSENT-SKIP slots; FAILs: `test-guide36.py`,
`test-release10.py`). HEALTH20 is 6 PASS / 5 FAIL-STATE /
1 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows (12 executed; FAILs:
the 6 above). Counts not directly comparable across sweeps because
name sets differ.

- `test-guide36.py` — overlap: FAIL-STATE rc1 in HEALTH19 (sole fail
  `audit-exists GUIDE36-AUDIT.md missing`, audit then absent) →
  TRANSIENT-RACE rc1 here (sole fail `outcome-o1-decision26`,
  `RESULT passes=27 fails=1`; GUIDE36 audit now present, GUIDE37
  R27/`DECISION-ROWS: 27` edit at 01:42:40 superseded the pin).
- `test-release10.py` — overlap: FAIL-STATE rc1 in both; HEALTH19
  1 fail (L5 no-fd12-named) → HEALTH20 2 fails (same L5 fail +
  FD12BUILD-AUDIT ABSENT-snapshot fail, FD12BUILD now present).
- `test-hangsynth12.py` — PASS rc0 in both HEALTH19 and HEALTH20 (hold).
- `test-fd12build.py` — ABSENT-SKIP in HEALTH19 (safety1 substitute
  PASS) → present PASS rc0 `RESULT PASS` here (first own execution).
- `test-push85.py` — excluded/absent in HEALTH19 (HEAD landing to
  `26d5306df357c7a059ed7aec70574463528b26c0` observed after its
  runs) → present PASS rc0 `OVERALL PASS (0 fail)` here, ancestor
  checks PASS at HEAD `960ecee87b7b72546361a71f92bdba2f47f404a8`.
- `test-health19.py` — new in this sweep: PASS rc0, validates
  HEALTH19-AUDIT.md.
- `test-guide22.py` / `test-guide23.py` — new in this sweep: PASS
  rc0 (`passes=38 fails=0` / `passes=47 fails=0`). Flip-back vs
  GUIDE36 §3 post-edit reruns (guide22 rc1 `passes=17 fails=9`,
  guide23 rc1 `passes=21 fails=14`): the SHAFIX41-updated harnesses
  now assert the present tokens and PASS on the GUIDE37-era docs.
- GUIDE36 §3 pending-flip list — all four expected FAIL-state
  historical harnesses CONFIRMED actual FAIL-STATE rc1 here:
  `test-guide35.py` rc1 `passes=32 fails=4` (exact GUIDE36 §3
  match: `live-oc-r26-pending`, `live-bi-pending`,
  `live-tg-pending count=0`, `live-ph-pending`);
  `test-outcome4.py` rc1 `RESULT FAIL: 9 checks failed` (GUIDE36 §3
  had 7 at its post-edit rerun; +2 now —
  `DECISION-ROWS: 26` token and R-row count vs the GUIDE37
  `DECISION-ROWS: 27` bump — same pending-token class);
  `test-photoform4.py` rc1 `RESULT FAIL: 2 checks failed` (exact
  §3 match); `test-specx2.py` rc1 `passes=200 fails=15` (exact §3
  match). None flipped back to PASS.

## Harness

- `scripts/test-health20.py` (stdlib): asserts the count tokens
  (`PASS: 6`, `FAIL-STATE: 5`, `TRANSIENT-RACE: 1`, `ENV: 0`,
  `ABSENT: 0`, `TOTAL: 12`), the HEAD SHA
  (`960ecee87b7b72546361a71f92bdba2f47f404a8` at start/every run/end),
  the `ABSENT-SKIP` token, the `FAIL harnesses (6): ...` line, every
  one of the 12 table harness names, and each FAIL harness name
  (test-guide36.py, test-release10.py, test-guide35.py,
  test-outcome4.py, test-photoform4.py, test-specx2.py). Optional
  path arg validates that file instead. → PASS rc0
  (logs/phase-health20-harness.log).
- Seed: copy of this audit in `tmp/phase-health20/` with count token
  flipped (`PASS: 6` → `PASS: 5`) → FAIL rc1
  (logs/phase-health20-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health20-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health20/` removed at lane end, verified absent
(`logs/phase-health20-cleanup.log`). Deliverables only:
`HEALTH20-AUDIT.md`, `scripts/test-health20.py`, `logs/phase-health20-*.log`.
