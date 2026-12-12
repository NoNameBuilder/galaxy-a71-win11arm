# HEALTH150-AUDIT — harness health snapshot #150 (health149, health148, push214, push215, shafix76, phoneready25, hangsynth113, release126, assets148, tmpimage152, status124, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH150 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health150/`, removed at end).
Evidence: `logs/phase-health150-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push214 PASS rc0 with
`remote-eq-HEAD remote=9f1a63bbc616fb0cc4f5dc882052480826226c56 HEAD=9f1a63bbc616fb0cc4f5dc882052480826226c56`;
push215 ABSENT-SKIP at turn.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH150 in-flight state: brief states in-flight
STATUS124/RELEASE126/HANGSYNTH113/ASSETS148/TMPIMAGE152/PHONEREADY25/PUSH214
(SHAFIX76 noted HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` at its final; actual start governs).
HEAD first probe, prerun and all turns this lane:
`9f1a63bbc616fb0cc4f5dc882052480826226c56`; no move this lane.
Post-turn race: `scripts/test-status124.py` PRESENT 18925 B at end probe
after ABSENT-SKIP at turn, no rerun; `RELEASE126-AUDIT.md` PRESENT 28794 B at end probe.

## HEAD (start/end)

- HEAD first probe (start): `9f1a63bbc616fb0cc4f5dc882052480826226c56`
  (`logs/phase-health150-headstart.log`, `logs/phase-health150-prerun.log`).
- HEAD prerun: `9f1a63bbc616fb0cc4f5dc882052480826226c56`.
- HEAD turns: all 12 listed + substitute at
  `9f1a63bbc616fb0cc4f5dc882052480826226c56` (HEAD-at-turn in each log).
- HEAD endprobe/end: `9f1a63bbc616fb0cc4f5dc882052480826226c56`
  (`logs/phase-health150-endprobe.log`, `logs/phase-health150-end.log`);
  no move first-probe→turns→endprobe this lane.
- SHAFIX76 noted HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` at its final; actual start governs (`9f1a63bbc616fb0cc4f5dc882052480826226c56`).
- Prior HEAD: HEALTH149 turns `437b933caa2ab39f2e68739c390f9240540a5a6b`, end `009c477a449a1fbaadc9e71482cc885f16ab98ff`;
  SHAFIX76 end `9f1a63bbc616fb0cc4f5dc882052480826226c56`; stable into HEALTH150.
- ABSENT-SKIP: 5 at turn — `scripts/test-push215.py`,
  `scripts/test-hangsynth113.py`, `scripts/test-release126.py`,
  `scripts/test-assets148.py`, `scripts/test-status124.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health150-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health149.py | 0 | (none) | logs/phase-health150-test-health149.py.log |
| scripts/test-health148.py | 0 | (none) | logs/phase-health150-test-health148.py.log |
| scripts/test-push214.py | 0 | (none) | logs/phase-health150-test-push214.py.log |
| scripts/test-push215.py | ABSENT-SKIP | (none) | logs/phase-health150-test-push215.py.log |
| scripts/test-shafix76.py | 0 | (none) | logs/phase-health150-test-shafix76.py.log |
| scripts/test-phoneready25.py | 0 | (none) | logs/phase-health150-test-phoneready25.py.log |
| scripts/test-hangsynth113.py | ABSENT-SKIP | (none) | logs/phase-health150-test-hangsynth113.py.log |
| scripts/test-release126.py | ABSENT-SKIP | (none) | logs/phase-health150-test-release126.py.log |
| scripts/test-assets148.py | ABSENT-SKIP | (none) | logs/phase-health150-test-assets148.py.log |
| scripts/test-tmpimage152.py | 0 | (none) | logs/phase-health150-test-tmpimage152.py.log |
| scripts/test-status124.py | ABSENT-SKIP | (none) | logs/phase-health150-test-status124.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health150-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health150-test-shafix71-substitute.log |

