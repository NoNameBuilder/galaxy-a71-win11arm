# HEALTH155-AUDIT — harness health snapshot #155 (health154, health153, push217, push218, shafix77, stockready29, hangsynth116, release131, assets152, tmpimage158, status127, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH155 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health155/`, removed at end).
Evidence: `logs/phase-health155-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push217 ABSENT-SKIP at turn;
push218 ABSENT-SKIP at turn; no push harness executed this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH155 in-flight state: brief states in-flight
STATUS127/RELEASE131/HANGSYNTH116/ASSETS152/TMPIMAGE158/STOCKREADY29/PUSH217
(HEAD `15978e1a` per HEALTH154, full `15978e1ad645d28ea456b66d77dfd1746214739e`; actual start governs).
HEAD first probe, prerun and all turns this lane:
`e276c21e949809d542cccb3b30e7c306f558fbc9`; no move this lane.
ABSENT-SKIP scripts (push217, push218, hangsynth116, assets152, tmpimage158, status127) still ABSENT at end probe.

## HEAD (start/end)

- HEAD first probe (start): `e276c21e949809d542cccb3b30e7c306f558fbc9`
  (`logs/phase-health155-headstart.log`, `logs/phase-health155-prerun.log`).
- HEAD prerun: `e276c21e949809d542cccb3b30e7c306f558fbc9`.
- HEAD turns: all 12 listed + substitute at
  `e276c21e949809d542cccb3b30e7c306f558fbc9` (HEAD-at-turn in each log).
- HEAD endprobe: `e276c21e949809d542cccb3b30e7c306f558fbc9`
  (`logs/phase-health155-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `e276c21e949809d542cccb3b30e7c306f558fbc9`
  (`logs/phase-health155-end.log`); no move this lane.
- HEALTH154 noted HEAD `15978e1ad645d28ea456b66d77dfd1746214739e` at its end; actual start governs (`e276c21e949809d542cccb3b30e7c306f558fbc9`).
- Prior HEAD: HEALTH154 turns/endprobe/end `15978e1ad645d28ea456b66d77dfd1746214739e`;
  HEALTH153 end `21075aadaf61351bb5a35ae4a086986483411e1b`;
  moved into HEALTH155 at `e276c21e949809d542cccb3b30e7c306f558fbc9` before headstart probe.
