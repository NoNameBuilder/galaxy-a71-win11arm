# HEALTH10-AUDIT — harness health snapshot #10 (safety1, stockready, guide32, runbook5, guide31, feeddecide, hangsynth8, release4, health8, health9, assets4, diskguard)

Lane HEALTH10 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each;
scratch only `tmp/phase-health10/`, removed at end). Evidence:
`logs/phase-health10-*.log`, never staged by this lane.

## HEAD (start/end, landing noted)

- HEAD start: `60420237502ef9c4d2612994a6a9f87a0f6368fd`
  (`logs/phase-health10-head-start.log`, 2026-12-12T01:24:49+02:00)
- HEAD end: `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec`
  (`logs/phase-health10-head-end.log`)
- Landing-vs-runs: PUSH75B may land mid-lane (noted); it did land
  mid-lane, after the 12 runs. All 12 runs are pre-landing: start,
  every per-harness trailing log SHA, and the runs-end HEAD are
  `60420237502ef9c4d2612994a6a9f87a0f6368fd` (subject `work:
  feeddecide, hangsynth8, release4, safety1/stockready fixes, health8,
  p...`; runs 01:24:49–01:24:51+02:00). The landing that followed was
  PUSH75B (`d5e45c14620f6ece996fe91a160fe3c172698473`, committerdate
  2026-12-12T01:25:15+02:00, parent `6042023...`, subject `work:
  phone-ready G lines, feedrestore5 schema2 attempt, status3,
  health9, push75b record`), first observed at this lane's harness
  stage; a further landing followed during audit writing (HEAD end
  `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec`, committerdate
  2026-12-12T01:26:44+02:00, parent `d5e45c1...`, subject `work:
  push72/73 snapshot-scope harness fixes, release5 chain states,
  assets5 disk snapshot, push76 record`), also after all 12 runs.
  No harness was rerun after either landing (one run each, no
  retry >1): zero TRANSIENT, zero reruns. No timeout (rc 124) and no
  env error in any run: zero ENV. None of the 12 listed harnesses is
  a push harness, and no harness failed on `remote==HEAD`. Note the
  harnesses read the live working tree: the PHONE-READY G lines
  committed by the PUSH75B landing were already live during the runs
  (test-guide32.py PASS asserts them), which is the safety1 drift
  below.

## Results (12 runs, one each; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-safety1.py | 1 | `FAIL census total 195 :: total=198`; `FAIL census per-file 81/14/83/7/10 :: per_file={'TEST-GUIDE.md': 81, 'PHONE-READY.md': 17, 'BISECT-PROTOCOL.md': 83, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}`; `FAIL SHAFIX32 census token 'Census total: 198 lines'`; `FAIL SHAFIX32 census token 'SAFE-CONSISTENT: 198'`; `FAIL SHAFIX32 census token '**NONE.** Coverage: all 198 censused lines'`; `FAIL SHAFIX32 census token 'PHONE-READY.md: 17 token lines'`; `FAIL expected verdict split 195/0/0 :: safe=198 amb=0`; `RESULT FAIL: 7 failure(s), 43 checks` | logs/phase-health10-test-safety1.py.log |
| scripts/test-stockready.py | 0 | (none) | logs/phase-health10-test-stockready.py.log |
| scripts/test-guide32.py | 0 | (none) | logs/phase-health10-test-guide32.py.log |
| scripts/test-runbook5.py | 0 | (none) | logs/phase-health10-test-runbook5.py.log |
| scripts/test-guide31.py | 0 | (none) | logs/phase-health10-test-guide31.py.log |
| scripts/test-feeddecide.py | 0 | (none) | logs/phase-health10-test-feeddecide.py.log |
| scripts/test-hangsynth8.py | 0 | (none) | logs/phase-health10-test-hangsynth8.py.log |
| scripts/test-release4.py | 0 | (none) | logs/phase-health10-test-release4.py.log |
| scripts/test-health8.py | 0 | (none) | logs/phase-health10-test-health8.py.log |
| scripts/test-health9.py | 0 | (none) | logs/phase-health10-test-health9.py.log |
| scripts/test-assets4.py | 0 | (none) | logs/phase-health10-test-assets4.py.log |
| scripts/test-diskguard.py | 0 | (none) | logs/phase-health10-test-diskguard.py.log |

