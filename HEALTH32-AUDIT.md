# HEALTH32-AUDIT — harness health snapshot #32 (health31, health30, push97, guide39, webpit2, status20, release17, hangsynth18, tmpimage8, assets11, safety1, diskgrowth1; 12 of 12 listed present at run turns, 0 ABSENT-SKIP)

Lane HEALTH32 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each, no
retry of any executed harness; scratch only `tmp/phase-health32/`, removed
at end). Evidence: `logs/phase-health32-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. They are excluded/not run
here (see Excluded) and contribute 0 to the executed counts below.

## HEAD (start/end, landing noted)

- HEAD start: `6c2731a4b0c413f01c3b792b55fae87614217a1f`
  (`logs/phase-health32-head-start.log`, 2026-12-12T02:03:49+02:00;
  same SHA at pre-run, `logs/phase-health32-prerun.log`).
- HEAD end: `6c2731a4b0c413f01c3b792b55fae87614217a1f` at excluded/end
  capture (`logs/phase-health32-excluded-end.log`,
  2026-12-12T02:04:11+02:00); final HEAD-end capture after cleanup:
  `6c2731a4b0c413f01c3b792b55fae87614217a1f`
  (`logs/phase-health32-head-end.log`; same SHA in
  `logs/phase-health32-cleanup.log`).
- HEAD stable start→runs→excluded-end→final: every executed run
  (12 listed present = 12 runs) appends
  `HEAD-at-end=6c2731a4b0c413f01c3b792b55fae87614217a1f`.
  PUSH98 may land after this snapshot per lane prompt — noted; no move
  observed in any capture here (`scripts/test-push98.py` PRESENT at
  pre-run and end captures, see In-flight). No harness failed on
  `remote==HEAD` (push97 PASSed its internal `remote-eq-HEAD` at
  `remote=6c2731a4b0c413f01c3b792b55fae87614217a1f
  HEAD=6c2731a4b0c413f01c3b792b55fae87614217a1f
  COMMIT=166e9b1681b4465e3e829619feb18c0c58c8a820`), so
  TRANSIENT-RACE: 0. No timeout (rc 124) and no env error in any run:
  zero ENV. NOTE safety1 under SHAFIX46 in flight — run may race;
  record actual: actual is PASS rc0 below, no race failure, size
  unchanged (see In-flight SHAFIX46).
- ABSENT-SKIP: 0. No listed harness absent at pre-run, at its run turn,
  or at end capture (`logs/phase-health32-prerun.log`,
  `logs/phase-health32-excluded-end.log`); therefore no substitute run
  was needed (`scripts/test-stockready.py` PRESENT 4102 B but not run
  here / not run as substitute).

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health31.py | 0 | (none) | logs/phase-health32-test-health31.py.log |
| scripts/test-health30.py | 0 | (none) | logs/phase-health32-test-health30.py.log |
| scripts/test-push97.py | 0 | (none) | logs/phase-health32-test-push97.py.log |
| scripts/test-guide39.py | 0 | (none) | logs/phase-health32-test-guide39.py.log |
| scripts/test-webpit2.py | 0 | (none) | logs/phase-health32-test-webpit2.py.log |
| scripts/test-status20.py | 0 | (none) | logs/phase-health32-test-status20.py.log |
| scripts/test-release17.py | 0 | (none) | logs/phase-health32-test-release17.py.log |
| scripts/test-hangsynth18.py | 0 | (none) | logs/phase-health32-test-hangsynth18.py.log |
| scripts/test-tmpimage8.py | 0 | (none) | logs/phase-health32-test-tmpimage8.py.log |
| scripts/test-assets11.py | 0 | (none) | logs/phase-health32-test-assets11.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health32-test-safety1.py.log |
| scripts/test-diskgrowth1.py | 0 | (none) | logs/phase-health32-test-diskgrowth1.py.log |

Per-log overall lines: health31 `PASS`; health30 `PASS`; push97
`OVERALL PASS (0 fail)` (including `remote-eq-HEAD` PASS at
`remote=6c2731a4b0c413f01c3b792b55fae87614217a1f`,
HEAD `6c2731a4b0c413f01c3b792b55fae87614217a1f`,
COMMIT `166e9b1681b4465e3e829619feb18c0c58c8a820`); guide39
`RESULT PASS: 0 failure(s), 16 checks`; webpit2
`RESULT PASS: 0 failure(s), 25 checks`; status20 `RESULT PASS`;
release17 `RESULT PASS`; hangsynth18 `RESULT PASS`;
tmpimage8 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0`;
assets11 `RESULT PASS 64/64`; safety1
`RESULT PASS: 0 failure(s), 43 checks`; diskgrowth1 `RESULT PASS 41/41`.
Each executed log ends with its `rc=` line and the HEAD SHA observed at
log-append time (`6c2731a4b0c413f01c3b792b55fae87614217a1f` for all 12
executed runs).

