# HEALTH122-AUDIT — harness health snapshot #122 (health121, health120, push187, push188, pitgate16, stocksess17, hangsynth86, release93, assets111, tmpimage112, status95, safety1, substitute stockready2; 12 listed, 9 executed PASS listed, 10 executed PASS incl. substitute, 3 ABSENT at turn)

Lane HEALTH122 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health122/`, removed at end).
Evidence: `logs/phase-health122-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH121-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
push187 PASS with remote-eq-HEAD equal at turn (quoted below);
push188 ABSENT-SKIP at turn (not run). Classified TRANSIENT-RACE: 0.

NOTE HEALTH122 in-flight state: brief states in-flight
STATUS95/RELEASE93/HANGSYNTH86/ASSETS111/TMPIMAGE112/PITGATE16/PUSH188
at HEAD `d89975f1b3abdb7c7eabf63c33137f122be85991` stable per HEALTH121;
state at prerun/turn/end below. HEAD at this lane start:
`d89975f1b3abdb7c7eabf63c33137f122be85991`, stable within lane.

## HEAD (start/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `d89975f1b3abdb7c7eabf63c33137f122be85991` (brief-noted HEAD
  `d89975f1b3abdb7c7eabf63c33137f122be85991` per HEALTH121; no commit by
  this lane).
- HEAD prerun/turns: `d89975f1b3abdb7c7eabf63c33137f122be85991`
  (`logs/phase-health122-prerun.log` HEAD
  `d89975f1b3abdb7c7eabf63c33137f122be85991`; runner HEAD-at-turn captures
  same at every turn).
- HEAD end: `d89975f1b3abdb7c7eabf63c33137f122be85991`
  (`logs/phase-health122-end.log` HEAD-end
  `d89975f1b3abdb7c7eabf63c33137f122be85991`). HEAD stable
  start→prerun→turns→end-capture; HEAD then moved (other lane, no commit
  by this lane) before cleanup: final at cleanup
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` in
  `logs/phase-health122-cleanup.log`.
- ABSENT-SKIP: 3 at turn — `scripts/test-push188.py`,
  `scripts/test-release93.py`, `scripts/test-assets111.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-stockready2.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slots).
- Presence churn prerun→turn→end: none — every listed script presence and
  size identical at prerun, turn, and end captures.

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn + 1 substitute; 10 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health121.py | 0 | (none) | logs/phase-health122-test-health121.log |
| scripts/test-health120.py | 0 | (none) | logs/phase-health122-test-health120.log |
| scripts/test-push187.py | 0 | (none) | logs/phase-health122-test-push187.log |
| scripts/test-push188.py | ABSENT-SKIP | (not run) | logs/phase-health122-test-push188.log |
| scripts/test-pitgate16.py | 0 | (none) | logs/phase-health122-test-pitgate16.log |
| scripts/test-stocksess17.py | 0 | (none) | logs/phase-health122-test-stocksess17.log |
| scripts/test-hangsynth86.py | 0 | (none) | logs/phase-health122-test-hangsynth86.log |
| scripts/test-release93.py | ABSENT-SKIP | (not run) | logs/phase-health122-test-release93.log |
| scripts/test-assets111.py | ABSENT-SKIP | (not run) | logs/phase-health122-test-assets111.log |
| scripts/test-tmpimage112.py | 0 | (none) | logs/phase-health122-test-tmpimage112.log |
| scripts/test-status95.py | 0 | (none) | logs/phase-health122-test-status95.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health122-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health122-test-stockready2.log |

Per-log overall lines: health121 `PASS`;
health120 `PASS`;
push187 `OVERALL PASS (0 fail)`;
pitgate16 `RESULT PASS: 0 failure(s), 50 checks`;
stocksess17 `PASS`;
hangsynth86 `PASS hangsynth86: chain PASS-L5, D86-01 DEVSESS17 SPEC-CURRENT fd10e1e stale0, PITGATE15 carried 389B rc2, residuals/tree/obsolete confirmed`;
tmpimage112 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status95 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No FAIL assert lines, no Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL-STATE token inside health121/health120 logs).
Push remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=d89975f1b3abdb7c7eabf63c33137f122be85991 HEAD=d89975f1b3abdb7c7eabf63c33137f122be85991 COMMIT=d89975f1b3abdb7c7eabf63c33137f122be85991` (push187).

FAIL classification:

- FAIL-STATE: 0 (no rc1 executed run; no retry).
- TRANSIENT-RACE: 0 — no occurrence; push187 PASS remote-eq-HEAD
  equal at turn, per brief push remote-eq-HEAD lag =
  TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 3 — `scripts/test-push188.py`,
  `scripts/test-release93.py`, `scripts/test-assets111.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute stockready2 PASS, run once.
