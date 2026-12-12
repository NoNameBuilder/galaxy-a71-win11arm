# HEALTH92-AUDIT — harness health snapshot #92 (health91, health90, push165, push166 ABSENT-SKIP, phoneready11 ABSENT-SKIP, shafix59 ABSENT-SKIP, shafix60 ABSENT-SKIP, hangsynth64 FAIL, release64 ABSENT-SKIP, assets80, tmpimage76 ABSENT-SKIP, status73 ABSENT-SKIP, substitute stockready2; 5 of 12 listed present at turn, 7 ABSENT-SKIP + substitute stockready2 once; 6 executed runs)

Lane HEALTH92 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health92/`, removed at end). Evidence:
`logs/phase-health92-*.log`, never staged by this lane.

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
push165 executed PASS remote-eq-HEAD (remote == HEAD ==
`e2f0f378e48cb02227fdeff5a667e41b9a825358` at its turn), no lag line.
Classified TRANSIENT-RACE: 0.

NOTE HEALTH91 release63/assets79 FAILs were audit-tail races
(SHAFIX59/60 rc0) per brief. Observed this sweep: `scripts/test-shafix59.py`
and `scripts/test-shafix60.py` ABSENT-SKIP at turn (not run here), so no
shafix execution this sweep; the HEALTH91 FAIL-STATE classification above
is the brief's audit-tail-race note, not re-executed here.

NOTE mid-sweep landings this sweep: HEAD first capture
`091054c9523f6d7ae5a0162f50cc8c838f351d98` (091054c9 PUSH165 per brief /
PUSH165 completion) moved to `e2f0f378e48cb02227fdeff5a667e41b9a825358`
by prerun capture; prerun/turns/end HEAD-at-turn capture
`e2f0f378e48cb02227fdeff5a667e41b9a825358` unchanged thereafter.
`scripts/test-assets80.py` + `ASSETS80-AUDIT.md` were absent at first
listing, PRESENT at prerun (run at turn). `PHONEREADY11-AUDIT.md` absent
at first listing, PRESENT 8472 B at prerun/end (script still ABSENT at
turn). `scripts/test-hangsynth64.py` size 15919 B at prerun, 15917 B at
turn/end logs (in-flight edit during sweep; turn log size governs rc).
The 7 ABSENT slots stayed absent at their turns and at end capture.

## HEAD (start/end)

- HEAD start: `091054c9523f6d7ae5a0162f50cc8c838f351d98`
  (first external capture `logs/phase-health92-prerun.log` HEAD-start
  `091054c9523f6d7ae5a0162f50cc8c838f351d98`; brief expected HEAD
  091054c9 PUSH165 per PUSH165 completion).
- HEAD prerun/turns: `e2f0f378e48cb02227fdeff5a667e41b9a825358`
  (`logs/phase-health92-prerun.log` HEAD-at-prerun-capture
  `e2f0f378e48cb02227fdeff5a667e41b9a825358`; runner HEAD-at-turn captures
  `e2f0f378e48cb02227fdeff5a667e41b9a825358` at every turn).
- HEAD end: `e2f0f378e48cb02227fdeff5a667e41b9a825358`
  (`logs/phase-health92-end.log`).
- ABSENT-SKIP: 7 at run turn — `scripts/test-push166.py`,
  `scripts/test-phoneready11.py`, `scripts/test-shafix59.py`,
  `scripts/test-shafix60.py`, `scripts/test-release64.py`,
  `scripts/test-tmpimage76.py`, `scripts/test-status73.py` ABSENT at
  turn (not run); substitute `scripts/test-stockready2.py` PRESENT
  8236 B at prerun/turn/end, run once PASS rc0. Other 5 listed PRESENT
  at their turn. No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 7 ABSENT-SKIP + 1 substitute = 6 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health91.py | 0 | (none) | logs/phase-health92-test-health91.log |
| scripts/test-health90.py | 0 | (none) | logs/phase-health92-test-health90.log |
| scripts/test-push165.py | 0 | (none) | logs/phase-health92-test-push165.log |
| scripts/test-push166.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push166.py` absent at turn (not run) | logs/phase-health92-test-push166.log |
| scripts/test-phoneready11.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-phoneready11.py` absent at turn (not run) | logs/phase-health92-test-phoneready11.log |
| scripts/test-shafix59.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix59.py` absent at turn (not run) | logs/phase-health92-test-shafix59.log |
| scripts/test-shafix60.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix60.py` absent at turn (not run) | logs/phase-health92-test-shafix60.log |
| scripts/test-hangsynth64.py | 1 | FAIL  live: DEVSESS11 folded tokens live (D64-01) | logs/phase-health92-test-hangsynth64.log |
| scripts/test-release64.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-release64.py` absent at turn (not run) | logs/phase-health92-test-release64.log |
| scripts/test-assets80.py | 0 | (none) | logs/phase-health92-test-assets80.log |
| scripts/test-tmpimage76.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-tmpimage76.py` absent at turn (not run) | logs/phase-health92-test-tmpimage76.log |
| scripts/test-status73.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status73.py` absent at turn (not run) | logs/phase-health92-test-status73.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health92-test-stockready2.log |