FAIL classification: none. Zero FAIL-STATE this sweep (no rc 1, no
`FAIL ` assert line in any executed log; only `FAIL` grep hits, if any,
are token-echo lines in the executed harnesses themselves).

## Deliberately excluded / in-flight (not run, state at pre-run / end capture)

- EXCLUDED obsolete (TRIAGE2, EXPECTED rc1 by design — classify
  OBSOLETE-BY-DESIGN, not FAIL-STATE-regression):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  pre-run and end capture (5225 B, 3673 B, 10706 B, 4930 B
  respectively); not run in this lane, no result claimed, counted
  OBSOLETE-BY-DESIGN: 0 in the executed table (excluded rows are not
  executed rows).
- STATUS21 — in flight (not in run list; listed harness here is
  status20, run PASS): `scripts/test-status21.py` PRESENT at pre-run
  (12136 B) and end capture (12391 B, size changed during sweep —
  in-flight editing observed); `STATUS21-AUDIT.md` PRESENT at both
  captures (29191 B at pre-run, 29184 B at end). Not run.
- RELEASE18 — in flight (not in run list; listed harness here is
  release17, run PASS): `scripts/test-release18.py` ABSENT at pre-run
  and end captures; `RELEASE18-AUDIT.md` ABSENT at both captures.
  Not run.
- HANGSYNTH19 — in flight (not in run list; listed harness here is
  hangsynth18, run PASS): `scripts/test-hangsynth19.py` PRESENT at
  pre-run and end captures (19870 B); `HANGSYNTH19-AUDIT.md` ABSENT at
  both captures; `acpi/HANGSYNTH19-AUDIT.md` PRESENT at both captures
  (42870 B). Not run.
- WEBPIT3 — in flight (not in run list; listed harness here is
  webpit2, run PASS): `scripts/test-webpit3.py` ABSENT at pre-run and
  end captures; `WEBPIT3-AUDIT.md` ABSENT at both captures. Not run.
- GUIDE39-landed — landed and run here (in run list, PASS above, not
  excluded): `scripts/test-guide39.py` PRESENT at pre-run and end
  captures (4359 B); `GUIDE39-AUDIT.md` PRESENT at both captures
  (3703 B).
- SHAFIX46 — in flight (safety1 under SHAFIX46; listed harness here
  is safety1, run PASS rc0 — actual recorded, race did not
  materialise): `SHAFIX46-AUDIT.md` PRESENT at pre-run and end
  captures (4584 B); `scripts/test-shafix46.py` ABSENT at both
  captures; `scripts/test-safety1.py` PRESENT at both captures
  (10359 B, unchanged). Not separately run beyond safety1 above.
- PUSH98 — in flight (not in run list; listed harness here is push97,
  run PASS): `scripts/test-push98.py` PRESENT at pre-run and end
  captures (9105 B); `PUSH98-AUDIT.md` PRESENT at both captures
  (5938 B). PUSH98 may land after this snapshot (noted per lane
  prompt); HEAD unchanged in all captures here. Not run, no result
  claimed.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 executed runs (12 listed present; no substitute needed).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 0 = 12.

FAIL harnesses (0): (none)

## Delta vs HEALTH31 (clean 12/12 at c674b55f→166e9b16)

HEALTH31 was 12 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows (12 executed; HEAD start
`c674b55fb20da3011b0b362d5526584d2ff22cdb`, excluded-end same
`c674b55fb20da3011b0b362d5526584d2ff22cdb`, final head-end/cleanup
`166e9b1681b4465e3e829619feb18c0c58c8a820` — the clean 12/12 baseline
at c674b55f→166e9b16).
HEALTH32 is 12 PASS / 0 FAIL-STATE / 0 OBSOLETE-BY-DESIGN /
0 TRANSIENT-RACE / 0 ENV / 0 ABSENT of 12 rows (12 executed; HEAD start
`6c2731a4b0c413f01c3b792b55fae87614217a1f`, excluded-end same
`6c2731a4b0c413f01c3b792b55fae87614217a1f`, final head-end/cleanup
same `6c2731a4b0c413f01c3b792b55fae87614217a1f`; HEAD unchanged through
all captures here — PUSH98 may land after snapshot, noted above).
PASS count holds at 12; ABSENT holds at 0; counts not directly
comparable across sweeps because name sets differ; overlaps:

