# HEALTH115-AUDIT — harness health snapshot #115 (health114, health113, push183, push184, stockready15, phoneready16, hangsynth81, release87, assets104, tmpimage105, status91, safety1, substitute stockready2; 12 listed, 9 executed PASS listed, 10 executed PASS incl. substitute, 3 ABSENT at turn)

Lane HEALTH115 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health115/`, removed at end).
Evidence: `logs/phase-health115-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH114-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins were intentionally
flipped); health sweeps must classify them OBSOLETE-BY-DESIGN, not
FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. The brief
never-run/create instruction for that file was obeyed (short name only here).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push183 PASS with remote-eq-HEAD equal at turn (quoted
below). Classified TRANSIENT-RACE: 0.

NOTE HEALTH114 in-flight state: brief states in-flight
STATUS91/RELEASE87/HANGSYNTH81/ASSETS104/TMPIMAGE105/STOCKREADY15/PUSH184
at HEAD `81a61ef697866bde912abf4cabe3df993bfe2d26` per HEALTH114 end
(sighted there, likely PUSH183); state at prerun/turn/end below.

## HEAD (start/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `81a61ef697866bde912abf4cabe3df993bfe2d26` (brief-noted HEAD
  `81a61ef697866bde912abf4cabe3df993bfe2d26` per HEALTH114 end; no commit by
  this lane).
- HEAD prerun/turns: `81a61ef697866bde912abf4cabe3df993bfe2d26`
  (`logs/phase-health115-prerun.log` HEAD
  `81a61ef697866bde912abf4cabe3df993bfe2d26`; runner HEAD-at-turn captures
  same at every turn).
- HEAD end: `81a61ef697866bde912abf4cabe3df993bfe2d26`
  (`logs/phase-health115-end.log` HEAD-end
  `81a61ef697866bde912abf4cabe3df993bfe2d26`). HEAD stable
  start→prerun→turns→end-capture; moved after end-capture, before
  cleanup: HEAD final `f126b665e9719c4106ae0d35727b0cf772b92724`
  (`logs/phase-health115-cleanup.log` HEAD
  `f126b665e9719c4106ae0d35727b0cf772b92724`; no commit by this lane).
- ABSENT-SKIP: 3 at turn — `scripts/test-push184.py`,
  `scripts/test-tmpimage105.py`, `scripts/test-status91.py` ABSENT at
  turn (not run). Substitute:
  `scripts/test-stockready2.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slots).
- Presence churn first-probe→prerun: `scripts/test-release87.py`
  ABSENT at lane first probe, PRESENT at prerun/turn/end (15650 B
  throughout prerun/turn/end).
- Presence churn prerun→turn→end: none. All captured sizes identical
  prerun/turn/end; absent listed stay absent, present stay present.

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn + 1 substitute; 10 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health114.py | 0 | (none) | logs/phase-health115-test-health114.log |
| scripts/test-health113.py | 0 | (none) | logs/phase-health115-test-health113.log |
| scripts/test-push183.py | 0 | (none) | logs/phase-health115-test-push183.log |
| scripts/test-push184.py | ABSENT-SKIP | (not run) | logs/phase-health115-test-push184.log |
| scripts/test-stockready15.py | 0 | (none) | logs/phase-health115-test-stockready15.log |
| scripts/test-phoneready16.py | 0 | (none) | logs/phase-health115-test-phoneready16.log |
| scripts/test-hangsynth81.py | 0 | (none) | logs/phase-health115-test-hangsynth81.log |
| scripts/test-release87.py | 0 | (none) | logs/phase-health115-test-release87.log |
| scripts/test-assets104.py | 0 | (none) | logs/phase-health115-test-assets104.log |
| scripts/test-tmpimage105.py | ABSENT-SKIP | (not run) | logs/phase-health115-test-tmpimage105.log |
| scripts/test-status91.py | ABSENT-SKIP | (not run) | logs/phase-health115-test-status91.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health115-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health115-test-stockready2.log |

Per-log overall lines: health114 `PASS`;
health113 `PASS`;
push183 `OVERALL PASS (0 fail)`;
stockready15 `PASS`;
phoneready16 `RESULT passes=124 fails=0 scratch_absent=True` / `OVERALL PASS`;
hangsynth81 `RESULT PASS`;
release87 `RESULT PASS`;
assets104 `RESULT PASS 167/167`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No FAIL assert lines, no Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL-STATE token inside health113/health114 logs, and hangsynth81
`ok    audit: token 'FAIL-by-design'` lib token line).
Push remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=81a61ef697866bde912abf4cabe3df993bfe2d26 HEAD=81a61ef697866bde912abf4cabe3df993bfe2d26 COMMIT=81a61ef697866bde912abf4cabe3df993bfe2d26` (push183).

