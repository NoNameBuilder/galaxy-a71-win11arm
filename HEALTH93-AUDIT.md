# HEALTH93-AUDIT — harness health snapshot #93 (health92, health91, push167, push168, hangrc2, shafix61 ABSENT-SKIP, hangsynth64 PASS, hangsynth66, release66, assets82, tmpimage78, status75 ABSENT-SKIP, substitute stockready2; 10 of 12 listed present at turn, 2 ABSENT-SKIP + substitute stockready2 once; 11 executed runs)

Lane HEALTH93 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health93/`, removed at end). Evidence:
`logs/phase-health93-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. The brief
never-run/create instruction for that file was obeyed (short name only here).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push167 executed PASS remote-eq-HEAD (remote == HEAD ==
`be06d14c86055b5476bb9d2747a003d036633f9b` at its turn, COMMIT=833de04f),
push168 executed PASS remote-eq-HEAD (remote == HEAD ==
`be06d14c86055b5476bb9d2747a003d036633f9b` at its turn, COMMIT=be06d14c),
no lag line. Classified TRANSIENT-RACE: 0.

NOTE HEALTH92 hangsynth64 FAIL was harness-tail race (SHAFIX61 rc0) per
brief. Observed this sweep: `scripts/test-hangsynth64.py` PASS rc0
(`RESULT PASS`), `scripts/test-shafix61.py` ABSENT-SKIP at turn (not run
here, `SHAFIX61-AUDIT.md` PRESENT), so no shafix61 execution this sweep;
the HEALTH92 FAIL-STATE classification above is the brief's
harness-tail-race note, not re-executed here.

NOTE mid-sweep landings this sweep: HEAD first capture
`833de04f4028ba68b1c5e0a9177dd7489f63cb5b` (833de04f PUSH167 per brief /
PUSH167 completion) at start/prerun, moved to
`be06d14c86055b5476bb9d2747a003d036633f9b` by first turn; turns/end
HEAD-at-turn capture `be06d14c86055b5476bb9d2747a003d036633f9b` unchanged
thereafter. `scripts/test-push168.py`, `scripts/test-hangrc2.py`,
`scripts/test-release66.py`, `scripts/test-assets82.py` were absent at
first listing/prerun, PRESENT at their turns (run at turn). Their audits
were absent at prerun except `ASSETS82-AUDIT.md` PRESENT, PRESENT at end.
`scripts/test-hangsynth66.py` size 16199 B at prerun/turn, 17131 B at end
capture (in-flight edit after turn; turn log size governs rc).
`scripts/test-release66.py` size 16441 B at turn, 16602 B at end capture
(in-flight edit after turn; turn log size governs rc). The 2 ABSENT slots
stayed absent at their turns and at end capture.

## HEAD (start/end)

