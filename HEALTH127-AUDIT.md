# HEALTH127-AUDIT — harness health snapshot #127 (health126, health125, push191, push192, devsess19, pitgate17, hangsynth90, release96, assets114, tmpimage117, status100, safety1, substitute shafix68; 12 listed, 4 executed PASS listed, 5 executed PASS incl. substitute, 0 FAIL listed, 8 ABSENT at turn)

Lane HEALTH127 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health127/`, removed at end).
Evidence: `logs/phase-health127-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH126-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
Predecessor line quoted for class reference only (HEALTH126 push190):
`PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=010b8177d0ba24b3c1a23accaa5e1540a7774f51`;
predecessor overall `OVERALL PASS (0 fail)` / `OVERALL PASS` there, not this sweep.
Classified TRANSIENT-RACE: 0 this sweep.

NOTE HEALTH127 in-flight state: brief states in-flight
STATUS100/RELEASE96/HANGSYNTH90/ASSETS114/TMPIMAGE117/DEVSESS19/PUSH191
at HEAD `977939417929662d845c80a97eacc12ce922d913` stable per HEALTH126,
likely the listed successors; state at prerun/turn/end below. HEAD at this lane
start: `977939417929662d845c80a97eacc12ce922d913` (brief-noted stable per
HEALTH126; unchanged throughout this sweep, no commit by this lane).

## HEAD (start/prerun/turns/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `977939417929662d845c80a97eacc12ce922d913`.
- HEAD prerun: `977939417929662d845c80a97eacc12ce922d913`
  (`logs/phase-health127-prerun.log` HEAD-start
  `977939417929662d845c80a97eacc12ce922d913`).
- HEAD turns: health126/health125/push191/push192/devsess19/pitgate17/hangsynth90/release96/assets114/tmpimage117/status100/safety1/shafix68 all at
  `977939417929662d845c80a97eacc12ce922d913` (runner HEAD-at-turn captures
  per log; no mid-sweep HEAD move this sweep).
- HEAD end: `977939417929662d845c80a97eacc12ce922d913`
  (`logs/phase-health127-end.log` HEAD-end
  `977939417929662d845c80a97eacc12ce922d913`). HEAD
  start→prerun→(turns)→end:
  `977939417929662d845c80a97eacc12ce922d913` stable.
- ABSENT-SKIP: 8 at turn — `scripts/test-push191.py`,
  `scripts/test-push192.py`, `scripts/test-devsess19.py`,
  `scripts/test-hangsynth90.py`, `scripts/test-release96.py`,
  `scripts/test-assets114.py`, `scripts/test-tmpimage117.py`,
  `scripts/test-status100.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-shafix68.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slot).
- Presence churn prerun→turn→end: release96 script ABSENT at
  prerun/turn (ABSENT-SKIP), PRESENT 15573 B at end (landed after turn);
  all other listed presence/sizes unchanged prerun→end.

## Results (13 table rows: 12 listed, 8 ABSENT-SKIP at turn + 1 substitute; 5 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health126.py | 0 | (none) | logs/phase-health127-test-health126.log |
| scripts/test-health125.py | 0 | (none) | logs/phase-health127-test-health125.log |
| scripts/test-push191.py | ABSENT-SKIP | (not run) | logs/phase-health127-test-push191.log |
| scripts/test-push192.py | ABSENT-SKIP | (not run) | logs/phase-health127-test-push192.log |
| scripts/test-devsess19.py | ABSENT-SKIP | (not run) | logs/phase-health127-test-devsess19.log |
| scripts/test-pitgate17.py | 0 | (none) | logs/phase-health127-test-pitgate17.log |
| scripts/test-hangsynth90.py | ABSENT-SKIP | (not run) | logs/phase-health127-test-hangsynth90.log |
| scripts/test-release96.py | ABSENT-SKIP | (not run) | logs/phase-health127-test-release96.log |
| scripts/test-assets114.py | ABSENT-SKIP | (not run) | logs/phase-health127-test-assets114.log |
| scripts/test-tmpimage117.py | ABSENT-SKIP | (not run) | logs/phase-health127-test-tmpimage117.log |
| scripts/test-status100.py | ABSENT-SKIP | (not run) | logs/phase-health127-test-status100.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health127-test-safety1.log |
| scripts/test-shafix68.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health127-test-shafix68.log |

Per-log overall lines: health126 `PASS`;
health125 `PASS`;
pitgate17 `RESULT PASS: 0 failure(s), 50 checks`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix68 (substitute) `PASS`. No Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL tokens inside predecessor health126/health125/shafix68 logs).
Push remote-eq-HEAD lines this sweep: none —
push191/push192 ABSENT-SKIP at turn, not run.
Predecessor push190 line (HEALTH126, for TRANSIENT-RACE class reference):
`PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=010b8177d0ba24b3c1a23accaa5e1540a7774f51`.

FAIL classification:

- FAIL-STATE: 0 — no executed harness failed; one run each, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push191/push192 ABSENT-SKIP at turn, per brief push remote-eq-HEAD lag = TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 8 — `scripts/test-push191.py`, `scripts/test-push192.py`,
  `scripts/test-devsess19.py`, `scripts/test-hangsynth90.py`,
  `scripts/test-release96.py`, `scripts/test-assets114.py`,
  `scripts/test-tmpimage117.py`, `scripts/test-status100.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute shafix68 PASS, run once.