- ABSENT-SKIP: 6 at turn — `scripts/test-push217.py`,
  `scripts/test-push218.py`, `scripts/test-hangsynth116.py`,
  `scripts/test-assets152.py`, `scripts/test-tmpimage158.py`,
  `scripts/test-status127.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health155-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 7 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health154.py | 0 | (none) | logs/phase-health155-test-health154.py.log |
| scripts/test-health153.py | 0 | (none) | logs/phase-health155-test-health153.py.log |
| scripts/test-push217.py | ABSENT-SKIP | (none) | logs/phase-health155-test-push217.py.log |
| scripts/test-push218.py | ABSENT-SKIP | (none) | logs/phase-health155-test-push218.py.log |
| scripts/test-shafix77.py | 0 | (none) | logs/phase-health155-test-shafix77.py.log |
| scripts/test-stockready29.py | 0 | (none) | logs/phase-health155-test-stockready29.py.log |
| scripts/test-hangsynth116.py | ABSENT-SKIP | (none) | logs/phase-health155-test-hangsynth116.py.log |
| scripts/test-release131.py | 0 | (none) | logs/phase-health155-test-release131.py.log |
| scripts/test-assets152.py | ABSENT-SKIP | (none) | logs/phase-health155-test-assets152.py.log |
| scripts/test-tmpimage158.py | ABSENT-SKIP | (none) | logs/phase-health155-test-tmpimage158.py.log |
| scripts/test-status127.py | ABSENT-SKIP | (none) | logs/phase-health155-test-status127.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health155-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health155-test-shafix71-substitute.log |

Per-log overall lines: health154 `PASS`;
health153 `PASS`;
push217 `ABSENT-SKIP scripts/test-push217.py absent at turn`;
push218 `ABSENT-SKIP scripts/test-push218.py absent at turn`;
shafix77 `PASS`;
stockready29 `PASS`;
hangsynth116 `ABSENT-SKIP scripts/test-hangsynth116.py absent at turn`;
release131 `RESULT PASS`;
assets152 `ABSENT-SKIP scripts/test-assets152.py absent at turn`;
tmpimage158 `ABSENT-SKIP scripts/test-tmpimage158.py absent at turn`;
status127 `ABSENT-SKIP scripts/test-status127.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lag line this sweep: none as failure (push217/push218 ABSENT-SKIP at turn, no push harness executed); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (HEAD stable `e276c21e949809d542cccb3b30e7c306f558fbc9` prerun→turns→endprobe; push217/push218 ABSENT-SKIP, no push harness executed).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 6 — `scripts/test-push217.py`, `scripts/test-push218.py`, `scripts/test-hangsynth116.py`, `scripts/test-assets152.py`, `scripts/test-tmpimage158.py`, `scripts/test-status127.py` absent at turn.
- `scripts/test-health154.py` — PASS rc0: script PRESENT 3944 B; `HEALTH154-AUDIT.md` PRESENT 17358 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-health153.py` — PASS rc0: script PRESENT 3957 B; `HEALTH153-AUDIT.md` PRESENT 18056 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->7 rejected`.
- `scripts/test-push217.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `PUSH217-AUDIT.md` ABSENT at end probe.
- `scripts/test-push218.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `PUSH218-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix77.py` — PASS rc0: script PRESENT 2994 B; `SHAFIX77-AUDIT.md` PRESENT 6055 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-stockready29.py` — PASS rc0: script PRESENT 9292 B; `STOCKREADY29-AUDIT.md` PRESENT 9475 B; `PASS`; seed line `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
- `scripts/test-hangsynth116.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `HANGSYNTH116-AUDIT.md` ABSENT at end probe.
- `scripts/test-release131.py` — PASS rc0: script PRESENT 15919 B; `RELEASE131-AUDIT.md` PRESENT 30343 B; `RESULT PASS`.
- `scripts/test-assets152.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `ASSETS152-AUDIT.md` ABSENT at end probe.
- `scripts/test-tmpimage158.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `TMPIMAGE158-AUDIT.md` ABSENT at end probe.
- `scripts/test-status127.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `STATUS127-AUDIT.md` PRESENT 50861 B at end probe.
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
- STATUS127 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status127.py` ABSENT at turn/end probe; `STATUS127-AUDIT.md` PRESENT 50861 B at end probe.
- RELEASE131 — in flight per brief, listed here PASS rc0:
  `scripts/test-release131.py` PRESENT 15919 B; `RELEASE131-AUDIT.md` PRESENT 30343 B.
- HANGSYNTH116 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth116.py` ABSENT at turn/end probe; `HANGSYNTH116-AUDIT.md` ABSENT at end probe.
- ASSETS152 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets152.py` ABSENT at turn/end probe; `ASSETS152-AUDIT.md` ABSENT at end probe.
- TMPIMAGE158 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage158.py` ABSENT at turn/end probe; `TMPIMAGE158-AUDIT.md` ABSENT at end probe.
- STOCKREADY29 — in flight per brief, listed here PASS rc0:
  `scripts/test-stockready29.py` PRESENT 9292 B; `STOCKREADY29-AUDIT.md` PRESENT 9475 B.
- PUSH217 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push217.py` ABSENT at turn/end probe; `PUSH217-AUDIT.md` ABSENT at end probe; push218 successor also ABSENT-SKIP here.

In-flight set per brief: STATUS127/RELEASE131/HANGSYNTH116/ASSETS152/TMPIMAGE158/STOCKREADY29/PUSH217 — state above each (HEAD `15978e1a` per HEALTH154, full `15978e1ad645d28ea456b66d77dfd1746214739e`; actual HEALTH155 start `e276c21e949809d542cccb3b30e7c306f558fbc9` governs, stable prerun→turns→endprobe).

## Summary counts

- PASS: 6
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 6
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 6 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
7 executed runs, 0 FAIL-STATE among them.
PASS 6 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 6 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (6): scripts/test-push217.py, scripts/test-push218.py, scripts/test-hangsynth116.py, scripts/test-assets152.py, scripts/test-tmpimage158.py, scripts/test-status127.py

## Delta vs HEALTH154 (PASS8/ABSENT4-push217,push218,tmpimage157,status127)

HEALTH154 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH155 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 8 → 6, FAIL-STATE 0 → 0,
ABSENT 4 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS8/FAIL0/ABSENT4-push217,push218,tmpimage157,status127 HEALTH154 → PASS6/FAIL0/ABSENT6-push217,push218,hangsynth116,assets152,tmpimage158,status127 HEALTH155.
Compact: PASS8/ABSENT4-push217,push218,tmpimage157,status127
Compact now: PASS6/ABSENT6-push217,push218,hangsynth116,assets152,tmpimage158,status127

Overlap PASS→PASS both sweeps (listed): `test-health153.py`, `test-shafix77.py`, `test-safety1.py` PASS both sweeps; `test-health154.py` is new here (predecessor harness, PASS here).
Successor-slot PASS→ABSENT here: `test-hangsynth115.py` PASS HEALTH154 → `test-hangsynth116.py` ABSENT-SKIP here; `test-assets151.py` PASS HEALTH154 → `test-assets152.py` ABSENT-SKIP here.
Successor-slot PASS→PASS here: `test-release130.py` PASS HEALTH154 → `test-release131.py` PASS rc0 here.
Successor-slot ABSENT→ABSENT here: `test-tmpimage157.py` ABSENT-SKIP HEALTH154 → `test-tmpimage158.py` ABSENT-SKIP here; `test-push217.py` ABSENT-SKIP both sweeps; `test-push218.py` ABSENT-SKIP both sweeps; `test-status127.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health154.py` (predecessor harness), `test-stockready29.py`, `test-release131.py`.
Newly listed ABSENT here: `test-hangsynth116.py`, `test-assets152.py`, `test-tmpimage158.py`.
Newly listed FAIL-STATE here: (none).
Not in this run list (in HEALTH154, no claim here): `test-health152.py`,
`test-phoneready26.py`, `test-hangsynth115.py`, `test-release130.py`,
`test-assets151.py`, `test-tmpimage157.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH154: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 6 ABSENT at turn).

