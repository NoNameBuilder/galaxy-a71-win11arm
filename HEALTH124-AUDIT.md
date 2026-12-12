# HEALTH124-AUDIT — harness health snapshot #124 (health123, health122, push188, push189, photorec16, devsess18, hangsynth88, release94, assets111, tmpimage114, status97, safety1, substitute stockready2; 12 listed, 7 executed PASS listed, 8 executed PASS incl. substitute, 1 FAIL listed, 4 ABSENT at turn)

Lane HEALTH124 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health124/`, removed at end).
Evidence: `logs/phase-health124-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH123-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
push188 PASS with remote-eq-HEAD equal at turn (quoted below);
push189 ABSENT-SKIP at turn (not run). Classified TRANSIENT-RACE: 0.

NOTE HEALTH124 in-flight state: brief states in-flight
STATUS97/RELEASE94/HANGSYNTH88/ASSETS111/TMPIMAGE114/PHOTOREC16/PUSH189
at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` per HEALTH123 end, likely PUSH189;
state at prerun/turn/end below. HEAD at this lane start:
`bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, moved mid-sweep to
`734e6ab1271e2e0bb0a49171027612666fdbaa8d` (between photorec16 turn at
`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` and devsess18 turn at
`734e6ab1271e2e0bb0a49171027612666fdbaa8d`).

## HEAD (start/mid-sweep-move/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (brief-noted HEAD
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` per HEALTH123 end, stable there; no commit by
  this lane).
- HEAD prerun: `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`
  (`logs/phase-health124-prerun.log` HEAD-start
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`).
- HEAD turns: health123/health122/push188/push189/photorec16 at
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`; devsess18/hangsynth88/release94/assets111/tmpimage114/status97/safety1/stockready2 at
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d` (runner HEAD-at-turn captures
  per log; mid-sweep HEAD move, in-flight landing, not a push lag).
