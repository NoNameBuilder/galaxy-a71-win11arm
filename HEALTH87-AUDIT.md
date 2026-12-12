# HEALTH87-AUDIT — harness health snapshot #87 (health86, health85, push158, push159 ABSENT-SKIP, stockready8, phoneready9, hangsynth58, release58, assets74 ABSENT-SKIP, tmpimage67, status67 ABSENT-SKIP, safety1, substitute stockready2; 9 of 12 listed present at turn, 3 ABSENT-SKIP + substitute stockready2 once; 10 executed runs)

Lane HEALTH87 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health87/`, removed at end). Evidence:
`logs/phase-health87-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. The brief
never-run/create instruction for that file was obeyed (short name only here).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push158 PASS with remote-eq-HEAD verbatim below.
Classified TRANSIENT-RACE: 0.

NOTE mid-sweep/prerun landings this sweep: HEAD brief/early/prerun
`8c766bfb89689084da9d1e55b34c3a530088ac76` (8c766bfb PUSH158, per
HEALTH86 end) → `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` between
prerun and first turn; HEAD end
`88539c51d96bc075d0d8d3593b4fab2a32d5b63c`. TMPIMAGE67 script ABSENT at
very early check, PRESENT 4440 B at prerun/turn/end (landed before
prerun, run PASS). PUSH159/STATUS67 scripts ABSENT at prerun/turn,
PRESENT at end (10182 B / 14240 B, landed after their turns, not run,
no retry); PUSH159 audit ABSENT at prerun/end, STATUS67 audit PRESENT
45083 B at prerun/end. ASSETS74 script ABSENT at prerun/turn/end
(not run); ASSETS74 audit ABSENT at prerun, PRESENT 19417 B at end.

## HEAD (start/end)

- HEAD start: `8c766bfb89689084da9d1e55b34c3a530088ac76`
  (`logs/phase-health87-prerun.log`, HEAD-start
  `8c766bfb89689084da9d1e55b34c3a530088ac76`; brief expected HEAD
  8c766bfb PUSH158 per HEALTH86 end, matched at start/prerun).
- HEAD end: `88539c51d96bc075d0d8d3593b4fab2a32d5b63c`
  (`logs/phase-health87-end.log`; runner HEAD-at-turn captures
  `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` at every turn from
  health86 through stockready2 substitute/end; moved between prerun
  and first turn, not mid-sweep after first turn).
- ABSENT-SKIP: 3 at run turn — `scripts/test-push159.py`,
  `scripts/test-assets74.py`, `scripts/test-status67.py` ABSENT at
  their turns (not run; push159/status67 PRESENT at end after their
  turns, assets74 script ABSENT at end); substitute
  `scripts/test-stockready2.py` PRESENT 8236 B at prerun/turn/end,
  run once PASS rc0. Other 9 listed PRESENT at their turn. No retry
  (each harness run once).

## Results (13 table rows: 12 listed incl. 3 ABSENT-SKIP + 1 substitute = 10 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health86.py | 0 | (none) | logs/phase-health87-test-health86.log |
| scripts/test-health85.py | 0 | (none) | logs/phase-health87-test-health85.log |
| scripts/test-push158.py | 0 | (none) | logs/phase-health87-test-push158.log |
| scripts/test-push159.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push159.py` absent at prerun/turn (not run; landed PRESENT 10182 B at end, after its turn) | logs/phase-health87-test-push159.log |
| scripts/test-stockready8.py | 0 | (none) | logs/phase-health87-test-stockready8.log |
| scripts/test-phoneready9.py | 0 | (none) | logs/phase-health87-test-phoneready9.log |
| scripts/test-hangsynth58.py | 0 | (none) | logs/phase-health87-test-hangsynth58.log |
| scripts/test-release58.py | 0 | (none) | logs/phase-health87-test-release58.log |
| scripts/test-assets74.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-assets74.py` absent at prerun/turn/end (not run) | logs/phase-health87-test-assets74.log |
| scripts/test-tmpimage67.py | 0 | (none) | logs/phase-health87-test-tmpimage67.log |
| scripts/test-status67.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status67.py` absent at prerun/turn (not run; landed PRESENT 14240 B at end, after its turn) | logs/phase-health87-test-status67.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health87-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health87-test-stockready2.log |

Per-log overall lines: health86 `PASS`;
health85 `PASS`;
push158 `PASS remote-eq-HEAD remote=88539c51d96bc075d0d8d3593b4fab2a32d5b63c HEAD=88539c51d96bc075d0d8d3593b4fab2a32d5b63c COMMIT=8c766bfb89689084da9d1e55b34c3a530088ac76` + `OVERALL PASS (0 fail)`;
stockready8 `PASS`;
phoneready9 `RESULT passes=106 fails=0 scratch_absent=True` + `OVERALL PASS`;
hangsynth58 `RESULT PASS`;
release58 `RESULT PASS`;
tmpimage67 `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 0 — no executed harness rc1.
- TRANSIENT-RACE: 0 — no occurrence; push158 remote-eq-HEAD
  PASS verbatim above, per brief not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 3 — `scripts/test-push159.py` at prerun/turn (landed after
  turn, at end), `scripts/test-assets74.py` at prerun/turn/end,
  `scripts/test-status67.py` at prerun/turn (landed after turn, at end)
  (substitute stockready2 PASS, run once).
