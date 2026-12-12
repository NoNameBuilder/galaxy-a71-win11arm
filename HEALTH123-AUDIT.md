# HEALTH123-AUDIT — harness health snapshot #123 (health122, health121, push188, push189, devsess18, pitgate16, hangsynth87, release93, assets111, tmpimage113, status96, safety1, substitute stockready2; 12 listed, 6 executed PASS listed, 7 executed PASS incl. substitute, 6 ABSENT at turn)

Lane HEALTH123 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health123/`, removed at end).
Evidence: `logs/phase-health123-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH122-AUDIT.md` — OBSOLETE-BY-DESIGN set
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

NOTE HEALTH123 in-flight state: brief states in-flight
STATUS96/RELEASE93/HANGSYNTH87/ASSETS111/TMPIMAGE113/DEVSESS18/PUSH188
at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` per HEALTH122 end, likely PUSH188;
state at prerun/turn/end below. HEAD at this lane start:
`bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, stable start→prerun→turns→end.

## HEAD (start/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (brief-noted HEAD
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` per HEALTH122 end, likely PUSH188; no commit by
  this lane).
- HEAD prerun/turns: `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`
  (`logs/phase-health123-prerun.log` HEAD-start
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`; runner HEAD-at-turn captures
  same at every turn).
- HEAD end: `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`
  (`logs/phase-health123-end.log` HEAD-end
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`). HEAD stable
  start→prerun→turns→end.
- ABSENT-SKIP: 6 at turn — `scripts/test-push189.py`,
  `scripts/test-devsess18.py`, `scripts/test-hangsynth87.py`,
  `scripts/test-assets111.py`, `scripts/test-tmpimage113.py`,
  `scripts/test-status96.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-stockready2.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slots).
- Presence churn prerun→turn→end: devsess18, hangsynth87, tmpimage113,
  status96 scripts ABSENT at prerun/turn, PRESENT at end capture
  (in-flight landing mid-sweep, not rerun — no retry); push189, assets111
  ABSENT at prerun/turn/end. All other listed present unchanged.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn + 1 substitute; 7 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health122.py | 0 | (none) | logs/phase-health123-test-health122.log |
| scripts/test-health121.py | 0 | (none) | logs/phase-health123-test-health121.log |
| scripts/test-push188.py | 0 | (none) | logs/phase-health123-test-push188.log |
| scripts/test-push189.py | ABSENT-SKIP | (not run) | logs/phase-health123-test-push189.log |
| scripts/test-devsess18.py | ABSENT-SKIP | (not run) | logs/phase-health123-test-devsess18.log |
| scripts/test-pitgate16.py | 0 | (none) | logs/phase-health123-test-pitgate16.log |
| scripts/test-hangsynth87.py | ABSENT-SKIP | (not run) | logs/phase-health123-test-hangsynth87.log |
| scripts/test-release93.py | 0 | (none) | logs/phase-health123-test-release93.log |
| scripts/test-assets111.py | ABSENT-SKIP | (not run) | logs/phase-health123-test-assets111.log |
| scripts/test-tmpimage113.py | ABSENT-SKIP | (not run) | logs/phase-health123-test-tmpimage113.log |
| scripts/test-status96.py | ABSENT-SKIP | (not run) | logs/phase-health123-test-status96.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health123-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health123-test-stockready2.log |

Per-log overall lines: health122 `PASS`;
health121 `PASS`;
push188 `OVERALL PASS (0 fail)`;
pitgate16 `RESULT PASS: 0 failure(s), 50 checks`;
release93 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No FAIL assert lines, no Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL-STATE token inside health122/health121 logs).
Push remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=bab4323c622dc8e8413d3308c8aab2bbf9b2e344 HEAD=bab4323c622dc8e8413d3308c8aab2bbf9b2e344 COMMIT=bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (push188).

FAIL classification:

- FAIL-STATE: 0 (no rc1 executed run; no retry).
- TRANSIENT-RACE: 0 — no occurrence; push188 PASS remote-eq-HEAD
  equal at turn, per brief push remote-eq-HEAD lag =
  TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 6 — `scripts/test-push189.py`,
  `scripts/test-devsess18.py`, `scripts/test-hangsynth87.py`,
  `scripts/test-assets111.py`, `scripts/test-tmpimage113.py`,
  `scripts/test-status96.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute stockready2 PASS, run once.
