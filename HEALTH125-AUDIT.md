# HEALTH125-AUDIT — harness health snapshot #125 (health124, health123, push189, push190, stocksess18, stockready17, hangsynth89, release95, assets113, tmpimage115, status98, safety1, substitute shafix68; 12 listed, 11 executed PASS listed, 12 executed PASS incl. substitute, 0 FAIL listed, 1 ABSENT at turn)

Lane HEALTH125 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health125/`, removed at end).
Evidence: `logs/phase-health125-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH124-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
push189 PASS and push190 PASS with remote-eq-HEAD equal at turn (quoted
below). Classified TRANSIENT-RACE: 0.

NOTE HEALTH124 FAIL-STATE release94 resolved SHAFIX68 TRANSIENT-RACE no-edit
(per brief, quoted):
`# SHAFIX68-AUDIT — scripts/test-release94.py HEALTH124 FAIL already resolved, no edit`
HEALTH124 repro claim quoted there:
`| scripts/test-release94.py | 1 | FAIL  token 'RELEASE90' present; FAIL  token 'STOCKSESS16' present; RESULT FAIL: 2 checks failed | logs/phase-health124-test-release94.log |`
Resolution quoted: `Classification: audit/harness-tail TRANSIENT-RACE → STOP, NO EDIT`;
delta `27691 − 27667 = +24 B` exactly `len(', RELEASE90') + len(', STOCKSESS16') = 11 + 13 = 24`;
reruns `scripts/test-release94.py` rerun1/rerun2 both rc0 `RESULT PASS`, post-cleanup rc0 `RESULT PASS`.
Edited: NOTHING in the subject harness/audit. Successor `scripts/test-release95.py`
executed PASS rc0 in this sweep (below).

NOTE HEALTH125 in-flight state: brief states in-flight
STATUS98/RELEASE95/HANGSYNTH89/ASSETS113/TMPIMAGE115/STOCKSESS18/PUSH190
at HEAD `734e6ab1271e2e0bb0a49171027612666fdbaa8d` per HEALTH124 end, likely
the listed successors; state at prerun/turn/end below. HEAD at this lane
start: `010b8177d0ba24b3c1a23accaa5e1540a7774f51` (brief-noted
`734e6ab1271e2e0bb0a49171027612666fdbaa8d` per HEALTH124 end, moved before
this lane start; stable throughout this sweep, no commit by this lane).