- `scripts/test-health126.py` — PASS rc0: script PRESENT 3077 B at prerun/turn/end; `HEALTH126-AUDIT.md` PRESENT 16628 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 8->9 rejected`. Prior HEAD `010b8177d0ba24b3c1a23accaa5e1540a7774f51` in that audit.
- `scripts/test-health125.py` — PASS rc0: script PRESENT 3341 B at prerun/turn/end; `HEALTH125-AUDIT.md` PRESENT 19081 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 12->13 rejected`. Prior HEAD `734e6ab1271e2e0bb0a49171027612666fdbaa8d` cited there.
- `scripts/test-push191.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH191-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-push192.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH192-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-devsess19.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `DEVSESS19-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-pitgate17.py` — PASS rc0: script PRESENT 7509 B at prerun/turn/end (run once); `PITGATE17-AUDIT.md` PRESENT 8675 B at prerun/end; `RESULT PASS: 0 failure(s), 50 checks`.
- `scripts/test-hangsynth90.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `HANGSYNTH90-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH90-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release96.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 15573 B at end (landed after turn, not run); `RELEASE96-AUDIT.md` PRESENT 28462 B at prerun/end.
- `scripts/test-assets114.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS114-AUDIT.md` ABSENT at prerun/end.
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
- RELEASE96 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release96.py` ABSENT at prerun/turn, PRESENT 15573 B at end (landed after turn, not run); `RELEASE96-AUDIT.md` PRESENT 28462 B at prerun/end.
- HANGSYNTH90 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth90.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH90-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH90-AUDIT.md` ABSENT at prerun/end.
- ASSETS114 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets114.py` ABSENT at prerun/turn/end (not run); `ASSETS114-AUDIT.md` ABSENT at prerun/end.
- TMPIMAGE117 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage117.py` ABSENT at prerun/turn/end (not run); `TMPIMAGE117-AUDIT.md` ABSENT at prerun/end.
- DEVSESS19 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-devsess19.py` ABSENT at prerun/turn/end (not run); `DEVSESS19-AUDIT.md` ABSENT at prerun/end.
- PUSH191 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push191.py` ABSENT at prerun/turn/end (not run); `PUSH191-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS100/RELEASE96/HANGSYNTH90/ASSETS114/TMPIMAGE117/DEVSESS19/PUSH191 — state above each (HEAD `977939417929662d845c80a97eacc12ce922d913` per HEALTH126 end → HEALTH127 start/prerun/turns/end `977939417929662d845c80a97eacc12ce922d913`).

## Summary counts

- PASS: 5
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 8
- TOTAL: 13

TOTAL 13 = 12 listed (4 present executed PASS, 8 ABSENT-SKIP at turn, 0 FAIL)
+ 1 substitute row `scripts/test-shafix68.py` PASS run once;
5 executed runs, 0 FAIL among them.
PASS 5 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 8 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH126 (PASS8/ABSENT5-push191,release96,assets114,tmpimage116,status99)

HEALTH126 was PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13 at HEAD start/prerun/turns/end
`977939417929662d845c80a97eacc12ce922d913` (5 ABSENT-SKIP at turn push191/release96/assets114/tmpimage116/status99; substitute shafix68
PASS extra row run once).
HEALTH127 is PASS: 5, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 8, TOTAL: 13, HEAD start/prerun/turns/end
`977939417929662d845c80a97eacc12ce922d913` (stable per HEALTH126, unchanged;
8 ABSENT-SKIP at turn push191/push192/devsess19/hangsynth90/release96/assets114/tmpimage117/status100; substitute shafix68
PASS extra row run once).
Delta vs HEALTH126 = PASS -3, FAIL-STATE 0, TRANSIENT-RACE 0,
ABSENT +3, TOTAL 0
(HEALTH126 TOTAL 13 incl. 1 substitute extra row shafix68, 12 listed;
HEALTH127 TOTAL 13 incl. 1 substitute extra row shafix68, 12 listed;
listed present 7→4 at turn, listed PASS 7→4, listed FAIL 0→0).

