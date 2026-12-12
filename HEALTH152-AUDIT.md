# HEALTH152-AUDIT — harness health snapshot #152 (health151, health150, push216, push217, shafix76, devsess26, hangsynth114, release128, assets149, tmpimage154, status125, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH152 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health152/`, removed at end).
Evidence: `logs/phase-health152-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push216 ABSENT-SKIP at turn;
push217 ABSENT-SKIP at turn; no push harness executed this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH152 in-flight state: brief states in-flight
STATUS125/RELEASE128/HANGSYNTH114/ASSETS149/TMPIMAGE154/DEVSESS26/PUSH216
(HEAD `21075aadaf61351bb5a35ae4a086986483411e1b` per HEALTH151 end; actual start governs).
HEAD first probe, prerun and all turns this lane:
`21075aadaf61351bb5a35ae4a086986483411e1b`; no move this lane.
Post-turn race: none observed at end probe — all 5 ABSENT-SKIP scripts still ABSENT at end probe, no rerun; `RELEASE128-AUDIT.md` PRESENT 29160 B at turn/end probe though `scripts/test-release128.py` ABSENT at turn/end probe, no rerun.

## HEAD (start/end)

- HEAD first probe (start): `21075aadaf61351bb5a35ae4a086986483411e1b`
  (`logs/phase-health152-headstart.log`, `logs/phase-health152-prerun.log`).
- HEAD prerun: `21075aadaf61351bb5a35ae4a086986483411e1b`.
- HEAD turns: all 12 listed + substitute at
  `21075aadaf61351bb5a35ae4a086986483411e1b` (HEAD-at-turn in each log).
- HEAD endprobe: `21075aadaf61351bb5a35ae4a086986483411e1b`
  (`logs/phase-health152-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `21075aadaf61351bb5a35ae4a086986483411e1b`
  (`logs/phase-health152-end.log`); no move this lane.
- SHAFIX76 noted HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` at its final; actual start governs (`21075aadaf61351bb5a35ae4a086986483411e1b`).
- Prior HEAD: HEALTH151 turns/endprobe `9f1a63bbc616fb0cc4f5dc882052480826226c56`, end `21075aadaf61351bb5a35ae4a086986483411e1b`;
  HEALTH150 turns/end `9f1a63bbc616fb0cc4f5dc882052480826226c56`;
  stable into HEALTH152 at HEALTH151 end.
- ABSENT-SKIP: 5 at turn — `scripts/test-push216.py`,
  `scripts/test-push217.py`, `scripts/test-devsess26.py`,
  `scripts/test-release128.py`, `scripts/test-assets149.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health152-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health151.py | 0 | (none) | logs/phase-health152-test-health151.py.log |
| scripts/test-health150.py | 0 | (none) | logs/phase-health152-test-health150.py.log |
| scripts/test-push216.py | ABSENT-SKIP | (none) | logs/phase-health152-test-push216.py.log |
| scripts/test-push217.py | ABSENT-SKIP | (none) | logs/phase-health152-test-push217.py.log |
| scripts/test-shafix76.py | 0 | (none) | logs/phase-health152-test-shafix76.py.log |
| scripts/test-devsess26.py | ABSENT-SKIP | (none) | logs/phase-health152-test-devsess26.py.log |
| scripts/test-hangsynth114.py | 0 | (none) | logs/phase-health152-test-hangsynth114.py.log |
| scripts/test-release128.py | ABSENT-SKIP | (none) | logs/phase-health152-test-release128.py.log |
| scripts/test-assets149.py | ABSENT-SKIP | (none) | logs/phase-health152-test-assets149.py.log |
| scripts/test-tmpimage154.py | 0 | (none) | logs/phase-health152-test-tmpimage154.py.log |
| scripts/test-status125.py | 0 | (none) | logs/phase-health152-test-status125.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health152-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health152-test-shafix71-substitute.log |