- `scripts/test-health86.py` — PASS rc0 (own predecessor): script
  PRESENT 3445 B at prerun/turn/end; `HEALTH86-AUDIT.md` PRESENT 15977 B at prerun/end.
- `scripts/test-health85.py` — PASS rc0: script PRESENT 3503 B at prerun/turn/end; `HEALTH85-AUDIT.md` PRESENT 15544 B at prerun/end.
- `scripts/test-push158.py` — PASS rc0: script PRESENT 10182 B at prerun/turn/end; `PUSH158-AUDIT.md` PRESENT 3832 B at prerun/end.
- `scripts/test-push159.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 10182 B at end (landed after turn, not run); `PUSH159-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-stockready8.py` — PASS rc0: script PRESENT 9180 B at prerun/turn/end; `STOCKREADY8-AUDIT.md` PRESENT 8131 B at prerun/end.
- `scripts/test-phoneready9.py` — PASS rc0: script PRESENT 9883 B at prerun/turn/end; `PHONEREADY9-AUDIT.md` PRESENT 8332 B at prerun/end.
- `scripts/test-hangsynth58.py` — PASS rc0: script PRESENT 14471 B at prerun/turn/end; `HANGSYNTH58-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH58-AUDIT.md` PRESENT 34074 B at prerun/end.
- `scripts/test-release58.py` — PASS rc0: script PRESENT 22667 B at prerun/turn/end; `RELEASE58-AUDIT.md` PRESENT 32989 B at prerun/end.
- `scripts/test-assets74.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS74-AUDIT.md` ABSENT at prerun, PRESENT 19417 B at end.
- `scripts/test-tmpimage67.py` — PASS rc0: script PRESENT 4440 B at prerun/turn/end (ABSENT at very early check, landed before prerun); `TMPIMAGE67-AUDIT.md` PRESENT 18248 B at prerun/end.
- `scripts/test-status67.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 14240 B at end (landed after turn, not run); `STATUS67-AUDIT.md` PRESENT 45083 B at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at prerun/end check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS67 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status67.py` ABSENT at prerun/turn, PRESENT 14240 B at end (landed after turn, not run); `STATUS67-AUDIT.md` PRESENT 45083 B at prerun/end.
- RELEASE58 — in flight per brief, listed here and executed PASS:
  `scripts/test-release58.py` PRESENT 22667 B at prerun/turn/end; `RELEASE58-AUDIT.md` PRESENT 32989 B at prerun/end.
- HANGSYNTH58 — in flight per brief, listed here and executed PASS:
  `scripts/test-hangsynth58.py` PRESENT 14471 B at prerun/turn/end; `HANGSYNTH58-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH58-AUDIT.md` PRESENT 34074 B at prerun/end.
- ASSETS74 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets74.py` ABSENT at prerun/turn/end (not run); `ASSETS74-AUDIT.md` ABSENT at prerun, PRESENT 19417 B at end.
- TMPIMAGE67 — in flight per brief, listed here and executed PASS:
  `scripts/test-tmpimage67.py` PRESENT 4440 B at prerun/turn/end (ABSENT at very early check, landed before prerun); `TMPIMAGE67-AUDIT.md` PRESENT 18248 B at prerun/end.
- STOCKREADY8 — in flight per brief, listed here and executed PASS:
  `scripts/test-stockready8.py` PRESENT 9180 B at prerun/turn/end; `STOCKREADY8-AUDIT.md` PRESENT 8131 B at prerun/end.
- PUSH159 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push159.py` ABSENT at prerun/turn, PRESENT 10182 B at end (landed after turn, not run); `PUSH159-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS67/RELEASE58/HANGSYNTH58/ASSETS74/TMPIMAGE67/STOCKREADY8/PUSH159 — state above each (HEAD 8c766bfb PUSH158 per HEALTH86 end / start/prerun; HEAD end `88539c51d96bc075d0d8d3593b4fab2a32d5b63c`, moved between prerun and first turn).

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (9 present at turn + 3 ABSENT-SKIP:
`scripts/test-push159.py`, `scripts/test-assets74.py`,
`scripts/test-status67.py`) + 1 substitute row
`scripts/test-stockready2.py` (run once for the absent slots);
10 executed runs with 0 FAIL among them.
PASS 10 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH86 (PASS9/ABSENT4-push158,release58,assets73,status66)

