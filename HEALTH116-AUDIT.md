# HEALTH116-AUDIT — harness health snapshot #116 (health115, push184, push185, stocksess16, stockready15, hangsynth82, release87, assets105, tmpimage106, status91, safety1, substitute stockready2; brief labelled 12, enumerates 11 listed, 8 executed PASS listed, 9 executed PASS incl. substitute, 3 ABSENT at turn)

Lane HEALTH116 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health116/`, removed at end).
Evidence: `logs/phase-health116-*.log`, never staged by this lane.

Brief RUN LIST discrepancy: brief says `12` but enumerates 11 names
(health115/push184/push185/stocksess16/stockready15/hangsynth82/release87/
assets105/tmpimage106/status91/safety1). Ran enumerated 11 exactly, no
invented 12th listed; substitute stockready2 is the 12th table row.

Read first via predecessor format: `HEALTH115-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
push184 PASS with remote-eq-HEAD equal at turn (quoted
below). Classified TRANSIENT-RACE: 0.

NOTE HEALTH115 in-flight state: brief states in-flight
STATUS91/RELEASE87/HANGSYNTH82/ASSETS105/TMPIMAGE106/STOCKSESS16/PUSH185
at HEAD `f126b665e9719c4106ae0d35727b0cf772b92724` per HEALTH115 end
(sighted there, likely PUSH184); state at prerun/turn/end below.

## HEAD (start/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `f126b665e9719c4106ae0d35727b0cf772b92724` (brief-noted HEAD
  `f126b665e9719c4106ae0d35727b0cf772b92724` per HEALTH115 end; no commit by
  this lane).
- HEAD prerun/turns: `f126b665e9719c4106ae0d35727b0cf772b92724`
  (`logs/phase-health116-prerun.log` HEAD
  `f126b665e9719c4106ae0d35727b0cf772b92724`; runner HEAD-at-turn captures
  same at every turn).
