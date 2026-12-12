# HEALTH126-AUDIT — harness health snapshot #126 (health125, health124, push190, push191, pitgate17, stocksess18, hangsynth89, release96, assets114, tmpimage116, status99, safety1, substitute shafix68; 12 listed, 7 executed PASS listed, 8 executed PASS incl. substitute, 0 FAIL listed, 5 ABSENT at turn)

Lane HEALTH126 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health126/`, removed at end).
Evidence: `logs/phase-health126-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH125-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
push190 PASS with remote-eq-HEAD equal at turn (quoted below);
push191 ABSENT-SKIP at turn (not run). Classified TRANSIENT-RACE: 0.

NOTE HEALTH126 in-flight state: brief states in-flight
STATUS99/RELEASE96/HANGSYNTH89/ASSETS114/TMPIMAGE116/PITGATE17/PUSH191
at HEAD `010b8177d0ba24b3c1a23accaa5e1540a7774f51` stable per HEALTH125,
likely the listed successors; state at prerun/turn/end below. HEAD at this lane
start: `977939417929662d845c80a97eacc12ce922d913` (brief-noted
`010b8177d0ba24b3c1a23accaa5e1540a7774f51` per HEALTH125 end, moved before
this lane start; stable throughout this sweep, no commit by this lane).

## HEAD (start/prerun/turns/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `977939417929662d845c80a97eacc12ce922d913`.
- HEAD prerun: `977939417929662d845c80a97eacc12ce922d913`
  (`logs/phase-health126-prerun.log` HEAD-start
  `977939417929662d845c80a97eacc12ce922d913`).
- HEAD turns: health125/health124/push190/push191/pitgate17/stocksess18/hangsynth89/release96/assets114/tmpimage116/status99/safety1/shafix68 all at
  `977939417929662d845c80a97eacc12ce922d913` (runner HEAD-at-turn captures
  per log; no mid-sweep HEAD move this sweep).
- HEAD end: `977939417929662d845c80a97eacc12ce922d913`
  (`logs/phase-health126-end.log` HEAD-end
  `977939417929662d845c80a97eacc12ce922d913`). HEAD
  start→prerun→(turns)→end:
  `977939417929662d845c80a97eacc12ce922d913` stable.
- ABSENT-SKIP: 5 at turn — `scripts/test-push191.py`,
  `scripts/test-release96.py`, `scripts/test-assets114.py`,
  `scripts/test-tmpimage116.py`, `scripts/test-status99.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-shafix68.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slot).
- Presence churn prerun→turn→end: tmpimage116, status99 scripts ABSENT at
  prerun/turn (ABSENT-SKIP), PRESENT at end (5227 B, 15988 B respectively,
  landed after turn); tmpimage116 audit ABSENT at prerun, PRESENT 20512 B
  at end. hangsynth89 script PRESENT at prerun/turn/end. All other listed
  presence/sizes unchanged prerun→end.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn + 1 substitute; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health125.py | 0 | (none) | logs/phase-health126-test-health125.log |
| scripts/test-health124.py | 0 | (none) | logs/phase-health126-test-health124.log |
| scripts/test-push190.py | 0 | (none) | logs/phase-health126-test-push190.log |
| scripts/test-push191.py | ABSENT-SKIP | (not run) | logs/phase-health126-test-push191.log |
| scripts/test-pitgate17.py | 0 | (none) | logs/phase-health126-test-pitgate17.log |
| scripts/test-stocksess18.py | 0 | (none) | logs/phase-health126-test-stocksess18.log |
| scripts/test-hangsynth89.py | 0 | (none) | logs/phase-health126-test-hangsynth89.log |
| scripts/test-release96.py | ABSENT-SKIP | (not run) | logs/phase-health126-test-release96.log |
| scripts/test-assets114.py | ABSENT-SKIP | (not run) | logs/phase-health126-test-assets114.log |
| scripts/test-tmpimage116.py | ABSENT-SKIP | (not run) | logs/phase-health126-test-tmpimage116.log |
| scripts/test-status99.py | ABSENT-SKIP | (not run) | logs/phase-health126-test-status99.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health126-test-safety1.log |
| scripts/test-shafix68.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health126-test-shafix68.log |

Per-log overall lines: health125 `PASS`;
health124 `PASS`;
push190 `OVERALL PASS (0 fail)`;
pitgate17 `RESULT PASS: 0 failure(s), 50 checks`;
stocksess18 `PASS`;
hangsynth89 `PASS hangsynth89: chain PASS-L5`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix68 (substitute) `PASS`. No Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL tokens inside predecessor health125/health124/shafix68 logs).
Push remote-eq-HEAD lines verbatim:
`PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=010b8177d0ba24b3c1a23accaa5e1540a7774f51` (push190, equal at turn).
push191 ABSENT-SKIP at turn, no remote-eq-HEAD line this sweep.

FAIL classification:

- FAIL-STATE: 0 — no executed harness failed; one run each, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push190 PASS remote-eq-HEAD
  equal at turn, per brief push remote-eq-HEAD lag =
  TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 5 — `scripts/test-push191.py`, `scripts/test-release96.py`,
  `scripts/test-assets114.py`, `scripts/test-tmpimage116.py`,
  `scripts/test-status99.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute shafix68 PASS, run once.