In-flight state changes since HEALTH154: HEAD `15978e1ad645d28ea456b66d77dfd1746214739e` HEALTH154 end → `e276c21e949809d542cccb3b30e7c306f558fbc9` HEALTH155 start (actual start governs);
STATUS127 ABSENT-SKIP both sweeps;
RELEASE131 successor to RELEASE130 PASS HEALTH154, PASS rc0 here;
TMPIMAGE158 successor to TMPIMAGE157 ABSENT-SKIP HEALTH154, ABSENT-SKIP here;
HANGSYNTH116 successor to HANGSYNTH115 PASS HEALTH154, ABSENT-SKIP here;
ASSETS152 successor to ASSETS151 PASS HEALTH154, ABSENT-SKIP here;
STOCKREADY29 PASS rc0 here (newly listed, replaces phoneready26 slot);
PUSH217 ABSENT-SKIP HEALTH154 → ABSENT-SKIP here; PUSH218 ABSENT-SKIP both sweeps;
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health155.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHAs
  (`e276c21e949809d542cccb3b30e7c306f558fbc9`,
  `15978e1ad645d28ea456b66d77dfd1746214739e`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (6): scripts/test-push217.py, scripts/test-push218.py, scripts/test-hangsynth116.py, scripts/test-assets152.py, scripts/test-tmpimage158.py, scripts/test-status127.py`,
  `PASS8/FAIL0/ABSENT4-push217,push218,tmpimage157,status127`, `PASS6/FAIL0/ABSENT6-push217,push218,hangsynth116,assets152,tmpimage158,status127`, `PASS8/ABSENT4-push217,push218,tmpimage157,status127`, `PASS6/ABSENT6-push217,push218,hangsynth116,assets152,tmpimage158,status127`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT BLOCKED (audit missing)`,
  `RESULT PASS`,
  `SUPPLY-SOURCE-FOUND`,
  `scripts/test-release129.py`: TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern).
  `rc0x2 TRANSIENT-RACE audit-tail, no edits`,
  `ABSENT-SKIP scripts/test-push217.py absent at turn`,
  `ABSENT-SKIP scripts/test-push218.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth116.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets152.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage158.py absent at turn`,
  `ABSENT-SKIP scripts/test-status127.py absent at turn`,
  `seed: flipped count PASS: 6->4 rejected`, `ok   seed: flipped count PASS: 6->4 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status127.py`,
  `STATUS127-AUDIT.md`, `scripts/test-release131.py`, `RELEASE131-AUDIT.md`,
  `scripts/test-hangsynth116.py`, `HANGSYNTH116-AUDIT.md`,
  `scripts/test-assets152.py`, `ASSETS152-AUDIT.md`,
  `scripts/test-tmpimage158.py`, `TMPIMAGE158-AUDIT.md`,
  `scripts/test-stockready29.py`, `STOCKREADY29-AUDIT.md`,
  `scripts/test-push217.py`, `PUSH217-AUDIT.md`,
  `scripts/test-push218.py`, `PUSH218-AUDIT.md`,
  `scripts/test-health154.py`, `HEALTH154-AUDIT.md`,
  `scripts/test-health153.py`, `HEALTH153-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix77.py`, `SHAFIX77-AUDIT.md`,
  `scripts/test-release129.py`, `RELEASE129-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health155/` with count token
  flipped (`PASS: 6` → `PASS: 4`) must FAIL rc1
  (`logs/phase-health155-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health155-test-health155.py.log`).

## Cleanup

Scratch `tmp/phase-health155/` removed at lane end, verified absent
(`logs/phase-health155-cleanup.log`).
Deliverables only: `HEALTH155-AUDIT.md`, `scripts/test-health155.py`,
`logs/phase-health155-*.log`.