- Holds PASS→PASS rc0: `test-health30.py` (`PASS`),
  `test-hangsynth18.py` (`RESULT PASS`),
  `test-safety1.py` (`RESULT PASS: 0 failure(s), 43 checks`),
  `test-diskgrowth1.py` (`RESULT PASS 41/41`).
- In-flight-in-HEALTH31 → PASS here (landed before this sweep):
  `test-push97.py` PASS rc0 (`OVERALL PASS (0 fail)`, `remote-eq-HEAD`
  at `6c2731a4b0c413f01c3b792b55fae87614217a1f`,
  COMMIT `166e9b1681b4465e3e829619feb18c0c58c8a820`; ABSENT at
  HEALTH31 pre-run, PRESENT at HEALTH31 final capture, not run there);
  `test-status20.py` PASS rc0 (`RESULT PASS`; ABSENT at HEALTH31
  pre-run, PRESENT at HEALTH31 end, not run there);
  `test-release17.py` PASS rc0 (`RESULT PASS`; ABSENT at HEALTH31
  pre-run/end, not run there);
  `test-webpit2.py` PASS rc0 (`RESULT PASS: 0 failure(s), 25 checks`;
  ABSENT at HEALTH31 pre-run/end, not run there);
  `test-tmpimage8.py` PASS rc0 (`PASS PHASE_DIRS_EXCL_OWN 28 ...
  STALE_CANDIDATE_COUNT 0`; ABSENT at HEALTH31 pre-run, PRESENT at
  HEALTH31 end, not run there).
- New in this sweep: `test-health31.py` PASS rc0 (`PASS`, validates
  HEALTH31-AUDIT.md 12 PASS / 0 FAIL-STATE / 0 ABSENT at
  `c674b55fb20da3011b0b362d5526584d2ff22cdb` →
  `166e9b1681b4465e3e829619feb18c0c58c8a820`); `test-guide39.py`
  PASS rc0 (`RESULT PASS: 0 failure(s), 16 checks`; GUIDE39-landed,
  not in HEALTH31 run list); `test-assets11.py` PASS rc0
  (`RESULT PASS 64/64`; supersedes assets10 in HEALTH31 at 58/58,
  not in HEALTH31 run list).
- No ABSENT-SKIP here (held at 0 from HEALTH31). Substitute
  `scripts/test-stockready.py` PRESENT; not needed/run here.
- `test-guide35.py`/`test-outcome4.py`/`test-specx2.py`/`test-guide33.py`
  — OBSOLETE-BY-DESIGN per TRIAGE2, excluded here as in HEALTH31: no
  executed result this sweep, so no flip-back/regression claim.
- Not in this run list (in HEALTH31, no claim here): `test-health29.py`,
  `test-push96.py`, `test-status19.py`, `test-release16.py`,
  `test-webpit1.py`, `test-tmpreclaim1.py`, `test-tmpimage7.py`,
  `test-assets10.py`.

## Harness

- `scripts/test-health32.py` (stdlib): asserts the count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), the HEAD SHA
  (`6c2731a4b0c413f01c3b792b55fae87614217a1f` at start, at every run, at
  excluded-end capture, and at final head-end/cleanup capture),
  the `ABSENT-SKIP` and `OBSOLETE-BY-DESIGN` tokens, the
  `FAIL harnesses (0): (none)` line, every one of the 12 table harness
  names, `scripts/test-stockready.py` (present, not run as substitute),
  each obsolete-set name (test-guide35.py, test-outcome4.py,
  test-specx2.py, test-guide33.py), and each in-flight harness/name
  (scripts/test-status21.py, scripts/test-release18.py,
  scripts/test-hangsynth19.py, scripts/test-webpit3.py,
  scripts/test-guide39.py, scripts/test-shafix46.py,
  scripts/test-push98.py, SHAFIX46-AUDIT.md). Optional path
  arg validates that file instead. → PASS rc0
  (logs/phase-health32-harness.log).
- Seed: copy of this audit in `tmp/phase-health32/` with count token
  flipped (`PASS: 12` → `PASS: 11`) → FAIL rc1
  (logs/phase-health32-seed.log).
- Post-cleanup rerun: PASS rc0
  (logs/phase-health32-harness-postcleanup.log).

## Cleanup

Scratch `tmp/phase-health32/` removed at lane end, verified absent
(`logs/phase-health32-cleanup.log`). Deliverables only:
`HEALTH32-AUDIT.md`, `scripts/test-health32.py`,
`logs/phase-health32-*.log`.