- `scripts/test-health122.py` — PASS rc0: script PRESENT 3063 B at prerun/turn/end; `HEALTH122-AUDIT.md` PRESENT 16358 B at prerun/end; `PASS`. Prior HEAD in that audit: `d89975f1b3abdb7c7eabf63c33137f122be85991`, final there `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`.
- `scripts/test-health121.py` — PASS rc0: script PRESENT 3082 B at prerun/turn/end; `HEALTH121-AUDIT.md` PRESENT 16072 B at prerun/end; `PASS`.
- `scripts/test-push188.py` — PASS rc0: script PRESENT 10121 B at prerun/turn/end (run once); `PUSH188-AUDIT.md` PRESENT 4179 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push189.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH189-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-devsess18.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 3949 B at end (not run at turn, in-flight landing mid-sweep, no rerun); `DEVSESS18-AUDIT.md` PRESENT 16930 B at prerun/end.
- `scripts/test-pitgate16.py` — PASS rc0: script PRESENT 7412 B at prerun/turn/end (run once); `PITGATE16-AUDIT.md` PRESENT 8785 B at prerun/end; `RESULT PASS: 0 failure(s), 50 checks`.
- `scripts/test-hangsynth87.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 9572 B at end (not run at turn); `HANGSYNTH87-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH87-AUDIT.md` ABSENT at prerun, PRESENT 95427 B at end.
- `scripts/test-release93.py` — PASS rc0: script PRESENT 15287 B at prerun/turn/end (run once); `RELEASE93-AUDIT.md` PRESENT 27626 B at prerun/end; `RESULT PASS`.
- `scripts/test-assets111.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS111-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-tmpimage113.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 4898 B at end (not run at turn); `TMPIMAGE113-AUDIT.md` ABSENT at prerun, PRESENT 19977 B at end.
- `scripts/test-status96.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 15471 B at end (not run at turn); `STATUS96-AUDIT.md` PRESENT 44685 B at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS96 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status96.py` ABSENT at prerun/turn, PRESENT 15471 B at end (not run at turn); `STATUS96-AUDIT.md` PRESENT 44685 B at prerun/end.
- RELEASE93 — in flight per brief, listed here executed PASS:
  `scripts/test-release93.py` PRESENT 15287 B at prerun/turn/end (run once PASS rc0); `RELEASE93-AUDIT.md` PRESENT 27626 B at prerun/end.
- HANGSYNTH87 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-hangsynth87.py` ABSENT at prerun/turn, PRESENT 9572 B at end (not run at turn); `HANGSYNTH87-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH87-AUDIT.md` ABSENT at prerun, PRESENT 95427 B at end.
- ASSETS111 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets111.py` ABSENT at prerun/turn/end (not run); `ASSETS111-AUDIT.md` ABSENT at prerun/end.
- TMPIMAGE113 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-tmpimage113.py` ABSENT at prerun/turn, PRESENT 4898 B at end (not run at turn); `TMPIMAGE113-AUDIT.md` ABSENT at prerun, PRESENT 19977 B at end.
- DEVSESS18 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-devsess18.py` ABSENT at prerun/turn, PRESENT 3949 B at end (not run at turn); `DEVSESS18-AUDIT.md` PRESENT 16930 B at prerun/end.
- PUSH188 — in flight per brief, listed here executed PASS:
  `scripts/test-push188.py` PRESENT 10121 B at prerun/turn/end (run once PASS rc0); `PUSH188-AUDIT.md` PRESENT 4179 B at prerun/end.
- PUSH189 — listed here ABSENT-SKIP (not in brief in-flight set):
  `scripts/test-push189.py` ABSENT at prerun/turn/end (not run); `PUSH189-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS96/RELEASE93/HANGSYNTH87/ASSETS111/TMPIMAGE113/DEVSESS18/PUSH188 — state above each (HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` per HEALTH122 end → HEALTH123 start/prerun/turns/end `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`).

## Summary counts

- PASS: 7
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 6
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS + 6 ABSENT-SKIP at turn)
+ 1 substitute row `scripts/test-stockready2.py` PASS run once;
7 executed runs, 0 FAIL among them.
PASS 7 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 6 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH122 (PASS10/ABSENT3-push188,release93,assets111)

HEALTH122 was PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13 at HEAD start/prerun/turns/end-capture
`d89975f1b3abdb7c7eabf63c33137f122be85991` → final (cleanup)
`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (3 ABSENT-SKIP at turn
push188/release93/assets111; substitute stockready2
PASS extra row run once).
HEALTH123 is PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13, HEAD start/prerun/turns/end
`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (6 ABSENT-SKIP at turn push189/devsess18/hangsynth87/assets111/tmpimage113/status96; substitute stockready2
PASS extra row run once).
Delta vs HEALTH122 = PASS -3, FAIL-STATE 0, TRANSIENT-RACE 0,
ABSENT +3, TOTAL 0
(HEALTH122 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
HEALTH123 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
listed present 9→6 at turn, listed PASS 9→6, listed FAIL 0→0).