Per-log overall lines: health149 `PASS`;
health148 `PASS`;
push214 `OVERALL PASS (0 fail)`;
push215 `ABSENT-SKIP scripts/test-push215.py absent at turn`;
shafix76 `PASS`;
phoneready25 `OVERALL PASS` (`RESULT passes=128 fails=0 scratch_absent=True`);
hangsynth113 `ABSENT-SKIP scripts/test-hangsynth113.py absent at turn`;
release126 `ABSENT-SKIP scripts/test-release126.py absent at turn`;
assets148 `ABSENT-SKIP scripts/test-assets148.py absent at turn`;
tmpimage152 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status124 `ABSENT-SKIP scripts/test-status124.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lag line this sweep: none as failure (push214 PASS rc0 remote-eq-HEAD equal, push215 ABSENT-SKIP at turn); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (HEAD stable `9f1a63bbc616fb0cc4f5dc882052480826226c56` prerun→turns→endprobe).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push215.py`, `scripts/test-hangsynth113.py`, `scripts/test-release126.py`, `scripts/test-assets148.py`, `scripts/test-status124.py` absent at turn (status124 PRESENT only at end probe, see below).
- `scripts/test-health149.py` — PASS rc0: script PRESENT 4780 B; `HEALTH149-AUDIT.md` PRESENT 18539 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->7 rejected`.
- `scripts/test-health148.py` — PASS rc0: script PRESENT 4471 B; `HEALTH148-AUDIT.md` PRESENT 17660 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-push214.py` — PASS rc0: script PRESENT 10770 B; `PUSH214-AUDIT.md` PRESENT 4505 B; `OVERALL PASS (0 fail)`; `PASS remote-eq-HEAD remote=9f1a63bbc616fb0cc4f5dc882052480826226c56 HEAD=9f1a63bbc616fb0cc4f5dc882052480826226c56 COMMIT=9f1a63bbc616fb0cc4f5dc882052480826226c56`.
- `scripts/test-push215.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `PUSH215-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix76.py` — PASS rc0: script PRESENT 3167 B; `SHAFIX76-AUDIT.md` PRESENT 6992 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-phoneready25.py` — PASS rc0: script PRESENT 10742 B; `PHONEREADY25-AUDIT.md` PRESENT 9735 B; `OVERALL PASS`; `RESULT passes=128 fails=0 scratch_absent=True`.
- `scripts/test-hangsynth113.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `HANGSYNTH113-AUDIT.md` ABSENT at end probe.
- `scripts/test-release126.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn/end probe; `RELEASE126-AUDIT.md` ABSENT at prerun, PRESENT 28794 B at end probe (no rerun per no-retry rule).
- `scripts/test-assets148.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `ASSETS148-AUDIT.md` ABSENT at end probe.
- `scripts/test-tmpimage152.py` — PASS rc0: script PRESENT 5633 B; `TMPIMAGE152-AUDIT.md` PRESENT 21176 B; `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status124.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 18925 B at end probe (no rerun per no-retry rule); `STATUS124-AUDIT.md` PRESENT 54135 B at prerun/end probe.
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
  PRESENT at end probe (5225 B, 10706 B, 4930 B);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS124 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status124.py` ABSENT at turn, PRESENT 18925 B at end probe (no rerun); `STATUS124-AUDIT.md` PRESENT 54135 B.
- RELEASE126 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release126.py` ABSENT at turn/end probe; `RELEASE126-AUDIT.md` PRESENT 28794 B at end probe.
- HANGSYNTH113 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth113.py` ABSENT at turn/end probe; `HANGSYNTH113-AUDIT.md` ABSENT at end probe.
- ASSETS148 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets148.py` ABSENT at turn/end probe; `ASSETS148-AUDIT.md` ABSENT at end probe.
- TMPIMAGE152 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage152.py` PRESENT 5633 B; `TMPIMAGE152-AUDIT.md` PRESENT 21176 B.
- PHONEREADY25 — in flight per brief, listed here PASS rc0:
  `scripts/test-phoneready25.py` PRESENT 10742 B; `PHONEREADY25-AUDIT.md` PRESENT 9735 B.
- PUSH214 — in flight per brief, listed here PASS rc0:
  `scripts/test-push214.py` PRESENT 10770 B; `PUSH214-AUDIT.md` PRESENT 4505 B; push215 successor ABSENT-SKIP here.

In-flight set per brief: STATUS124/RELEASE126/HANGSYNTH113/ASSETS148/TMPIMAGE152/PHONEREADY25/PUSH214 — state above each (SHAFIX76 noted HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` at its final; actual HEALTH150 start `9f1a63bbc616fb0cc4f5dc882052480826226c56` governs, stable prerun→turns→endprobe).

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
ABSENT harnesses (5): scripts/test-push215.py, scripts/test-hangsynth113.py, scripts/test-release126.py, scripts/test-assets148.py, scripts/test-status124.py

## Delta vs HEALTH149 (PASS9/FAIL-STATE1-hangsynth111/ABSENT2)

HEALTH149 counts: PASS: 9, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13. HEALTH150 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 9 → 7, FAIL-STATE 1 → 0,
ABSENT 2 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS9/FAIL-STATE1-hangsynth111/ABSENT2 HEALTH149 → PASS7/FAIL-STATE0/ABSENT5 HEALTH150.
Compact: PASS9/FAIL-STATE1-hangsynth111/ABSENT2
Compact now: PASS7/ABSENT5

