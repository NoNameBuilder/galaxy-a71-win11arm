# HEALTH156-AUDIT — harness health snapshot #156 (health155, health154, push218, push219, shafix77, pitgate24, hangsynth117, release132, assets153, tmpimage159, status128, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH156 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health156/`, removed at end).
Evidence: `logs/phase-health156-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push218 ABSENT-SKIP at turn;
push219 ABSENT-SKIP at turn; no push harness executed this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH156 in-flight state: brief states in-flight
STATUS128/RELEASE132/HANGSYNTH117/ASSETS153/TMPIMAGE159/PITGATE24/PUSH218
(HEAD `e276c21e` per HEALTH155, full `e276c21e949809d542cccb3b30e7c306f558fbc9`; actual start governs).
HEAD first probe, prerun and all listed turns this lane:
`e276c21e949809d542cccb3b30e7c306f558fbc9`; no move during listed turns (move after endprobe, see HEAD section).
`scripts/test-pitgate24.py` ABSENT at prerun, PRESENT 7511 B at its turn (landed in-flight mid-sweep, between prerun and its turn, HEAD unchanged).
ABSENT-SKIP scripts (push218, push219, hangsynth117, tmpimage159, status128) still ABSENT at end probe.

## HEAD (start/end)

- HEAD first probe (start): `e276c21e949809d542cccb3b30e7c306f558fbc9`
  (`logs/phase-health156-headstart.log`, `logs/phase-health156-prerun.log`).
- HEAD prerun: `e276c21e949809d542cccb3b30e7c306f558fbc9`.
- HEAD turns: all 12 listed + substitute at
  `e276c21e949809d542cccb3b30e7c306f558fbc9` (HEAD-at-turn in each log).
- HEAD endprobe: `e276c21e949809d542cccb3b30e7c306f558fbc9`
  (`logs/phase-health156-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD move after endprobe, before seed run: `e276c21e949809d542cccb3b30e7c306f558fbc9` → `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` (in-flight landing by another lane; seed and post-cleanup harness runs at new HEAD, listed turns all at old HEAD).
- HEAD end: `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`
  (`logs/phase-health156-end.log`); moved once after endprobe this lane, no move during listed turns.
- HEALTH155 noted HEAD `e276c21e949809d542cccb3b30e7c306f558fbc9` at its end; actual start governs (`e276c21e949809d542cccb3b30e7c306f558fbc9`, unchanged).
- Prior HEAD: HEALTH155 turns/endprobe/end `e276c21e949809d542cccb3b30e7c306f558fbc9`;
  HEALTH154 end `15978e1ad645d28ea456b66d77dfd1746214739e`;
  no move HEALTH155→HEALTH156.