- HEAD start: `833de04f4028ba68b1c5e0a9177dd7489f63cb5b`
  (first external capture `logs/phase-health93-prerun.log` HEAD-start
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b`; brief expected HEAD
  833de04f PUSH167 per PUSH167 completion).
- HEAD prerun: `833de04f4028ba68b1c5e0a9177dd7489f63cb5b`
  (`logs/phase-health93-prerun.log` HEAD-prerun
  `833de04f4028ba68b1c5e0a9177dd7489f63cb5b`).
- HEAD turns/end: `be06d14c86055b5476bb9d2747a003d036633f9b`
  (runner HEAD-at-turn captures
  `be06d14c86055b5476bb9d2747a003d036633f9b` at every turn;
  `logs/phase-health93-end.log` HEAD-end
  `be06d14c86055b5476bb9d2747a003d036633f9b`).
- ABSENT-SKIP: 2 at run turn — `scripts/test-shafix61.py`,
  `scripts/test-status75.py` ABSENT at turn (not run); substitute
  `scripts/test-stockready2.py` PRESENT 8236 B at prerun/turn/end, run
  once PASS rc0. Other 10 listed PRESENT at their turn. No retry (each
  harness run once).

## Results (13 table rows: 12 listed incl. 2 ABSENT-SKIP + 1 substitute = 11 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health92.py | 0 | (none) | logs/phase-health93-test-health92.log |
| scripts/test-health91.py | 0 | (none) | logs/phase-health93-test-health91.log |
| scripts/test-push167.py | 0 | (none) | logs/phase-health93-test-push167.log |
| scripts/test-push168.py | 0 | (none) | logs/phase-health93-test-push168.log |
| scripts/test-hangrc2.py | 0 | (none) | logs/phase-health93-test-hangrc2.log |
| scripts/test-shafix61.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix61.py` absent at turn (not run) | logs/phase-health93-test-shafix61.log |
| scripts/test-hangsynth64.py | 0 | (none) | logs/phase-health93-test-hangsynth64.log |
| scripts/test-hangsynth66.py | 0 | (none) | logs/phase-health93-test-hangsynth66.log |
| scripts/test-release66.py | 0 | (none) | logs/phase-health93-test-release66.log |
| scripts/test-assets82.py | 0 | (none) | logs/phase-health93-test-assets82.log |
| scripts/test-tmpimage78.py | 0 | (none) | logs/phase-health93-test-tmpimage78.log |
| scripts/test-status75.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status75.py` absent at turn (not run) | logs/phase-health93-test-status75.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health93-test-stockready2.log |

Per-log overall lines: health92 `PASS`;
health91 `PASS`;
push167 `PASS remote-eq-HEAD remote=be06d14c86055b5476bb9d2747a003d036633f9b HEAD=be06d14c86055b5476bb9d2747a003d036633f9b COMMIT=833de04f4028ba68b1c5e0a9177dd7489f63cb5b` + `OVERALL PASS (0 fail)`;
push168 `PASS remote-eq-HEAD remote=be06d14c86055b5476bb9d2747a003d036633f9b HEAD=be06d14c86055b5476bb9d2747a003d036633f9b COMMIT=be06d14c86055b5476bb9d2747a003d036633f9b` + `OVERALL PASS (0 fail)`;
hangrc2 `RESULT PASS`;
hangsynth64 `RESULT PASS`;
hangsynth66 `RESULT PASS`;
release66 `RESULT PASS`;
assets82 `RESULT PASS 138/138`;
tmpimage78 `PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 0 — none; one run each, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push167/push168 PASS remote-eq-HEAD
  above, per brief not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 2 — `scripts/test-shafix61.py`, `scripts/test-status75.py` at
  turn (substitute stockready2 PASS, run once).
- `scripts/test-health92.py` — PASS rc0: script PRESENT 2959 B at prerun/turn/end; `HEALTH92-AUDIT.md` PRESENT 16901 B at prerun/end.
- `scripts/test-health91.py` — PASS rc0: script PRESENT 4012 B at prerun/turn/end; `HEALTH91-AUDIT.md` PRESENT 16255 B at prerun/end.
- `scripts/test-push167.py` — PASS rc0: script PRESENT 9853 B at prerun/turn/end; `PUSH167-AUDIT.md` PRESENT 3877 B at prerun/end.
- `scripts/test-push168.py` — PASS rc0: script ABSENT at prerun, PRESENT 10083 B at turn/end; `PUSH168-AUDIT.md` ABSENT at prerun, PRESENT 3938 B at end.
- `scripts/test-hangrc2.py` — PASS rc0: script ABSENT at prerun, PRESENT 3268 B at turn/end; `HANGRC2-AUDIT.md` ABSENT at prerun, PRESENT 3722 B at end.
- `scripts/test-shafix61.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `SHAFIX61-AUDIT.md` PRESENT 6563 B at prerun/end.
- `scripts/test-hangsynth64.py` — PASS rc0: script PRESENT 15827 B at prerun/turn/end; `HANGSYNTH64-AUDIT.md` ABSENT and `acpi/HANGSYNTH64-AUDIT.md` PRESENT 40369 B at prerun/end.
- `scripts/test-hangsynth66.py` — PASS rc0: script PRESENT 16199 B at prerun/turn, 17131 B at end; `HANGSYNTH66-AUDIT.md` ABSENT and `acpi/HANGSYNTH66-AUDIT.md` PRESENT 39701 B at prerun, 43317 B at end.
- `scripts/test-release66.py` — PASS rc0: script ABSENT at prerun, PRESENT 16441 B at turn, 16602 B at end; `RELEASE66-AUDIT.md` ABSENT at prerun, PRESENT 30223 B at end.
- `scripts/test-assets82.py` — PASS rc0: script ABSENT at prerun, PRESENT 10637 B at turn/end; `ASSETS82-AUDIT.md` PRESENT 16996 B at prerun/end.
- `scripts/test-tmpimage78.py` — PASS rc0: script PRESENT 4346 B at prerun/turn/end; `TMPIMAGE78-AUDIT.md` PRESENT 17961 B at prerun/end.
- `scripts/test-status75.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS75-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run or run as listed, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS75 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status75.py` ABSENT at prerun/turn/end (not run); `STATUS75-AUDIT.md` ABSENT at prerun/end.
- RELEASE66 — in flight per brief, listed here and executed PASS:
  `scripts/test-release66.py` ABSENT at prerun, PRESENT 16441 B at turn, 16602 B at end; `RELEASE66-AUDIT.md` ABSENT at prerun, PRESENT 30223 B at end.
- HANGSYNTH66 — in flight per brief, listed here and executed PASS:
  `scripts/test-hangsynth66.py` PRESENT 16199 B at prerun/turn, 17131 B at end; `HANGSYNTH66-AUDIT.md` ABSENT and `acpi/HANGSYNTH66-AUDIT.md` PRESENT 39701 B at prerun, 43317 B at end.
- ASSETS82 — in flight per brief, listed here and executed PASS:
  `scripts/test-assets82.py` ABSENT at prerun, PRESENT 10637 B at turn/end; `ASSETS82-AUDIT.md` PRESENT 16996 B at prerun/end.
- TMPIMAGE78 — in flight per brief, listed here and executed PASS:
  `scripts/test-tmpimage78.py` PRESENT 4346 B at prerun/turn/end; `TMPIMAGE78-AUDIT.md` PRESENT 17961 B at prerun/end.
- STOCKSESS11 — in flight per brief, not in run list, not run here:
  `scripts/test-stocksess11.py` PRESENT 8989 B at end capture; `STOCKSESS11-AUDIT.md` PRESENT 11201 B at prerun/end.
- HANGRC2 — in flight per brief, listed here and executed PASS:
  `scripts/test-hangrc2.py` ABSENT at prerun, PRESENT 3268 B at turn/end; `HANGRC2-AUDIT.md` ABSENT at prerun, PRESENT 3722 B at end.
- PUSH168 — in flight per brief, listed here and executed PASS:
  `scripts/test-push168.py` ABSENT at prerun, PRESENT 10083 B at turn/end; `PUSH168-AUDIT.md` ABSENT at prerun, PRESENT 3938 B at end.

In-flight set per brief: STATUS75/RELEASE66/HANGSYNTH66/ASSETS82/TMPIMAGE78/STOCKSESS11/HANGRC2/PUSH168 — state above each (HEAD 833de04f PUSH167 per PUSH167 completion at brief/start/prerun; HEAD `be06d14c86055b5476bb9d2747a003d036633f9b` turns/end).

## Summary counts

- PASS: 11
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 12 listed (10 present at turn + 2 ABSENT-SKIP:
`scripts/test-shafix61.py`, `scripts/test-status75.py`) + 1 substitute row
`scripts/test-stockready2.py` (run once for the absent slots);
11 executed runs with 0 FAIL among them.
PASS 11 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH92 (PASS5/FAIL1-hangsynth64-race/ABSENT7)

HEALTH92 was PASS: 5, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 7, TOTAL: 13 at HEAD start
`091054c9523f6d7ae5a0162f50cc8c838f351d98` → end
`e2f0f378e48cb02227fdeff5a667e41b9a825358` (091054c9 PUSH165 per brief at first capture, moved by prerun; 7 ABSENT-SKIP push166 + phoneready11 + shafix59 + shafix60 + release64 + tmpimage76 + status73 at turn + substitute stockready2 PASS; hangsynth64 FAIL rc1 harness-tail race per brief note above, SHAFIX61 rc0 per brief).
HEALTH93 is PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13, HEAD start
`833de04f4028ba68b1c5e0a9177dd7489f63cb5b` → turns/end
`be06d14c86055b5476bb9d2747a003d036633f9b` (833de04f PUSH167 per brief at start/prerun, moved by first turn; 2 ABSENT-SKIP shafix61 + status75 at turn + substitute stockready2 PASS; hangsynth64 PASS rc0).
Delta = PASS +6, FAIL-STATE -1, TRANSIENT-RACE 0, ABSENT -5, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 5→10, listed PASS 4→10).
Counts differ from HEALTH92 by five fewer ABSENT slots, one fewer FAIL, six more PASS;
composition rotated (see below).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health91.py`;
PASS→PASS substitute both sweeps: `test-stockready2.py`.
FAIL→PASS here: `test-hangsynth64.py` (HEALTH92 FAIL-STATE harness-tail race).
Newly listed PASS here: `test-health92.py` (own predecessor),
`test-push167.py`, `test-push168.py`, `test-hangrc2.py`,
`test-hangsynth66.py`, `test-release66.py`,
`test-assets82.py` (HEALTH92 `test-assets80.py` PASS successor),
`test-tmpimage78.py` (HEALTH92 `test-tmpimage76.py` ABSENT-SKIP successor).
Newly listed ABSENT-SKIP here: `test-shafix61.py` (ABSENT at prerun/turn/end, not run; audit PRESENT),
`test-status75.py` (ABSENT at prerun/turn/end, not run; HEALTH92 `test-status73.py` ABSENT successor).
Not in this run list (in HEALTH92, no claim here): `test-health90.py`,
`test-push165.py`, `test-push166.py`, `test-phoneready11.py`,
`test-shafix59.py`, `test-shafix60.py`, `test-release64.py`,
`test-assets80.py`, `test-tmpimage76.py`, `test-status73.py`.

In-flight state changes since HEALTH92 brief captures: PUSH167 script+audit PRESENT, executed PASS remote-eq-HEAD at be06d14c (COMMIT 833de04f);
PUSH168 script ABSENT at prerun then PRESENT at turn, audit PRESENT at end, executed PASS remote-eq-HEAD;
HANGRC2 script ABSENT at prerun then PRESENT at turn, audit PRESENT at end, executed PASS;
RELEASE66 script ABSENT at prerun then PRESENT at turn (size moving after turn), audit PRESENT at end, executed PASS;
ASSETS82 script ABSENT at prerun then PRESENT at turn, audit PRESENT throughout, executed PASS;
TMPIMAGE78 script+audit PRESENT throughout, executed PASS;
HANGSYNTH66 script PRESENT (size moving after turn), acpi audit PRESENT (size moving), executed PASS;
STOCKSESS11 script+audit PRESENT at end capture (audit PRESENT throughout, not run here);
STATUS75 script+audit still ABSENT (not run);
SHAFIX61 script still ABSENT at turn (audit PRESENT, not run);
HEAD `e2f0f378e48cb02227fdeff5a667e41b9a825358` HEALTH92 turns/end → `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` HEALTH93 start/prerun → `be06d14c86055b5476bb9d2747a003d036633f9b` HEALTH93 turns/end;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health93.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`833de04f4028ba68b1c5e0a9177dd7489f63cb5b`,
  `be06d14c86055b5476bb9d2747a003d036633f9b`,
  `e2f0f378e48cb02227fdeff5a667e41b9a825358`,
  `091054c9523f6d7ae5a0162f50cc8c838f351d98`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=be06d14c86055b5476bb9d2747a003d036633f9b HEAD=be06d14c86055b5476bb9d2747a003d036633f9b COMMIT=833de04f4028ba68b1c5e0a9177dd7489f63cb5b`,
  `PASS remote-eq-HEAD remote=be06d14c86055b5476bb9d2747a003d036633f9b HEAD=be06d14c86055b5476bb9d2747a003d036633f9b COMMIT=be06d14c86055b5476bb9d2747a003d036633f9b`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS 138/138`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status75.py`,
  `STATUS75-AUDIT.md`, `scripts/test-release66.py`, `RELEASE66-AUDIT.md`,
  `scripts/test-hangsynth66.py`, `HANGSYNTH66-AUDIT.md`,
  `acpi/HANGSYNTH66-AUDIT.md`, `scripts/test-assets82.py`, `ASSETS82-AUDIT.md`,
  `scripts/test-tmpimage78.py`, `TMPIMAGE78-AUDIT.md`,
  `scripts/test-stocksess11.py`, `STOCKSESS11-AUDIT.md`,
  `scripts/test-hangrc2.py`, `HANGRC2-AUDIT.md`,
  `scripts/test-push168.py`, `PUSH168-AUDIT.md`,
  `scripts/test-push167.py`, `PUSH167-AUDIT.md`,
  `scripts/test-shafix61.py`, `SHAFIX61-AUDIT.md`,
  `scripts/test-hangsynth64.py`, `HANGSYNTH64-AUDIT.md`,
  `acpi/HANGSYNTH64-AUDIT.md`,
  `scripts/test-health92.py`, `HEALTH92-AUDIT.md`,
  `scripts/test-health91.py`, `HEALTH91-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health93/` with count token
  flipped (`PASS: 11` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health93-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health93-test-health93.log`).

## Cleanup

Scratch `tmp/phase-health93/` removed at lane end, verified absent
(`logs/phase-health93-cleanup.log`).
Deliverables only: `HEALTH93-AUDIT.md`, `scripts/test-health93.py`,
`logs/phase-health93-*.log`.
