# HEALTH36-AUDIT — harness health snapshot #36 (health35, health34, push100, guide40, guide39 FAIL-STATE, safety1 FAIL-STATE, webpit3, status22 FAIL-STATE, release19, hangsynth20 FAIL-STATE, assets12, tmpimage9; 12 of 12 listed present at run turns, 0 ABSENT-SKIP, no substitute run)

Lane HEALTH36 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health36/`, removed at end). Evidence:
`logs/phase-health36-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.

## HEAD (start/end, PUSH101 landing noted)

- HEAD start: `4957a0e296c01e4cf7a63f2428174331b262ce6c`
  (`logs/phase-health36-prerun.log`, 2026-12-12T02:09:13+02:00).
- HEAD end: `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`
  (`logs/phase-health36-excluded-end.log`, 2026-12-12T02:10:01+02:00).
  HEAD moved mid-sweep, between pre-run capture and the first executed
  run's end append; every executed run appends
  `HEAD-at-end=c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`.
  PUSH101 may land (noted per lane): `scripts/test-push101.py` ABSENT at
  pre-run, PRESENT at end (9394 B), `PUSH101-AUDIT.md` ABSENT at both;
  the observed HEAD landing is not evidenced here as PUSH101 beyond that
  timing/script presence, so no PUSH101 result claimed. `test-push100.py`
  PASS rc0 with `remote-eq-HEAD remote=c33cb634b9b46a817c299c46d4bbd1c5ae936d6d HEAD=c33cb634b9b46a817c299c46d4bbd1c5ae936d6d COMMIT=4957a0e296c01e4cf7a63f2428174331b262ce6c`
  (its COMMIT is the start HEAD above).
- ABSENT-SKIP: 0 — all 12 listed scripts PRESENT at pre-run, at run turn,
  and at end (`logs/phase-health36-prerun.log`,
  `logs/phase-health36-excluded-end.log`); no substitute
  `scripts/test-stockready.py` run needed or run.

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health35.py | 0 | (none) | logs/phase-health36-test-health35.py.log |
| scripts/test-health34.py | 0 | (none) | logs/phase-health36-test-health34.py.log |
| scripts/test-push100.py | 0 | (none) | logs/phase-health36-test-push100.py.log |
| scripts/test-guide40.py | 0 | (none) | logs/phase-health36-test-guide40.py.log |
| scripts/test-guide39.py | 1 | `FAIL guide: token present: 'FACTOR-CONFLICT'`; `FAIL guide: token present: '16384×512=8388608'`; `FAIL guide: token present: '512 B Samsung S-LK pit_format.h'`; `FAIL guide: token present: '4096 B DeviceType8 samloader-rs'`; `FAIL guide: token present: 'heimdall/samsung docs state no factor'`; `FAIL guide: token present: 'size-GO under BOTH factors'`; `FAIL guide: order anchor < web-pit < flash-stop (526<None<530)`; `RESULT FAIL: 7 failure(s), 16 checks` | logs/phase-health36-test-guide39.py.log |
| scripts/test-safety1.py | 1 | `FAIL census total 205 :: total=204`; `FAIL census per-file 87/17/84/7/10 :: per_file={'TEST-GUIDE.md': 86, 'PHONE-READY.md': 17, 'BISECT-PROTOCOL.md': 84, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}`; `FAIL SHAFIX46 census token 'Census total: 204 lines'`; `FAIL SHAFIX46 census token 'SAFE-CONSISTENT: 204'`; `FAIL SHAFIX46 census token '**NONE.** Coverage: all 204 censused lines'`; `FAIL SHAFIX46 census token 'TEST-GUIDE.md: 86 token lines'`; `FAIL expected verdict split 205/0/0 :: safe=204 amb=0`; `RESULT FAIL: 7 failure(s), 43 checks` | logs/phase-health36-test-safety1.py.log |
| scripts/test-webpit3.py | 0 | (none) | logs/phase-health36-test-webpit3.py.log |
| scripts/test-status22.py | 1 | `FAIL missing source token '16384×512=8388608' in TEST-GUIDE.md`; `FAIL missing source token 'size-GO under BOTH factors' in TEST-GUIDE.md`; `FAIL live TEST-GUIDE gate token missing: '16384×512=8388608'`; `FAIL live TEST-GUIDE gate token missing: 'size-GO under BOTH factors'`; `RESULT FAIL (4 fails)` | logs/phase-health36-test-status22.py.log |
| scripts/test-release19.py | 0 | (none) | logs/phase-health36-test-release19.py.log |
| scripts/test-hangsynth20.py | 1 | `FAIL  live: TEST-GUIDE.md:527 exact line`; `FAIL  live: TEST-GUIDE.md:528 exact line`; `FAIL  live: TEST-GUIDE.md:529 exact line`; `RESULT FAIL: 3 checks failed` | logs/phase-health36-test-hangsynth20.py.log |
| scripts/test-assets12.py | 0 | (none) | logs/phase-health36-test-assets12.py.log |
| scripts/test-tmpimage9.py | 0 | (none) | logs/phase-health36-test-tmpimage9.py.log |