- `scripts/test-health121.py` — PASS rc0: script PRESENT 3082 B at prerun/turn/end; `HEALTH121-AUDIT.md` PRESENT 16072 B at prerun/end; `PASS`. Prior HEAD in that audit: `d89975f1b3abdb7c7eabf63c33137f122be85991`, final there `d89975f1b3abdb7c7eabf63c33137f122be85991`.
- `scripts/test-health120.py` — PASS rc0: script PRESENT 2859 B at prerun/turn/end; `HEALTH120-AUDIT.md` PRESENT 15443 B at prerun/end; `PASS`.
- `scripts/test-push187.py` — PASS rc0: script PRESENT 10102 B at prerun/turn/end (run once); `PUSH187-AUDIT.md` PRESENT 4179 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push188.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH188-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-pitgate16.py` — PASS rc0: script PRESENT 7412 B at prerun/turn/end (run once); `PITGATE16-AUDIT.md` PRESENT 8785 B at prerun/end; `RESULT PASS: 0 failure(s), 50 checks`.
- `scripts/test-stocksess17.py` — PASS rc0: script PRESENT 10192 B at prerun/turn/end (run once); `STOCKSESS17-AUDIT.md` PRESENT 12782 B at prerun/end; `PASS`.
- `scripts/test-hangsynth86.py` — PASS rc0: script PRESENT 8138 B at prerun/turn/end (run once); `HANGSYNTH86-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH86-AUDIT.md` PRESENT 82166 B at prerun/end; `PASS hangsynth86: chain PASS-L5, D86-01 DEVSESS17 SPEC-CURRENT fd10e1e stale0, PITGATE15 carried 389B rc2, residuals/tree/obsolete confirmed`.
- `scripts/test-release93.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `RELEASE93-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-assets111.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS111-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-tmpimage112.py` — PASS rc0: script PRESENT 4895 B at prerun/turn/end (run once); `TMPIMAGE112-AUDIT.md` PRESENT 19555 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status95.py` — PASS rc0: script PRESENT 18895 B at prerun/turn/end (run once); `STATUS95-AUDIT.md` PRESENT 44567 B at prerun/end; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS95 — in flight per brief, listed here executed PASS:
  `scripts/test-status95.py` PRESENT 18895 B at prerun/turn/end (run once PASS rc0); `STATUS95-AUDIT.md` PRESENT 44567 B at prerun/end.
- RELEASE93 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release93.py` ABSENT at prerun/turn/end (not run); `RELEASE93-AUDIT.md` ABSENT at prerun/end.
- HANGSYNTH86 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth86.py` PRESENT 8138 B at prerun/turn/end (run once PASS rc0); `HANGSYNTH86-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH86-AUDIT.md` PRESENT 82166 B at prerun/end.
- ASSETS111 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets111.py` ABSENT at prerun/turn/end (not run); `ASSETS111-AUDIT.md` ABSENT at prerun/end.
- TMPIMAGE112 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage112.py` PRESENT 4895 B at prerun/turn/end (run once PASS rc0); `TMPIMAGE112-AUDIT.md` PRESENT 19555 B at prerun/end.
- PITGATE16 — in flight per brief, listed here executed PASS:
  `scripts/test-pitgate16.py` PRESENT 7412 B at prerun/turn/end (run once PASS rc0); `PITGATE16-AUDIT.md` PRESENT 8785 B at prerun/end.
- PUSH188 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push188.py` ABSENT at prerun/turn/end (not run); `PUSH188-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS95/RELEASE93/HANGSYNTH86/ASSETS111/TMPIMAGE112/PITGATE16/PUSH188 — state above each (HEAD `d89975f1b3abdb7c7eabf63c33137f122be85991` per HEALTH121 final → HEALTH122 start/prerun/turns/end `d89975f1b3abdb7c7eabf63c33137f122be85991`).

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed PASS + 3 ABSENT-SKIP at turn)
+ 1 substitute row `scripts/test-stockready2.py` PASS run once;
10 executed runs, 0 FAIL among them.
PASS 10 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH121 (PASS: 9, ABSENT: 4-hangsynth86,assets110,tmpimage111,status95)

HEALTH121 was PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13 at HEAD start/prerun/turns/end-capture
`d89975f1b3abdb7c7eabf63c33137f122be85991` → final (cleanup)
`d89975f1b3abdb7c7eabf63c33137f122be85991` (4 ABSENT-SKIP at turn
hangsynth86/assets110/tmpimage111/status95; substitute stockready2
PASS extra row run once).
HEALTH122 is PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13, HEAD start/prerun/turns/end-capture
`d89975f1b3abdb7c7eabf63c33137f122be85991` → final (cleanup)
`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` captured in cleanup log (3 ABSENT-SKIP at turn push188/release93/assets111; substitute stockready2
PASS extra row run once).
Delta vs HEALTH121 = PASS +1, FAIL-STATE 0, TRANSIENT-RACE 0,
ABSENT -1, TOTAL 0
(HEALTH121 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
HEALTH122 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
listed present 8→9 at turn, listed PASS 8→9, listed FAIL 0→0).

Overlap PASS→PASS both sweeps (listed): `test-health120.py`,
`test-push187.py`, `test-safety1.py`;
`test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT→PASS here: `test-hangsynth86.py`, `test-status95.py` (ABSENT-SKIP at turn in HEALTH121, now listed PASS).
Newly listed PASS here: `test-health121.py` (predecessor harness),
`test-pitgate16.py`, `test-stocksess17.py`,
`test-tmpimage112.py` (successor to tmpimage111 ABSENT-SKIP there).
Newly listed FAIL here: none.
Newly listed ABSENT-SKIP here: `test-push188.py`, `test-release93.py`,
`test-assets111.py` (successor to assets110 ABSENT-SKIP there).
Not in this run list (in HEALTH121, no claim here): `test-health119.py`,
`test-push186.py`, `test-stockready16.py`, `test-phoneready17.py`,
`test-release91.py`, `test-assets110.py`, `test-tmpimage111.py`.