Per-log overall lines: health151 `PASS`;
health150 `PASS`;
push216 `ABSENT-SKIP scripts/test-push216.py absent at turn`;
push217 `ABSENT-SKIP scripts/test-push217.py absent at turn`;
shafix76 `PASS`;
devsess26 `ABSENT-SKIP scripts/test-devsess26.py absent at turn`;
hangsynth114 `PASS hangsynth114: chain PASS-L5, D114-01 STOCKSESS26-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`;
release128 `ABSENT-SKIP scripts/test-release128.py absent at turn`;
assets149 `ABSENT-SKIP scripts/test-assets149.py absent at turn`;
tmpimage154 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status125 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lag line this sweep: none as failure (push216/push217 ABSENT-SKIP at turn, no push harness executed); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (HEAD stable `21075aadaf61351bb5a35ae4a086986483411e1b` prerun→turns→endprobe).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push216.py`, `scripts/test-push217.py`, `scripts/test-devsess26.py`, `scripts/test-release128.py`, `scripts/test-assets149.py` absent at turn.
- `scripts/test-health151.py` — PASS rc0: script PRESENT 4323 B; `HEALTH151-AUDIT.md` PRESENT 18143 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health150.py` — PASS rc0: script PRESENT 4036 B; `HEALTH150-AUDIT.md` PRESENT 17659 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-push216.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `PUSH216-AUDIT.md` ABSENT at end probe.
- `scripts/test-push217.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `PUSH217-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix76.py` — PASS rc0: script PRESENT 3167 B; `SHAFIX76-AUDIT.md` PRESENT 6992 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-devsess26.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `DEVSESS26-AUDIT.md` ABSENT at end probe.
- `scripts/test-hangsynth114.py` — PASS rc0: script PRESENT 10852 B; `HANGSYNTH114-AUDIT.md` ABSENT at end probe; `PASS hangsynth114: chain PASS-L5, D114-01 STOCKSESS26-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`.
- `scripts/test-release128.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn/end probe; `RELEASE128-AUDIT.md` PRESENT 29160 B at end probe (no rerun per no-retry rule).
- `scripts/test-assets149.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `ASSETS149-AUDIT.md` ABSENT at end probe.
- `scripts/test-tmpimage154.py` — PASS rc0: script PRESENT 5854 B; `TMPIMAGE154-AUDIT.md` PRESENT 22399 B; `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status125.py` — PASS rc0: script PRESENT 21133 B; `STATUS125-AUDIT.md` PRESENT 59395 B; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

SHAFIX76 disposition (quoted verbatim from `SHAFIX76-AUDIT.md`):
`scripts/test-hangsynth111.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-75 pattern).
Brief shorthand verbatim: rc0x2 TRANSIENT-RACE script/audit-tail, no edits.
Subject rerun line verbatim: `PASS hangsynth111: chain PASS-L5, D111-01 STOCKSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS125 — in flight per brief, listed here PASS rc0:
  `scripts/test-status125.py` PRESENT 21133 B; `STATUS125-AUDIT.md` PRESENT 59395 B.
- RELEASE128 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release128.py` ABSENT at turn/end probe; `RELEASE128-AUDIT.md` PRESENT 29160 B at end probe.
- HANGSYNTH114 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth114.py` PRESENT 10852 B; `HANGSYNTH114-AUDIT.md` ABSENT at end probe.
- ASSETS149 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets149.py` ABSENT at turn/end probe; `ASSETS149-AUDIT.md` ABSENT at end probe.
- TMPIMAGE154 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage154.py` PRESENT 5854 B; `TMPIMAGE154-AUDIT.md` PRESENT 22399 B.
- DEVSESS26 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-devsess26.py` ABSENT at turn/end probe; `DEVSESS26-AUDIT.md` ABSENT at end probe.
- PUSH216 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push216.py` ABSENT at turn/end probe; `PUSH216-AUDIT.md` ABSENT at end probe; push217 successor also ABSENT-SKIP here.

In-flight set per brief: STATUS125/RELEASE128/HANGSYNTH114/ASSETS149/TMPIMAGE154/DEVSESS26/PUSH216 — state above each (HEAD `21075aadaf61351bb5a35ae4a086986483411e1b` per HEALTH151 end; actual HEALTH152 start `21075aadaf61351bb5a35ae4a086986483411e1b` governs, stable prerun→turns→endprobe).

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
ABSENT harnesses (5): scripts/test-push216.py, scripts/test-push217.py, scripts/test-devsess26.py, scripts/test-release128.py, scripts/test-assets149.py

## Delta vs HEALTH151 (PASS7/ABSENT5-push215,push216,release127,assets149,status125)

HEALTH151 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH152 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 7 → 7, FAIL-STATE 0 → 0,
ABSENT 5 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS7/ABSENT5-push215,push216,release127,assets149,status125 HEALTH151 → PASS7/ABSENT5-push216,push217,devsess26,release128,assets149 HEALTH152.
Compact: PASS7/ABSENT5-push215,push216,release127,assets149,status125
Compact now: PASS7/ABSENT5-push216,push217,devsess26,release128,assets149

Overlap PASS→PASS both sweeps (listed): `test-health150.py`, `test-shafix76.py`, `test-safety1.py` PASS both sweeps; `test-health151.py` is new here (predecessor harness, PASS here).
Successor-slot PASS→PASS here: `test-tmpimage153.py` PASS HEALTH151 → `test-tmpimage154.py` PASS here; `test-hangsynth113.py` PASS HEALTH151 → `test-hangsynth114.py` PASS here.
Successor-slot ABSENT→PASS here: `test-status125.py` ABSENT-SKIP HEALTH151 → PASS rc0 here (same listed name, now present).
Successor-slot ABSENT→ABSENT here: `test-release127.py` ABSENT-SKIP HEALTH151 → `test-release128.py` ABSENT-SKIP here; `test-assets149.py` ABSENT-SKIP both sweeps; `test-push216.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health151.py` (predecessor harness), `test-hangsynth114.py`, `test-tmpimage154.py`.
Newly listed ABSENT-SKIP here: `test-push217.py`, `test-devsess26.py`, `test-release128.py` (successor slots); `test-assets149.py` ABSENT-SKIP both sweeps.
Not in this run list (in HEALTH151, no claim here): `test-health149.py`,
`test-push215.py`, `test-stocksess26.py`, `test-hangsynth113.py`, `test-release127.py`, `test-tmpimage153.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH151: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH151: HEAD `21075aadaf61351bb5a35ae4a086986483411e1b` HEALTH151 end → `21075aadaf61351bb5a35ae4a086986483411e1b` HEALTH152 start (stable per HEALTH151 end; actual start governs);
STATUS125 ABSENT-SKIP HEALTH151 → PASS rc0 here;
RELEASE128 successor to RELEASE127 ABSENT-SKIP HEALTH151, ABSENT-SKIP here (audit PRESENT end probe);
TMPIMAGE154 successor to TMPIMAGE153 PASS HEALTH151, PASS rc0 here;
HANGSYNTH114 successor to HANGSYNTH113 PASS HEALTH151, PASS rc0 here;
ASSETS149 ABSENT-SKIP HEALTH151 → ABSENT-SKIP here;
DEVSESS26 new listed here ABSENT-SKIP (stocksess26 PASS HEALTH151, not listed here);
PUSH216 ABSENT-SKIP HEALTH151 → ABSENT-SKIP here; PUSH217 new listed here ABSENT-SKIP (successor slot);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health152.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`21075aadaf61351bb5a35ae4a086986483411e1b`,
  `9f1a63bbc616fb0cc4f5dc882052480826226c56`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push216.py, scripts/test-push217.py, scripts/test-devsess26.py, scripts/test-release128.py, scripts/test-assets149.py`,
  `PASS7/ABSENT5-push215,push216,release127,assets149,status125`, `PASS7/ABSENT5-push216,push217,devsess26,release128,assets149`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS hangsynth114: chain PASS-L5, D114-01 STOCKSESS26-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `scripts/test-hangsynth111.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-75 pattern).
  `rc0x2 TRANSIENT-RACE script/audit-tail, no edits`,
  `ABSENT-SKIP scripts/test-push216.py absent at turn`,
  `ABSENT-SKIP scripts/test-push217.py absent at turn`,
  `ABSENT-SKIP scripts/test-devsess26.py absent at turn`,
  `ABSENT-SKIP scripts/test-release128.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets149.py absent at turn`,
  `PASS hangsynth111: chain PASS-L5, D111-01 STOCKSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status125.py`,
  `STATUS125-AUDIT.md`, `scripts/test-release128.py`, `RELEASE128-AUDIT.md`,
  `scripts/test-hangsynth114.py`, `HANGSYNTH114-AUDIT.md`,
  `scripts/test-assets149.py`, `ASSETS149-AUDIT.md`,
  `scripts/test-tmpimage154.py`, `TMPIMAGE154-AUDIT.md`,
  `scripts/test-devsess26.py`, `DEVSESS26-AUDIT.md`,
  `scripts/test-push216.py`, `PUSH216-AUDIT.md`,
  `scripts/test-push217.py`, `PUSH217-AUDIT.md`,
  `scripts/test-health151.py`, `HEALTH151-AUDIT.md`,
  `scripts/test-health150.py`, `HEALTH150-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix76.py`, `SHAFIX76-AUDIT.md`,
  `scripts/test-hangsynth111.py`, `HANGSYNTH111-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health152/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health152-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health152-test-health152.py.log`).

## Cleanup

Scratch `tmp/phase-health152/` removed at lane end, verified absent
(`logs/phase-health152-cleanup.log`).
Deliverables only: `HEALTH152-AUDIT.md`, `scripts/test-health152.py`,
`logs/phase-health152-*.log`.