Overlap PASS→PASS both sweeps (listed): `test-health121.py`,
`test-pitgate16.py`, `test-safety1.py`;
`test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT→PASS here: `test-push188.py`, `test-release93.py` (ABSENT-SKIP at turn in HEALTH122, now listed PASS).
Newly listed PASS here: `test-health122.py` (predecessor harness).
Newly listed FAIL here: none.
Newly listed ABSENT-SKIP here: `test-push189.py`, `test-devsess18.py`,
`test-hangsynth87.py` (successor to hangsynth86 PASS there),
`test-tmpimage113.py` (successor to tmpimage112 PASS there),
`test-status96.py` (successor to status95 PASS there);
`test-assets111.py` still ABSENT-SKIP (ABSENT-SKIP there too).
Not in this run list (in HEALTH122, no claim here): `test-health120.py`,
`test-push187.py`, `test-stocksess17.py`, `test-hangsynth86.py`,
`test-tmpimage112.py`, `test-status95.py`.

In-flight state changes since HEALTH122: HEAD `d89975f1b3abdb7c7eabf63c33137f122be85991` HEALTH122 start/prerun/turns/end-capture →
`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` HEALTH123 start/prerun/turns/end;
STATUS96 script ABSENT at turn, PRESENT 15471 B at end + audit PRESENT 44685 B (successor to STATUS95 PASS there);
RELEASE93 script PRESENT 15287 B + audit PRESENT 27626 B executed PASS (ABSENT-SKIP there);
HANGSYNTH87 script ABSENT at turn, PRESENT 9572 B at end, root audit still ABSENT, acpi audit ABSENT prerun→PRESENT 95427 B at end (successor to HANGSYNTH86 PASS there);
ASSETS111 script+audit still ABSENT, ABSENT-SKIP (ABSENT-SKIP there);
TMPIMAGE113 script ABSENT at turn, PRESENT 4898 B at end + audit ABSENT prerun→PRESENT 19977 B at end (successor to TMPIMAGE112 PASS there);
DEVSESS18 script ABSENT at turn, PRESENT 3949 B at end + audit PRESENT 16930 B (newly listed here);
PUSH188 script PRESENT 10121 B + audit PRESENT 4179 B executed PASS (ABSENT-SKIP there), likely PUSH188 per brief at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health123.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHA
  (`bab4323c622dc8e8413d3308c8aab2bbf9b2e344`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD`,
  `PASS remote-eq-HEAD remote=bab4323c622dc8e8413d3308c8aab2bbf9b2e344 HEAD=bab4323c622dc8e8413d3308c8aab2bbf9b2e344 COMMIT=bab4323c622dc8e8413d3308c8aab2bbf9b2e344`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 50 checks`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status96.py`,
  `STATUS96-AUDIT.md`, `scripts/test-release93.py`, `RELEASE93-AUDIT.md`,
  `scripts/test-hangsynth87.py`, `HANGSYNTH87-AUDIT.md`, `acpi/HANGSYNTH87-AUDIT.md`,
  `scripts/test-assets111.py`, `ASSETS111-AUDIT.md`,
  `scripts/test-tmpimage113.py`, `TMPIMAGE113-AUDIT.md`,
  `scripts/test-devsess18.py`, `DEVSESS18-AUDIT.md`,
  `scripts/test-push188.py`, `PUSH188-AUDIT.md`,
  `scripts/test-push189.py`, `PUSH189-AUDIT.md`,
  `scripts/test-pitgate16.py`, `PITGATE16-AUDIT.md`,
  `scripts/test-health122.py`, `HEALTH122-AUDIT.md`,
  `scripts/test-health121.py`, `HEALTH121-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health123/` with count token
  flipped (`PASS: 7` → `PASS: 8`) must FAIL rc1
  (`logs/phase-health123-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health123-test-health123.log`).

## Cleanup

Scratch `tmp/phase-health123/` removed at lane end, verified absent
(`logs/phase-health123-cleanup.log`).
Deliverables only: `HEALTH123-AUDIT.md`, `scripts/test-health123.py`,
`logs/phase-health123-*.log`.