Per-log overall lines: health91 `PASS`;
health90 `PASS`;
push165 `PASS remote-eq-HEAD remote=e2f0f378e48cb02227fdeff5a667e41b9a825358 HEAD=e2f0f378e48cb02227fdeff5a667e41b9a825358 COMMIT=091054c9523f6d7ae5a0162f50cc8c838f351d98` + `OVERALL PASS (0 fail)`;
hangsynth64 `RESULT FAIL: 1`;
assets80 `RESULT PASS 154/154`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-hangsynth64.py` rc1 (1 fail above);
  one run, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push165 PASS remote-eq-HEAD
  above, per brief not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 7 — `scripts/test-push166.py`, `scripts/test-phoneready11.py`,
  `scripts/test-shafix59.py`, `scripts/test-shafix60.py`,
  `scripts/test-release64.py`, `scripts/test-tmpimage76.py`,
  `scripts/test-status73.py` at turn (substitute stockready2 PASS, run once).
- `scripts/test-health91.py` — PASS rc0: script PRESENT 4012 B at prerun/turn/end; `HEALTH91-AUDIT.md` PRESENT 16255 B at prerun/end.
- `scripts/test-health90.py` — PASS rc0: script PRESENT 3708 B at prerun/turn/end; `HEALTH90-AUDIT.md` PRESENT 16045 B at prerun/end.
- `scripts/test-push165.py` — PASS rc0: script PRESENT 10077 B at prerun/turn/end; `PUSH165-AUDIT.md` PRESENT 3886 B at prerun/end.
- `scripts/test-push166.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH166-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-phoneready11.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PHONEREADY11-AUDIT.md` PRESENT 8472 B at prerun/end.
- `scripts/test-shafix59.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `SHAFIX59-AUDIT.md` PRESENT 6236 B at prerun/end.
- `scripts/test-shafix60.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `SHAFIX60-AUDIT.md` PRESENT 6673 B at prerun/end.
- `scripts/test-hangsynth64.py` — FAIL-STATE rc1: script PRESENT 15919 B at prerun, 15917 B at turn/end logs; `HANGSYNTH64-AUDIT.md` ABSENT and `acpi/HANGSYNTH64-AUDIT.md` PRESENT 40369 B at prerun/end.
- `scripts/test-release64.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `RELEASE64-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-assets80.py` — PASS rc0: script PRESENT 11517 B at prerun/turn/end; `ASSETS80-AUDIT.md` PRESENT 18169 B at prerun/end.
- `scripts/test-tmpimage76.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `TMPIMAGE76-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-status73.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS73-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run or run as listed, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at prerun/end check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS73 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status73.py` ABSENT at prerun/turn/end (not run); `STATUS73-AUDIT.md` ABSENT at prerun/end.
- RELEASE64 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release64.py` ABSENT at prerun/turn/end (not run); `RELEASE64-AUDIT.md` ABSENT at prerun/end.
- HANGSYNTH64 — in flight per brief, listed here and executed FAIL-STATE:
  `scripts/test-hangsynth64.py` PRESENT 15919 B at prerun, 15917 B at turn/end logs; `HANGSYNTH64-AUDIT.md` ABSENT and `acpi/HANGSYNTH64-AUDIT.md` PRESENT 40369 B at prerun/end.
