# HEALTH151-AUDIT — harness health snapshot #151 (health150, health149, push215, push216, shafix76, stocksess26, hangsynth113, release127, assets149, tmpimage153, status125, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH151 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health151/`, removed at end).
Evidence: `logs/phase-health151-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push215 ABSENT-SKIP at turn;
push216 ABSENT-SKIP at turn; no push harness executed this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH151 in-flight state: brief states in-flight
STATUS125/RELEASE127/HANGSYNTH113/ASSETS149/TMPIMAGE153/STOCKSESS26/PUSH215
(ASSETS148 predecessor slot also noted in-flight; HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` stable per HEALTH150; actual start governs).
HEAD first probe, prerun and all turns this lane:
`9f1a63bbc616fb0cc4f5dc882052480826226c56`; no move this lane.
Post-turn race: `scripts/test-status125.py` ABSENT at end probe after ABSENT-SKIP at turn, no rerun; `RELEASE127-AUDIT.md` PRESENT 29125 B at end probe though `scripts/test-release127.py` ABSENT at turn/end probe, no rerun.

## HEAD (start/end)

- HEAD first probe (start): `9f1a63bbc616fb0cc4f5dc882052480826226c56`
  (`logs/phase-health151-headstart.log`, `logs/phase-health151-prerun.log`).
- HEAD prerun: `9f1a63bbc616fb0cc4f5dc882052480826226c56`.
- HEAD turns: all 12 listed + substitute at
  `9f1a63bbc616fb0cc4f5dc882052480826226c56` (HEAD-at-turn in each log).