- ABSENT-SKIP: 5 at turn — `scripts/test-push218.py`,
  `scripts/test-push219.py`, `scripts/test-hangsynth117.py`,
  `scripts/test-tmpimage159.py`, `scripts/test-status128.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health156-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health155.py | 0 | (none) | logs/phase-health156-test-health155.py.log |
| scripts/test-health154.py | 0 | (none) | logs/phase-health156-test-health154.py.log |
| scripts/test-push218.py | ABSENT-SKIP | (none) | logs/phase-health156-test-push218.py.log |
| scripts/test-push219.py | ABSENT-SKIP | (none) | logs/phase-health156-test-push219.py.log |
| scripts/test-shafix77.py | 0 | (none) | logs/phase-health156-test-shafix77.py.log |
| scripts/test-pitgate24.py | 0 | (none) | logs/phase-health156-test-pitgate24.py.log |
| scripts/test-hangsynth117.py | ABSENT-SKIP | (none) | logs/phase-health156-test-hangsynth117.py.log |
| scripts/test-release132.py | 0 | (none) | logs/phase-health156-test-release132.py.log |
| scripts/test-assets153.py | 0 | (none) | logs/phase-health156-test-assets153.py.log |
| scripts/test-tmpimage159.py | ABSENT-SKIP | (none) | logs/phase-health156-test-tmpimage159.py.log |
| scripts/test-status128.py | ABSENT-SKIP | (none) | logs/phase-health156-test-status128.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health156-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health156-test-shafix71-substitute.log |

Per-log overall lines: health155 `PASS`;
health154 `PASS`;
push218 `ABSENT-SKIP scripts/test-push218.py absent at turn`;
push219 `ABSENT-SKIP scripts/test-push219.py absent at turn`;
shafix77 `PASS`;
pitgate24 `RESULT PASS: 0 failure(s), 50 checks`;
hangsynth117 `ABSENT-SKIP scripts/test-hangsynth117.py absent at turn`;
release132 `RESULT PASS`;
assets153 `RESULT PASS 1038/1038`;
tmpimage159 `ABSENT-SKIP scripts/test-tmpimage159.py absent at turn`;
status128 `ABSENT-SKIP scripts/test-status128.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lag line this sweep: none as failure (push218/push219 ABSENT-SKIP at turn, no push harness executed); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (HEAD stable `e276c21e949809d542cccb3b30e7c306f558fbc9` prerun→turns→endprobe; push218/push219 ABSENT-SKIP, no push harness executed).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push218.py`, `scripts/test-push219.py`, `scripts/test-hangsynth117.py`, `scripts/test-tmpimage159.py`, `scripts/test-status128.py` absent at turn.
- `scripts/test-health155.py` — PASS rc0: script PRESENT 4106 B; `HEALTH155-AUDIT.md` PRESENT 17074 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->4 rejected`.
- `scripts/test-health154.py` — PASS rc0: script PRESENT 3944 B; `HEALTH154-AUDIT.md` PRESENT 17358 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-push218.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `PUSH218-AUDIT.md` ABSENT at end probe.
- `scripts/test-push219.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `PUSH219-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix77.py` — PASS rc0: script PRESENT 2994 B; `SHAFIX77-AUDIT.md` PRESENT 6055 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-pitgate24.py` — PASS rc0: script ABSENT at prerun, PRESENT 7511 B at turn/end probe (landed in-flight mid-sweep); `PITGATE24-AUDIT.md` PRESENT 8568 B at end probe; `RESULT PASS: 0 failure(s), 50 checks`.
- `scripts/test-hangsynth117.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `HANGSYNTH117-AUDIT.md` ABSENT at end probe.
- `scripts/test-release132.py` — PASS rc0: script PRESENT 15889 B; `RELEASE132-AUDIT.md` PRESENT 29451 B; `RESULT PASS`.
- `scripts/test-assets153.py` — PASS rc0: script PRESENT 39986 B; `ASSETS153-AUDIT.md` PRESENT 49616 B; `RESULT PASS 1038/1038`.
- `scripts/test-tmpimage159.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `TMPIMAGE159-AUDIT.md` ABSENT at end probe.
- `scripts/test-status128.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `STATUS128-AUDIT.md` ABSENT at end probe.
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
- STATUS128 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status128.py` ABSENT at turn/end probe; `STATUS128-AUDIT.md` ABSENT at end probe.
- RELEASE132 — in flight per brief, listed here PASS rc0:
  `scripts/test-release132.py` PRESENT 15889 B; `RELEASE132-AUDIT.md` PRESENT 29451 B.
- HANGSYNTH117 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth117.py` ABSENT at turn/end probe; `HANGSYNTH117-AUDIT.md` ABSENT at end probe.
- ASSETS153 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets153.py` PRESENT 39986 B; `ASSETS153-AUDIT.md` PRESENT 49616 B.
- TMPIMAGE159 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage159.py` ABSENT at turn/end probe; `TMPIMAGE159-AUDIT.md` ABSENT at end probe.
- PITGATE24 — in flight per brief, listed here PASS rc0:
  `scripts/test-pitgate24.py` ABSENT at prerun, PRESENT 7511 B at turn/end probe; `PITGATE24-AUDIT.md` PRESENT 8568 B at end probe.
- PUSH218 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push218.py` ABSENT at turn/end probe; `PUSH218-AUDIT.md` ABSENT at end probe; push219 successor also ABSENT-SKIP here.

In-flight set per brief: STATUS128/RELEASE132/HANGSYNTH117/ASSETS153/TMPIMAGE159/PITGATE24/PUSH218 — state above each (HEAD `e276c21e` per HEALTH155, full `e276c21e949809d542cccb3b30e7c306f558fbc9`; actual HEALTH156 start `e276c21e949809d542cccb3b30e7c306f558fbc9` governs, stable prerun→turns→endprobe).

## Summary counts