Per-log overall lines: health35 `PASS`; health34 `PASS`; push100
`OVERALL PASS (0 fail)`; guide40 `RESULT PASS: 0 failure(s), 22 checks`;
webpit3 `RESULT PASS: 0 failure(s), 27 checks`; release19 `RESULT PASS`;
assets12 `RESULT PASS 74/74`; tmpimage9
`PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.

FAIL classification:

- `scripts/test-guide39.py` — FAIL-STATE (rc 1, 7 fails): stale
  both-factor tokens removed by the GUIDE40 fold at `TEST-GUIDE.md:527-530`.
  Post-GUIDE40 hypothesis CONFIRMED verbatim (GUIDE40 predicted exactly
  these 7 failures / 16 checks; not edited by GUIDE40, SHAFIX follow-up
  pending).
- `scripts/test-safety1.py` — FAIL-STATE (rc 1, 7 fails): stale census
  205 vs live 204, TEST-GUIDE 87 vs 86 token lines. Post-GUIDE40
  hypothesis CONFIRMED verbatim (GUIDE40 predicted total=204 vs 205,
  TEST-GUIDE.md 86 vs 87, 7 failures / 43 checks; SHAFIX47 in flight, see
  below — run-turn state stands, no rerun).
- `scripts/test-status22.py` — FAIL-STATE (rc 1, 4 fails): same GUIDE40
  fold root cause — `16384×512=8388608` and `size-GO under BOTH factors`
  tokens gone from `TEST-GUIDE.md`. Not pre-hypothesized in the lane
  prompt (only safety1/guide39 were), measured here; all other checks PASS.
- `scripts/test-hangsynth20.py` — FAIL-STATE (rc 1, 3 fails): same GUIDE40
  fold root cause — `TEST-GUIDE.md:527`/`528`/`529` exact lines changed
  (530 unchanged PASS); all audit-token checks PASS. Not
  pre-hypothesized in the lane prompt, measured here.
- All 4 FAIL-STATE share the GUIDE40 APPLICABLE-4096 fold of
  `TEST-GUIDE.md:527-530` as root cause; none is a HEAD-move race (fails
  are missing-token/exact-line/census asserts against the folded doc, not
  remote/HEAD equality). Zero TRANSIENT-RACE (push100 `remote-eq-HEAD`
  PASS rc0 at the moved HEAD), zero ENV (no rc 124/timeout), one run each,
  no rerun (no retry >1 cap respected).

## Deliberately excluded / in-flight (not run, state at pre-run / end capture)

- EXCLUDED obsolete (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  pre-run and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS23 — in flight (listed harness here is status22, run FAIL-STATE
  above): `scripts/test-status23.py` PRESENT at pre-run and end (11319 B);
  `STATUS23-AUDIT.md` PRESENT at both (28906 B). Not run.
- RELEASE20 — in flight (listed harness here is release19, run PASS):
  `scripts/test-release20.py` ABSENT at pre-run and end;
  `RELEASE20-AUDIT.md` ABSENT at both. Not run.
- HANGSYNTH21 — in flight (listed harness here is hangsynth20, run
  FAIL-STATE above): `scripts/test-hangsynth21.py` PRESENT at pre-run and
  end (14787 B; was 14388 B at the first pre-prerun check, edited
  in-flight before pre-run capture); `HANGSYNTH21-AUDIT.md` ABSENT at both;
  `acpi/HANGSYNTH21-AUDIT.md` PRESENT at both (29279 B). Not run.
- ASSETS13 — in flight (listed harness here is assets12, run PASS):
  `scripts/test-assets13.py` ABSENT at pre-run, PRESENT at end (9744 B);
  `ASSETS13-AUDIT.md` ABSENT at pre-run, PRESENT at end (10461 B, landed
  mid-sweep). Not run.
- PUSH101 — in flight (listed harness here is push100, run PASS above):
  `scripts/test-push101.py` ABSENT at pre-run, PRESENT at end (9394 B,
  landed mid-sweep); `PUSH101-AUDIT.md` ABSENT at both. Not run.
- SHAFIX47 — in flight (listed harnesses here are safety1/guide39, both
  run FAIL-STATE above, post-GUIDE40 edges expected):
  `scripts/test-shafix47.py` ABSENT at pre-run and end;
  `SHAFIX47-AUDIT.md` ABSENT at both. `scripts/test-safety1.py` PRESENT
  and run at its run-turn state (10359 B); between pre-run and end it was
  modified in-flight (git `M scripts/test-safety1.py` at end, mtime
  2026-12-12T02:10:01+02:00, size still 10359 B) — outcome of that edit
  not claimed here (one run each, no rerun).
  `scripts/test-guide39.py` PRESENT (4359 B), untouched in flight
  (mtime 2026-12-12T02:02:14+02:00, no git status entry at pre-run or
  end). GUIDE40 landed (`GUIDE40-AUDIT.md` PRESENT 3864 B at both,
  `scripts/test-guide40.py` run PASS above).
- PUSH100 — no longer in flight (listed + run PASS above):
  `scripts/test-push100.py` PRESENT at pre-run and end (8796 B);
  `PUSH100-AUDIT.md` PRESENT at both (5767 B) — was ABSENT-SKIP in
  HEALTH35.
- WEBPIT3 — no longer in flight (listed + run PASS above):
  `scripts/test-webpit3.py` PRESENT at both (4085 B);
  `WEBPIT3-AUDIT.md` PRESENT at both (12531 B) — was in-flight in
  HEALTH35.

## Summary counts

- PASS: 8
- FAIL-STATE: 4
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 executed runs (8 PASS + 4 FAIL-STATE), 0 ABSENT-SKIP, no
substitute run. PASS 8 + FAIL-STATE 4 + OBSOLETE-BY-DESIGN 0 +
TRANSIENT-RACE 0 + ENV 0 + ABSENT 0 = 12.

FAIL harnesses (4): scripts/test-guide39.py, scripts/test-safety1.py, scripts/test-status22.py, scripts/test-hangsynth20.py

## Delta vs HEALTH35 (PASS 10, TRANSIENT-RACE 1, ABSENT 2 at 4a55e37d→4957a0e2)

HEALTH35 was PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 1, ENV: 0, ABSENT: 2, TOTAL: 13 at
`4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9` → start
`4957a0e296c01e4cf7a63f2428174331b262ce6c` (mid-sweep landing);
safety1/guide39 PASS confirmed there.
HEALTH36 is PASS: 8, FAIL-STATE: 4, TRANSIENT-RACE: 0, ABSENT: 0,
TOTAL: 12, HEAD start `4957a0e296c01e4cf7a63f2428174331b262ce6c` → end
`c33cb634b9b46a817c299c46d4bbd1c5ae936d6d` (another mid-sweep landing).
Delta = PASS −2, FAIL-STATE +4, TRANSIENT-RACE −1, ABSENT −2, TOTAL −1.

push99 TRANSIENT-RACE explained (HEALTH35, not re-run here): sole fail
`remote-eq-HEAD remote=4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9 HEAD=4957a0e296c01e4cf7a63f2428174331b262ce6c COMMIT=4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`
— remote still at the HEALTH35 start HEAD while HEAD had landed
`4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9` → `4957a0e296c01e4cf7a63f2428174331b262ce6c`
mid-sweep; remote-only lag, not FAIL-STATE. Its successor here,
`test-push100.py` (ABSENT-SKIP in HEALTH35), PASS rc0 with
`remote-eq-HEAD` remote=HEAD=`c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`.

safety1/guide39 FAIL-state post-GUIDE40 expected hypothesis vs actual:
hypothesis (GUIDE40-AUDIT, pre-HEALTH36) — guide39 rc1 7 failures / 16
checks on stale both-factor tokens; safety1 rc1 total=204 vs 205,
TEST-GUIDE.md 86 vs 87, 7 failures / 43 checks — ACTUAL CONFIRMED
verbatim in both logs here (see Results). Both were PASS rc0 in
HEALTH35 (pre-GUIDE40-fold); the flips are the expected GUIDE40 edges,
pending SHAFIX47, not new regressions beyond the fold.

Overlaps PASS→PASS rc0 (both sweeps): `test-health34.py` only (plus
substitute stockready in HEALTH35, not needed/run here).
Overlap changed PASS→FAIL-STATE rc1: `test-safety1.py`, `test-guide39.py`
(both post-GUIDE40, confirmed above). Not in this run list (in HEALTH35,
no claim here): `test-health33.py`, `test-push99.py`, `test-status21.py`,
`test-release18.py`, `test-assets11.py`, `test-webpit2.py`,
`test-hangsynth19.py`, `test-shafix46.py` (ABSENT-SKIP there; substitute
`test-stockready.py` PASS there, not run here — 0 absent).

Newly listed here (in-flight/absent in HEALTH35): `test-health35.py`
PASS (validates HEALTH35 counts at
`4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9` →
`4957a0e296c01e4cf7a63f2428174331b262ce6c`); `test-push100.py` PASS
(was ABSENT-SKIP); `test-guide40.py` PASS; `test-webpit3.py` PASS (was
in-flight); `test-status22.py` FAIL-STATE (was in-flight, same GUIDE40
fold); `test-release19.py` PASS (was in-flight); `test-hangsynth20.py`
FAIL-STATE (was in-flight, same GUIDE40 fold); `test-assets12.py` PASS
(was in-flight); `test-tmpimage9.py` PASS.

In-flight state changes since HEALTH35 captures: STATUS23/RELEASE20/
HANGSYNTH21/ASSETS13/PUSH101/SHAFIX47 now the in-flight set (above);
WEBPIT3/PUSH100 landed as listed+run here; ASSETS13 script+audit and
PUSH101 script landed mid-sweep (pre-run ABSENT → end PRESENT);
safety1 touched in-flight by SHAFIX47 lane between pre-run and end
(guide39 untouched); excluded obsolete set unchanged, not run.

## Harness

- `scripts/test-health36.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 4`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHAs
  (`4957a0e296c01e4cf7a63f2428174331b262ce6c`,
  `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (4): scripts/test-guide39.py, scripts/test-safety1.py, scripts/test-status22.py, scripts/test-hangsynth20.py`,
  `post-GUIDE40`, `remote-eq-HEAD`, `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`,
  every table harness name incl. `scripts/test-stockready.py`, each
  excluded name, and each in-flight name (`scripts/test-status23.py`,
  `STATUS23-AUDIT.md`, `scripts/test-release20.py`, `RELEASE20-AUDIT.md`,
  `scripts/test-hangsynth21.py`, `HANGSYNTH21-AUDIT.md`,
  `acpi/HANGSYNTH21-AUDIT.md`, `scripts/test-assets13.py`,
  `ASSETS13-AUDIT.md`, `scripts/test-push101.py`, `PUSH101-AUDIT.md`,
  `scripts/test-shafix47.py`, `SHAFIX47-AUDIT.md`, `PUSH100-AUDIT.md`,
  `scripts/test-webpit3.py`, `WEBPIT3-AUDIT.md`, `GUIDE40-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health36/` with count token
  flipped (`PASS: 8` → `PASS: 7`) must FAIL rc1.
- Post-cleanup rerun expected PASS rc0.

## Cleanup

Scratch `tmp/phase-health36/` removed at lane end, verified absent.
Deliverables only: `HEALTH36-AUDIT.md`, `scripts/test-health36.py`,
`logs/phase-health36-*.log`.