- HEAD endprobe: `9f1a63bbc616fb0cc4f5dc882052480826226c56`
  (`logs/phase-health151-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `21075aadaf61351bb5a35ae4a086986483411e1b`
  (`logs/phase-health151-end.log`); post-turn/post-endprobe move
  `9f1a63bbc616fb0cc4f5dc882052480826226c56` → `21075aadaf61351bb5a35ae4a086986483411e1b` during audit write, counts unaffected (all turns at prior HEAD).
- SHAFIX76 noted HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` at its final; actual start governs (`9f1a63bbc616fb0cc4f5dc882052480826226c56`).
- Prior HEAD: HEALTH150 turns/end `9f1a63bbc616fb0cc4f5dc882052480826226c56`;
  HEALTH149 turns `437b933caa2ab39f2e68739c390f9240540a5a6b`, end `009c477a449a1fbaadc9e71482cc885f16ab98ff`;
  stable into HEALTH151.
- ABSENT-SKIP: 5 at turn — `scripts/test-push215.py`,
  `scripts/test-push216.py`, `scripts/test-release127.py`,
  `scripts/test-assets149.py`, `scripts/test-status125.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health151-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health150.py | 0 | (none) | logs/phase-health151-test-health150.py.log |
| scripts/test-health149.py | 0 | (none) | logs/phase-health151-test-health149.py.log |
| scripts/test-push215.py | ABSENT-SKIP | (none) | logs/phase-health151-test-push215.py.log |
| scripts/test-push216.py | ABSENT-SKIP | (none) | logs/phase-health151-test-push216.py.log |
| scripts/test-shafix76.py | 0 | (none) | logs/phase-health151-test-shafix76.py.log |
| scripts/test-stocksess26.py | 0 | (none) | logs/phase-health151-test-stocksess26.py.log |
| scripts/test-hangsynth113.py | 0 | (none) | logs/phase-health151-test-hangsynth113.py.log |
| scripts/test-release127.py | ABSENT-SKIP | (none) | logs/phase-health151-test-release127.py.log |
| scripts/test-assets149.py | ABSENT-SKIP | (none) | logs/phase-health151-test-assets149.py.log |
| scripts/test-tmpimage153.py | 0 | (none) | logs/phase-health151-test-tmpimage153.py.log |
| scripts/test-status125.py | ABSENT-SKIP | (none) | logs/phase-health151-test-status125.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health151-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health151-test-shafix71-substitute.log |

Per-log overall lines: health150 `PASS`;
health149 `PASS`;
push215 `ABSENT-SKIP scripts/test-push215.py absent at turn`;
push216 `ABSENT-SKIP scripts/test-push216.py absent at turn`;
shafix76 `PASS`;
stocksess26 `PASS`;
hangsynth113 `PASS hangsynth113: chain PASS-L5, D113-01 DEVSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`;
release127 `ABSENT-SKIP scripts/test-release127.py absent at turn`;
assets149 `ABSENT-SKIP scripts/test-assets149.py absent at turn`;
tmpimage153 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 9 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status125 `ABSENT-SKIP scripts/test-status125.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lag line this sweep: none as failure (push215/push216 ABSENT-SKIP at turn, no push harness executed); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (HEAD stable `9f1a63bbc616fb0cc4f5dc882052480826226c56` prerun→turns→endprobe).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push215.py`, `scripts/test-push216.py`, `scripts/test-release127.py`, `scripts/test-assets149.py`, `scripts/test-status125.py` absent at turn.
- `scripts/test-health150.py` — PASS rc0: script PRESENT 4036 B; `HEALTH150-AUDIT.md` PRESENT 17659 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health149.py` — PASS rc0: script PRESENT 4780 B; `HEALTH149-AUDIT.md` PRESENT 18539 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->7 rejected`.
- `scripts/test-push215.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `PUSH215-AUDIT.md` ABSENT at end probe.
- `scripts/test-push216.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `PUSH216-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix76.py` — PASS rc0: script PRESENT 3167 B; `SHAFIX76-AUDIT.md` PRESENT 6992 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-stocksess26.py` — PASS rc0: script PRESENT 9574 B; `STOCKSESS26-AUDIT.md` PRESENT 12145 B; `PASS`; seed lines `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
- `scripts/test-hangsynth113.py` — PASS rc0: script PRESENT 9845 B; `HANGSYNTH113-AUDIT.md` ABSENT at end probe; `PASS hangsynth113: chain PASS-L5, D113-01 DEVSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`.
- `scripts/test-release127.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn/end probe; `RELEASE127-AUDIT.md` PRESENT 29125 B at end probe (no rerun per no-retry rule).
- `scripts/test-assets149.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `ASSETS149-AUDIT.md` ABSENT at end probe.
- `scripts/test-tmpimage153.py` — PASS rc0: script PRESENT 5899 B; `TMPIMAGE153-AUDIT.md` PRESENT 22632 B; `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 9 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status125.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `STATUS125-AUDIT.md` ABSENT at end probe.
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
- STATUS125 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status125.py` ABSENT at turn/end probe; `STATUS125-AUDIT.md` ABSENT at end probe.
- RELEASE127 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release127.py` ABSENT at turn/end probe; `RELEASE127-AUDIT.md` PRESENT 29125 B at end probe.
- HANGSYNTH113 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth113.py` PRESENT 9845 B; `HANGSYNTH113-AUDIT.md` ABSENT at end probe.
- ASSETS149 — in flight per brief (ASSETS148 predecessor slot), listed here ABSENT-SKIP:
  `scripts/test-assets149.py` ABSENT at turn/end probe; `ASSETS149-AUDIT.md` ABSENT at end probe; `scripts/test-assets148.py` ABSENT HEALTH150.
- TMPIMAGE153 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage153.py` PRESENT 5899 B; `TMPIMAGE153-AUDIT.md` PRESENT 22632 B.
- STOCKSESS26 — in flight per brief, listed here PASS rc0:
  `scripts/test-stocksess26.py` PRESENT 9574 B; `STOCKSESS26-AUDIT.md` PRESENT 12145 B.
- PUSH215 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push215.py` ABSENT at turn/end probe; `PUSH215-AUDIT.md` ABSENT at end probe; push216 successor also ABSENT-SKIP here.

In-flight set per brief: STATUS125/RELEASE127/HANGSYNTH113/ASSETS148/TMPIMAGE153/STOCKSESS26/PUSH215 — state above each (HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` stable per HEALTH150; actual HEALTH151 start `9f1a63bbc616fb0cc4f5dc882052480826226c56` governs, stable prerun→turns→endprobe).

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
ABSENT harnesses (5): scripts/test-push215.py, scripts/test-push216.py, scripts/test-release127.py, scripts/test-assets149.py, scripts/test-status125.py

## Delta vs HEALTH150 (PASS7/ABSENT5-push215,hangsynth113,release126,assets148,status124)

HEALTH150 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH151 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 7 → 7, FAIL-STATE 0 → 0,
ABSENT 5 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS7/ABSENT5-push215,hangsynth113,release126,assets148,status124 HEALTH150 → PASS7/ABSENT5-push215,push216,release127,assets149,status125 HEALTH151.
Compact: PASS7/ABSENT5-push215,hangsynth113,release126,assets148,status124
Compact now: PASS7/ABSENT5-push215,push216,release127,assets149,status125

