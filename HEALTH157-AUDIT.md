# HEALTH157-AUDIT — harness health snapshot #157 (health156, health155, push218, push219, shafix77, devsess27, hangsynth118, release133, assets154, tmpimage160, status129, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH157 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health157/`, removed at end).
Evidence: `logs/phase-health157-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push218 executed PASS rc0 with
`PASS remote-eq-HEAD remote=debe2b90149ce9f3cb9ed2e55775b64c36700bc6 HEAD=debe2b90149ce9f3cb9ed2e55775b64c36700bc6 COMMIT=debe2b90149ce9f3cb9ed2e55775b64c36700bc6`;
push219 ABSENT-SKIP at turn.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH157 in-flight state: brief states in-flight
STATUS129/RELEASE133/HANGSYNTH118/ASSETS154/TMPIMAGE160/DEVSESS27/PUSH218
(HEALTH156 HEAD start e276c21e all turns, end debe2b90149ce9f3cb9ed2e55775b64c36700bc6 moved after endprobe; actual start governs).
HEAD first probe, prerun and all listed turns this lane:
`debe2b90149ce9f3cb9ed2e55775b64c36700bc6`; no move during listed turns or to endprobe.
ABSENT-SKIP scripts (push219, devsess27, hangsynth118, status129) absent at prerun/turn; endprobe HEAD unchanged (see HEAD section).

## HEAD (start/end)

- HEAD first probe (start): `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`
  (`logs/phase-health157-headstart.log`, `logs/phase-health157-prerun.log`).
- HEAD prerun: `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`.
- HEAD turns: all 12 listed + substitute at
  `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` (HEAD-at-turn in each log).
- HEAD endprobe: `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`
  (`logs/phase-health157-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD move after endprobe/seed, before post-cleanup harness rerun: `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` → `2a64f82874cc876a5285328833c4f2f6d7e3f73a` (in-flight landing by another lane; listed turns + seed all at old HEAD, post-cleanup rerun at new HEAD).
- HEAD end: `2a64f82874cc876a5285328833c4f2f6d7e3f73a`
  (`logs/phase-health157-end.log`); moved once after endprobe this lane, no move during listed turns.
- HEALTH156 noted HEAD `e276c21e949809d542cccb3b30e7c306f558fbc9` at its start/turns/endprobe, end `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` moved after endprobe; HEALTH157 actual start governs (`debe2b90149ce9f3cb9ed2e55775b64c36700bc6`).
- Prior HEAD: HEALTH156 turns/endprobe `e276c21e949809d542cccb3b30e7c306f558fbc9`, end `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`;
  HEALTH155 end `e276c21e949809d542cccb3b30e7c306f558fbc9`;
  HEALTH154 end `15978e1ad645d28ea456b66d77dfd1746214739e`.