HEALTH86 was PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13 at HEAD start
`ac4bf5bff93ac13dc7669b9856747d065c78863f` → end
`8c766bfb89689084da9d1e55b34c3a530088ac76` (4 ABSENT-SKIP push158 +
release58 + assets73 + status66 at turn + substitute stockready2 PASS;
push157 PASS remote-eq-HEAD).
HEALTH87 is PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13, HEAD start
`8c766bfb89689084da9d1e55b34c3a530088ac76` → end
`88539c51d96bc075d0d8d3593b4fab2a32d5b63c` (brief/early/start/prerun 8c766bfb PUSH158,
moved between prerun and first turn to 88539c51; 3 ABSENT-SKIP push159 + assets74 +
status67 at turn + substitute stockready2 PASS; push158 PASS remote-eq-HEAD verbatim).
Delta = PASS +1, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT -1, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 8→9, listed PASS 8→9).
Counts differ from HEALTH86 by one fewer ABSENT slot and one more PASS;
composition rotated (see below).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health85.py`,
`test-phoneready9.py`, `test-safety1.py`;
substitute both sweeps: `test-stockready2.py`.
ABSENT-SKIP→PASS here: `test-push158.py` (ABSENT-SKIP in HEALTH86, PASS rc0 here),
`test-release58.py` (ABSENT-SKIP in HEALTH86, PASS rc0 here).
Newly listed PASS here: `test-health86.py` (own predecessor),
`test-stockready8.py`, `test-hangsynth58.py`, `test-tmpimage67.py`.
Newly listed ABSENT-SKIP here: `test-push159.py` (script landed after its turn, PRESENT at end, not run),
`test-assets74.py` (script ABSENT at end, audit PRESENT at end, not run), `test-status67.py`
(script landed after its turn, PRESENT at end, not run).
Not in this run list (in HEALTH86, no claim here): `test-health84.py`,
`test-push157.py`, `test-photorec7.py`, `test-hangsynth57.py`,
`test-assets73.py`, `test-tmpimage66.py`, `test-status66.py`.

In-flight state changes since HEALTH86 brief captures: PUSH158 landed
(script+audit PRESENT) and executed PASS remote-eq-HEAD;
RELEASE58 landed (script+audit PRESENT) and executed PASS;
STOCKREADY8 landed elsewhere and executed PASS;
HANGSYNTH58 landed (script PRESENT, acpi audit PRESENT, root audit ABSENT)
and executed PASS;
TMPIMAGE67 landed elsewhere and executed PASS (TMPIMAGE67 script
ABSENT at very early check, PRESENT before prerun);
PUSH159/STATUS67 scripts landed after their turns (ABSENT turn →
PRESENT end, not run); PUSH159 audit still ABSENT at end,
STATUS67 audit PRESENT at prerun/end;
ASSETS74 script still ABSENT at end, audit landed by end (not run);
HEAD `8c766bfb89689084da9d1e55b34c3a530088ac76` (brief/start/prerun) →
`88539c51d96bc075d0d8d3593b4fab2a32d5b63c` between prerun and first turn,
unchanged to end;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health87.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`8c766bfb89689084da9d1e55b34c3a530088ac76`,
  `88539c51d96bc075d0d8d3593b4fab2a32d5b63c`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=88539c51d96bc075d0d8d3593b4fab2a32d5b63c HEAD=88539c51d96bc075d0d8d3593b4fab2a32d5b63c COMMIT=8c766bfb89689084da9d1e55b34c3a530088ac76`,
  `RESULT passes=106 fails=0 scratch_absent=True`,
  `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status67.py`,
  `STATUS67-AUDIT.md`, `scripts/test-release58.py`, `RELEASE58-AUDIT.md`,
  `scripts/test-hangsynth58.py`, `HANGSYNTH58-AUDIT.md`,
  `acpi/HANGSYNTH58-AUDIT.md`, `scripts/test-assets74.py`, `ASSETS74-AUDIT.md`,
  `scripts/test-tmpimage67.py`, `TMPIMAGE67-AUDIT.md`,
  `scripts/test-stockready8.py`, `STOCKREADY8-AUDIT.md`,
  `scripts/test-push159.py`, `PUSH159-AUDIT.md`,
  `scripts/test-push158.py`, `PUSH158-AUDIT.md`,
  `scripts/test-phoneready9.py`, `PHONEREADY9-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health86.py`, `HEALTH86-AUDIT.md`,
  `scripts/test-health85.py`, `HEALTH85-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health87/` with count token
  flipped (`PASS: 10` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health87-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health87-test-health87.log`).

## Cleanup

Scratch `tmp/phase-health87/` removed at lane end, verified absent
(`logs/phase-health87-cleanup.log`).
Deliverables only: `HEALTH87-AUDIT.md`, `scripts/test-health87.py`,
`logs/phase-health87-*.log`.