- HEAD end: `734e6ab1271e2e0bb0a49171027612666fdbaa8d`
  (`logs/phase-health124-end.log` HEAD-end
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`). HEAD moved
  start→prerun→(turns)→end: `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` →
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`.
- ABSENT-SKIP: 4 at turn — `scripts/test-push189.py`,
  `scripts/test-hangsynth88.py`,
  `scripts/test-tmpimage114.py`, `scripts/test-status97.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-stockready2.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slots).
- Presence churn initial-probe→prerun→turn→end: release94, assets111 scripts
  ABSENT at initial probe, PRESENT at prerun/turn/end (in-flight landing
  before prerun, sizes unchanged prerun→end); push189, hangsynth88,
  tmpimage114, status97 ABSENT at prerun/turn/end. All other listed present
  unchanged.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn + 1 substitute; 9 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health123.py | 0 | (none) | logs/phase-health124-test-health123.log |
| scripts/test-health122.py | 0 | (none) | logs/phase-health124-test-health122.log |
| scripts/test-push188.py | 0 | (none) | logs/phase-health124-test-push188.log |
| scripts/test-push189.py | ABSENT-SKIP | (not run) | logs/phase-health124-test-push189.log |
| scripts/test-photorec16.py | 0 | (none) | logs/phase-health124-test-photorec16.log |
| scripts/test-devsess18.py | 0 | (none) | logs/phase-health124-test-devsess18.log |
| scripts/test-hangsynth88.py | ABSENT-SKIP | (not run) | logs/phase-health124-test-hangsynth88.log |
| scripts/test-release94.py | 1 | FAIL  token 'RELEASE90' present; FAIL  token 'STOCKSESS16' present; RESULT FAIL: 2 checks failed | logs/phase-health124-test-release94.log |
| scripts/test-assets111.py | 0 | (none) | logs/phase-health124-test-assets111.log |
| scripts/test-tmpimage114.py | ABSENT-SKIP | (not run) | logs/phase-health124-test-tmpimage114.log |
| scripts/test-status97.py | ABSENT-SKIP | (not run) | logs/phase-health124-test-status97.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health124-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health124-test-stockready2.log |

Per-log overall lines: health123 `PASS`;
health122 `PASS`;
push188 `OVERALL PASS (0 fail)`;
photorec16 `RESULT passes=79 fails=0 scratch_absent=True` + `OVERALL PASS`;
devsess18 `RESULT PASS: 0 failure(s), 66 checks`;
release94 `RESULT FAIL: 2 checks failed`;
assets111 `RESULT PASS 267/267`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL-STATE token inside health123/health122 logs).
Push remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=bab4323c622dc8e8413d3308c8aab2bbf9b2e344 HEAD=bab4323c622dc8e8413d3308c8aab2bbf9b2e344 COMMIT=bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (push188, pre-move turn).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-release94.py` rc1 one run, no retry:
  `FAIL  token 'RELEASE90' present`, `FAIL  token 'STOCKSESS16' present`,
  `RESULT FAIL: 2 checks failed`.
- TRANSIENT-RACE: 0 — no occurrence; push188 PASS remote-eq-HEAD
  equal at turn, per brief push remote-eq-HEAD lag =
  TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
  Mid-sweep HEAD move `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` →
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d` is in-flight landing, quoted
  above, not a push failure.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 4 — `scripts/test-push189.py`,
  `scripts/test-hangsynth88.py`,
  `scripts/test-tmpimage114.py`, `scripts/test-status97.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute stockready2 PASS, run once.
- `scripts/test-health123.py` — PASS rc0: script PRESENT 2895 B at prerun/turn/end; `HEALTH123-AUDIT.md` PRESENT 16375 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 7->8 rejected`. Prior HEAD in that audit: `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, final there `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`.
- `scripts/test-health122.py` — PASS rc0: script PRESENT 3063 B at prerun/turn/end; `HEALTH122-AUDIT.md` PRESENT 16358 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 10->11 rejected`.
- `scripts/test-push188.py` — PASS rc0: script PRESENT 10121 B at prerun/turn/end (run once); `PUSH188-AUDIT.md` PRESENT 4179 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push189.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH189-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-photorec16.py` — PASS rc0: script PRESENT 6976 B at prerun/turn/end (run once); `PHOTOREC16-AUDIT.md` PRESENT 12183 B at prerun/end; `RESULT passes=79 fails=0 scratch_absent=True`, `OVERALL PASS`.
- `scripts/test-devsess18.py` — PASS rc0: script PRESENT 3949 B at prerun/turn/end (run once); `DEVSESS18-AUDIT.md` PRESENT 16930 B at prerun/end; `RESULT PASS: 0 failure(s), 66 checks`.
- `scripts/test-hangsynth88.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `HANGSYNTH88-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH88-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release94.py` — FAIL rc1: script PRESENT 15357 B at prerun/turn/end (run once, no retry); `RELEASE94-AUDIT.md` PRESENT 27667 B at prerun/end; `FAIL  token 'RELEASE90' present`, `FAIL  token 'STOCKSESS16' present`, `RESULT FAIL: 2 checks failed`.
- `scripts/test-assets111.py` — PASS rc0: script PRESENT 16085 B at prerun/turn/end (run once; ABSENT at initial probe, landed before prerun); `ASSETS111-AUDIT.md` PRESENT 22948 B at prerun/end; `RESULT PASS 267/267`.
- `scripts/test-tmpimage114.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `TMPIMAGE114-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-status97.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS97-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS97 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status97.py` ABSENT at prerun/turn/end (not run); `STATUS97-AUDIT.md` ABSENT at prerun/end.
- RELEASE94 — in flight per brief, listed here executed FAIL:
  `scripts/test-release94.py` PRESENT 15357 B at prerun/turn/end (run once FAIL rc1); `RELEASE94-AUDIT.md` PRESENT 27667 B at prerun/end.
- HANGSYNTH88 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth88.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH88-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH88-AUDIT.md` ABSENT at prerun/end.
- ASSETS111 — in flight per brief, listed here executed PASS:
  `scripts/test-assets111.py` PRESENT 16085 B at prerun/turn/end (run once PASS rc0; ABSENT at initial probe); `ASSETS111-AUDIT.md` PRESENT 22948 B at prerun/end.
- TMPIMAGE114 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage114.py` ABSENT at prerun/turn/end (not run); `TMPIMAGE114-AUDIT.md` ABSENT at prerun/end.
- PHOTOREC16 — in flight per brief, listed here executed PASS:
  `scripts/test-photorec16.py` PRESENT 6976 B at prerun/turn/end (run once PASS rc0); `PHOTOREC16-AUDIT.md` PRESENT 12183 B at prerun/end.
- PUSH189 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push189.py` ABSENT at prerun/turn/end (not run); `PUSH189-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS97/RELEASE94/HANGSYNTH88/ASSETS111/TMPIMAGE114/PHOTOREC16/PUSH189 — state above each (HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` per HEALTH123 end → HEALTH124 start/prerun `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, mid-sweep move → turns/end `734e6ab1271e2e0bb0a49171027612666fdbaa8d`).

## Summary counts

- PASS: 8
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present executed: 7 PASS + 1 FAIL, 4 ABSENT-SKIP at turn)
+ 1 substitute row `scripts/test-stockready2.py` PASS run once;
9 executed runs, 1 FAIL among them.
PASS 8 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 13.

FAIL harnesses (1): scripts/test-release94.py

## Delta vs HEALTH123 (PASS7/ABSENT6-push189,devsess18,hangsynth87,assets111,tmpimage113,status96)

