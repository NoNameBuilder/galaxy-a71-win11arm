# HEALTH128-AUDIT — harness health snapshot #128 (health127, health126, push191, push192, devsess19, photorec16, hangsynth90, release97, assets115, tmpimage117, status100, safety1, substitute shafix68; 12 listed, 4 executed PASS listed, 1 executed FAIL listed, 5 executed PASS incl. substitute, 7 ABSENT at turn)

Lane HEALTH128 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health128/`, removed at end).
Evidence: `logs/phase-health128-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH127-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
push191/push192 ABSENT-SKIP at turn (not run, no remote-eq-HEAD line at turn).
Predecessor line quoted for class reference only (HEALTH127 push190 reference):
`PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=010b8177d0ba24b3c1a23accaa5e1540a7774f51`;
predecessor overall `OVERALL PASS (0 fail)` / `OVERALL PASS` there, not this sweep.
Classified TRANSIENT-RACE: 0 this sweep.

NOTE HEALTH128 in-flight state: brief states in-flight
STATUS100/RELEASE97/HANGSYNTH90/ASSETS115/TMPIMAGE117/DEVSESS19/PUSH191
at HEAD `977939417929662d845c80a97eacc12ce922d913` stable per HEALTH127,
likely the listed successors; state at prerun/turn/end below. HEAD at this lane
start: `977939417929662d845c80a97eacc12ce922d913` (brief-noted stable per
HEALTH127; unchanged throughout this sweep, no commit by this lane).

## HEAD (start/prerun/turns/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `977939417929662d845c80a97eacc12ce922d913`.
- HEAD prerun: `977939417929662d845c80a97eacc12ce922d913`
  (`logs/phase-health128-prerun.log` HEAD-start
  `977939417929662d845c80a97eacc12ce922d913`).
- HEAD turns: health127/health126/push191/push192/devsess19/photorec16/hangsynth90/release97/assets115/tmpimage117/status100/safety1/shafix68 all at
  `977939417929662d845c80a97eacc12ce922d913` (runner HEAD-at-turn captures
  per log; no mid-sweep HEAD move this sweep).
- HEAD end: `977939417929662d845c80a97eacc12ce922d913`
  (`logs/phase-health128-end.log` HEAD-end
  `977939417929662d845c80a97eacc12ce922d913`). HEAD
  start→prerun→(turns)→end:
  `977939417929662d845c80a97eacc12ce922d913` stable.
- ABSENT-SKIP: 7 at turn — `scripts/test-push191.py`,
  `scripts/test-push192.py`, `scripts/test-devsess19.py`,
  `scripts/test-release97.py`, `scripts/test-assets115.py`,
  `scripts/test-tmpimage117.py`, `scripts/test-status100.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-shafix68.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slot).
- Presence churn prerun→turn→end: none — all listed
  presence/sizes unchanged prerun→end (`logs/phase-health128-prerun.log`
  vs `logs/phase-health128-end.log`).

## Results (13 table rows: 12 listed, 7 ABSENT-SKIP at turn + 1 substitute; 6 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health127.py | 0 | (none) | logs/phase-health128-test-health127.log |
| scripts/test-health126.py | 0 | (none) | logs/phase-health128-test-health126.log |
| scripts/test-push191.py | ABSENT-SKIP | (not run) | logs/phase-health128-test-push191.log |
| scripts/test-push192.py | ABSENT-SKIP | (not run) | logs/phase-health128-test-push192.log |
| scripts/test-devsess19.py | ABSENT-SKIP | (not run) | logs/phase-health128-test-devsess19.log |
| scripts/test-photorec16.py | 0 | (none) | logs/phase-health128-test-photorec16.log |
| scripts/test-hangsynth90.py | 1 | live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale; live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale; live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51 | logs/phase-health128-test-hangsynth90.log |
| scripts/test-release97.py | ABSENT-SKIP | (not run) | logs/phase-health128-test-release97.log |
| scripts/test-assets115.py | ABSENT-SKIP | (not run) | logs/phase-health128-test-assets115.log |
| scripts/test-tmpimage117.py | ABSENT-SKIP | (not run) | logs/phase-health128-test-tmpimage117.log |
| scripts/test-status100.py | ABSENT-SKIP | (not run) | logs/phase-health128-test-status100.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health128-test-safety1.log |
| scripts/test-shafix68.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health128-test-shafix68.log |

Per-log overall lines: health127 `PASS`;
health126 `PASS`;
photorec16 `RESULT passes=79 fails=0 scratch_absent=True` / `OVERALL PASS`;
hangsynth90 `FAIL` (3 fail asserts verbatim above);
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix68 (substitute) `PASS`. No Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL tokens inside predecessor health127/health126/shafix68 logs).
Traceback count: 0.
Push remote-eq-HEAD lines this sweep: none —
push191/push192 ABSENT-SKIP at turn, not run.
Predecessor push190 line (HEALTH127, for TRANSIENT-RACE class reference):
`PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=010b8177d0ba24b3c1a23accaa5e1540a7774f51`.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-hangsynth90.py` rc1, one run, no retry:
  `live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`;
  `live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`;
  `live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51`.
