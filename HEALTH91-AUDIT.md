# HEALTH91-AUDIT — harness health snapshot #91 (health90, health89, push163, push164, outcomerc6 ABSENT-SKIP, devsess11, hangsynth63 ABSENT-SKIP, release63 FAIL, assets79 FAIL, tmpimage74, status72 ABSENT-SKIP, safety1, substitute stockready2; 9 of 12 listed present at turn, 3 ABSENT-SKIP + substitute stockready2 once; 10 executed runs)

Lane HEALTH91 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health91/`, removed at end). Evidence:
`logs/phase-health91-*.log`, never staged by this lane.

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
push163/push164 executed PASS remote-eq-HEAD (remote == HEAD ==
`36cbb9636f2256aaafe85f37249f2a323549e95e` at their turns), no lag line.
Classified TRANSIENT-RACE: 0.

NOTE mid-sweep landings this sweep: HEAD prerun/turns/end unchanged
`36cbb9636f2256aaafe85f37249f2a323549e95e` (36cbb963 PUSH164 landing,
sighted at HEALTH90 cleanup). `scripts/test-push164.py` PRESENT at prerun.
No landing between prerun and a turn; the 3 ABSENT slots stayed absent
at their turns and at end capture.

## HEAD (start/end)

- HEAD start: `36cbb9636f2256aaafe85f37249f2a323549e95e`
  (`logs/phase-health91-prerun.log`, HEAD-start
  `36cbb9636f2256aaafe85f37249f2a323549e95e`; brief expected HEAD
  36cbb963 sighted HEALTH90 cleanup, PUSH164 landing).
- HEAD end: `36cbb9636f2256aaafe85f37249f2a323549e95e`
  (`logs/phase-health91-end.log`; runner HEAD-at-turn captures
  `36cbb9636f2256aaafe85f37249f2a323549e95e` at every turn, unchanged
  to HEAD-end capture).
- ABSENT-SKIP: 3 at run turn — `scripts/test-outcomerc6.py`,
  `scripts/test-hangsynth63.py`, `scripts/test-status72.py` ABSENT at
  turn (not run); substitute `scripts/test-stockready2.py` PRESENT
  8236 B at prerun/turn/end, run once PASS rc0. Other 9 listed PRESENT
  at their turn. No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 3 ABSENT-SKIP + 1 substitute = 10 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health90.py | 0 | (none) | logs/phase-health91-test-health90.log |
| scripts/test-health89.py | 0 | (none) | logs/phase-health91-test-health89.log |
| scripts/test-push163.py | 0 | (none) | logs/phase-health91-test-push163.log |
| scripts/test-push164.py | 0 | (none) | logs/phase-health91-test-push164.log |
| scripts/test-outcomerc6.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-outcomerc6.py` absent at turn (not run) | logs/phase-health91-test-outcomerc6.log |
| scripts/test-devsess11.py | 0 | (none) | logs/phase-health91-test-devsess11.log |
| scripts/test-hangsynth63.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-hangsynth63.py` absent at turn (not run) | logs/phase-health91-test-hangsynth63.log |
| scripts/test-release63.py | 1 | FAIL  token 'cfdbd53255a7923924e467483b7e52ccb9d1950f' present; FAIL  token 'cfdbd53' present; FAIL  token '`STATUS71-AUDIT.md` sibling | ABSENT at snapshot' present | logs/phase-health91-test-release63.log |
| scripts/test-assets79.py | 1 | FAIL ASSETS77 start margin in audit :: missing '954900480'; FAIL ASSETS77 end margin in audit :: missing '956301312'; FAIL TMPIMAGE71 margin in audit :: missing '955322368'; FAIL TMPIMAGE69 margin in audit :: missing '962007040'; FAIL STATUS70 end token in audit :: missing '8396357632'; FAIL STATUS70 end margin in audit :: missing '954437632'; FAIL hours assets77 fd10 in audit :: missing '15.875'; FAIL hours assets77 drivers2 in audit :: missing '17.379'; FAIL hours assets77 pack10 in audit :: missing '15.879'; FAIL hours tmpimage72 fd10 in audit :: missing '15.867'; FAIL hours tmpimage72 drivers2 in audit :: missing '17.371'; FAIL hours tmpimage72 pack10 in audit :: missing '15.871' | logs/phase-health91-test-assets79.log |
| scripts/test-tmpimage74.py | 0 | (none) | logs/phase-health91-test-tmpimage74.log |
| scripts/test-status72.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status72.py` absent at turn (not run) | logs/phase-health91-test-status72.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health91-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health91-test-stockready2.log |