Per-log overall lines: safety1 `RESULT FAIL: 7 failure(s), 43 checks`;
stockready `PASS` (`lines <= 42 (42)`); guide32 `RESULT passes=19
fails=0`; runbook5 `RESULT passes=11 fails=0`; guide31 `RESULT
passes=5 fails=0`; feeddecide `PASS 89034cbb+8f10084c/OPTION
A/OPTION B/census/config-from ok`; hangsynth8 `RESULT PASS`; release4
`RESULT PASS`; health8 `PASS`; health9 `PASS`; assets4 `RESULT PASS
45/45`; diskguard `RESULT PASS 52/52`. Each log ends with its `rc=`
line and the HEAD SHA observed at log-append time.

FAIL classification:

- `scripts/test-safety1.py` — FAIL-STATE (rc 1, deterministic stale
  census tokens, post-SHAFIX32 drift): sole drift is PHONE-READY.md
  token lines 14 → 17 live, driving total 195 → 198, SAFE-CONSISTENT
  195 → 198, and verdict split 195/0/0 → safe=198 amb=0. The +3 are
  the PHONE-READY G lines (print-pit/BOOT-size/no-reboot lines
  carrying `heimdall`/`flash` tokens; live during the runs per
  test-guide32.py PASS, committed minutes later in the PUSH75B
  landing `d5e45c1...`). All other per-file counts PASS (TEST-GUIDE
  81, BISECT 83, STOCK 7, PHOTO 10), and
  prohibition/`--BOOT`-only/`.lz4`/±3-gate (ungated=[]) checks PASS.
  Not transient, not env.

## Deliberately excluded (not run)

- `scripts/test-push72.py`, `scripts/test-push73.py` — SHAFIX33 in
  flight; not run in this lane, no result claimed.
- PUSH75B-era push harnesses (`scripts/test-push74.py`,
  `scripts/test-push75b.py`) — in flight; not run in this lane, no
  result claimed.
- `scripts/test-guide26.py`, `scripts/test-guide27.py`,
  `scripts/test-guide28.py`, `scripts/test-guide29.py`,
  `scripts/test-guide30.py` — guide26-30, HEALTH8 PASS set; not run
  in this lane, no result claimed.
- `scripts/test-feedrestore5.py`, `scripts/test-feedrestore6.py`,
  `scripts/test-genfw2.py`, `scripts/test-status3.py`,
  `scripts/test-hangsynth9.py` — in flight; not run in this lane, no
  result claimed.

## Summary counts

- PASS: 11
- FAIL-STATE: 1
- TRANSIENT: 0
- ENV: 0
- TOTAL: 12

FAIL harnesses (1): scripts/test-safety1.py.

## Delta vs HEALTH7 / HEALTH9

HEALTH7 was 10 PASS / 2 FAIL-STATE of 12 (FAILs: `test-safety1.py`
stale census tokens, `test-tmpimage.py` stale live-state total -1).
HEALTH9 was 10 PASS / 2 FAIL-STATE / 1 ABSENT of 13 rows (FAILs:
`test-push72.py`, `test-push73.py` stale tree pins). HEALTH10 is
11 PASS / 1 FAIL-STATE of 12.

HEALTH7 run list: test-feedweb4.py, test-tmprm1.py, test-flashdry.py,
test-safety1.py, test-status1.py, test-release2.py, test-feedtoml.py,
test-feedtoml2.py, test-feedweb3.py, test-pitparse5.py,
test-diskguard.py, test-tmpimage.py.

