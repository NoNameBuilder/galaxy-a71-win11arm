# HEALTH117-AUDIT — harness health snapshot #117 (health116, health115, push185, push186, pitgate15, stocksess16, hangsynth83, release88, assets106, tmpimage107, status92, safety1, substitute stockready2; 12 listed, 10 executed PASS listed, 11 executed PASS incl. substitute, 2 ABSENT at turn)

Lane HEALTH117 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health117/`, removed at end).
Evidence: `logs/phase-health117-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH116-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins were intentionally
flipped); health sweeps must classify them OBSOLETE-BY-DESIGN, not
FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. The brief
never-run/create instruction for that file was obeyed (short name only here).
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push185 PASS with remote-eq-HEAD equal at turn (quoted
below). Classified TRANSIENT-RACE: 0.

NOTE HEALTH116 in-flight state: brief states in-flight
STATUS92/RELEASE89/HANGSYNTH83/ASSETS106/TMPIMAGE107/PITGATE15/PUSH186
at HEAD `fd10e1ea54a120cda0bdddc00d653707e3d911b4` per HEALTH116 final
(sighted there); state at prerun/turn/end below.

## HEAD (start/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4` (brief-noted HEAD
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4` per HEALTH116 final; no commit by
  this lane).
- HEAD prerun/turns: `fd10e1ea54a120cda0bdddc00d653707e3d911b4`
  (`logs/phase-health117-prerun.log` HEAD
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4`; runner HEAD-at-turn captures
  same at every turn).
- HEAD end: `fd10e1ea54a120cda0bdddc00d653707e3d911b4`
  (`logs/phase-health117-end.log` HEAD-end
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4`). HEAD stable
  start→prerun→turns→end-capture; final captured at cleanup in
  `logs/phase-health117-cleanup.log` (no commit by this lane).
- ABSENT-SKIP: 2 at turn — `scripts/test-push186.py`,
  `scripts/test-hangsynth83.py` ABSENT at turn (not run). Substitute:
  `scripts/test-stockready2.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slots).
- Presence churn first-probe→prerun: `scripts/test-tmpimage107.py` ABSENT at
  first probe → PRESENT 4540 B at prerun/turn/end (run once PASS).
- Presence churn prerun→turn→end: none other; all captured sizes identical
  prerun/turn/end.

## Results (13 table rows: 12 listed, 2 ABSENT-SKIP at turn + 1 substitute; 11 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health116.py | 0 | (none) | logs/phase-health117-test-health116.log |
| scripts/test-health115.py | 0 | (none) | logs/phase-health117-test-health115.log |
| scripts/test-push185.py | 0 | (none) | logs/phase-health117-test-push185.log |
| scripts/test-push186.py | ABSENT-SKIP | (not run) | logs/phase-health117-test-push186.log |
| scripts/test-pitgate15.py | 0 | (none) | logs/phase-health117-test-pitgate15.log |
| scripts/test-stocksess16.py | 0 | (none) | logs/phase-health117-test-stocksess16.log |
| scripts/test-hangsynth83.py | ABSENT-SKIP | (not run) | logs/phase-health117-test-hangsynth83.log |
| scripts/test-release88.py | 0 | (none) | logs/phase-health117-test-release88.log |
| scripts/test-assets106.py | 0 | (none) | logs/phase-health117-test-assets106.log |
| scripts/test-tmpimage107.py | 0 | (none) | logs/phase-health117-test-tmpimage107.log |
| scripts/test-status92.py | 0 | (none) | logs/phase-health117-test-status92.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health117-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health117-test-stockready2.log |

Per-log overall lines: health116 `PASS`;
health115 `PASS`;
push185 `OVERALL PASS (0 fail)`;
pitgate15 `RESULT PASS: 0 failure(s), 50 checks`;
stocksess16 `PASS`;
release88 `RESULT PASS`;
assets106 `RESULT PASS 183/183`;
tmpimage107 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status92 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No FAIL assert lines, no Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL-STATE token inside health116/health115 logs).
Push remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=fd10e1ea54a120cda0bdddc00d653707e3d911b4 HEAD=fd10e1ea54a120cda0bdddc00d653707e3d911b4 COMMIT=fd10e1ea54a120cda0bdddc00d653707e3d911b4` (push185).

FAIL classification:

- FAIL-STATE: 0 (no rc1 executed run; no retry).
- TRANSIENT-RACE: 0 — no occurrence; push185 PASS remote-eq-HEAD
  equal at turn, per brief push remote-eq-HEAD lag =
  TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 2 — `scripts/test-push186.py`, `scripts/test-hangsynth83.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute stockready2 PASS, run once.