- TRANSIENT-RACE: 0 — no occurrence; push191/push192 ABSENT-SKIP at turn, per brief push remote-eq-HEAD lag = TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 7 — `scripts/test-push191.py`, `scripts/test-push192.py`,
  `scripts/test-devsess19.py`, `scripts/test-release97.py`,
  `scripts/test-assets115.py`, `scripts/test-tmpimage117.py`,
  `scripts/test-status100.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute shafix68 PASS, run once.
- `scripts/test-health127.py` — PASS rc0: script PRESENT 3140 B at prerun/turn/end; `HEALTH127-AUDIT.md` PRESENT 16779 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 5->6 rejected`. Prior HEAD `010b8177d0ba24b3c1a23accaa5e1540a7774f51` and `734e6ab1271e2e0bb0a49171027612666fdbaa8d` cited there.
- `scripts/test-health126.py` — PASS rc0: script PRESENT 3077 B at prerun/turn/end; `HEALTH126-AUDIT.md` PRESENT 16628 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 8->9 rejected`.
- `scripts/test-push191.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH191-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-push192.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH192-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-devsess19.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `DEVSESS19-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-photorec16.py` — PASS rc0: script PRESENT 6976 B at prerun/turn/end (run once); `PHOTOREC16-AUDIT.md` PRESENT 12183 B at prerun/end; `RESULT passes=79 fails=0 scratch_absent=True`; `OVERALL PASS`.
- `scripts/test-hangsynth90.py` — FAIL rc1: script PRESENT 12637 B at prerun/turn/end (run once, no retry); `HANGSYNTH90-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH90-AUDIT.md` PRESENT 86388 B at prerun/end; fails verbatim in FAIL-STATE above.
- `scripts/test-release97.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `RELEASE97-AUDIT.md` ABSENT at prerun/end. Predecessor `scripts/test-release96.py` PRESENT 15573 B and `RELEASE96-AUDIT.md` PRESENT 28462 B at prerun/end (not in this run list).
- `scripts/test-assets115.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS115-AUDIT.md` ABSENT at prerun/end. Predecessor `scripts/test-assets114.py` PRESENT 15439 B and `ASSETS114-AUDIT.md` PRESENT 26824 B at prerun/end (not in this run list).
- `scripts/test-tmpimage117.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `TMPIMAGE117-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-status100.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS100-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix68.py` — PASS rc0 substitute: script PRESENT 2395 B at prerun/turn/end; `SHAFIX68-AUDIT.md` PRESENT 7884 B at prerun/end; run once only; seed line `ok   seed: flipped token RELEASE90->RELEASEXX rejected`.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS100 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status100.py` ABSENT at prerun/turn/end (not run); `STATUS100-AUDIT.md` ABSENT at prerun/end.
- RELEASE97 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release97.py` ABSENT at prerun/turn/end (not run); `RELEASE97-AUDIT.md` ABSENT at prerun/end.
- HANGSYNTH90 — in flight per brief, listed here FAIL rc1:
  `scripts/test-hangsynth90.py` PRESENT 12637 B at prerun/turn/end (run once, FAIL); `HANGSYNTH90-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH90-AUDIT.md` PRESENT 86388 B at prerun/end.