## HEAD (start/prerun/turns/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51`.
- HEAD prerun: `010b8177d0ba24b3c1a23accaa5e1540a7774f51`
  (`logs/phase-health125-prerun.log` HEAD-start
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51`).
- HEAD turns: health124/health123/push189/push190/stocksess18/stockready17/hangsynth89/release95/assets113/tmpimage115/status98/safety1/shafix68 all at
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51` (runner HEAD-at-turn captures
  per log; no mid-sweep HEAD move this sweep).
- HEAD end: `010b8177d0ba24b3c1a23accaa5e1540a7774f51`
  (`logs/phase-health125-end.log` HEAD-end
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51`). HEAD
  start→prerun→(turns)→end:
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51` stable.
- ABSENT-SKIP: 1 at turn — `scripts/test-hangsynth89.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-shafix68.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slot).
- Presence churn initial-probe→prerun→turn→end: stocksess18, assets113,
  status98 scripts ABSENT at initial probe, PRESENT at prerun/turn/end
  (in-flight landing before prerun); assets113 script size grew during
  sweep (14153 B at prerun → 14906 B at end, still in flight, executed
  PASS `RESULT PASS 361/361` at turn); hangsynth89 script ABSENT at
  prerun/turn/end, root audit ABSENT at prerun/end, `acpi/HANGSYNTH89-AUDIT.md`
  ABSENT at prerun, PRESENT 73329 B at end (landed after turn). All other
  listed present unchanged.

## Results (13 table rows: 12 listed, 1 ABSENT-SKIP at turn + 1 substitute; 12 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health124.py | 0 | (none) | logs/phase-health125-test-health124.log |
| scripts/test-health123.py | 0 | (none) | logs/phase-health125-test-health123.log |
| scripts/test-push189.py | 0 | (none) | logs/phase-health125-test-push189.log |
| scripts/test-push190.py | 0 | (none) | logs/phase-health125-test-push190.log |
| scripts/test-stocksess18.py | 0 | (none) | logs/phase-health125-test-stocksess18.log |
| scripts/test-stockready17.py | 0 | (none) | logs/phase-health125-test-stockready17.log |
| scripts/test-hangsynth89.py | ABSENT-SKIP | (not run) | logs/phase-health125-test-hangsynth89.log |
| scripts/test-release95.py | 0 | (none) | logs/phase-health125-test-release95.log |
| scripts/test-assets113.py | 0 | (none) | logs/phase-health125-test-assets113.log |
| scripts/test-tmpimage115.py | 0 | (none) | logs/phase-health125-test-tmpimage115.log |
| scripts/test-status98.py | 0 | (none) | logs/phase-health125-test-status98.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health125-test-safety1.log |
| scripts/test-shafix68.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health125-test-shafix68.log |

Per-log overall lines: health124 `PASS`;
health123 `PASS`;
push189 `OVERALL PASS (0 fail)`;
push190 `OVERALL PASS (0 fail)`;
stocksess18 `PASS`;
stockready17 `PASS`;
release95 `RESULT PASS`;
assets113 `RESULT PASS 361/361`;
tmpimage115 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status98 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix68 (substitute) `PASS`. No Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL-STATE / FAIL tokens inside predecessor health/shafix68 logs).
Push remote-eq-HEAD lines verbatim:
`PASS remote-eq-HEAD remote=010b8177d0ba24b3c1a23accaa5e1540a7774f51 HEAD=010b8177d0ba24b3c1a23accaa5e1540a7774f51 COMMIT=734e6ab1271e2e0bb0a49171027612666fdbaa8d` (push189, equal at turn);
`PASS remote-eq-HEAD remote=010b8177d0ba24b3c1a23accaa5e1540a7774f51 HEAD=010b8177d0ba24b3c1a23accaa5e1540a7774f51 COMMIT=010b8177d0ba24b3c1a23accaa5e1540a7774f51` (push190, equal at turn).

FAIL classification:

- FAIL-STATE: 0 — no executed harness failed; one run each, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push189/push190 PASS remote-eq-HEAD
  equal at turn, per brief push remote-eq-HEAD lag =
  TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
  HEALTH124 release94 FAIL-STATE resolved per SHAFIX68 quoted above as
  audit/harness-tail TRANSIENT-RACE, no edit (not counted here; release94
  not in this run list, successor release95 PASS).
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 1 — `scripts/test-hangsynth89.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute shafix68 PASS, run once.
- `scripts/test-health124.py` — PASS rc0: script PRESENT 3159 B at prerun/turn/end; `HEALTH124-AUDIT.md` PRESENT 17588 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 8->9 rejected`. Prior HEADs in that audit: `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, `734e6ab1271e2e0bb0a49171027612666fdbaa8d`.
- `scripts/test-health123.py` — PASS rc0: script PRESENT 2895 B at prerun/turn/end; `HEALTH123-AUDIT.md` PRESENT 16375 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 7->8 rejected`.
- `scripts/test-push189.py` — PASS rc0: script PRESENT 10233 B at prerun/turn/end (run once); `PUSH189-AUDIT.md` PRESENT 4190 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push190.py` — PASS rc0: script PRESENT 10348 B at prerun/turn/end (run once); `PUSH190-AUDIT.md` PRESENT 4349 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-stocksess18.py` — PASS rc0: script PRESENT 10326 B at prerun/turn/end (run once; ABSENT at initial probe, landed before prerun); `STOCKSESS18-AUDIT.md` PRESENT 13010 B at prerun/end; `PASS`.
- `scripts/test-stockready17.py` — PASS rc0: script PRESENT 9169 B at prerun/turn/end (run once); `STOCKREADY17-AUDIT.md` PRESENT 9068 B at prerun/end; `PASS`.
- `scripts/test-hangsynth89.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `HANGSYNTH89-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH89-AUDIT.md` ABSENT at prerun, PRESENT 73329 B at end (landed after turn).
- `scripts/test-release95.py` — PASS rc0: script PRESENT 15509 B at prerun/turn/end (run once); `RELEASE95-AUDIT.md` PRESENT 27935 B at prerun/end; `RESULT PASS`.
- `scripts/test-assets113.py` — PASS rc0: script PRESENT at prerun/turn/end, size grew 14153 B at prerun → 14906 B at end (run once PASS rc0 at turn; ABSENT at initial probe, in flight during sweep); `ASSETS113-AUDIT.md` PRESENT 25932 B at prerun/end; `RESULT PASS 361/361`.
- `scripts/test-tmpimage115.py` — PASS rc0: script PRESENT 5143 B at prerun/turn/end (run once); `TMPIMAGE115-AUDIT.md` PRESENT 20364 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status98.py` — PASS rc0: script PRESENT 15773 B at prerun/turn/end (run once; ABSENT at initial probe, landed before prerun); `STATUS98-AUDIT.md` PRESENT 44303 B at prerun/end; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix68.py` — PASS rc0 substitute: script PRESENT 2395 B at prerun/turn/end; `SHAFIX68-AUDIT.md` PRESENT 7884 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS98 — in flight per brief, listed here executed PASS:
  `scripts/test-status98.py` PRESENT 15773 B at prerun/turn/end (run once PASS rc0; ABSENT at initial probe); `STATUS98-AUDIT.md` PRESENT 44303 B at prerun/end.
- RELEASE95 — in flight per brief, listed here executed PASS:
  `scripts/test-release95.py` PRESENT 15509 B at prerun/turn/end (run once PASS rc0); `RELEASE95-AUDIT.md` PRESENT 27935 B at prerun/end.
- HANGSYNTH89 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth89.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH89-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH89-AUDIT.md` ABSENT at prerun, PRESENT 73329 B at end (landed after turn).
- ASSETS113 — in flight per brief, listed here executed PASS:
  `scripts/test-assets113.py` PRESENT at prerun/turn/end (run once PASS rc0; ABSENT at initial probe; size 14153 B at prerun → 14906 B at end, still growing); `ASSETS113-AUDIT.md` PRESENT 25932 B at prerun/end.
- TMPIMAGE115 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage115.py` PRESENT 5143 B at prerun/turn/end (run once PASS rc0); `TMPIMAGE115-AUDIT.md` PRESENT 20364 B at prerun/end.
- STOCKSESS18 — in flight per brief, listed here executed PASS:
  `scripts/test-stocksess18.py` PRESENT 10326 B at prerun/turn/end (run once PASS rc0; ABSENT at initial probe); `STOCKSESS18-AUDIT.md` PRESENT 13010 B at prerun/end.
- PUSH190 — in flight per brief, listed here executed PASS:
  `scripts/test-push190.py` PRESENT 10348 B at prerun/turn/end (run once PASS rc0); `PUSH190-AUDIT.md` PRESENT 4349 B at prerun/end.

In-flight set per brief: STATUS98/RELEASE95/HANGSYNTH89/ASSETS113/TMPIMAGE115/STOCKSESS18/PUSH190 — state above each (HEAD `734e6ab1271e2e0bb0a49171027612666fdbaa8d` per HEALTH124 end → HEALTH125 start/prerun/turns/end `010b8177d0ba24b3c1a23accaa5e1540a7774f51`).

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 listed (11 present executed PASS, 1 ABSENT-SKIP at turn, 0 FAIL)
+ 1 substitute row `scripts/test-shafix68.py` PASS run once;
12 executed runs, 0 FAIL among them.
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH124 (PASS8/FAIL1-release94/ABSENT4-push189,hangsynth88,tmpimage114,status97)

HEALTH124 was PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13 at HEAD start/prerun
`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` → mid-sweep/end
`734e6ab1271e2e0bb0a49171027612666fdbaa8d` (4 ABSENT-SKIP at turn push189/hangsynth88/tmpimage114/status97; substitute stockready2
PASS extra row run once).
HEALTH125 is PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start/prerun/turns/end
`010b8177d0ba24b3c1a23accaa5e1540a7774f51` (brief-noted
`734e6ab1271e2e0bb0a49171027612666fdbaa8d` per HEALTH124 end, moved before
this lane start; 1 ABSENT-SKIP at turn hangsynth89; substitute shafix68
PASS extra row run once).
Delta vs HEALTH124 = PASS +4, FAIL-STATE -1, TRANSIENT-RACE 0,
ABSENT -3, TOTAL 0
(HEALTH124 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
HEALTH125 TOTAL 13 incl. 1 substitute extra row shafix68, 12 listed;
listed present 8→11 at turn, listed PASS 7→11, listed FAIL 1→0).

Overlap PASS→PASS both sweeps (listed): `test-health123.py`,
`test-safety1.py`.
ABSENT→PASS here: `test-push189.py` (ABSENT-SKIP there, now PASS executed);
successors of ABSENT there now PASS: `test-status98.py` (successor to status97 ABSENT there),
`test-tmpimage115.py` (successor to tmpimage114 ABSENT there).
Newly listed PASS here: `test-health124.py` (predecessor harness),
`test-push190.py`, `test-stocksess18.py`, `test-stockready17.py`,
`test-release95.py` (successor to release94 FAIL there, resolved SHAFIX68
TRANSIENT-RACE no-edit quoted above), `test-assets113.py` (successor to assets111 PASS there).
Newly listed ABSENT-SKIP here: `test-hangsynth89.py` (successor to hangsynth88 ABSENT there);
`test-push189.py` ABSENT→PASS (above).
Not in this run list (in HEALTH124, no claim here): `test-health122.py`,
`test-push188.py`, `test-photorec16.py`, `test-devsess18.py`,
`test-hangsynth88.py`, `test-release94.py`, `test-assets111.py`,
`test-tmpimage114.py`, `test-status97.py`, `test-stockready2.py` (substitute there).

In-flight state changes since HEALTH124: HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` HEALTH124 start/prerun →
`734e6ab1271e2e0bb0a49171027612666fdbaa8d` HEALTH124 mid-sweep/end →
`010b8177d0ba24b3c1a23accaa5e1540a7774f51` HEALTH125 start/prerun/turns/end;
STATUS98 script PRESENT 15773 B + audit PRESENT 44303 B executed PASS (successor to STATUS97 ABSENT-there);
RELEASE95 script PRESENT 15509 B + audit PRESENT 27935 B executed PASS (successor to RELEASE94 FAIL-there, SHAFIX68 TRANSIENT-RACE resolved);
HANGSYNTH89 script still ABSENT, ABSENT-SKIP, root audit ABSENT, acpi audit landed after turn at 73329 B (successor to HANGSYNTH88 ABSENT-there);
ASSETS113 script PRESENT (growing in flight) + audit PRESENT 25932 B executed PASS (successor to ASSETS111 PASS-there);
TMPIMAGE115 script PRESENT 5143 B + audit PRESENT 20364 B executed PASS (successor to TMPIMAGE114 ABSENT-there);
STOCKSESS18 script PRESENT 10326 B + audit PRESENT 13010 B executed PASS (newly listed here);
PUSH190 script PRESENT 10348 B + audit PRESENT 4349 B executed PASS (successor to PUSH189);
PUSH189 script PRESENT 10233 B + audit PRESENT 4190 B executed PASS (ABSENT-SKIP there);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health125.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`,
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD`,
  `PASS remote-eq-HEAD remote=010b8177d0ba24b3c1a23accaa5e1540a7774f51 HEAD=010b8177d0ba24b3c1a23accaa5e1540a7774f51 COMMIT=734e6ab1271e2e0bb0a49171027612666fdbaa8d`,
  `PASS remote-eq-HEAD remote=010b8177d0ba24b3c1a23accaa5e1540a7774f51 HEAD=010b8177d0ba24b3c1a23accaa5e1540a7774f51 COMMIT=010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS 361/361`,
  `PASS PHASE_DIRS_EXCL_OWN 29`,
  `FAIL  token 'RELEASE90' present`,
  `FAIL  token 'STOCKSESS16' present`,
  `already resolved, no edit`,
  `audit/harness-tail TRANSIENT-RACE`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-shafix68.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status98.py`,
  `STATUS98-AUDIT.md`, `scripts/test-release95.py`, `RELEASE95-AUDIT.md`,
  `scripts/test-hangsynth89.py`, `HANGSYNTH89-AUDIT.md`, `acpi/HANGSYNTH89-AUDIT.md`,
  `scripts/test-assets113.py`, `ASSETS113-AUDIT.md`,
  `scripts/test-tmpimage115.py`, `TMPIMAGE115-AUDIT.md`,
  `scripts/test-stocksess18.py`, `STOCKSESS18-AUDIT.md`,
  `scripts/test-push190.py`, `PUSH190-AUDIT.md`,
  `scripts/test-push189.py`, `PUSH189-AUDIT.md`,
  `scripts/test-stockready17.py`, `STOCKREADY17-AUDIT.md`,
  `scripts/test-health124.py`, `HEALTH124-AUDIT.md`,
  `scripts/test-health123.py`, `HEALTH123-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix68.py`, `SHAFIX68-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health125/` with count token
  flipped (`PASS: 12` → `PASS: 13`) must FAIL rc1
  (`logs/phase-health125-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health125-test-health125.log`).

## Cleanup

Scratch `tmp/phase-health125/` removed at lane end, verified absent
(`logs/phase-health125-cleanup.log`).
Deliverables only: `HEALTH125-AUDIT.md`, `scripts/test-health125.py`,
`logs/phase-health125-*.log`.