- `scripts/test-health116.py` — PASS rc0: script PRESENT 3020 B at prerun/turn/end; `HEALTH116-AUDIT.md` PRESENT 16387 B at prerun/end; `PASS`. Prior HEAD in that audit: `f126b665e9719c4106ae0d35727b0cf772b92724`, final there `fd10e1ea54a120cda0bdddc00d653707e3d911b4`.
- `scripts/test-health115.py` — PASS rc0: script PRESENT 2996 B at prerun/turn/end; `HEALTH115-AUDIT.md` PRESENT 15725 B at prerun/end; `PASS`.
- `scripts/test-push185.py` — PASS rc0: script PRESENT 10186 B at prerun/turn/end (ABSENT-SKIP in HEALTH116, now present); `PUSH185-AUDIT.md` PRESENT 4280 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push186.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH186-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-pitgate15.py` — PASS rc0: script PRESENT 7412 B at prerun/turn/end (run once); `PITGATE15-AUDIT.md` PRESENT 8795 B at prerun/end; `RESULT PASS: 0 failure(s), 50 checks`.
- `scripts/test-stocksess16.py` — PASS rc0: script PRESENT 10676 B at prerun/turn/end (run once); `STOCKSESS16-AUDIT.md` PRESENT 12951 B at prerun/end; `PASS`.
- `scripts/test-hangsynth83.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `HANGSYNTH83-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH83-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release88.py` — PASS rc0: script PRESENT 15809 B at prerun/turn/end (run once); `RELEASE88-AUDIT.md` PRESENT 26886 B at prerun/end; `RESULT PASS`.
- `scripts/test-assets106.py` — PASS rc0: script PRESENT 12207 B at prerun/turn/end (run once); `ASSETS106-AUDIT.md` PRESENT 19514 B at prerun/end; `RESULT PASS 183/183`.
- `scripts/test-tmpimage107.py` — PASS rc0: script ABSENT at first probe, PRESENT 4540 B at prerun/turn/end (run once); `TMPIMAGE107-AUDIT.md` PRESENT 19726 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status92.py` — PASS rc0: script PRESENT 17510 B at prerun/turn/end (run once); `STATUS92-AUDIT.md` PRESENT 45064 B at prerun/end; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS92 — in flight per brief, listed here executed PASS:
  `scripts/test-status92.py` PRESENT 17510 B at prerun/turn/end (run once PASS rc0); `STATUS92-AUDIT.md` PRESENT 45064 B at prerun/end.
- RELEASE89? — in flight per brief (queried successor), not in run list:
  `RELEASE89-AUDIT.md` ABSENT at prerun/end; listed predecessor `scripts/test-release88.py` PRESENT 15809 B executed PASS rc0, `RELEASE88-AUDIT.md` PRESENT 26886 B at prerun/end.
- HANGSYNTH83 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth83.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH83-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH83-AUDIT.md` ABSENT at prerun/end.
- ASSETS106 — in flight per brief, listed here executed PASS:
  `scripts/test-assets106.py` PRESENT 12207 B at prerun/turn/end (run once PASS rc0); `ASSETS106-AUDIT.md` PRESENT 19514 B at prerun/end.