- `scripts/test-health125.py` — PASS rc0: script PRESENT 3341 B at prerun/turn/end; `HEALTH125-AUDIT.md` PRESENT 19081 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 12->13 rejected`. Prior HEADs in that audit: `010b8177d0ba24b3c1a23accaa5e1540a7774f51`, `734e6ab1271e2e0bb0a49171027612666fdbaa8d`.
- `scripts/test-health124.py` — PASS rc0: script PRESENT 3159 B at prerun/turn/end; `HEALTH124-AUDIT.md` PRESENT 17588 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 8->9 rejected`.
- `scripts/test-push190.py` — PASS rc0: script PRESENT 10348 B at prerun/turn/end (run once); `PUSH190-AUDIT.md` PRESENT 4349 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push191.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH191-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-pitgate17.py` — PASS rc0: script PRESENT 7509 B at prerun/turn/end (run once); `PITGATE17-AUDIT.md` PRESENT 8675 B at prerun/end; `RESULT PASS: 0 failure(s), 50 checks`.
- `scripts/test-stocksess18.py` — PASS rc0: script PRESENT 10326 B at prerun/turn/end (run once); `STOCKSESS18-AUDIT.md` PRESENT 13010 B at prerun/end; `PASS`.
- `scripts/test-hangsynth89.py` — PASS rc0: script PRESENT 11167 B at prerun/turn/end (run once; ABSENT-SKIP in HEALTH125, now landed); `HANGSYNTH89-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH89-AUDIT.md` PRESENT 73824 B at prerun/end; `PASS hangsynth89: chain PASS-L5`.
- `scripts/test-release96.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `RELEASE96-AUDIT.md` PRESENT 28462 B at prerun/end.
- `scripts/test-assets114.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS114-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-tmpimage116.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 5227 B at end (landed after turn, not run); `TMPIMAGE116-AUDIT.md` ABSENT at prerun, PRESENT 20512 B at end.
- `scripts/test-status99.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 15988 B at end (landed after turn, not run); `STATUS99-AUDIT.md` PRESENT 42598 B at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix68.py` — PASS rc0 substitute: script PRESENT 2395 B at prerun/turn/end; `SHAFIX68-AUDIT.md` PRESENT 7884 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS99 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status99.py` ABSENT at prerun/turn, PRESENT 15988 B at end (landed after turn, not run); `STATUS99-AUDIT.md` PRESENT 42598 B at prerun/end.
- RELEASE96 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release96.py` ABSENT at prerun/turn/end (not run); `RELEASE96-AUDIT.md` PRESENT 28462 B at prerun/end.
- HANGSYNTH89 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth89.py` PRESENT 11167 B at prerun/turn/end (run once PASS rc0); `HANGSYNTH89-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH89-AUDIT.md` PRESENT 73824 B at prerun/end.
- ASSETS114 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets114.py` ABSENT at prerun/turn/end (not run); `ASSETS114-AUDIT.md` ABSENT at prerun/end.
- TMPIMAGE116 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage116.py` ABSENT at prerun/turn, PRESENT 5227 B at end (landed after turn, not run); `TMPIMAGE116-AUDIT.md` ABSENT at prerun, PRESENT 20512 B at end.
- PITGATE17 — in flight per brief, listed here executed PASS:
  `scripts/test-pitgate17.py` PRESENT 7509 B at prerun/turn/end (run once PASS rc0); `PITGATE17-AUDIT.md` PRESENT 8675 B at prerun/end.
- PUSH191 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push191.py` ABSENT at prerun/turn/end (not run); `PUSH191-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS99/RELEASE96/HANGSYNTH89/ASSETS114/TMPIMAGE116/PITGATE17/PUSH191 — state above each (HEAD `010b8177d0ba24b3c1a23accaa5e1540a7774f51` per HEALTH125 end → HEALTH126 start/prerun/turns/end `977939417929662d845c80a97eacc12ce922d913`).

## Summary counts

- PASS: 8
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (7 present executed PASS, 5 ABSENT-SKIP at turn, 0 FAIL)
+ 1 substitute row `scripts/test-shafix68.py` PASS run once;
8 executed runs, 0 FAIL among them.
PASS 8 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH125 (PASS12/ABSENT1-hangsynth89)