Per-log overall lines: health90 `PASS`;
health89 `PASS`;
push163 `PASS remote-eq-HEAD remote=36cbb9636f2256aaafe85f37249f2a323549e95e HEAD=36cbb9636f2256aaafe85f37249f2a323549e95e COMMIT=9c3d5ffa410b84f2a90885fe2502bff4c666758b` + `OVERALL PASS (0 fail)`;
push164 `PASS remote-eq-HEAD remote=36cbb9636f2256aaafe85f37249f2a323549e95e HEAD=36cbb9636f2256aaafe85f37249f2a323549e95e COMMIT=36cbb9636f2256aaafe85f37249f2a323549e95e` + `OVERALL PASS (0 fail)`;
devsess11 `RESULT PASS: 0 failure(s), 57 checks`;
release63 `RESULT FAIL: 3 checks failed`;
assets79 `RESULT FAIL 183/195`;
tmpimage74 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 2 — `scripts/test-release63.py` rc1 (3 token fails above),
  `scripts/test-assets79.py` rc1 (12 audit-token fails above); one run each.
- TRANSIENT-RACE: 0 — no occurrence; push163/push164 PASS remote-eq-HEAD
  above, per brief not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 3 — `scripts/test-outcomerc6.py`, `scripts/test-hangsynth63.py`,
  `scripts/test-status72.py` at turn (substitute stockready2 PASS, run once).
- `scripts/test-health90.py` — PASS rc0: script PRESENT 3708 B at prerun/turn/end; `HEALTH90-AUDIT.md` PRESENT 16045 B at prerun/end.
- `scripts/test-health89.py` — PASS rc0: script PRESENT 3381 B at prerun/turn/end; `HEALTH89-AUDIT.md` PRESENT 14809 B at prerun/end.
- `scripts/test-push163.py` — PASS rc0: script PRESENT 10294 B at prerun/turn/end; `PUSH163-AUDIT.md` PRESENT 4090 B at prerun/end.
- `scripts/test-push164.py` — PASS rc0: script PRESENT 10168 B at prerun/turn/end; `PUSH164-AUDIT.md` PRESENT 3784 B at prerun/end.
- `scripts/test-outcomerc6.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `OUTCOMERC6-AUDIT.md` PRESENT 6319 B at prerun/end.
- `scripts/test-devsess11.py` — PASS rc0: script PRESENT 4724 B at prerun/turn/end; `DEVSESS11-AUDIT.md` PRESENT 18475 B at prerun/end.
- `scripts/test-hangsynth63.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `HANGSYNTH63-AUDIT.md` ABSENT and `acpi/HANGSYNTH63-AUDIT.md` PRESENT 33983 B at prerun/end.
- `scripts/test-release63.py` — FAIL-STATE rc1: script PRESENT 16297 B at prerun/turn/end; `RELEASE63-AUDIT.md` PRESENT 29676 B at prerun/end.
- `scripts/test-assets79.py` — FAIL-STATE rc1: script PRESENT 13718 B at prerun/turn/end; `ASSETS79-AUDIT.md` PRESENT 19545 B at prerun/end.
- `scripts/test-tmpimage74.py` — PASS rc0: script PRESENT 4895 B at prerun/turn/end; `TMPIMAGE74-AUDIT.md` PRESENT 20409 B at prerun/end.
- `scripts/test-status72.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS72-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run or run as listed, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at prerun/end check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS72 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status72.py` ABSENT at prerun/turn/end (not run); `STATUS72-AUDIT.md` ABSENT at prerun/end.
- RELEASE63 — in flight per brief, listed here and executed FAIL-STATE:
  `scripts/test-release63.py` PRESENT 16297 B at prerun/turn/end; `RELEASE63-AUDIT.md` PRESENT 29676 B at prerun/end.