- TMPIMAGE107 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage107.py` ABSENT at first probe, PRESENT 4540 B at prerun/turn/end (run once PASS rc0); `TMPIMAGE107-AUDIT.md` PRESENT 19726 B at prerun/end.
- PITGATE15 — in flight per brief, listed here executed PASS:
  `scripts/test-pitgate15.py` PRESENT 7412 B at prerun/turn/end (run once PASS rc0); `PITGATE15-AUDIT.md` PRESENT 8795 B at prerun/end.
- PUSH186 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push186.py` ABSENT at prerun/turn/end (not run); `PUSH186-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS92/RELEASE89/HANGSYNTH83/ASSETS106/TMPIMAGE107/PITGATE15/PUSH186 — state above each (HEAD `fd10e1ea54a120cda0bdddc00d653707e3d911b4` per HEALTH116 final / HEALTH117 start/prerun/turns/end).

## Summary counts

- PASS: 11
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 12 listed (10 present executed PASS + 2 ABSENT-SKIP at turn)
+ 1 substitute row `scripts/test-stockready2.py` PASS run once;
11 executed runs, 0 FAIL among them.
PASS 11 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH116 (PASS: 9, ABSENT: 3)

HEALTH116 was PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 12 at HEAD start/prerun/turns/end-capture
`f126b665e9719c4106ae0d35727b0cf772b92724` → final (cleanup)
`fd10e1ea54a120cda0bdddc00d653707e3d911b4` (3 ABSENT-SKIP at turn
push185/hangsynth82/assets105; substitute stockready2
PASS extra row run once).
HEALTH117 is PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13, HEAD start/prerun/turns/end-capture
`fd10e1ea54a120cda0bdddc00d653707e3d911b4` → final (cleanup)
captured in cleanup log (3→2 ABSENT-SKIP at turn push186/hangsynth83; substitute stockready2
PASS extra row run once).
Delta vs HEALTH116 = PASS +2, FAIL-STATE 0, TRANSIENT-RACE 0,
ABSENT -1, TOTAL +1
(HEALTH116 TOTAL 12 incl. 1 substitute extra row stockready2, 11 enumerated listed;
HEALTH117 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
listed present 8→10 at turn, listed PASS 8→10, listed FAIL 0→0).

Overlap PASS→PASS both sweeps (listed): `test-health115.py`,
`test-stocksess16.py`, `test-safety1.py`;
`test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT→PASS here: `test-push185.py`
(ABSENT-SKIP in HEALTH116, PASS here; successor assets106 PASS here
for assets105 ABSENT-SKIP there).
Newly listed PASS here: `test-health116.py` (predecessor harness),
`test-pitgate15.py`, `test-release88.py`, `test-assets106.py`,
`test-tmpimage107.py`, `test-status92.py`.
Newly listed FAIL here: none.
Newly listed ABSENT-SKIP here: `test-push186.py`, `test-hangsynth83.py`.
Not in this run list (in HEALTH116, no claim here): `test-push184.py`,
`test-stockready15.py`, `test-hangsynth82.py`, `test-release87.py`,
`test-assets105.py`, `test-tmpimage106.py`, `test-status91.py`.

In-flight state changes since HEALTH116: STATUS92 script PRESENT 17510 B + audit PRESENT 45064 B executed PASS (successor to STATUS91 PASS there);
RELEASE89 audit still ABSENT (predecessor RELEASE88 script+audit PRESENT 15809 B/26886 B executed PASS here);
HANGSYNTH83 script+audit(root/acpi) still ABSENT, ABSENT-SKIP (successor to HANGSYNTH82 ABSENT-SKIP there);
ASSETS106 script PRESENT 12207 B + audit PRESENT 19514 B executed PASS (successor to ASSETS105 ABSENT-SKIP there, present at end there);
TMPIMAGE107 script PRESENT 4540 B at prerun + audit PRESENT 19726 B executed PASS (successor to TMPIMAGE106 PASS there);
PITGATE15 script PRESENT 7412 B + audit PRESENT 8795 B executed PASS (newly listed);
PUSH186 script+audit still ABSENT, ABSENT-SKIP (successor-ish to PUSH185 ABSENT-SKIP there, PASS here);
HEAD `f126b665e9719c4106ae0d35727b0cf772b92724` HEALTH116 start/prerun/turns/end-capture →
`fd10e1ea54a120cda0bdddc00d653707e3d911b4` HEALTH116 final and HEALTH117
start/prerun/turns/end-capture → final HEALTH117 (cleanup);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health117.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`fd10e1ea54a120cda0bdddc00d653707e3d911b4`,
  `f126b665e9719c4106ae0d35727b0cf772b92724`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 50 checks`,
  `RESULT PASS 183/183`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status92.py`,
  `STATUS92-AUDIT.md`, `scripts/test-release88.py`, `RELEASE88-AUDIT.md`,
  `RELEASE89-AUDIT.md`,
  `scripts/test-hangsynth83.py`, `HANGSYNTH83-AUDIT.md`, `acpi/HANGSYNTH83-AUDIT.md`,
  `scripts/test-assets106.py`, `ASSETS106-AUDIT.md`,
  `scripts/test-tmpimage107.py`, `TMPIMAGE107-AUDIT.md`,
  `scripts/test-pitgate15.py`, `PITGATE15-AUDIT.md`,
  `scripts/test-push185.py`, `PUSH185-AUDIT.md`,
  `scripts/test-push186.py`, `PUSH186-AUDIT.md`,
  `scripts/test-health116.py`, `HEALTH116-AUDIT.md`,
  `scripts/test-health115.py`, `HEALTH115-AUDIT.md`,
  `scripts/test-stocksess16.py`, `STOCKSESS16-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health117/` with count token
  flipped (`PASS: 11` → `PASS: 12`) must FAIL rc1
  (`logs/phase-health117-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health117-test-health117.log`).

## Cleanup

Scratch `tmp/phase-health117/` removed at lane end, verified absent
(`logs/phase-health117-cleanup.log`).
Deliverables only: `HEALTH117-AUDIT.md`, `scripts/test-health117.py`,
`logs/phase-health117-*.log`.