- ABSENT-SKIP: 4 at turn — `scripts/test-push219.py`,
  `scripts/test-devsess27.py`, `scripts/test-hangsynth118.py`,
  `scripts/test-status129.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health157-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 9 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health156.py | 0 | (none) | logs/phase-health157-test-health156.py.log |
| scripts/test-health155.py | 0 | (none) | logs/phase-health157-test-health155.py.log |
| scripts/test-push218.py | 0 | (none) | logs/phase-health157-test-push218.py.log |
| scripts/test-push219.py | ABSENT-SKIP | (none) | logs/phase-health157-test-push219.py.log |
| scripts/test-shafix77.py | 0 | (none) | logs/phase-health157-test-shafix77.py.log |
| scripts/test-devsess27.py | ABSENT-SKIP | (none) | logs/phase-health157-test-devsess27.py.log |
| scripts/test-hangsynth118.py | ABSENT-SKIP | (none) | logs/phase-health157-test-hangsynth118.py.log |
| scripts/test-release133.py | 0 | (none) | logs/phase-health157-test-release133.py.log |
| scripts/test-assets154.py | 0 | (none) | logs/phase-health157-test-assets154.py.log |
| scripts/test-tmpimage160.py | 0 | (none) | logs/phase-health157-test-tmpimage160.py.log |
| scripts/test-status129.py | ABSENT-SKIP | (none) | logs/phase-health157-test-status129.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health157-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health157-test-shafix71-substitute.log |

Per-log overall lines: health156 `PASS`;
health155 `PASS`;
push218 `OVERALL PASS (0 fail)`;
push219 `ABSENT-SKIP scripts/test-push219.py absent at turn`;
shafix77 `PASS`;
devsess27 `ABSENT-SKIP scripts/test-devsess27.py absent at turn`;
hangsynth118 `ABSENT-SKIP scripts/test-hangsynth118.py absent at turn`;
release133 `RESULT PASS`;
assets154 `RESULT PASS 1077/1077`;
tmpimage160 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status129 `ABSENT-SKIP scripts/test-status129.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=debe2b90149ce9f3cb9ed2e55775b64c36700bc6 HEAD=debe2b90149ce9f3cb9ed2e55775b64c36700bc6 COMMIT=debe2b90149ce9f3cb9ed2e55775b64c36700bc6` (push218 PASS, no lag failure); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push218 remote-eq-HEAD PASS at unchanged HEAD `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`; push219 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 4 — `scripts/test-push219.py`, `scripts/test-devsess27.py`, `scripts/test-hangsynth118.py`, `scripts/test-status129.py` absent at turn.
- `scripts/test-health156.py` — PASS rc0: script PRESENT 4072 B; `HEALTH156-AUDIT.md` PRESENT 17764 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health155.py` — PASS rc0: script PRESENT 4106 B; `HEALTH155-AUDIT.md` PRESENT 17074 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->4 rejected`.
- `scripts/test-push218.py` — PASS rc0: script PRESENT 10721 B; `PUSH218-AUDIT.md` PRESENT 4395 B; `OVERALL PASS (0 fail)`; remote line above.
- `scripts/test-push219.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `PUSH219-AUDIT.md` ABSENT at prerun.
- `scripts/test-shafix77.py` — PASS rc0: script PRESENT 2994 B; `SHAFIX77-AUDIT.md` PRESENT 6055 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-devsess27.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `DEVSESS27-AUDIT.md` ABSENT at prerun.
- `scripts/test-hangsynth118.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `HANGSYNTH118-AUDIT.md` ABSENT at prerun.
- `scripts/test-release133.py` — PASS rc0: script PRESENT 15098 B; `RELEASE133-AUDIT.md` PRESENT 27890 B; `RESULT PASS`.
- `scripts/test-assets154.py` — PASS rc0: script PRESENT 40894 B; `ASSETS154-AUDIT.md` PRESENT 50935 B; `RESULT PASS 1077/1077`.
- `scripts/test-tmpimage160.py` — PASS rc0: script PRESENT 6578 B; `TMPIMAGE160-AUDIT.md` PRESENT 22848 B; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status129.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `STATUS129-AUDIT.md` ABSENT at prerun.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

SHAFIX77 disposition (quoted verbatim from `SHAFIX77-AUDIT.md`):
`scripts/test-release129.py`: TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern).
Brief shorthand verbatim: rc0x2 TRANSIENT-RACE audit-tail, no edits.
Subject rerun line verbatim: `RESULT PASS`.
HEALTH153 subject fails verbatim quoted there: `RESULT BLOCKED (audit missing)` rc=2.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS129 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status129.py` ABSENT at turn; `STATUS129-AUDIT.md` ABSENT at prerun.
- RELEASE133 — in flight per brief, listed here PASS rc0:
  `scripts/test-release133.py` PRESENT 15098 B; `RELEASE133-AUDIT.md` PRESENT 27890 B.
- HANGSYNTH118 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth118.py` ABSENT at turn; `HANGSYNTH118-AUDIT.md` ABSENT at prerun.
- ASSETS154 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets154.py` PRESENT 40894 B; `ASSETS154-AUDIT.md` PRESENT 50935 B.
- TMPIMAGE160 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage160.py` PRESENT 6578 B; `TMPIMAGE160-AUDIT.md` PRESENT 22848 B.
- DEVSESS27 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-devsess27.py` ABSENT at turn; `DEVSESS27-AUDIT.md` ABSENT at prerun.
- PUSH218 — in flight per brief, listed here PASS rc0:
  `scripts/test-push218.py` PRESENT 10721 B; `PUSH218-AUDIT.md` PRESENT 4395 B; push219 successor ABSENT-SKIP here.

In-flight set per brief: STATUS129/RELEASE133/HANGSYNTH118/ASSETS154/TMPIMAGE160/DEVSESS27/PUSH218 — state above each (HEALTH156 HEAD start e276c21e all turns, end debe2b90149ce9f3cb9ed2e55775b64c36700bc6 moved after endprobe; actual HEALTH157 start `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` governs, stable prerun→turns→endprobe).

## Summary counts

- PASS: 8
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 4 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
9 executed runs, 0 FAIL-STATE among them.
PASS 8 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push219.py, scripts/test-devsess27.py, scripts/test-hangsynth118.py, scripts/test-status129.py

## Delta vs HEALTH156 (PASS7/ABSENT5-push218,push219,hangsynth117,tmpimage159,status128)

HEALTH156 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH157 counts:
PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 7 → 8, FAIL-STATE 0 → 0,
ABSENT 5 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS7/FAIL0/ABSENT5-push218,push219,hangsynth117,tmpimage159,status128 HEALTH156 → PASS8/FAIL0/ABSENT4-push219,devsess27,hangsynth118,status129 HEALTH157.
Compact: PASS7/ABSENT5-push218,push219,hangsynth117,tmpimage159,status128
Compact now: PASS8/ABSENT4-push219,devsess27,hangsynth118,status129