- HANGSYNTH63 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth63.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH63-AUDIT.md` ABSENT and `acpi/HANGSYNTH63-AUDIT.md` PRESENT 33983 B at prerun/end.
- ASSETS79 — in flight per brief, listed here and executed FAIL-STATE:
  `scripts/test-assets79.py` PRESENT 13718 B at prerun/turn/end; `ASSETS79-AUDIT.md` PRESENT 19545 B at prerun/end.
- TMPIMAGE74 — in flight per brief, listed here and executed PASS:
  `scripts/test-tmpimage74.py` PRESENT 4895 B at prerun/turn/end; `TMPIMAGE74-AUDIT.md` PRESENT 20409 B at prerun/end.
- OUTCOMERC6 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-outcomerc6.py` ABSENT at prerun/turn/end (not run); `OUTCOMERC6-AUDIT.md` PRESENT 6319 B at prerun/end.
- PUSH164 — in flight per brief, listed here and executed PASS:
  `scripts/test-push164.py` PRESENT 10168 B at prerun/turn/end; `PUSH164-AUDIT.md` PRESENT 3784 B at prerun/end.

In-flight set per brief: STATUS72/RELEASE63/HANGSYNTH63/ASSETS79/TMPIMAGE74/OUTCOMERC6/PUSH164 — state above each (HEAD 36cbb9636f2256aaafe85f37249f2a323549e95e per HEALTH90 cleanup / PUSH164 landing; HEAD 36cbb9636f2256aaafe85f37249f2a323549e95e prerun/turns/end).

## Summary counts

- PASS: 8
- FAIL-STATE: 2
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (9 present at turn + 3 ABSENT-SKIP:
`scripts/test-outcomerc6.py`, `scripts/test-hangsynth63.py`,
`scripts/test-status72.py`) + 1 substitute row
`scripts/test-stockready2.py` (run once for the absent slots);
10 executed runs with 2 FAIL among them.
PASS 8 + FAIL-STATE 2 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 13.

FAIL harnesses (2): scripts/test-release63.py, scripts/test-assets79.py

## Delta vs HEALTH90 (PASS11/ABSENT2-shafix58,status71)