- ASSETS80 — in flight per brief, listed here and executed PASS:
  `scripts/test-assets80.py` PRESENT 11517 B at prerun/turn/end; `ASSETS80-AUDIT.md` PRESENT 18169 B at prerun/end.
- TMPIMAGE76 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage76.py` ABSENT at prerun/turn/end (not run); `TMPIMAGE76-AUDIT.md` ABSENT at prerun/end.
- PHONEREADY11 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-phoneready11.py` ABSENT at prerun/turn/end (not run); `PHONEREADY11-AUDIT.md` PRESENT 8472 B at prerun/end.
- PUSH166 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push166.py` ABSENT at prerun/turn/end (not run); `PUSH166-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS73/RELEASE64/HANGSYNTH64/ASSETS80/TMPIMAGE76/PHONEREADY11/PUSH166 — state above each (HEAD 091054c9 PUSH165 per PUSH165 completion at brief/first capture; HEAD `e2f0f378e48cb02227fdeff5a667e41b9a825358` prerun/turns/end).

## Summary counts

- PASS: 5
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 7
- TOTAL: 13

TOTAL 13 = 12 listed (5 present at turn + 7 ABSENT-SKIP:
`scripts/test-push166.py`, `scripts/test-phoneready11.py`,
`scripts/test-shafix59.py`, `scripts/test-shafix60.py`,
`scripts/test-release64.py`, `scripts/test-tmpimage76.py`,
`scripts/test-status73.py`) + 1 substitute row
`scripts/test-stockready2.py` (run once for the absent slots);
6 executed runs with 1 FAIL among them.
PASS 5 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 7 = 13.

FAIL harnesses (1): scripts/test-hangsynth64.py

## Delta vs HEALTH91 (PASS8/FAILSTATE2-release63,assets79-races/ABSENT3)