Overlap PASS→PASS both sweeps (listed): `test-health155.py`, `test-shafix77.py`, `test-safety1.py` PASS both sweeps; `test-health156.py` is new here (predecessor harness, PASS here).
Successor-slot ABSENT→PASS here: `test-push218.py` ABSENT-SKIP HEALTH156 → PASS rc0 here; `test-tmpimage159.py` ABSENT-SKIP HEALTH156 → `test-tmpimage160.py` PASS rc0 here.
Successor-slot PASS→PASS here: `test-release132.py` PASS HEALTH156 → `test-release133.py` PASS rc0 here; `test-assets153.py` PASS HEALTH156 → `test-assets154.py` PASS rc0 here.
Successor-slot ABSENT→ABSENT here: `test-hangsynth117.py` ABSENT-SKIP HEALTH156 → `test-hangsynth118.py` ABSENT-SKIP here; `test-status128.py` ABSENT-SKIP HEALTH156 → `test-status129.py` ABSENT-SKIP here; `test-push219.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health156.py` (predecessor harness), `test-push218.py`, `test-release133.py`, `test-assets154.py`, `test-tmpimage160.py`.
Newly listed ABSENT here: `test-devsess27.py`, `test-hangsynth118.py`, `test-status129.py`.
Newly listed FAIL-STATE here: (none).
Not in this run list (in HEALTH156, no claim here): `test-health154.py`,
`test-pitgate24.py`, `test-hangsynth117.py`,
`test-release132.py`, `test-assets153.py`, `test-tmpimage159.py`,
`test-status128.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH156: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 4 ABSENT at turn).

In-flight state changes since HEALTH156: HEAD `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` HEALTH156 end → `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` HEALTH157 start (actual start governs, no move at start);
STATUS129 successor to STATUS128 ABSENT-SKIP HEALTH156, ABSENT-SKIP here;
RELEASE133 successor to RELEASE132 PASS HEALTH156, PASS rc0 here;
TMPIMAGE160 successor to TMPIMAGE159 ABSENT-SKIP HEALTH156, PASS rc0 here;
HANGSYNTH118 successor to HANGSYNTH117 ABSENT-SKIP HEALTH156, ABSENT-SKIP here;
ASSETS154 successor to ASSETS153 PASS HEALTH156, PASS rc0 here;
DEVSESS27 ABSENT-SKIP here (newly listed);
PUSH218 ABSENT-SKIP HEALTH156 → PASS rc0 here; PUSH219 ABSENT-SKIP both sweeps;
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health157.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`2a64f82874cc876a5285328833c4f2f6d7e3f73a`,
  `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`,
  `e276c21e949809d542cccb3b30e7c306f558fbc9`,
  `15978e1ad645d28ea456b66d77dfd1746214739e`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push219.py, scripts/test-devsess27.py, scripts/test-hangsynth118.py, scripts/test-status129.py`,
  `PASS7/FAIL0/ABSENT5-push218,push219,hangsynth117,tmpimage159,status128`, `PASS8/FAIL0/ABSENT4-push219,devsess27,hangsynth118,status129`, `PASS7/ABSENT5-push218,push219,hangsynth117,tmpimage159,status128`, `PASS8/ABSENT4-push219,devsess27,hangsynth118,status129`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS 1077/1077`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT BLOCKED (audit missing)`,
  `RESULT PASS`,
  `scripts/test-release129.py`: TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern).
  `rc0x2 TRANSIENT-RACE audit-tail, no edits`,
  `ABSENT-SKIP scripts/test-push219.py absent at turn`,
  `ABSENT-SKIP scripts/test-devsess27.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth118.py absent at turn`,
  `ABSENT-SKIP scripts/test-status129.py absent at turn`,
  `seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped count PASS: 8->6 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status129.py`,
  `STATUS129-AUDIT.md`, `scripts/test-release133.py`, `RELEASE133-AUDIT.md`,
  `scripts/test-hangsynth118.py`, `HANGSYNTH118-AUDIT.md`,
  `scripts/test-assets154.py`, `ASSETS154-AUDIT.md`,
  `scripts/test-tmpimage160.py`, `TMPIMAGE160-AUDIT.md`,
  `scripts/test-devsess27.py`, `DEVSESS27-AUDIT.md`,
  `scripts/test-push218.py`, `PUSH218-AUDIT.md`,
  `scripts/test-push219.py`, `PUSH219-AUDIT.md`,
  `scripts/test-health156.py`, `HEALTH156-AUDIT.md`,
  `scripts/test-health155.py`, `HEALTH155-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix77.py`, `SHAFIX77-AUDIT.md`,
  `scripts/test-release129.py`, `RELEASE129-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health157/` with count token
  flipped (`PASS: 8` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health157-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health157-test-health157.py.log`).

## Cleanup

Scratch `tmp/phase-health157/` removed at lane end, verified absent
(`logs/phase-health157-cleanup.log`).
Deliverables only: `HEALTH157-AUDIT.md`, `scripts/test-health157.py`,
`logs/phase-health157-*.log`.