HEALTH90 was PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13 at HEAD start
`9c3d5ffa410b84f2a90885fe2502bff4c666758b` → end
`9c3d5ffa410b84f2a90885fe2502bff4c666758b` (very-early HEAD cc38b5bb PUSH162 per ASSETS77 live, moved by prerun; 2 ABSENT-SKIP shafix58 + status71 at turn + substitute stockready2 PASS).
HEALTH91 is PASS: 8, FAIL-STATE: 2, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13, HEAD start
`36cbb9636f2256aaafe85f37249f2a323549e95e` → end
`36cbb9636f2256aaafe85f37249f2a323549e95e` (36cbb963 PUSH164 landing, sighted HEALTH90 cleanup; 3 ABSENT-SKIP outcomerc6 + hangsynth63 + status72 at turn + substitute stockready2 PASS; release63 FAIL rc1, assets79 FAIL rc1).
Delta = PASS -3, FAIL-STATE +2, TRANSIENT-RACE 0, ABSENT +1, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 10→9, listed PASS 10→7).
Counts differ from HEALTH90 by one more ABSENT slot, two more FAIL, three fewer PASS;
composition rotated (see below).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health89.py`,
`test-push163.py`, `test-tmpimage74.py` successor line (HEALTH90 `test-tmpimage73.py`);
substitute both sweeps: `test-stockready2.py`.
Newly listed PASS here: `test-health90.py` (own predecessor),
`test-push164.py`, `test-devsess11.py`, `test-safety1.py`.
Successor PASS→FAIL here: `test-release63.py` (HEALTH90 `test-release62.py` PASS),
`test-assets79.py` (HEALTH90 `test-assets78.py` PASS).
Newly listed ABSENT-SKIP here: `test-outcomerc6.py` (ABSENT at prerun/turn/end, not run),
`test-hangsynth63.py` (ABSENT at prerun/turn/end, not run),
`test-status72.py` (ABSENT at prerun/turn/end, not run; HEALTH90 `test-status71.py` ABSENT successor).
Not in this run list (in HEALTH90, no claim here): `test-health88.py`,
`test-push162.py`, `test-hangrc1.py`, `test-hangsynth60.py`,
`test-hangsynth62.py`, `test-release62.py`, `test-assets78.py`,
`test-tmpimage73.py`, `test-shafix58.py`, `test-status71.py`.

In-flight state changes since HEALTH90 brief captures: PUSH164 script+audit PRESENT, executed PASS remote-eq-HEAD at 36cbb963;
RELEASE63/ASSETS79 scripts+audit PRESENT, executed FAIL-STATE;
TMPIMAGE74 script+audit PRESENT, executed PASS;
OUTCOMERC6 script still ABSENT (audit PRESENT, not run);
HANGSYNTH63 script still ABSENT (acpi audit PRESENT, not run);
STATUS72 script+audit still ABSENT (not run);
HEAD `9c3d5ffa410b84f2a90885fe2502bff4c666758b` HEALTH90 start/end → `36cbb9636f2256aaafe85f37249f2a323549e95e` prerun/turns/end;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health91.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 2`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`36cbb9636f2256aaafe85f37249f2a323549e95e`,
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`,
  `cc38b5bb577b829aeac3ee33512d49beff0aa393`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (2): scripts/test-release63.py, scripts/test-assets79.py`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=36cbb9636f2256aaafe85f37249f2a323549e95e HEAD=36cbb9636f2256aaafe85f37249f2a323549e95e COMMIT=9c3d5ffa410b84f2a90885fe2502bff4c666758b`,
  `PASS remote-eq-HEAD remote=36cbb9636f2256aaafe85f37249f2a323549e95e HEAD=36cbb9636f2256aaafe85f37249f2a323549e95e COMMIT=36cbb9636f2256aaafe85f37249f2a323549e95e`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `RESULT FAIL: 3 checks failed`,
  `RESULT FAIL 183/195`,
  `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status72.py`,
  `STATUS72-AUDIT.md`, `scripts/test-release63.py`, `RELEASE63-AUDIT.md`,
  `scripts/test-hangsynth63.py`, `HANGSYNTH63-AUDIT.md`,
  `acpi/HANGSYNTH63-AUDIT.md`, `scripts/test-assets79.py`, `ASSETS79-AUDIT.md`,
  `scripts/test-tmpimage74.py`, `TMPIMAGE74-AUDIT.md`,
  `scripts/test-outcomerc6.py`, `OUTCOMERC6-AUDIT.md`,
  `scripts/test-push164.py`, `PUSH164-AUDIT.md`,
  `scripts/test-push163.py`, `PUSH163-AUDIT.md`,
  `scripts/test-devsess11.py`, `DEVSESS11-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health90.py`, `HEALTH90-AUDIT.md`,
  `scripts/test-health89.py`, `HEALTH89-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health91/` with count token
  flipped (`PASS: 8` → `PASS: 7`) must FAIL rc1
  (`logs/phase-health91-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health91-test-health91.log`).

## Cleanup

Scratch `tmp/phase-health91/` removed at lane end, verified absent
(`logs/phase-health91-cleanup.log`).
Deliverables only: `HEALTH91-AUDIT.md`, `scripts/test-health91.py`,
`logs/phase-health91-*.log`.