- PASS: 7
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (7 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 5 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
8 executed runs, 0 FAIL-STATE among them.
PASS 7 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (5): scripts/test-push218.py, scripts/test-push219.py, scripts/test-hangsynth117.py, scripts/test-tmpimage159.py, scripts/test-status128.py

## Delta vs HEALTH155 (PASS6/ABSENT6-push217,push218,hangsynth116,assets152,tmpimage158,status127)

HEALTH155 counts: PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13. HEALTH156 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 6 → 7, FAIL-STATE 0 → 0,
ABSENT 6 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS6/FAIL0/ABSENT6-push217,push218,hangsynth116,assets152,tmpimage158,status127 HEALTH155 → PASS7/FAIL0/ABSENT5-push218,push219,hangsynth117,tmpimage159,status128 HEALTH156.
Compact: PASS6/ABSENT6-push217,push218,hangsynth116,assets152,tmpimage158,status127
Compact now: PASS7/ABSENT5-push218,push219,hangsynth117,tmpimage159,status128

Overlap PASS→PASS both sweeps (listed): `test-health154.py`, `test-shafix77.py`, `test-safety1.py` PASS both sweeps; `test-health155.py` is new here (predecessor harness, PASS here).
Successor-slot ABSENT→PASS here: `test-assets152.py` ABSENT-SKIP HEALTH155 → `test-assets153.py` PASS rc0 here.
Successor-slot PASS→PASS here: `test-release131.py` PASS HEALTH155 → `test-release132.py` PASS rc0 here.
Successor-slot ABSENT→ABSENT here: `test-hangsynth116.py` ABSENT-SKIP HEALTH155 → `test-hangsynth117.py` ABSENT-SKIP here; `test-tmpimage158.py` ABSENT-SKIP HEALTH155 → `test-tmpimage159.py` ABSENT-SKIP here; `test-status127.py` ABSENT-SKIP HEALTH155 → `test-status128.py` ABSENT-SKIP here; `test-push218.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health155.py` (predecessor harness), `test-pitgate24.py`, `test-release132.py`, `test-assets153.py`.
Newly listed ABSENT here: `test-push219.py`, `test-hangsynth117.py`, `test-tmpimage159.py`, `test-status128.py`.
Newly listed FAIL-STATE here: (none).
Not in this run list (in HEALTH155, no claim here): `test-health153.py`,
`test-push217.py`, `test-stockready29.py`, `test-hangsynth116.py`,
`test-release131.py`, `test-assets152.py`, `test-tmpimage158.py`,
`test-status127.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH155: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH155: HEAD `e276c21e949809d542cccb3b30e7c306f558fbc9` HEALTH155 end → `e276c21e949809d542cccb3b30e7c306f558fbc9` HEALTH156 start (actual start governs, no move at start; moved to `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` after endprobe);
STATUS128 successor to STATUS127 ABSENT-SKIP HEALTH155, ABSENT-SKIP here;
RELEASE132 successor to RELEASE131 PASS HEALTH155, PASS rc0 here;
TMPIMAGE159 successor to TMPIMAGE158 ABSENT-SKIP HEALTH155, ABSENT-SKIP here;
HANGSYNTH117 successor to HANGSYNTH116 ABSENT-SKIP HEALTH155, ABSENT-SKIP here;
ASSETS153 successor to ASSETS152 ABSENT-SKIP HEALTH155, PASS rc0 here;
PITGATE24 PASS rc0 here (newly listed, replaces stockready29 slot; landed mid-sweep);
PUSH218 ABSENT-SKIP HEALTH155 → ABSENT-SKIP here; PUSH219 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health156.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`e276c21e949809d542cccb3b30e7c306f558fbc9`,
  `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`,
  `15978e1ad645d28ea456b66d77dfd1746214739e`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push218.py, scripts/test-push219.py, scripts/test-hangsynth117.py, scripts/test-tmpimage159.py, scripts/test-status128.py`,
  `PASS6/FAIL0/ABSENT6-push217,push218,hangsynth116,assets152,tmpimage158,status127`, `PASS7/FAIL0/ABSENT5-push218,push219,hangsynth117,tmpimage159,status128`, `PASS6/ABSENT6-push217,push218,hangsynth116,assets152,tmpimage158,status127`, `PASS7/ABSENT5-push218,push219,hangsynth117,tmpimage159,status128`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 50 checks`,
  `RESULT PASS 1038/1038`,
  `RESULT BLOCKED (audit missing)`,
  `RESULT PASS`,
  `scripts/test-release129.py`: TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern).
  `rc0x2 TRANSIENT-RACE audit-tail, no edits`,
  `ABSENT-SKIP scripts/test-push218.py absent at turn`,
  `ABSENT-SKIP scripts/test-push219.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth117.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage159.py absent at turn`,
  `ABSENT-SKIP scripts/test-status128.py absent at turn`,
  `seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status128.py`,
  `STATUS128-AUDIT.md`, `scripts/test-release132.py`, `RELEASE132-AUDIT.md`,
  `scripts/test-hangsynth117.py`, `HANGSYNTH117-AUDIT.md`,
  `scripts/test-assets153.py`, `ASSETS153-AUDIT.md`,
  `scripts/test-tmpimage159.py`, `TMPIMAGE159-AUDIT.md`,
  `scripts/test-pitgate24.py`, `PITGATE24-AUDIT.md`,
  `scripts/test-push218.py`, `PUSH218-AUDIT.md`,
  `scripts/test-push219.py`, `PUSH219-AUDIT.md`,
  `scripts/test-health155.py`, `HEALTH155-AUDIT.md`,
  `scripts/test-health154.py`, `HEALTH154-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix77.py`, `SHAFIX77-AUDIT.md`,
  `scripts/test-release129.py`, `RELEASE129-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health156/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health156-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health156-test-health156.py.log`).

## Cleanup

Scratch `tmp/phase-health156/` removed at lane end, verified absent
(`logs/phase-health156-cleanup.log`).
Deliverables only: `HEALTH156-AUDIT.md`, `scripts/test-health156.py`,
`logs/phase-health156-*.log`.