Overlap PASS→PASS both sweeps (listed): `test-health125.py`,
`test-pitgate17.py`, `test-safety1.py`.
Newly listed PASS here: `test-health126.py` (predecessor harness).
Still ABSENT-SKIP both sweeps: `test-push191.py`,
`test-release96.py`, `test-assets114.py`.
Newly listed ABSENT-SKIP here: `test-push192.py` (successor to push191 ABSENT there),
`test-devsess19.py`, `test-hangsynth90.py` (successor to hangsynth89 PASS there),
`test-tmpimage117.py` (successor to tmpimage116 ABSENT there),
`test-status100.py` (successor to status99 ABSENT there).
Not in this run list (in HEALTH126, no claim here): `test-health124.py`,
`test-push190.py`, `test-stocksess18.py`, `test-hangsynth89.py`,
`test-tmpimage116.py`, `test-status99.py`.

In-flight state changes since HEALTH126: HEAD `977939417929662d845c80a97eacc12ce922d913` HEALTH126 start/prerun/turns/end →
`977939417929662d845c80a97eacc12ce922d913` HEALTH127 start/prerun/turns/end (stable);
STATUS100 script+audit still ABSENT, ABSENT-SKIP (successor to STATUS99 ABSENT-there, script PRESENT 15988 B at HEALTH126 end, audit PRESENT 42598 B there);
RELEASE96 script ABSENT at turn, PRESENT 15573 B at end (landed after turn, not run), ABSENT-SKIP, audit PRESENT 28462 B (unchanged);
HANGSYNTH90 script+audit still ABSENT, ABSENT-SKIP (successor to HANGSYNTH89 PASS-there script PRESENT 11167 B, acpi audit PRESENT 73824 B there);
ASSETS114 script+audit still ABSENT, ABSENT-SKIP (unchanged);
TMPIMAGE117 script+audit still ABSENT, ABSENT-SKIP (successor to TMPIMAGE116 ABSENT-there at turn, script PRESENT 5227 B + audit PRESENT 20512 B at HEALTH126 end);
DEVSESS19 script+audit ABSENT, ABSENT-SKIP (newly listed here);
PUSH191 script+audit still ABSENT, ABSENT-SKIP (successor to PUSH190 PASS-there);
PUSH192 script+audit ABSENT, ABSENT-SKIP (newly listed here, not in brief in-flight set);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health127.py` (stdlib): asserts count tokens
  (`PASS: 5`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 8`, `TOTAL: 13`), HEAD SHAs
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
  `seed: flipped count PASS: 8->9 rejected`,
  `seed: flipped count PASS: 12->13 rejected`,
  `seed: flipped token RELEASE90->RELEASEXX rejected`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-shafix68.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status100.py`,
  `STATUS100-AUDIT.md`, `scripts/test-release96.py`, `RELEASE96-AUDIT.md`,
  `scripts/test-hangsynth90.py`, `HANGSYNTH90-AUDIT.md`, `acpi/HANGSYNTH90-AUDIT.md`,
  `scripts/test-assets114.py`, `ASSETS114-AUDIT.md`,
  `scripts/test-tmpimage117.py`, `TMPIMAGE117-AUDIT.md`,
  `scripts/test-devsess19.py`, `DEVSESS19-AUDIT.md`,
  `scripts/test-push191.py`, `PUSH191-AUDIT.md`,
  `scripts/test-push192.py`, `PUSH192-AUDIT.md`,
  `scripts/test-pitgate17.py`, `PITGATE17-AUDIT.md`,
  `scripts/test-health126.py`, `HEALTH126-AUDIT.md`,
  `scripts/test-health125.py`, `HEALTH125-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix68.py`, `SHAFIX68-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health127/` with count token
  flipped (`PASS: 5` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health127-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health127-test-health127.log`).

## Cleanup

Scratch `tmp/phase-health127/` removed at lane end, verified absent
(`logs/phase-health127-cleanup.log`).
Deliverables only: `HEALTH127-AUDIT.md`, `scripts/test-health127.py`,
`logs/phase-health127-*.log`.