HEALTH123 was PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13 at HEAD start/prerun/turns/end
`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (6 ABSENT-SKIP at turn push189/devsess18/hangsynth87/assets111/tmpimage113/status96; substitute stockready2
PASS extra row run once).
HEALTH124 is PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13, HEAD start/prerun
`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` → mid-sweep/end
`734e6ab1271e2e0bb0a49171027612666fdbaa8d` (4 ABSENT-SKIP at turn push189/hangsynth88/tmpimage114/status97; substitute stockready2
PASS extra row run once).
Delta vs HEALTH123 = PASS +1, FAIL-STATE +1, TRANSIENT-RACE 0,
ABSENT -2, TOTAL 0
(HEALTH123 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
HEALTH124 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
listed present 6→8 at turn, listed PASS 6→7, listed FAIL 0→1).

Overlap PASS→PASS both sweeps (listed): `test-health122.py`,
`test-push188.py`, `test-safety1.py`;
`test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT→PASS here: `test-devsess18.py`, `test-assets111.py` (ABSENT-SKIP at turn in HEALTH123, now listed PASS executed).
Newly listed PASS here: `test-health123.py` (predecessor harness),
`test-photorec16.py`.
Newly listed FAIL here: `test-release94.py` (successor to release93 PASS there).
Newly listed ABSENT-SKIP here: `test-hangsynth88.py` (successor to hangsynth87 ABSENT there),
`test-tmpimage114.py` (successor to tmpimage113 ABSENT there),
`test-status97.py` (successor to status96 ABSENT there);
`test-push189.py` still ABSENT-SKIP (ABSENT-SKIP there too).
Not in this run list (in HEALTH123, no claim here): `test-health121.py`,
`test-pitgate16.py`, `test-hangsynth87.py`,
`test-release93.py`, `test-tmpimage113.py`, `test-status96.py`.

In-flight state changes since HEALTH123: HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` HEALTH123 start/prerun/turns/end →
HEALTH124 start/prerun `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, mid-sweep move →
`734e6ab1271e2e0bb0a49171027612666fdbaa8d` turns/end;
STATUS97 script+audit still ABSENT, ABSENT-SKIP (successor to STATUS96 ABSENT-at-turn there);
RELEASE94 script PRESENT 15357 B + audit PRESENT 27667 B executed FAIL rc1 (successor to RELEASE93 PASS there);
HANGSYNTH88 script+audit (root+acpi) still ABSENT, ABSENT-SKIP (successor to HANGSYNTH87 ABSENT-at-turn there);
ASSETS111 script PRESENT 16085 B + audit PRESENT 22948 B executed PASS (ABSENT-SKIP there);
TMPIMAGE114 script+audit still ABSENT, ABSENT-SKIP (successor to TMPIMAGE113 ABSENT-at-turn there);
PHOTOREC16 script PRESENT 6976 B + audit PRESENT 12183 B executed PASS (newly listed here);
PUSH189 script+audit still ABSENT, ABSENT-SKIP (ABSENT-SKIP there);
DEVSESS18 script PRESENT 3949 B + audit PRESENT 16930 B executed PASS (ABSENT-at-turn there);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health124.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`bab4323c622dc8e8413d3308c8aab2bbf9b2e344`,
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-release94.py`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD`,
  `PASS remote-eq-HEAD remote=bab4323c622dc8e8413d3308c8aab2bbf9b2e344 HEAD=bab4323c622dc8e8413d3308c8aab2bbf9b2e344 COMMIT=bab4323c622dc8e8413d3308c8aab2bbf9b2e344`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 66 checks`,
  `RESULT PASS 267/267`,
  `RESULT passes=79 fails=0 scratch_absent=True`,
  `RESULT FAIL: 2 checks failed`,
  `FAIL  token 'RELEASE90' present`,
  `FAIL  token 'STOCKSESS16' present`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status97.py`,
  `STATUS97-AUDIT.md`, `scripts/test-release94.py`, `RELEASE94-AUDIT.md`,
  `scripts/test-hangsynth88.py`, `HANGSYNTH88-AUDIT.md`, `acpi/HANGSYNTH88-AUDIT.md`,
  `scripts/test-assets111.py`, `ASSETS111-AUDIT.md`,
  `scripts/test-tmpimage114.py`, `TMPIMAGE114-AUDIT.md`,
  `scripts/test-photorec16.py`, `PHOTOREC16-AUDIT.md`,
  `scripts/test-push189.py`, `PUSH189-AUDIT.md`,
  `scripts/test-devsess18.py`, `DEVSESS18-AUDIT.md`,
  `scripts/test-push188.py`, `PUSH188-AUDIT.md`,
  `scripts/test-health123.py`, `HEALTH123-AUDIT.md`,
  `scripts/test-health122.py`, `HEALTH122-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health124/` with count token
  flipped (`PASS: 8` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health124-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health124-test-health124.log`).

## Cleanup

Scratch `tmp/phase-health124/` removed at lane end, verified absent
(`logs/phase-health124-cleanup.log`).
Deliverables only: `HEALTH124-AUDIT.md`, `scripts/test-health124.py`,
`logs/phase-health124-*.log`.
