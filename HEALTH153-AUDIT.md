# HEALTH153-AUDIT — harness health snapshot #153 (health152, health151, push216, push217, shafix76, devsess26, hangsynth114, release129, assets149, tmpimage155, status125, safety1; 12 listed, 9 executed PASS listed, 1 executed FAIL-STATE listed, 2 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH153 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health153/`, removed at end).
Evidence: `logs/phase-health153-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry. (First sweep attempt aborted on a runner-side
log-path bug before any log was written; no count here uses that attempt.)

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

NOTE HEALTH153 in-flight state: brief states in-flight
STATUS125/RELEASE129/HANGSYNTH114/ASSETS149/TMPIMAGE155/DEVSESS26/PUSH216
(HEAD `21075aadaf61351bb5a35ae4a086986483411e1b` per HEALTH152 end; actual start governs).
HEAD first probe, prerun and all turns this lane:
`21075aadaf61351bb5a35ae4a086986483411e1b`; no move this lane.
Landing note: `scripts/test-devsess26.py`, `scripts/test-release129.py`,
`scripts/test-tmpimage155.py` ABSENT at prerun, PRESENT at turn (6457 B,
17387 B, 5885 B; landed mid-sweep between prerun and turn, run once each,
no rerun); `scripts/test-assets149.py` PRESENT 36893 B at prerun/turn.
Post-turn race: `RELEASE129-AUDIT.md` ABSENT at turn/end probe though
`scripts/test-release129.py` PRESENT at turn (rc2 BLOCKED, no rerun);
both ABSENT-SKIP scripts (push216, push217) still ABSENT at end probe.

## HEAD (start/end)

- HEAD first probe (start): `21075aadaf61351bb5a35ae4a086986483411e1b`
  (`logs/phase-health153-headstart.log`, `logs/phase-health153-prerun.log`).
- HEAD prerun: `21075aadaf61351bb5a35ae4a086986483411e1b`.
- HEAD turns: all 12 listed + substitute at
  `21075aadaf61351bb5a35ae4a086986483411e1b` (HEAD-at-turn in each log).
- HEAD endprobe: `21075aadaf61351bb5a35ae4a086986483411e1b`
  (`logs/phase-health153-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD end: `21075aadaf61351bb5a35ae4a086986483411e1b`
  (`logs/phase-health153-end.log`); no move this lane.
- SHAFIX76 noted HEAD `9f1a63bbc616fb0cc4f5dc882052480826226c56` at its final; actual start governs (`21075aadaf61351bb5a35ae4a086986483411e1b`).
- Prior HEAD: HEALTH152 turns/endprobe `21075aadaf61351bb5a35ae4a086986483411e1b`, end `21075aadaf61351bb5a35ae4a086986483411e1b`;
  HEALTH151 turns/endprobe `9f1a63bbc616fb0cc4f5dc882052480826226c56`, end `21075aadaf61351bb5a35ae4a086986483411e1b`;
  stable into HEALTH153 at HEALTH152 end.