HEALTH91 was PASS: 8, FAIL-STATE: 2, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13 at HEAD start
`36cbb9636f2256aaafe85f37249f2a323549e95e` → end
`36cbb9636f2256aaafe85f37249f2a323549e95e` (36cbb963 PUSH164 landing, sighted HEALTH90 cleanup; 3 ABSENT-SKIP outcomerc6 + hangsynth63 + status72 at turn + substitute stockready2 PASS; release63 FAIL rc1, assets79 FAIL rc1 — audit-tail races per brief note above, SHAFIX59/60 rc0 per brief).
HEALTH92 is PASS: 5, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 7, TOTAL: 13, HEAD start
`091054c9523f6d7ae5a0162f50cc8c838f351d98` → prerun/turns/end
`e2f0f378e48cb02227fdeff5a667e41b9a825358` (091054c9 PUSH165 per brief at first capture, moved by prerun; 7 ABSENT-SKIP push166 + phoneready11 + shafix59 + shafix60 + release64 + tmpimage76 + status73 at turn + substitute stockready2 PASS; hangsynth64 FAIL rc1).
Delta = PASS -3, FAIL-STATE -1, TRANSIENT-RACE 0, ABSENT +4, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 9→5, listed PASS 7→4).
Counts differ from HEALTH91 by four more ABSENT slots, one fewer FAIL, three fewer PASS;
composition rotated (see below).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health90.py`;
substitute both sweeps: `test-stockready2.py`.
Newly listed PASS here: `test-health91.py` (own predecessor),
`test-push165.py`, `test-assets80.py` (HEALTH91 `test-assets79.py` FAIL-STATE audit-tail race PASS here as successor).
Newly listed FAIL here: `test-hangsynth64.py` (HEALTH91 `test-hangsynth63.py` ABSENT-SKIP).
Newly listed ABSENT-SKIP here: `test-push166.py` (ABSENT at prerun/turn/end, not run),
`test-phoneready11.py` (ABSENT at prerun/turn/end, not run; audit PRESENT at prerun),
`test-shafix59.py` (ABSENT at prerun/turn/end, not run; audit PRESENT),
`test-shafix60.py` (ABSENT at prerun/turn/end, not run; audit PRESENT),
`test-release64.py` (ABSENT at prerun/turn/end, not run; HEALTH91 `test-release63.py` FAIL-STATE race successor),
`test-tmpimage76.py` (ABSENT at prerun/turn/end, not run; HEALTH91 `test-tmpimage74.py` PASS),
`test-status73.py` (ABSENT at prerun/turn/end, not run; HEALTH91 `test-status72.py` ABSENT successor).
Not in this run list (in HEALTH91, no claim here): `test-health89.py`,
`test-push163.py`, `test-push164.py`, `test-outcomerc6.py`,
`test-devsess11.py`, `test-hangsynth63.py`, `test-release63.py`,
`test-assets79.py`, `test-tmpimage74.py`, `test-status72.py`,
`test-safety1.py`.

In-flight state changes since HEALTH91 brief captures: PUSH165 script+audit PRESENT, executed PASS remote-eq-HEAD at e2f0f378;
ASSETS80 script+audit PRESENT at prerun (absent at first listing), executed PASS;
HANGSYNTH64 script PRESENT (size moving in-flight), acpi audit PRESENT, executed FAIL-STATE;
PHONEREADY11 script still ABSENT (audit PRESENT at prerun, not run);
PUSH166 script+audit still ABSENT (not run);
RELEASE64 script+audit still ABSENT (not run);
TMPIMAGE76 script+audit still ABSENT (not run);
STATUS73 script+audit still ABSENT (not run);
HEAD `36cbb9636f2256aaafe85f37249f2a323549e95e` HEALTH91 start/end → `091054c9523f6d7ae5a0162f50cc8c838f351d98` first capture → `e2f0f378e48cb02227fdeff5a667e41b9a825358` prerun/turns/end;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health92.py` (stdlib): asserts count tokens
  (`PASS: 5`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 7`, `TOTAL: 13`), HEAD SHAs
  (`e2f0f378e48cb02227fdeff5a667e41b9a825358`,
  `091054c9523f6d7ae5a0162f50cc8c838f351d98`,
  `36cbb9636f2256aaafe85f37249f2a323549e95e`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-hangsynth64.py`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=e2f0f378e48cb02227fdeff5a667e41b9a825358 HEAD=e2f0f378e48cb02227fdeff5a667e41b9a825358 COMMIT=091054c9523f6d7ae5a0162f50cc8c838f351d98`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS 154/154`,
  `RESULT FAIL: 1`,
  `FAIL  live: DEVSESS11 folded tokens live (D64-01)`,
  `PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status73.py`,
  `STATUS73-AUDIT.md`, `scripts/test-release64.py`, `RELEASE64-AUDIT.md`,
  `scripts/test-hangsynth64.py`, `HANGSYNTH64-AUDIT.md`,
  `acpi/HANGSYNTH64-AUDIT.md`, `scripts/test-assets80.py`, `ASSETS80-AUDIT.md`,
  `scripts/test-tmpimage76.py`, `TMPIMAGE76-AUDIT.md`,
  `scripts/test-phoneready11.py`, `PHONEREADY11-AUDIT.md`,
  `scripts/test-push166.py`, `PUSH166-AUDIT.md`,
  `scripts/test-push165.py`, `PUSH165-AUDIT.md`,
  `scripts/test-shafix59.py`, `SHAFIX59-AUDIT.md`,
  `scripts/test-shafix60.py`, `SHAFIX60-AUDIT.md`,
  `scripts/test-health91.py`, `HEALTH91-AUDIT.md`,
  `scripts/test-health90.py`, `HEALTH90-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health92/` with count token
  flipped (`PASS: 5` → `PASS: 4`) must FAIL rc1
  (`logs/phase-health92-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health92-test-health92.log`).

## Cleanup

Scratch `tmp/phase-health92/` removed at lane end, verified absent
(`logs/phase-health92-cleanup.log`).
Deliverables only: `HEALTH92-AUDIT.md`, `scripts/test-health92.py`,
`logs/phase-health92-*.log`.