Overlap PASS→PASS both sweeps (listed): `test-health148.py`, `test-safety1.py` PASS both sweeps; `test-health149.py` is new here (predecessor harness, PASS here); `test-push214.py` ABSENT-SKIP HEALTH149 → PASS here.
Successor-slot PASS→PASS here: `test-shafix75.py` PASS HEALTH149 → `test-shafix76.py` PASS here; `test-tmpimage149.py` PASS HEALTH149 → `test-tmpimage152.py` PASS here.
Successor-slot PASS→ABSENT here: `test-release123.py` PASS HEALTH149 → `test-release126.py` ABSENT-SKIP here; `test-assets145.py` PASS HEALTH149 → `test-assets148.py` ABSENT-SKIP here; `test-status122.py` PASS HEALTH149 → `test-status124.py` ABSENT-SKIP at turn here (PRESENT only at end probe, no rerun).
Newly listed PASS here: `test-health149.py` (predecessor harness), `test-phoneready25.py`.
Newly listed ABSENT-SKIP here: `test-push215.py`, `test-hangsynth113.py`, `test-release126.py`, `test-assets148.py`, `test-status124.py`.
Resolved FAIL-STATE here (not listed, SHAFIX76 disposition above): `test-hangsynth111.py` FAIL-STATE HEALTH149 → TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-75 pattern), rc0x2 reruns.
Not in this run list (in HEALTH149, no claim here): `test-health147.py`,
`test-push213.py`, `test-shafix75.py`, `test-stockready27.py`, `test-hangsynth111.py`, `test-release123.py`, `test-assets145.py`, `test-tmpimage149.py`, `test-status122.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH149: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH149: HEAD `009c477a449a1fbaadc9e71482cc885f16ab98ff` HEALTH149 endprobe/end → `9f1a63bbc616fb0cc4f5dc882052480826226c56` HEALTH150 first probe→end stable (SHAFIX76 noted HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` at its final; actual start governs);
STATUS124 successor to STATUS122 PASS HEALTH149, ABSENT-SKIP at turn here;
RELEASE126 successor to RELEASE123 PASS HEALTH149, ABSENT-SKIP here;
TMPIMAGE152 successor to TMPIMAGE149 PASS HEALTH149, PASS rc0 here;
HANGSYNTH113 successor slot to HANGSYNTH111 FAIL-STATE HEALTH149, ABSENT-SKIP here;
ASSETS148 successor to ASSETS145 PASS HEALTH149, ABSENT-SKIP here;
PHONEREADY25 new listed here PASS rc0 (stockready27 PASS HEALTH149, not listed here);
PUSH214 ABSENT-SKIP HEALTH149 → PASS rc0 here; PUSH215 new listed here ABSENT-SKIP (successor slot);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health150.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`9f1a63bbc616fb0cc4f5dc882052480826226c56`,
  `437b933caa2ab39f2e68739c390f9240540a5a6b`,
  `009c477a449a1fbaadc9e71482cc885f16ab98ff`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push215.py, scripts/test-hangsynth113.py, scripts/test-release126.py, scripts/test-assets148.py, scripts/test-status124.py`,
  `PASS9/FAIL-STATE1-hangsynth111/ABSENT2`, `PASS7/ABSENT5`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `OVERALL PASS (0 fail)`,
  `RESULT passes=128 fails=0 scratch_absent=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `scripts/test-hangsynth111.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-75 pattern).
  `rc0x2 TRANSIENT-RACE script/audit-tail, no edits`,
  `ABSENT-SKIP scripts/test-push215.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth113.py absent at turn`,
  `ABSENT-SKIP scripts/test-release126.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets148.py absent at turn`,
  `ABSENT-SKIP scripts/test-status124.py absent at turn`,
  `PASS hangsynth111: chain PASS-L5, D111-01 STOCKSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status124.py`,
  `STATUS124-AUDIT.md`, `scripts/test-release126.py`, `RELEASE126-AUDIT.md`,
  `scripts/test-hangsynth113.py`, `HANGSYNTH113-AUDIT.md`,
  `scripts/test-assets148.py`, `ASSETS148-AUDIT.md`,
  `scripts/test-tmpimage152.py`, `TMPIMAGE152-AUDIT.md`,
  `scripts/test-phoneready25.py`, `PHONEREADY25-AUDIT.md`,
  `scripts/test-push214.py`, `PUSH214-AUDIT.md`,
  `scripts/test-push215.py`, `PUSH215-AUDIT.md`,
  `scripts/test-health149.py`, `HEALTH149-AUDIT.md`,
  `scripts/test-health148.py`, `HEALTH148-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix76.py`, `SHAFIX76-AUDIT.md`,
  `scripts/test-hangsynth111.py`, `HANGSYNTH111-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health150/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health150-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health150-test-health150.py.log`).

## Cleanup

Scratch `tmp/phase-health150/` removed at lane end, verified absent
(`logs/phase-health150-cleanup.log`).
Deliverables only: `HEALTH150-AUDIT.md`, `scripts/test-health150.py`,
`logs/phase-health150-*.log`.