- ABSENT-SKIP: 2 at turn — `scripts/test-push216.py`,
  `scripts/test-push217.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health153-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 2 ABSENT-SKIP at turn, 1 substitute extra; 11 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health152.py | 0 | (none) | logs/phase-health153-test-health152.py.log |
| scripts/test-health151.py | 0 | (none) | logs/phase-health153-test-health151.py.log |
| scripts/test-push216.py | ABSENT-SKIP | (none) | logs/phase-health153-test-push216.py.log |
| scripts/test-push217.py | ABSENT-SKIP | (none) | logs/phase-health153-test-push217.py.log |
| scripts/test-shafix76.py | 0 | (none) | logs/phase-health153-test-shafix76.py.log |
| scripts/test-devsess26.py | 0 | (none) | logs/phase-health153-test-devsess26.py.log |
| scripts/test-hangsynth114.py | 0 | (none) | logs/phase-health153-test-hangsynth114.py.log |
| scripts/test-release129.py | 2 | RESULT BLOCKED (audit missing) | logs/phase-health153-test-release129.py.log |
| scripts/test-assets149.py | 0 | (none) | logs/phase-health153-test-assets149.py.log |
| scripts/test-tmpimage155.py | 0 | (none) | logs/phase-health153-test-tmpimage155.py.log |
| scripts/test-status125.py | 0 | (none) | logs/phase-health153-test-status125.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health153-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health153-test-shafix71-substitute.log |

Per-log overall lines: health152 `PASS`;
health151 `PASS`;
push216 `ABSENT-SKIP scripts/test-push216.py absent at turn`;
push217 `ABSENT-SKIP scripts/test-push217.py absent at turn`;
shafix76 `PASS`;
devsess26 `RESULT PASS: 0 failure(s), 83 checks`;
hangsynth114 `PASS hangsynth114: chain PASS-L5, D114-01 STOCKSESS26-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`;
release129 `RESULT BLOCKED (audit missing)`;
assets149 `RESULT PASS 911/911`;
tmpimage155 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`;
status125 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lag line this sweep: none as failure (push216/push217 ABSENT-SKIP at turn, no push harness executed); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-release129.py` rc2 `RESULT BLOCKED (audit missing)` verbatim above (audit ABSENT at turn/end probe; counted FAIL-STATE at turn, no retry).
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (HEAD stable `21075aadaf61351bb5a35ae4a086986483411e1b` prerun→turns→endprobe; push216/push217 ABSENT-SKIP, no push harness executed).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 2 — `scripts/test-push216.py`, `scripts/test-push217.py` absent at turn.
- `scripts/test-health152.py` — PASS rc0: script PRESENT 4044 B; `HEALTH152-AUDIT.md` PRESENT 17614 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health151.py` — PASS rc0: script PRESENT 4323 B; `HEALTH151-AUDIT.md` PRESENT 18143 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-push216.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `PUSH216-AUDIT.md` ABSENT at end probe.
- `scripts/test-push217.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end probe; `PUSH217-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix76.py` — PASS rc0: script PRESENT 3167 B; `SHAFIX76-AUDIT.md` PRESENT 6992 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-devsess26.py` — PASS rc0: script ABSENT at prerun, PRESENT 6457 B at turn/end probe (landed mid-sweep); `DEVSESS26-AUDIT.md` PRESENT 18685 B; `RESULT PASS: 0 failure(s), 83 checks`.
- `scripts/test-hangsynth114.py` — PASS rc0: script PRESENT 10852 B; `HANGSYNTH114-AUDIT.md` ABSENT at end probe; `PASS hangsynth114: chain PASS-L5, D114-01 STOCKSESS26-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`.
- `scripts/test-release129.py` — FAIL-STATE rc2 BLOCKED: script ABSENT at prerun, PRESENT 17387 B at turn/end probe (landed mid-sweep); `RELEASE129-AUDIT.md` ABSENT at turn/end probe; `RESULT BLOCKED (audit missing)`.
- `scripts/test-assets149.py` — PASS rc0: script PRESENT 36893 B; `ASSETS149-AUDIT.md` PRESENT 47640 B; `RESULT PASS 911/911`.
- `scripts/test-tmpimage155.py` — PASS rc0: script ABSENT at prerun, PRESENT 5885 B at turn/end probe (landed mid-sweep); `TMPIMAGE155-AUDIT.md` PRESENT 22286 B; `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status125.py` — PASS rc0: script PRESENT 21133 B; `STATUS125-AUDIT.md` PRESENT 60089 B; `RESULT PASS`.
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
  `scripts/test-status125.py` PRESENT 21133 B; `STATUS125-AUDIT.md` PRESENT 60089 B.
- RELEASE129 — in flight per brief, listed here FAIL-STATE rc2 BLOCKED:
  `scripts/test-release129.py` PRESENT 17387 B at turn/end probe (ABSENT at prerun, landed mid-sweep); `RELEASE129-AUDIT.md` ABSENT at turn/end probe.
- HANGSYNTH114 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth114.py` PRESENT 10852 B; `HANGSYNTH114-AUDIT.md` ABSENT at end probe.
- ASSETS149 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets149.py` PRESENT 36893 B; `ASSETS149-AUDIT.md` PRESENT 47640 B.
- TMPIMAGE155 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage155.py` PRESENT 5885 B at turn/end probe (ABSENT at prerun, landed mid-sweep); `TMPIMAGE155-AUDIT.md` PRESENT 22286 B.
- DEVSESS26 — in flight per brief, listed here PASS rc0:
  `scripts/test-devsess26.py` PRESENT 6457 B at turn/end probe (ABSENT at prerun, landed mid-sweep); `DEVSESS26-AUDIT.md` PRESENT 18685 B.
- PUSH216 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push216.py` ABSENT at turn/end probe; `PUSH216-AUDIT.md` ABSENT at end probe; push217 successor also ABSENT-SKIP here.

In-flight set per brief: STATUS125/RELEASE129/HANGSYNTH114/ASSETS149/TMPIMAGE155/DEVSESS26/PUSH216 — state above each (HEAD `21075aadaf61351bb5a35ae4a086986483411e1b` per HEALTH152 end; actual HEALTH153 start `21075aadaf61351bb5a35ae4a086986483411e1b` governs, stable prerun→turns→endprobe).

## Summary counts

- PASS: 9
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed PASS, 1 present executed FAIL-STATE rc2, 0 TRANSIENT-RACE, 2 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
11 executed runs, 1 FAIL-STATE among them.
PASS 9 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-release129.py

FAIL-STATE harnesses (1): scripts/test-release129.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (2): scripts/test-push216.py, scripts/test-push217.py

## Delta vs HEALTH152 (PASS7/ABSENT5-push216,push217,devsess26,release128,assets149)

HEALTH152 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH153 counts:
PASS: 9, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 2, TOTAL: 13. PASS count 7 → 9, FAIL-STATE 0 → 1,
ABSENT 5 → 2, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS7/ABSENT5-push216,push217,devsess26,release128,assets149 HEALTH152 → PASS9/FAIL1/ABSENT2-push216,push217 HEALTH153.
Compact: PASS7/ABSENT5-push216,push217,devsess26,release128,assets149
Compact now: PASS9/FAIL1/ABSENT2-push216,push217