In-flight state changes since HEALTH121: STATUS95 script PRESENT 18895 B + audit PRESENT 44567 B executed PASS (successor to STATUS95 ABSENT-SKIP there, same name now present);
RELEASE93 script+audit still ABSENT, ABSENT-SKIP (successor to RELEASE91 PASS there);
HANGSYNTH86 script PRESENT 8138 B executed PASS, root audit still ABSENT, acpi audit PRESENT 82166 B (ABSENT-SKIP there);
ASSETS111 script+audit still ABSENT, ABSENT-SKIP (successor to ASSETS110 ABSENT-SKIP there);
TMPIMAGE112 script PRESENT 4895 B + audit PRESENT 19555 B executed PASS (successor to TMPIMAGE111 ABSENT-SKIP there);
PITGATE16 script PRESENT 7412 B + audit PRESENT 8785 B executed PASS (newly listed);
PUSH188 script+audit still ABSENT, ABSENT-SKIP (successor to PUSH187 PASS there);
HEAD `d89975f1b3abdb7c7eabf63c33137f122be85991` HEALTH121 start/prerun/turns/end-capture →
`d89975f1b3abdb7c7eabf63c33137f122be85991` HEALTH122
start/prerun/turns/end-capture → final HEALTH122 (cleanup);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health122.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHA
  (`d89975f1b3abdb7c7eabf63c33137f122be85991`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD`,
  `PASS remote-eq-HEAD remote=d89975f1b3abdb7c7eabf63c33137f122be85991 HEAD=d89975f1b3abdb7c7eabf63c33137f122be85991 COMMIT=d89975f1b3abdb7c7eabf63c33137f122be85991`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 50 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS hangsynth86: chain PASS-L5`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status95.py`,
  `STATUS95-AUDIT.md`, `scripts/test-release93.py`, `RELEASE93-AUDIT.md`,
  `scripts/test-hangsynth86.py`, `HANGSYNTH86-AUDIT.md`, `acpi/HANGSYNTH86-AUDIT.md`,
  `scripts/test-assets111.py`, `ASSETS111-AUDIT.md`,
  `scripts/test-tmpimage112.py`, `TMPIMAGE112-AUDIT.md`,
  `scripts/test-pitgate16.py`, `PITGATE16-AUDIT.md`,
  `scripts/test-stocksess17.py`, `STOCKSESS17-AUDIT.md`,
  `scripts/test-push187.py`, `PUSH187-AUDIT.md`,
  `scripts/test-push188.py`, `PUSH188-AUDIT.md`,
  `scripts/test-health121.py`, `HEALTH121-AUDIT.md`,
  `scripts/test-health120.py`, `HEALTH120-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health122/` with count token
  flipped (`PASS: 10` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health122-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health122-test-health122.log`).

## Cleanup

Scratch `tmp/phase-health122/` removed at lane end, verified absent
(`logs/phase-health122-cleanup.log`).
Deliverables only: `HEALTH122-AUDIT.md`, `scripts/test-health122.py`,
`logs/phase-health122-*.log`.
