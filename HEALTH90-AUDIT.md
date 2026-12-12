# HEALTH90-AUDIT — harness health snapshot #90 (health89, health88, push162, push163, hangrc1, shafix58 ABSENT-SKIP, hangsynth60 PASS, hangsynth62, release62, assets78, tmpimage73, status71 ABSENT-SKIP, substitute stockready2; 10 of 12 listed present at turn, 2 ABSENT-SKIP + substitute stockready2 once; 11 executed runs)

Lane HEALTH90 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health90/`, removed at end). Evidence:
`logs/phase-health90-*.log`, never staged by this lane.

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
push162/push163 executed PASS remote-eq-HEAD (remote == HEAD ==
`9c3d5ffa410b84f2a90885fe2502bff4c666758b` at their turns), no lag line.
HEALTH89 note carried: hangsynth60 FAIL there was audit-tail race
(SHAFIX58/HANGRC1 rc0 there); expected PASS here, recorded actual PASS rc0.
Classified TRANSIENT-RACE: 0.

NOTE mid-sweep landings this sweep: HEAD very-early check
`cc38b5bb577b829aeac3ee33512d49beff0aa393` (cc38b5bb PUSH162, per
ASSETS77 live / brief), by prerun HEAD
`9c3d5ffa410b84f2a90885fe2502bff4c666758b`, unchanged prerun/turns/end.
`scripts/test-push163.py` and `scripts/test-tmpimage73.py` ABSENT at
very-early check, PRESENT at prerun (landed between early check and
prerun) and run at their turns PASS. No landing between prerun and a turn.

## HEAD (start/end)

- HEAD start: `9c3d5ffa410b84f2a90885fe2502bff4c666758b`
  (`logs/phase-health90-prerun.log`, HEAD-start
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`; brief expected HEAD
  cc38b5bb PUSH162 per ASSETS77 live, matched at very-early check
  `cc38b5bb577b829aeac3ee33512d49beff0aa393` before prerun).