HEALTH125 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start/prerun/turns/end
`010b8177d0ba24b3c1a23accaa5e1540a7774f51` (1 ABSENT-SKIP at turn hangsynth89; substitute shafix68
PASS extra row run once).
HEALTH126 is PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13, HEAD start/prerun/turns/end
`977939417929662d845c80a97eacc12ce922d913` (brief-noted
`010b8177d0ba24b3c1a23accaa5e1540a7774f51` stable per HEALTH125, moved before
this lane start; 5 ABSENT-SKIP at turn push191/release96/assets114/tmpimage116/status99; substitute shafix68
PASS extra row run once).
Delta vs HEALTH125 = PASS -4, FAIL-STATE 0, TRANSIENT-RACE 0,
ABSENT +4, TOTAL 0
(HEALTH125 TOTAL 13 incl. 1 substitute extra row shafix68, 12 listed;
HEALTH126 TOTAL 13 incl. 1 substitute extra row shafix68, 12 listed;
listed present 11→7 at turn, listed PASS 11→7, listed FAIL 0→0).

Overlap PASS→PASS both sweeps (listed): `test-health124.py`,
`test-push190.py`, `test-stocksess18.py`, `test-safety1.py`.
ABSENT→PASS here: `test-hangsynth89.py` (ABSENT-SKIP there, now PASS executed).
Newly listed PASS here: `test-health125.py` (predecessor harness),
`test-pitgate17.py`.
Newly listed ABSENT-SKIP here: `test-push191.py`,
`test-release96.py` (successor to release95 PASS there),
`test-assets114.py` (successor to assets113 PASS there),
`test-tmpimage116.py` (successor to tmpimage115 PASS there; script+audit landed after turn),
`test-status99.py` (successor to status98 PASS there; script landed after turn).
Not in this run list (in HEALTH125, no claim here): `test-health123.py`,
`test-push189.py`, `test-stockready17.py`, `test-release95.py`,
`test-assets113.py`, `test-tmpimage115.py`, `test-status98.py`.

In-flight state changes since HEALTH125: HEAD `010b8177d0ba24b3c1a23accaa5e1540a7774f51` HEALTH125 start/prerun/turns/end →
`977939417929662d845c80a97eacc12ce922d913` HEALTH126 start/prerun/turns/end;
STATUS99 script ABSENT at turn, PRESENT 15988 B at end + audit PRESENT 42598 B (successor to STATUS98 PASS-there);
RELEASE96 script still ABSENT, ABSENT-SKIP, audit PRESENT 28462 B (successor to RELEASE95 PASS-there);
HANGSYNTH89 script PRESENT 11167 B executed PASS (ABSENT-SKIP there), root audit still ABSENT, acpi audit PRESENT 73824 B;
ASSETS114 script+audit still ABSENT, ABSENT-SKIP (successor to ASSETS113 PASS-there);
TMPIMAGE116 script ABSENT at turn, PRESENT 5227 B at end + audit PRESENT 20512 B at end (successor to TMPIMAGE115 PASS-there);
PITGATE17 script PRESENT 7509 B + audit PRESENT 8675 B executed PASS (newly listed here);
PUSH191 script+audit still ABSENT, ABSENT-SKIP (successor to PUSH190 PASS-there and here);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health126.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`977939417929662d845c80a97eacc12ce922d913`,
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD`,
  `PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 50 checks`,
  `PASS hangsynth89: chain PASS-L5`,
  `seed: flipped count PASS: 12->13 rejected`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-shafix68.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status99.py`,
  `STATUS99-AUDIT.md`, `scripts/test-release96.py`, `RELEASE96-AUDIT.md`,
  `scripts/test-hangsynth89.py`, `HANGSYNTH89-AUDIT.md`, `acpi/HANGSYNTH89-AUDIT.md`,
  `scripts/test-assets114.py`, `ASSETS114-AUDIT.md`,
  `scripts/test-tmpimage116.py`, `TMPIMAGE116-AUDIT.md`,
  `scripts/test-pitgate17.py`, `PITGATE17-AUDIT.md`,
  `scripts/test-push191.py`, `PUSH191-AUDIT.md`,
  `scripts/test-push190.py`, `PUSH190-AUDIT.md`,
  `scripts/test-stocksess18.py`, `STOCKSESS18-AUDIT.md`,
  `scripts/test-health125.py`, `HEALTH125-AUDIT.md`,
  `scripts/test-health124.py`, `HEALTH124-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix68.py`, `SHAFIX68-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health126/` with count token
  flipped (`PASS: 8` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health126-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health126-test-health126.log`).

## Cleanup

Scratch `tmp/phase-health126/` removed at lane end, verified absent
(`logs/phase-health126-cleanup.log`).
Deliverables only: `HEALTH126-AUDIT.md`, `scripts/test-health126.py`,
`logs/phase-health126-*.log`.