FAIL classification:

- FAIL-STATE: 0 (no rc1 executed run; no retry).
- TRANSIENT-RACE: 0 — no occurrence; push183 PASS remote-eq-HEAD
  equal at turn, per brief push remote-eq-HEAD lag =
  TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 3 — `scripts/test-push184.py`, `scripts/test-tmpimage105.py`,
  `scripts/test-status91.py` absent at turn (ABSENT-SKIP, not run);
  substitute stockready2 PASS, run once.
- `scripts/test-health114.py` — PASS rc0: script PRESENT 3132 B at prerun/turn/end; `HEALTH114-AUDIT.md` PRESENT 16058 B at prerun/end; `PASS`.
- `scripts/test-health113.py` — PASS rc0: script PRESENT 3197 B at prerun/turn/end; `HEALTH113-AUDIT.md` PRESENT 15987 B at prerun/end; `PASS`.
- `scripts/test-push183.py` — PASS rc0: script PRESENT 10208 B at prerun/turn/end; `PUSH183-AUDIT.md` PRESENT 4130 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push184.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH184-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-stockready15.py` — PASS rc0: script PRESENT 9523 B at prerun/turn/end (run once); `STOCKREADY15-AUDIT.md` PRESENT 9932 B at prerun/end; `PASS`.
- `scripts/test-phoneready16.py` — PASS rc0: script PRESENT 10700 B at prerun/turn/end (run once); `PHONEREADY16-AUDIT.md` PRESENT 9501 B at prerun/end; `RESULT passes=124 fails=0 scratch_absent=True` / `OVERALL PASS`.
- `scripts/test-hangsynth81.py` — PASS rc0: script PRESENT 23400 B at prerun/turn/end (run once; ABSENT-SKIP in HEALTH114, now present); `HANGSYNTH81-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH81-AUDIT.md` PRESENT 94257 B at prerun/end; `RESULT PASS`.
- `scripts/test-release87.py` — PASS rc0: script PRESENT 15650 B at prerun/turn/end (run once; ABSENT at lane first probe); `RELEASE87-AUDIT.md` ABSENT at prerun/end; `RESULT PASS`.
- `scripts/test-assets104.py` — PASS rc0: script PRESENT 11440 B at prerun/turn/end (run once; ABSENT-SKIP in HEALTH114, now present); `ASSETS104-AUDIT.md` PRESENT 21771 B at prerun/end; `RESULT PASS 167/167`.
- `scripts/test-tmpimage105.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `TMPIMAGE105-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-status91.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS91-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS91 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status91.py` ABSENT at prerun/turn/end (not run); `STATUS91-AUDIT.md` ABSENT at prerun/end.
- RELEASE87 — in flight per brief, listed here executed PASS:
  `scripts/test-release87.py` PRESENT 15650 B at prerun/turn/end (run once PASS rc0; ABSENT at lane first probe); `RELEASE87-AUDIT.md` ABSENT at prerun/end.
- HANGSYNTH81 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth81.py` PRESENT 23400 B at prerun/turn/end (run once PASS rc0; ABSENT-SKIP in HEALTH114); `HANGSYNTH81-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH81-AUDIT.md` PRESENT 94257 B at prerun/end.
- ASSETS104 — in flight per brief, listed here executed PASS:
  `scripts/test-assets104.py` PRESENT 11440 B at prerun/turn/end (run once PASS rc0; ABSENT-SKIP in HEALTH114); `ASSETS104-AUDIT.md` PRESENT 21771 B at prerun/end.
- TMPIMAGE105 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage105.py` ABSENT at prerun/turn/end (not run); `TMPIMAGE105-AUDIT.md` ABSENT at prerun/end.
- STOCKREADY15 — in flight per brief, listed here executed PASS:
  `scripts/test-stockready15.py` PRESENT 9523 B at prerun/turn/end (run once PASS rc0); `STOCKREADY15-AUDIT.md` PRESENT 9932 B at prerun/end.
- PUSH184 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push184.py` ABSENT at prerun/turn/end (not run); `PUSH184-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS91/RELEASE87/HANGSYNTH81/ASSETS104/TMPIMAGE105/STOCKREADY15/PUSH184 — state above each (HEAD `81a61ef697866bde912abf4cabe3df993bfe2d26` per HEALTH114 end / HEALTH115 start/prerun/turns/end).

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

## Delta vs HEALTH114 (PASS8/ABSENT5-push184,hangsynth81,release86-at-turn,assets104,status90)