- ASSETS115 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets115.py` ABSENT at prerun/turn/end (not run); `ASSETS115-AUDIT.md` ABSENT at prerun/end.
- TMPIMAGE117 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage117.py` ABSENT at prerun/turn/end (not run); `TMPIMAGE117-AUDIT.md` ABSENT at prerun/end.
- DEVSESS19 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-devsess19.py` ABSENT at prerun/turn/end (not run); `DEVSESS19-AUDIT.md` ABSENT at prerun/end.
- PUSH191 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push191.py` ABSENT at prerun/turn/end (not run); `PUSH191-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS100/RELEASE97/HANGSYNTH90/ASSETS115/TMPIMAGE117/DEVSESS19/PUSH191 — state above each (HEAD `977939417929662d845c80a97eacc12ce922d913` per HEALTH127 end → HEALTH128 start/prerun/turns/end `977939417929662d845c80a97eacc12ce922d913`).

## Summary counts

- PASS: 5
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 7
- TOTAL: 13

TOTAL 13 = 12 listed (4 present executed PASS, 1 present executed FAIL, 7 ABSENT-SKIP at turn, 0 other)
+ 1 substitute row `scripts/test-shafix68.py` PASS run once;
6 executed runs, 1 FAIL among them.
PASS 5 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 7 = 13.

FAIL harnesses (1): scripts/test-hangsynth90.py

## Delta vs HEALTH127 (PASS5/ABSENT8)

HEALTH127 was PASS: 5, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 8, TOTAL: 13 at HEAD start/prerun/turns/end
`977939417929662d845c80a97eacc12ce922d913` (8 ABSENT-SKIP at turn push191/push192/devsess19/hangsynth90/release96/assets114/tmpimage117/status100; substitute shafix68
PASS extra row run once).
HEALTH128 is PASS: 5, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 7, TOTAL: 13, HEAD start/prerun/turns/end
`977939417929662d845c80a97eacc12ce922d913` (stable per HEALTH127, unchanged;
7 ABSENT-SKIP at turn push191/push192/devsess19/release97/assets115/tmpimage117/status100; 1 FAIL hangsynth90; substitute shafix68
PASS extra row run once).
Delta vs HEALTH127 = PASS 0, FAIL-STATE +1, TRANSIENT-RACE 0,
ABSENT -1, TOTAL 0
(HEALTH127 TOTAL 13 incl. 1 substitute extra row shafix68, 12 listed;
HEALTH128 TOTAL 13 incl. 1 substitute extra row shafix68, 12 listed;
listed present 4→5 at turn, listed PASS 4→4, listed FAIL 0→1).

Overlap PASS→PASS both sweeps (listed): `test-health126.py`,
`test-safety1.py`.
Newly listed PASS here: `test-health127.py` (predecessor harness),
`test-photorec16.py`.
Still ABSENT-SKIP both sweeps: `test-push191.py`, `test-push192.py`,
`test-devsess19.py`, `test-tmpimage117.py`, `test-status100.py`.
Newly listed ABSENT-SKIP here: `test-release97.py` (successor to release96 ABSENT at turn there),
`test-assets115.py` (successor to assets114 ABSENT there).
Now present FAIL here (ABSENT-SKIP there): `test-hangsynth90.py`.
Not in this run list (in HEALTH127, no claim here): `test-health125.py`,
`scripts/test-pitgate17.py`, `scripts/test-release96.py`,
`scripts/test-assets114.py`.

In-flight state changes since HEALTH127: HEAD `977939417929662d845c80a97eacc12ce922d913` HEALTH127 start/prerun/turns/end →
`977939417929662d845c80a97eacc12ce922d913` HEALTH128 start/prerun/turns/end (stable);
STATUS100 script+audit still ABSENT, ABSENT-SKIP;
RELEASE97 script+audit ABSENT, ABSENT-SKIP (successor to RELEASE96 ABSENT-at-turn-there, script PRESENT 15573 B + audit PRESENT 28462 B at HEALTH128 prerun/end);
HANGSYNTH90 script PRESENT 12637 B now, FAIL rc1 (was ABSENT-SKIP there; root audit still ABSENT, `acpi/HANGSYNTH90-AUDIT.md` PRESENT 86388 B now, was ABSENT there);
ASSETS115 script+audit ABSENT, ABSENT-SKIP (successor to ASSETS114 ABSENT-there, script PRESENT 15439 B + audit PRESENT 26824 B at HEALTH128 prerun/end);
TMPIMAGE117 script+audit still ABSENT, ABSENT-SKIP;
DEVSESS19 script+audit still ABSENT, ABSENT-SKIP;
PUSH191 script+audit still ABSENT, ABSENT-SKIP;
PUSH192 script+audit still ABSENT, ABSENT-SKIP (not in brief in-flight set);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health128.py` (stdlib): asserts count tokens
  (`PASS: 5`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 7`, `TOTAL: 13`), HEAD SHAs
  (`977939417929662d845c80a97eacc12ce922d913`,
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-hangsynth90.py`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD`,
  `PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT passes=79 fails=0 scratch_absent=True`,
  `live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`,
  `live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`,
  `live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `seed: flipped count PASS: 5->6 rejected`,
  `seed: flipped count PASS: 8->9 rejected`,
  `seed: flipped token RELEASE90->RELEASEXX rejected`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-shafix68.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status100.py`,
  `STATUS100-AUDIT.md`, `scripts/test-release97.py`, `RELEASE97-AUDIT.md`,
  `scripts/test-hangsynth90.py`, `HANGSYNTH90-AUDIT.md`, `acpi/HANGSYNTH90-AUDIT.md`,
  `scripts/test-assets115.py`, `ASSETS115-AUDIT.md`,
  `scripts/test-tmpimage117.py`, `TMPIMAGE117-AUDIT.md`,
  `scripts/test-devsess19.py`, `DEVSESS19-AUDIT.md`,
  `scripts/test-push191.py`, `PUSH191-AUDIT.md`,
  `scripts/test-push192.py`, `PUSH192-AUDIT.md`,
  `scripts/test-photorec16.py`, `PHOTOREC16-AUDIT.md`,
  `scripts/test-health127.py`, `HEALTH127-AUDIT.md`,
  `scripts/test-health126.py`, `HEALTH126-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix68.py`, `SHAFIX68-AUDIT.md`,
  `scripts/test-release96.py`, `RELEASE96-AUDIT.md`,
  `scripts/test-assets114.py`, `ASSETS114-AUDIT.md`,
  `scripts/test-pitgate17.py`, `scripts/test-health125.py`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health128/` with count token
  flipped (`PASS: 5` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health128-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health128-test-health128.log`).

## Cleanup

Scratch `tmp/phase-health128/` removed at lane end, verified absent
(`logs/phase-health128-cleanup.log`).
Deliverables only: `HEALTH128-AUDIT.md`, `scripts/test-health128.py`,
`logs/phase-health128-*.log`.