Overlap PASS→PASS both sweeps (listed): `test-health149.py`, `test-shafix76.py`, `test-safety1.py` PASS both sweeps; `test-health150.py` is new here (predecessor harness, PASS here).
Successor-slot PASS→PASS here: `test-tmpimage152.py` PASS HEALTH150 → `test-tmpimage153.py` PASS here.
Successor-slot ABSENT→PASS here: `test-hangsynth113.py` ABSENT-SKIP HEALTH150 → PASS here.
Successor-slot ABSENT→ABSENT here: `test-release126.py` ABSENT-SKIP HEALTH150 → `test-release127.py` ABSENT-SKIP here; `test-assets148.py` ABSENT-SKIP HEALTH150 → `test-assets149.py` ABSENT-SKIP here; `test-status124.py` ABSENT-SKIP HEALTH150 → `test-status125.py` ABSENT-SKIP here.
Newly listed PASS here: `test-health150.py` (predecessor harness), `test-stocksess26.py`.
Newly listed ABSENT-SKIP here: `test-push216.py`, `test-release127.py`, `test-assets149.py`, `test-status125.py` (successor slots); `test-push215.py` ABSENT-SKIP both sweeps.
Not in this run list (in HEALTH150, no claim here): `test-health148.py`,
`test-push214.py`, `test-phoneready25.py`, `test-release126.py`, `test-assets148.py`, `test-tmpimage152.py`, `test-status124.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH150: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH150: HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` HEALTH150 first probe→end stable → `9f1a63bbc616fb0cc4f5dc882052480826226c56` HEALTH151 first probe→end stable (stable per HEALTH150; actual start governs);
STATUS125 successor to STATUS124 ABSENT-SKIP HEALTH150, ABSENT-SKIP here;
RELEASE127 successor to RELEASE126 ABSENT-SKIP HEALTH150, ABSENT-SKIP here (audit PRESENT end probe);
TMPIMAGE153 successor to TMPIMAGE152 PASS HEALTH150, PASS rc0 here;
HANGSYNTH113 ABSENT-SKIP HEALTH150 → PASS rc0 here;
ASSETS149 successor to ASSETS148 ABSENT-SKIP HEALTH150, ABSENT-SKIP here;
STOCKSESS26 new listed here PASS rc0 (phoneready25 PASS HEALTH150, not listed here);
PUSH215 ABSENT-SKIP HEALTH150 → ABSENT-SKIP here; PUSH216 new listed here ABSENT-SKIP (successor slot);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health151.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`9f1a63bbc616fb0cc4f5dc882052480826226c56`,
  `437b933caa2ab39f2e68739c390f9240540a5a6b`,
  `009c477a449a1fbaadc9e71482cc885f16ab98ff`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push215.py, scripts/test-push216.py, scripts/test-release127.py, scripts/test-assets149.py, scripts/test-status125.py`,
  `PASS7/ABSENT5-push215,hangsynth113,release126,assets148,status124`, `PASS7/ABSENT5-push215,push216,release127,assets149,status125`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS hangsynth113: chain PASS-L5, D113-01 DEVSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 9 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `scripts/test-hangsynth111.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-75 pattern).
  `rc0x2 TRANSIENT-RACE script/audit-tail, no edits`,
  `ABSENT-SKIP scripts/test-push215.py absent at turn`,
  `ABSENT-SKIP scripts/test-push216.py absent at turn`,
  `ABSENT-SKIP scripts/test-release127.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets149.py absent at turn`,
  `ABSENT-SKIP scripts/test-status125.py absent at turn`,
  `PASS hangsynth111: chain PASS-L5, D111-01 STOCKSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status125.py`,
  `STATUS125-AUDIT.md`, `scripts/test-release127.py`, `RELEASE127-AUDIT.md`,
  `scripts/test-hangsynth113.py`, `HANGSYNTH113-AUDIT.md`,
  `scripts/test-assets149.py`, `ASSETS149-AUDIT.md`,
  `scripts/test-assets148.py`, `ASSETS148-AUDIT.md`,
  `scripts/test-tmpimage153.py`, `TMPIMAGE153-AUDIT.md`,
  `scripts/test-stocksess26.py`, `STOCKSESS26-AUDIT.md`,
  `scripts/test-push215.py`, `PUSH215-AUDIT.md`,
  `scripts/test-push216.py`, `PUSH216-AUDIT.md`,
  `scripts/test-health150.py`, `HEALTH150-AUDIT.md`,
  `scripts/test-health149.py`, `HEALTH149-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix76.py`, `SHAFIX76-AUDIT.md`,
  `scripts/test-hangsynth111.py`, `HANGSYNTH111-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health151/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health151-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health151-test-health151.py.log`).

## Cleanup

Scratch `tmp/phase-health151/` removed at lane end, verified absent
(`logs/phase-health151-cleanup.log`).
Deliverables only: `HEALTH151-AUDIT.md`, `scripts/test-health151.py`,
`logs/phase-health151-*.log`.