HEALTH9 run list (listed): test-feedrestore4.py, test-feedhash.py,
test-tmprm1.py, test-shafix31.py (ABSENT-SKIP), test-health6.py,
test-health7.py, test-push72.py, test-push73.py, test-guide28.py,
test-runbook5.py, test-pitparse4.py, test-pitparse5.py; executed
substitute: test-triage1.py.

HEALTH10 run list: test-safety1.py, test-stockready.py,
test-guide32.py, test-runbook5.py, test-guide31.py,
test-feeddecide.py, test-hangsynth8.py, test-release4.py,
test-health8.py, test-health9.py, test-assets4.py,
test-diskguard.py.

Hypothesis vs actual (SHAFIX30+32 fixes, both excluded/not-run in
HEALTH9 while SHAFIX32 was in flight):

- `test-safety1.py` — hypothesis: FAIL in HEALTH7 (rc1, 6 fails,
  stale 184/176/8 census) → SHAFIX30 (census 190, split 188/2/0) +
  SHAFIX32 (census 195, split 195/0/0) fixed → expect PASS in
  HEALTH10. Actual: FAIL-STATE rc1, 7 fails / 43 checks — hypothesis
  rejected in the live state: PHONE-READY.md drifted +3 token lines
  (14 → 17) after the SHAFIX32 snapshot (the G lines above, landed
  in PUSH75B `d5e45c1...` after the runs; already live at run time),
  so total/safe moved 195 → 198. Status vs HEALTH7 is still FAIL,
  but the failing tokens are entirely the new post-SHAFIX32 census,
  not the HEALTH7 ones.
- `test-stockready.py` — hypothesis: SHAFIX32 fixed the sole repro
  fail (`lines > 40` at 42 lines, cap 40 → 42) → expect PASS in
  HEALTH10 (not run in HEALTH7 or HEALTH9). Actual: PASS rc0,
  `lines <= 42 (42)` — hypothesis confirmed.

Overlapping vs HEALTH7 (identical names): 2 — `test-safety1.py`
(FAIL rc1 → FAIL rc1, different census tokens as above) and
`test-diskguard.py` (PASS rc0 → PASS rc0, `RESULT PASS 52/52` both
sweeps, no delta).

Overlapping vs HEALTH9 (identical executed names): 1 —
`test-runbook5.py` (PASS rc0 → PASS rc0, `RESULT passes=11 fails=0`
both sweeps, no delta).

All other HEALTH10 names are new vs the HEALTH7/HEALTH9
identical-name executed sets (guide32/guide31/feeddecide/hangsynth8/
release4/assets4 were HEALTH9-excluded in-flight, now PASS;
health8/health9 harnesses validate their audits PASS here;
stockready first HEALTH-sweep observation since its SHAFIX32 fix,
PASS). Overall counts are not directly comparable across sweeps
because the name sets differ: HEALTH7 10 PASS / 2 FAIL-STATE,
HEALTH9 10 PASS / 2 FAIL-STATE / 1 ABSENT (of 13 rows), HEALTH10
11 PASS / 1 FAIL-STATE.

## Harness

- `scripts/test-health10.py` (stdlib): asserts the count tokens
  (`PASS: 11`, `FAIL-STATE: 1`, `TRANSIENT: 0`, `ENV: 0`,
  `TOTAL: 12`), the HEAD SHAs (`60420237502ef9c4d2612994a6a9f87a0f6368fd`,
  `d5e45c14620f6ece996fe91a160fe3c172698473`,
  `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec`),
  every one of the 12 table harness names, and the FAIL harness name
  (test-safety1.py). Optional path arg validates that file instead.
  → PASS rc0 (logs/phase-health10-harness.log).
- Seed: copy of this audit in `tmp/phase-health10/` with count token
  flipped → FAIL rc1 (logs/phase-health10-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health10-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health10/` removed at lane end, verified absent
(`logs/phase-health10-cleanup.log`). Deliverables only:
`HEALTH10-AUDIT.md`, `scripts/test-health10.py`, `logs/phase-health10-*.log`.