Overlap PASS→PASS both sweeps (listed): `test-health151.py`, `test-shafix76.py`, `test-hangsynth114.py`, `test-status125.py`, `test-safety1.py` PASS both sweeps; `test-health152.py` is new here (predecessor harness, PASS here).
Successor-slot PASS→PASS here: `test-tmpimage154.py` PASS HEALTH152 → `test-tmpimage155.py` PASS here.
Successor-slot ABSENT→FAIL-STATE here: `test-release128.py` ABSENT-SKIP HEALTH152 → `test-release129.py` FAIL-STATE rc2 BLOCKED here (script landed mid-sweep, audit ABSENT).
Successor-slot ABSENT→PASS here: `test-devsess26.py` ABSENT-SKIP HEALTH152 → PASS rc0 here (script landed mid-sweep); `test-assets149.py` ABSENT-SKIP HEALTH152 → PASS rc0 here.
Successor-slot ABSENT→ABSENT here: `test-push216.py` ABSENT-SKIP both sweeps; `test-push217.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health152.py` (predecessor harness), `test-tmpimage155.py`, `test-devsess26.py`, `test-assets149.py`.
Newly listed FAIL-STATE here: `test-release129.py` rc2 BLOCKED (successor slot).
Not in this run list (in HEALTH152, no claim here): `test-health150.py`,
`test-release128.py`, `test-tmpimage154.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH152: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 2 ABSENT at turn).

In-flight state changes since HEALTH152: HEAD `21075aadaf61351bb5a35ae4a086986483411e1b` HEALTH152 end → `21075aadaf61351bb5a35ae4a086986483411e1b` HEALTH153 start (stable per HEALTH152 end; actual start governs);
STATUS125 PASS rc0 HEALTH152 → PASS rc0 here;
RELEASE129 successor to RELEASE128 ABSENT-SKIP HEALTH152, FAIL-STATE rc2 BLOCKED here (script landed mid-sweep, audit ABSENT at turn/end probe);
TMPIMAGE155 successor to TMPIMAGE154 PASS HEALTH152, PASS rc0 here (script landed mid-sweep);
HANGSYNTH114 PASS rc0 HEALTH152 → PASS rc0 here;
ASSETS149 ABSENT-SKIP HEALTH152 → PASS rc0 here;
DEVSESS26 ABSENT-SKIP HEALTH152 → PASS rc0 here (script landed mid-sweep);
PUSH216 ABSENT-SKIP HEALTH152 → ABSENT-SKIP here; PUSH217 ABSENT-SKIP HEALTH152 → ABSENT-SKIP here;
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health153.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`21075aadaf61351bb5a35ae4a086986483411e1b`,
  `9f1a63bbc616fb0cc4f5dc882052480826226c56`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-release129.py`,
  `FAIL-STATE harnesses (1): scripts/test-release129.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (2): scripts/test-push216.py, scripts/test-push217.py`,
  `PASS7/ABSENT5-push216,push217,devsess26,release128,assets149`, `PASS9/FAIL1/ABSENT2-push216,push217`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS hangsynth114: chain PASS-L5, D114-01 STOCKSESS26-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 83 checks`,
  `RESULT PASS 911/911`,
  `RESULT BLOCKED (audit missing)`,
  `RESULT PASS`,
  `scripts/test-hangsynth111.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-75 pattern).
  `rc0x2 TRANSIENT-RACE script/audit-tail, no edits`,
  `ABSENT-SKIP scripts/test-push216.py absent at turn`,
  `ABSENT-SKIP scripts/test-push217.py absent at turn`,
  `PASS hangsynth111: chain PASS-L5, D111-01 STOCKSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `seed: flipped count PASS: 9->7 rejected`, `ok   seed: flipped count PASS: 9->7 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status125.py`,
  `STATUS125-AUDIT.md`, `scripts/test-release129.py`, `RELEASE129-AUDIT.md`,
  `scripts/test-hangsynth114.py`, `HANGSYNTH114-AUDIT.md`,
  `scripts/test-assets149.py`, `ASSETS149-AUDIT.md`,
  `scripts/test-tmpimage155.py`, `TMPIMAGE155-AUDIT.md`,
  `scripts/test-devsess26.py`, `DEVSESS26-AUDIT.md`,
  `scripts/test-push216.py`, `PUSH216-AUDIT.md`,
  `scripts/test-push217.py`, `PUSH217-AUDIT.md`,
  `scripts/test-health152.py`, `HEALTH152-AUDIT.md`,
  `scripts/test-health151.py`, `HEALTH151-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix76.py`, `SHAFIX76-AUDIT.md`,
  `scripts/test-hangsynth111.py`, `HANGSYNTH111-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health153/` with count token
  flipped (`PASS: 9` → `PASS: 7`) must FAIL rc1
  (`logs/phase-health153-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health153-test-health153.py.log`).

## Cleanup

Scratch `tmp/phase-health153/` removed at lane end, verified absent
(`logs/phase-health153-cleanup.log`).
Deliverables only: `HEALTH153-AUDIT.md`, `scripts/test-health153.py`,
`logs/phase-health153-*.log`.