- HEAD end: `f126b665e9719c4106ae0d35727b0cf772b92724`
  (`logs/phase-health116-end.log` HEAD-end
  `f126b665e9719c4106ae0d35727b0cf772b92724`). HEAD stable
  start→prerun→turns→end-capture; moved after end-capture, before
  cleanup: HEAD final `fd10e1ea54a120cda0bdddc00d653707e3d911b4`
  (`logs/phase-health116-cleanup.log` HEAD
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4`; no commit by this lane).
- ABSENT-SKIP: 3 at turn — `scripts/test-push185.py`,
  `scripts/test-hangsynth82.py`, `scripts/test-assets105.py` ABSENT at
  turn (not run). Substitute:
  `scripts/test-stockready2.py` run once PASS rc0 as substitute extra row
  (not in enumerated listed 11; condition met: absent listed slots).
- Presence churn first-probe→prerun: `ASSETS105-AUDIT.md` (22711 B) and
  `TMPIMAGE106-AUDIT.md` (20309 B) audits PRESENT at prerun (scripts absent).
- Presence churn prerun→turn: `scripts/test-tmpimage106.py` ABSENT at
  prerun → PRESENT 5262 B at turn/end (run once PASS).
- Presence churn turn→end: `scripts/test-assets105.py` ABSENT at
  prerun/turn → PRESENT 12000 B at end (landed after its turn, not run,
  no retry). All other captured sizes identical prerun/turn/end.

## Results (12 table rows: 11 enumerated listed, 3 ABSENT-SKIP at turn + 1 substitute; 9 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health115.py | 0 | (none) | logs/phase-health116-test-health115.log |
| scripts/test-push184.py | 0 | (none) | logs/phase-health116-test-push184.log |
| scripts/test-push185.py | ABSENT-SKIP | (not run) | logs/phase-health116-test-push185.log |
| scripts/test-stocksess16.py | 0 | (none) | logs/phase-health116-test-stocksess16.log |
| scripts/test-stockready15.py | 0 | (none) | logs/phase-health116-test-stockready15.log |
| scripts/test-hangsynth82.py | ABSENT-SKIP | (not run) | logs/phase-health116-test-hangsynth82.log |
| scripts/test-release87.py | 0 | (none) | logs/phase-health116-test-release87.log |
| scripts/test-assets105.py | ABSENT-SKIP | (not run) | logs/phase-health116-test-assets105.log |
| scripts/test-tmpimage106.py | 0 | (none) | logs/phase-health116-test-tmpimage106.log |
| scripts/test-status91.py | 0 | (none) | logs/phase-health116-test-status91.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health116-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health116-test-stockready2.log |

Per-log overall lines: health115 `PASS`;
push184 `OVERALL PASS (0 fail)`;
stocksess16 `PASS`;
stockready15 `PASS`;
release87 `RESULT PASS`;
tmpimage106 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status91 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No FAIL assert lines, no Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL-STATE token inside health115 log).
Push remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=f126b665e9719c4106ae0d35727b0cf772b92724 HEAD=f126b665e9719c4106ae0d35727b0cf772b92724 COMMIT=f126b665e9719c4106ae0d35727b0cf772b92724` (push184).

FAIL classification:

- FAIL-STATE: 0 (no rc1 executed run; no retry).
- TRANSIENT-RACE: 0 — no occurrence; push184 PASS remote-eq-HEAD
  equal at turn, per brief push remote-eq-HEAD lag =
  TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 3 — `scripts/test-push185.py`, `scripts/test-hangsynth82.py`,
  `scripts/test-assets105.py` absent at turn (ABSENT-SKIP, not run);
  substitute stockready2 PASS, run once.
  Note `scripts/test-assets105.py` PRESENT 12000 B at end capture
  (after its ABSENT-SKIP turn; not run, no retry).
- `scripts/test-health115.py` — PASS rc0: script PRESENT 2996 B at prerun/turn/end; `HEALTH115-AUDIT.md` PRESENT 15725 B at prerun/end; `PASS`. Prior HEAD in that log: `81a61ef697866bde912abf4cabe3df993bfe2d26`.
- `scripts/test-push184.py` — PASS rc0: script PRESENT 10135 B at prerun/turn/end (ABSENT-SKIP in HEALTH115, now present); `PUSH184-AUDIT.md` PRESENT 4131 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push185.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH185-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-stocksess16.py` — PASS rc0: script PRESENT 10676 B at prerun/turn/end (run once); `STOCKSESS16-AUDIT.md` PRESENT 12951 B at prerun/end; `PASS`.
- `scripts/test-stockready15.py` — PASS rc0: script PRESENT 9523 B at prerun/turn/end (run once); `STOCKREADY15-AUDIT.md` PRESENT 9932 B at prerun/end; `PASS`.
- `scripts/test-hangsynth82.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `HANGSYNTH82-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH82-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release87.py` — PASS rc0: script PRESENT 15671 B at prerun/turn/end (run once); `RELEASE87-AUDIT.md` PRESENT 28775 B at prerun/end; `RESULT PASS`.
- `scripts/test-assets105.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 12000 B at end (not run, no retry); `ASSETS105-AUDIT.md` PRESENT 22711 B at prerun/end.
- `scripts/test-tmpimage106.py` — PASS rc0: script ABSENT at prerun, PRESENT 5262 B at turn/end (run once); `TMPIMAGE106-AUDIT.md` PRESENT 20309 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status91.py` — PASS rc0: script PRESENT 15895 B at prerun/turn/end (run once; ABSENT-SKIP in HEALTH115, now present); `STATUS91-AUDIT.md` PRESENT 41457 B at prerun/end; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS91 — in flight per brief, listed here executed PASS:
  `scripts/test-status91.py` PRESENT 15895 B at prerun/turn/end (run once PASS rc0; ABSENT-SKIP in HEALTH115); `STATUS91-AUDIT.md` PRESENT 41457 B at prerun/end.
- RELEASE87 — in flight per brief, listed here executed PASS:
  `scripts/test-release87.py` PRESENT 15671 B at prerun/turn/end (run once PASS rc0); `RELEASE87-AUDIT.md` PRESENT 28775 B at prerun/end.
- HANGSYNTH82 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth82.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH82-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH82-AUDIT.md` ABSENT at prerun/end.
- ASSETS105 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-assets105.py` ABSENT at prerun/turn, PRESENT 12000 B at end (not run, no retry); `ASSETS105-AUDIT.md` PRESENT 22711 B at prerun/end.
- TMPIMAGE106 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage106.py` ABSENT at prerun, PRESENT 5262 B at turn/end (run once PASS rc0); `TMPIMAGE106-AUDIT.md` PRESENT 20309 B at prerun/end.
- STOCKSESS16 — in flight per brief, listed here executed PASS:
  `scripts/test-stocksess16.py` PRESENT 10676 B at prerun/turn/end (run once PASS rc0); `STOCKSESS16-AUDIT.md` PRESENT 12951 B at prerun/end.
- PUSH185 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push185.py` ABSENT at prerun/turn/end (not run); `PUSH185-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS91/RELEASE87/HANGSYNTH82/ASSETS105/TMPIMAGE106/STOCKSESS16/PUSH185 — state above each (HEAD `f126b665e9719c4106ae0d35727b0cf772b92724` per HEALTH115 end / HEALTH116 start/prerun/turns/end).

## Summary counts

- PASS: 9
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 12

TOTAL 12 = 11 enumerated listed (8 present executed PASS + 3 ABSENT-SKIP at turn)
+ 1 substitute row `scripts/test-stockready2.py` PASS run once;
9 executed runs, 0 FAIL among them.
PASS 9 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 12.

FAIL harnesses (0): (none)

## Delta vs HEALTH115 (PASS: 10/ABSENT: 3-push184,tmpimage105,status91)

HEALTH115 was PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13 at HEAD start/prerun/turns/end-capture
`81a61ef697866bde912abf4cabe3df993bfe2d26` → final (cleanup)
`f126b665e9719c4106ae0d35727b0cf772b92724` (3 ABSENT-SKIP at turn
push184/tmpimage105/status91; substitute stockready2
PASS extra row run once).
HEALTH116 is PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 12, HEAD start/prerun/turns/end-capture
`f126b665e9719c4106ae0d35727b0cf772b92724` → final (cleanup)
`fd10e1ea54a120cda0bdddc00d653707e3d911b4` (3 ABSENT-SKIP at turn
push185/hangsynth82/assets105; substitute stockready2
PASS extra row run once).
Delta vs HEALTH115 = PASS -1, FAIL-STATE 0, TRANSIENT-RACE 0,
ABSENT 0, TOTAL -1
(HEALTH115 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
HEALTH116 TOTAL 12 incl. 1 substitute extra row stockready2, 11 enumerated listed;
listed present 9→8 at turn, listed PASS 9→8, listed FAIL 0→0).

Overlap PASS→PASS both sweeps (listed): `test-stockready15.py`,
`test-release87.py`, `test-safety1.py`;
`test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT→PASS here: `test-push184.py`, `test-status91.py`
(ABSENT-SKIP in HEALTH115, PASS here; successor tmpimage106 PASS here
for tmpimage105 ABSENT-SKIP there).
Newly listed PASS here: `test-health115.py` (predecessor harness),
`test-stocksess16.py`, `test-tmpimage106.py`.
Newly listed FAIL here: none.
Newly listed ABSENT-SKIP here: `test-push185.py`, `test-hangsynth82.py`,
`test-assets105.py`.
Not in this run list (in HEALTH115, no claim here): `test-health114.py`,
`test-health113.py`, `test-push183.py`, `test-phoneready16.py`,
`test-hangsynth81.py`, `test-assets104.py`, `test-tmpimage105.py`.

In-flight state changes since HEALTH115: STATUS91 script+audit PRESENT 15895 B/41457 B executed PASS, PASS (ABSENT-SKIP there);
RELEASE87 script PRESENT 15671 B + audit PRESENT 28775 B executed PASS (PASS there);
HANGSYNTH82 script+audit(root/acpi) still ABSENT, ABSENT-SKIP (successor to HANGSYNTH81 PASS there);
ASSETS105 audit PRESENT 22711 B, script ABSENT at turn PRESENT 12000 B at end (not run), ABSENT-SKIP (successor to ASSETS104 PASS there);
TMPIMAGE106 script PRESENT 5262 B at turn + audit PRESENT 20309 B executed PASS (successor to TMPIMAGE105 ABSENT-SKIP there);
STOCKSESS16 script PRESENT 10676 B + audit PRESENT 12951 B executed PASS (newly listed);
PUSH185 script+audit still ABSENT, ABSENT-SKIP (successor-ish to PUSH184 ABSENT-SKIP there, PASS here);
HEAD `81a61ef697866bde912abf4cabe3df993bfe2d26` HEALTH115 start/prerun/turns/end-capture →
`f126b665e9719c4106ae0d35727b0cf772b92724` HEALTH115 final and HEALTH116
start/prerun/turns/end-capture → `fd10e1ea54a120cda0bdddc00d653707e3d911b4` HEALTH116 final (cleanup);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health116.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 12`), HEAD SHAs
  (`f126b665e9719c4106ae0d35727b0cf772b92724`,
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS`,
  every table harness name (12 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status91.py`,
  `STATUS91-AUDIT.md`, `scripts/test-release87.py`, `RELEASE87-AUDIT.md`,
  `scripts/test-hangsynth82.py`, `HANGSYNTH82-AUDIT.md`, `acpi/HANGSYNTH82-AUDIT.md`,
  `scripts/test-assets105.py`, `ASSETS105-AUDIT.md`,
  `scripts/test-tmpimage106.py`, `TMPIMAGE106-AUDIT.md`,
  `scripts/test-stocksess16.py`, `STOCKSESS16-AUDIT.md`,
  `scripts/test-push184.py`, `PUSH184-AUDIT.md`,
  `scripts/test-push185.py`, `PUSH185-AUDIT.md`,
  `scripts/test-health115.py`, `HEALTH115-AUDIT.md`,
  `scripts/test-stockready15.py`, `STOCKREADY15-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health116/` with count token
  flipped (`PASS: 9` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health116-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health116-test-health116.log`).

## Cleanup

Scratch `tmp/phase-health116/` removed at lane end, verified absent
(`logs/phase-health116-cleanup.log`).
Deliverables only: `HEALTH116-AUDIT.md`, `scripts/test-health116.py`,
`logs/phase-health116-*.log`.