- HEAD end: `9c3d5ffa410b84f2a90885fe2502bff4c666758b`
  (`logs/phase-health90-end.log`; runner HEAD-at-turn captures
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b` at every turn, unchanged
  to HEAD-end capture; cleanup capture later `36cbb9636f2256aaafe85f37249f2a323549e95e`
  (`logs/phase-health90-cleanup.log`, HEAD moved after runner end, before cleanup).
- ABSENT-SKIP: 2 at run turn — `scripts/test-shafix58.py`,
  `scripts/test-status71.py` ABSENT at turn (not run);
  substitute `scripts/test-stockready2.py` PRESENT 8236 B at
  prerun/turn/end, run once PASS rc0. Other 10 listed PRESENT at their
  turn. No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 2 ABSENT-SKIP + 1 substitute = 11 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health89.py | 0 | (none) | logs/phase-health90-test-health89.log |
| scripts/test-health88.py | 0 | (none) | logs/phase-health90-test-health88.log |
| scripts/test-push162.py | 0 | (none) | logs/phase-health90-test-push162.log |
| scripts/test-push163.py | 0 | (none) | logs/phase-health90-test-push163.log |
| scripts/test-hangrc1.py | 0 | (none) | logs/phase-health90-test-hangrc1.log |
| scripts/test-shafix58.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix58.py` absent at turn (not run) | logs/phase-health90-test-shafix58.log |
| scripts/test-hangsynth60.py | 0 | (none) | logs/phase-health90-test-hangsynth60.log |
| scripts/test-hangsynth62.py | 0 | (none) | logs/phase-health90-test-hangsynth62.log |
| scripts/test-release62.py | 0 | (none) | logs/phase-health90-test-release62.log |
| scripts/test-assets78.py | 0 | (none) | logs/phase-health90-test-assets78.log |
| scripts/test-tmpimage73.py | 0 | (none) | logs/phase-health90-test-tmpimage73.log |
| scripts/test-status71.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status71.py` absent at turn (not run) | logs/phase-health90-test-status71.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health90-test-stockready2.log |

Per-log overall lines: health89 `PASS`;
health88 `PASS`;
push162 `PASS remote-eq-HEAD remote=9c3d5ffa410b84f2a90885fe2502bff4c666758b HEAD=9c3d5ffa410b84f2a90885fe2502bff4c666758b COMMIT=cc38b5bb577b829aeac3ee33512d49beff0aa393` + `OVERALL PASS (0 fail)`;
push163 `PASS remote-eq-HEAD remote=9c3d5ffa410b84f2a90885fe2502bff4c666758b HEAD=9c3d5ffa410b84f2a90885fe2502bff4c666758b COMMIT=9c3d5ffa410b84f2a90885fe2502bff4c666758b` + `OVERALL PASS (0 fail)`;
hangrc1 `RESULT PASS`;
hangsynth60 `RESULT PASS`;
hangsynth62 `RESULT PASS`;
release62 `RESULT PASS`;
assets78 `RESULT PASS 170/170`;
tmpimage73 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 0 — no executed harness rc1; hangsynth60 PASS rc0 here (HEALTH89 FAIL was audit-tail race, per brief note).
- TRANSIENT-RACE: 0 — no occurrence; push162/push163 PASS remote-eq-HEAD above, per brief not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 2 — `scripts/test-shafix58.py`, `scripts/test-status71.py` at turn
  (substitute stockready2 PASS, run once).
- `scripts/test-health89.py` — PASS rc0: script PRESENT 3381 B at prerun/turn/end; `HEALTH89-AUDIT.md` PRESENT 14809 B at prerun/end.
- `scripts/test-health88.py` — PASS rc0: script PRESENT 3462 B at prerun/turn/end; `HEALTH88-AUDIT.md` PRESENT 14975 B at prerun/end.
- `scripts/test-push162.py` — PASS rc0: script PRESENT 10260 B at prerun/turn/end; `PUSH162-AUDIT.md` PRESENT 4101 B at prerun/end.
- `scripts/test-push163.py` — PASS rc0: script PRESENT 10294 B at prerun/turn/end (ABSENT at very-early check, landed before prerun); `PUSH163-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-hangrc1.py` — PASS rc0: script PRESENT 2772 B at prerun/turn/end; `HANGRC1-AUDIT.md` PRESENT 2687 B at prerun/end.
- `scripts/test-shafix58.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `SHAFIX58-AUDIT.md` PRESENT 6148 B at prerun/end.
- `scripts/test-hangsynth60.py` — PASS rc0: script PRESENT 14981 B at prerun/turn/end; `HANGSYNTH60-AUDIT.md` ABSENT and `acpi/HANGSYNTH60-AUDIT.md` PRESENT 34573 B at prerun/end.
- `scripts/test-hangsynth62.py` — PASS rc0: script PRESENT 15341 B at prerun/turn/end; `HANGSYNTH62-AUDIT.md` ABSENT and `acpi/HANGSYNTH62-AUDIT.md` PRESENT 35405 B at prerun/end.
- `scripts/test-release62.py` — PASS rc0: script PRESENT 16077 B at prerun/turn/end; `RELEASE62-AUDIT.md` PRESENT 29037 B at prerun/end.
- `scripts/test-assets78.py` — PASS rc0: script PRESENT 12506 B at prerun/turn/end; `ASSETS78-AUDIT.md` PRESENT 19099 B at prerun/end; `ASSETS77-AUDIT.md` PRESENT 19913 B at prerun/end (brief HEAD cc38b5bb PUSH162 per ASSETS77 live).
- `scripts/test-tmpimage73.py` — PASS rc0: script PRESENT 4798 B at prerun/turn/end (ABSENT at very-early check, landed before prerun); `TMPIMAGE73-AUDIT.md` PRESENT 19211 B at prerun/end.
- `scripts/test-status71.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS71-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.
- `scripts/test-pitgate9.py` — not run here (in-flight, not in run list): script PRESENT 7636 B at prerun/end; `PITGATE9-AUDIT.md` PRESENT 8325 B at prerun/end.

## Deliberately excluded / in-flight (not run or run as listed, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at prerun/end check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS71 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status71.py` ABSENT at prerun/turn/end (not run); `STATUS71-AUDIT.md` ABSENT at prerun/end.
- RELEASE62 — in flight per brief, listed here and executed PASS:
  `scripts/test-release62.py` PRESENT 16077 B at prerun/turn/end; `RELEASE62-AUDIT.md` PRESENT 29037 B at prerun/end.
- HANGSYNTH62 — in flight per brief, listed here and executed PASS:
  `scripts/test-hangsynth62.py` PRESENT 15341 B at prerun/turn/end; `HANGSYNTH62-AUDIT.md` ABSENT and `acpi/HANGSYNTH62-AUDIT.md` PRESENT 35405 B at prerun/end.
- ASSETS78 — in flight per brief, listed here and executed PASS:
  `scripts/test-assets78.py` PRESENT 12506 B at prerun/turn/end; `ASSETS78-AUDIT.md` PRESENT 19099 B at prerun/end.
- TMPIMAGE73 — in flight per brief, listed here and executed PASS:
  `scripts/test-tmpimage73.py` PRESENT 4798 B at prerun/turn/end; `TMPIMAGE73-AUDIT.md` PRESENT 19211 B at prerun/end.
- PITGATE9 — in flight per brief, not in run list, not run here:
  `scripts/test-pitgate9.py` PRESENT 7636 B at prerun/end; `PITGATE9-AUDIT.md` PRESENT 8325 B at prerun/end.
- PUSH163 — in flight per brief, listed here and executed PASS:
  `scripts/test-push163.py` PRESENT 10294 B at prerun/turn/end; `PUSH163-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS71/RELEASE62/HANGSYNTH62/ASSETS78/TMPIMAGE73/PITGATE9/PUSH163 — state above each (HEAD cc38b5bb PUSH162 per ASSETS77 live at very-early check; HEAD 9c3d5ffa410b84f2a90885fe2502bff4c666758b prerun/turns/end).

## Summary counts

- PASS: 11
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 12 listed (10 present at turn + 2 ABSENT-SKIP:
`scripts/test-shafix58.py`, `scripts/test-status71.py`) + 1 substitute row
`scripts/test-stockready2.py` (run once for the absent slots);
11 executed runs with 0 FAIL among them.
PASS 11 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH89 (PASS8/FAILSTATE1-hangsynth60-race/ABSENT4-push161,push162,assets76,status69)

HEALTH89 was PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13 at HEAD start
`d8f87e528cec20dd158bd5cbac672e2c0bd57567` → end
`d8f87e528cec20dd158bd5cbac672e2c0bd57567` (very-early HEAD cfdbd532 PUSH160; 4 ABSENT-SKIP push161 + push162 + assets76 + status69 at turn + substitute stockready2 PASS; hangsynth60 landed mid-sweep FAIL rc1).
HEALTH90 is PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13, HEAD start
`9c3d5ffa410b84f2a90885fe2502bff4c666758b` → end
`9c3d5ffa410b84f2a90885fe2502bff4c666758b` (very-early HEAD cc38b5bb PUSH162 per ASSETS77 live, moved by prerun; 2 ABSENT-SKIP shafix58 + status71 at turn + substitute stockready2 PASS; hangsynth60 PASS rc0, HEALTH89 FAIL audit-tail race resolved).
Delta = PASS +3, FAIL-STATE -1, TRANSIENT-RACE 0, ABSENT -2, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 8→10, listed PASS 7→10).
Counts differ from HEALTH89 by two fewer ABSENT slots, one fewer FAIL, three more PASS;
composition rotated (see below).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health88.py`,
`test-release62.py` successor line (HEALTH89 `test-release60.py`), `test-tmpimage73.py` successor line (HEALTH89 `test-tmpimage70.py`);
substitute both sweeps: `test-stockready2.py`.
Newly listed PASS here: `test-health89.py` (own predecessor),
`test-push162.py` (ABSENT-SKIP in HEALTH89, here PASS remote-eq-HEAD),
`test-push163.py`, `test-hangrc1.py`, `test-hangsynth62.py`,
`test-assets78.py` (HEALTH89 `test-assets76.py` ABSENT-SKIP successor).
Hangsynth60 FAIL→PASS: `test-hangsynth60.py` (HEALTH89 FAIL rc1 audit-tail race `FAIL  audit: token 'OUTCOME-CURRENT'`; here PASS rc0 `RESULT PASS`).
Newly listed ABSENT-SKIP here: `test-shafix58.py` (ABSENT at prerun/turn/end, not run),
`test-status71.py` (ABSENT at prerun/turn/end, not run; HEALTH89 `test-status69.py` ABSENT successor).
Not in this run list (in HEALTH89, no claim here): `test-health87.py`,
`test-outcomerc5.py`, `test-devsess10.py`, `test-release60.py`,
`test-assets76.py`, `test-tmpimage70.py`, `test-status69.py`,
`test-safety1.py`, `test-push161.py`.

In-flight state changes since HEALTH89 brief captures: PUSH162/PUSH163/HANGSYNTH62/ASSETS78/TMPIMAGE73/RELEASE62 scripts+audit captures above, executed PASS;
STATUS71 script+audit still ABSENT at prerun/turn/end (not run);
PITGATE9 script+audit PRESENT, not in run list, not run here;
HEAD `cc38b5bb577b829aeac3ee33512d49beff0aa393` very-early → `9c3d5ffa410b84f2a90885fe2502bff4c666758b` prerun/turns/end;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health90.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`cc38b5bb577b829aeac3ee33512d49beff0aa393`,
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`,
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=9c3d5ffa410b84f2a90885fe2502bff4c666758b HEAD=9c3d5ffa410b84f2a90885fe2502bff4c666758b COMMIT=cc38b5bb577b829aeac3ee33512d49beff0aa393`,
  `PASS remote-eq-HEAD remote=9c3d5ffa410b84f2a90885fe2502bff4c666758b HEAD=9c3d5ffa410b84f2a90885fe2502bff4c666758b COMMIT=9c3d5ffa410b84f2a90885fe2502bff4c666758b`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `RESULT PASS 170/170`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status71.py`,
  `STATUS71-AUDIT.md`, `scripts/test-release62.py`, `RELEASE62-AUDIT.md`,
  `scripts/test-hangsynth62.py`, `HANGSYNTH62-AUDIT.md`,
  `acpi/HANGSYNTH62-AUDIT.md`, `scripts/test-assets78.py`, `ASSETS78-AUDIT.md`,
  `ASSETS77-AUDIT.md`, `scripts/test-tmpimage73.py`, `TMPIMAGE73-AUDIT.md`,
  `scripts/test-pitgate9.py`, `PITGATE9-AUDIT.md`,
  `scripts/test-push163.py`, `PUSH163-AUDIT.md`,
  `scripts/test-push162.py`, `PUSH162-AUDIT.md`,
  `scripts/test-hangrc1.py`, `HANGRC1-AUDIT.md`,
  `scripts/test-shafix58.py`, `SHAFIX58-AUDIT.md`,
  `scripts/test-hangsynth60.py`, `HANGSYNTH60-AUDIT.md`,
  `acpi/HANGSYNTH60-AUDIT.md`,
  `scripts/test-health89.py`, `HEALTH89-AUDIT.md`,
  `scripts/test-health88.py`, `HEALTH88-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health90/` with count token
  flipped (`PASS: 11` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health90-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health90-test-health90.log`).

## Cleanup

Scratch `tmp/phase-health90/` removed at lane end, verified absent
(`logs/phase-health90-cleanup.log`).
Deliverables only: `HEALTH90-AUDIT.md`, `scripts/test-health90.py`,
`logs/phase-health90-*.log`.