HEALTH114 was PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13 at HEAD start/prerun/turns/end
`81a61ef697866bde912abf4cabe3df993bfe2d26` (5 ABSENT-SKIP at turn
push184/hangsynth81/release86/assets104/status90; substitute stockready2
PASS extra row run once).
HEALTH115 is PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13, HEAD start/prerun/turns/end-capture
`81a61ef697866bde912abf4cabe3df993bfe2d26` → final (cleanup)
`f126b665e9719c4106ae0d35727b0cf772b92724` (3 ABSENT-SKIP at turn
push184/tmpimage105/status91; substitute stockready2
PASS extra row run once).
Delta vs HEALTH114 = PASS +2, FAIL-STATE 0, TRANSIENT-RACE 0,
ABSENT -2, TOTAL 0
(HEALTH114 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
HEALTH115 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
listed present 7→9 at turn, listed PASS 7→9, listed FAIL 0→0).

Overlap PASS→PASS both sweeps (listed): `test-health113.py`,
`test-push183.py`, `test-phoneready16.py`, `test-safety1.py`;
`test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT→PASS here: `test-hangsynth81.py`, `test-assets104.py`
(ABSENT-SKIP in HEALTH114, PASS here).
Newly listed PASS here: `test-health114.py` (predecessor harness),
`test-stockready15.py`, `test-release87.py`.
Newly listed FAIL here: none.
Newly listed ABSENT-SKIP here: `test-tmpimage105.py`, `test-status91.py`
(`test-push184.py` ABSENT-SKIP both sweeps).
Not in this run list (in HEALTH114, no claim here): `test-health112.py`,
`test-photorec14.py`, `test-release86.py`, `test-tmpimage104.py`,
`test-status90.py`.

In-flight state changes since HEALTH114: STATUS91 script+audit still ABSENT at prerun/turn/end, ABSENT-SKIP (successor to STATUS90 ABSENT-SKIP there);
RELEASE87 script PRESENT 15650 B executed PASS, audit ABSENT (successor to RELEASE86 ABSENT-SKIP there, PRESENT 15769 B at HEALTH114 end);
HANGSYNTH81 script PRESENT 23400 B executed PASS, `acpi/HANGSYNTH81-AUDIT.md` PRESENT 94257 B (ABSENT-SKIP there; audit root still ABSENT);
ASSETS104 script PRESENT 11440 B + audit PRESENT 21771 B executed PASS (ABSENT-SKIP there);
TMPIMAGE105 script+audit still ABSENT, ABSENT-SKIP (successor to TMPIMAGE104 PASS there);
STOCKREADY15 script PRESENT 9523 B + audit PRESENT 9932 B executed PASS (newly listed);
PUSH184 script+audit still ABSENT, ABSENT-SKIP (ABSENT-SKIP there);
HEAD `81a61ef697866bde912abf4cabe3df993bfe2d26` HEALTH114 start/prerun/turns/end →
`81a61ef697866bde912abf4cabe3df993bfe2d26` HEALTH115
start/prerun/turns/end-capture → `f126b665e9719c4106ae0d35727b0cf772b92724` HEALTH115 final (cleanup);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health115.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`81a61ef697866bde912abf4cabe3df993bfe2d26`,
  `f126b665e9719c4106ae0d35727b0cf772b92724`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT passes=124 fails=0 scratch_absent=True`,
  `RESULT PASS 167/167`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status91.py`,
  `STATUS91-AUDIT.md`, `scripts/test-release87.py`, `RELEASE87-AUDIT.md`,
  `scripts/test-hangsynth81.py`, `HANGSYNTH81-AUDIT.md`, `acpi/HANGSYNTH81-AUDIT.md`,
  `scripts/test-assets104.py`, `ASSETS104-AUDIT.md`,
  `scripts/test-tmpimage105.py`, `TMPIMAGE105-AUDIT.md`,
  `scripts/test-stockready15.py`, `STOCKREADY15-AUDIT.md`,
  `scripts/test-push183.py`, `PUSH183-AUDIT.md`,
  `scripts/test-push184.py`, `PUSH184-AUDIT.md`,
  `scripts/test-health114.py`, `HEALTH114-AUDIT.md`,
  `scripts/test-health113.py`, `HEALTH113-AUDIT.md`,
  `scripts/test-phoneready16.py`, `PHONEREADY16-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health115/` with count token
  flipped (`PASS: 10` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health115-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health115-test-health115.log`).

## Cleanup

Scratch `tmp/phase-health115/` removed at lane end, verified absent
(`logs/phase-health115-cleanup.log`).
Deliverables only: `HEALTH115-AUDIT.md`, `scripts/test-health115.py`,
`logs/phase-health115-*.log`.
