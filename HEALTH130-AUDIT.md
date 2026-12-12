# HEALTH130-AUDIT — harness health snapshot #130 (health129, health128, push192, push193, pitgate18, stocksess19, hangsynth94, release100, assets118, tmpimage120, status103, safety1, substitute shafix69; 12 listed, 6 executed PASS listed, 0 executed FAIL-STATE listed, 1 TRANSIENT-RACE listed, 7 executed PASS incl. substitute, 5 ABSENT at turn)

Lane HEALTH130 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health130/`, removed at end).
Evidence: `logs/phase-health130-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH129-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
NOT call FAIL-STATE for pure HEAD-move lag. Occurred once this sweep,
push192 FAIL classified TRANSIENT-RACE (not FAIL-STATE), HEAD moved
mid-sweep between health turns and push turn:
`FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`
`OVERALL FAIL (1 fail)`.
push193 ABSENT-SKIP at turn (not run, no remote-eq-HEAD line at turn).
Classified TRANSIENT-RACE: 1 this sweep.

NOTE predecessor hangsynth90/health128 FAIL-STATE resolved SHAFIX69
TRANSIENT-RACE no-edit (quoted from HEALTH129, not re-run here):
`audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-68 pattern).`
`live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`;
`live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`;
`live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51`.

NOTE HEALTH130 in-flight state: brief states in-flight
STATUS103/RELEASE100/HANGSYNTH94/ASSETS118/TMPIMAGE120/PITGATE18/PUSH193
at HEAD `4eb0bd0302050585f76168a26bdf5b7940336770` per HEALTH129 end,
likely the listed successors; state at prerun/turn/end below. HEAD at this lane
start: `4eb0bd0302050585f76168a26bdf5b7940336770` (brief-noted per
HEALTH129 end; stable start→prerun, moved to `67566c6d297be3c4ddb700d1294692d533bcf411` mid-sweep by other-lane commit, no commit by this lane).

## HEAD (start/prerun/turns/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `4eb0bd0302050585f76168a26bdf5b7940336770`.
- HEAD prerun: `4eb0bd0302050585f76168a26bdf5b7940336770`
  (`logs/phase-health130-prerun.log` HEAD-start
  `4eb0bd0302050585f76168a26bdf5b7940336770`).
- HEAD turns: health129/health128 at
  `4eb0bd0302050585f76168a26bdf5b7940336770`; push192 onward
  (push192/push193/pitgate18/stocksess19/hangsynth94/release100/assets118/tmpimage120/status103/safety1/shafix69) at
  `67566c6d297be3c4ddb700d1294692d533bcf411` (runner HEAD-at-turn captures
  per log; HEAD moved mid-sweep start→turns, other-lane commit).
- HEAD end: `67566c6d297be3c4ddb700d1294692d533bcf411`
  (`logs/phase-health130-end.log` HEAD-end
  `67566c6d297be3c4ddb700d1294692d533bcf411`). HEAD
  start→prerun→(turns)→end:
  `4eb0bd0302050585f76168a26bdf5b7940336770` → `67566c6d297be3c4ddb700d1294692d533bcf411`
  (moved mid-sweep, other-lane commit; turn classifications unaffected except push192 TRANSIENT-RACE above).
- ABSENT-SKIP: 5 at turn — `scripts/test-push193.py`,
  `scripts/test-hangsynth94.py`, `scripts/test-release100.py`,
  `scripts/test-assets118.py`, `scripts/test-status103.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-shafix69.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slot).
- Presence churn prerun→turn→end: in-flight landings after turn —
  `scripts/test-hangsynth94.py` ABSENT at prerun/turn → PRESENT 12150 B at end,
  `acpi/HANGSYNTH94-AUDIT.md` ABSENT at prerun → PRESENT 55257 B at end
  (`HANGSYNTH94-AUDIT.md` ABSENT at prerun/end);
  `scripts/test-release100.py` ABSENT at prerun/turn → PRESENT 16599 B at end,
  `RELEASE100-AUDIT.md` PRESENT 28594 B at prerun/end;
  `ASSETS118-AUDIT.md` ABSENT at prerun → PRESENT 30870 B at end,
  `scripts/test-assets118.py` ABSENT at prerun/turn/end;
  `scripts/test-push193.py`/`PUSH193-AUDIT.md` ABSENT at prerun/turn/end;
  `scripts/test-status103.py`/`STATUS103-AUDIT.md` ABSENT at prerun/turn/end
  (`logs/phase-health130-prerun.log` vs `logs/phase-health130-end.log`).
  All other listed presence/sizes unchanged prerun→end. ABSENT-SKIP at turn stands (not run when absent).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn + 1 substitute; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health129.py | 0 | (none) | logs/phase-health130-test-health129.log |
| scripts/test-health128.py | 0 | (none) | logs/phase-health130-test-health128.log |
| scripts/test-push192.py | 1 | FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770 | logs/phase-health130-test-push192.log |
| scripts/test-push193.py | ABSENT-SKIP | (not run) | logs/phase-health130-test-push193.log |
| scripts/test-pitgate18.py | 0 | (none) | logs/phase-health130-test-pitgate18.log |
| scripts/test-stocksess19.py | 0 | (none) | logs/phase-health130-test-stocksess19.log |
| scripts/test-hangsynth94.py | ABSENT-SKIP | (not run) | logs/phase-health130-test-hangsynth94.log |
| scripts/test-release100.py | ABSENT-SKIP | (not run) | logs/phase-health130-test-release100.log |
| scripts/test-assets118.py | ABSENT-SKIP | (not run) | logs/phase-health130-test-assets118.log |
| scripts/test-tmpimage120.py | 0 | (none) | logs/phase-health130-test-tmpimage120.log |
| scripts/test-status103.py | ABSENT-SKIP | (not run) | logs/phase-health130-test-status103.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health130-test-safety1.log |
| scripts/test-shafix69.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health130-test-shafix69.log |

Per-log overall lines: health129 `PASS`;
health128 `PASS`;
push192 `OVERALL FAIL (1 fail)` (single fail line verbatim above, TRANSIENT-RACE class);
pitgate18 `RESULT PASS: 0 failure(s), 50 checks`;
stocksess19 `PASS`;
tmpimage120 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix69 (substitute) `PASS`. No Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL tokens inside predecessor health129/health128/shafix69 logs).
Traceback count: 0.
Push remote-eq-HEAD lines this sweep: push192 FAIL line verbatim above (TRANSIENT-RACE);
push193 ABSENT-SKIP at turn, not run.

FAIL classification:

- FAIL-STATE: 0 — no executed FAIL-STATE this sweep.
- TRANSIENT-RACE: 1 — `scripts/test-push192.py` rc1 sole fail
  `FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`;
  per brief push remote-eq-HEAD lag = TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag (HEAD `4eb0bd0302050585f76168a26bdf5b7940336770` → `67566c6d297be3c4ddb700d1294692d533bcf411` mid-sweep).
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 5 — `scripts/test-push193.py`,
  `scripts/test-hangsynth94.py`, `scripts/test-release100.py`,
  `scripts/test-assets118.py`, `scripts/test-status103.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute shafix69 PASS, run once.
- `scripts/test-health129.py` — PASS rc0: script PRESENT 4211 B at prerun/turn/end; `HEALTH129-AUDIT.md` PRESENT 21874 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`. Prior HEAD `977939417929662d845c80a97eacc12ce922d913` and `4eb0bd0302050585f76168a26bdf5b7940336770` cited there.
- `scripts/test-health128.py` — PASS rc0: script PRESENT 3639 B at prerun/turn/end; `HEALTH128-AUDIT.md` PRESENT 17912 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 5->6 rejected`.
- `scripts/test-push192.py` — TRANSIENT-RACE rc1: script PRESENT 10389 B at prerun/turn/end (run once); `PUSH192-AUDIT.md` PRESENT 4425 B at prerun/end; `OVERALL FAIL (1 fail)`; sole fail verbatim above.
- `scripts/test-push193.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH193-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-pitgate18.py` — PASS rc0: script PRESENT 7511 B at prerun/turn/end (run once); `PITGATE18-AUDIT.md` PRESENT 8670 B at prerun/end; `RESULT PASS: 0 failure(s), 50 checks`.
- `scripts/test-stocksess19.py` — PASS rc0: script PRESENT 10460 B at prerun/turn/end (run once); `STOCKSESS19-AUDIT.md` PRESENT 13238 B at prerun/end; `PASS`; seed lines `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
- `scripts/test-hangsynth94.py` — ABSENT-SKIP: script ABSENT at prerun/turn (not run), PRESENT 12150 B at end; `HANGSYNTH94-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH94-AUDIT.md` ABSENT at prerun, PRESENT 55257 B at end. Predecessor `scripts/test-hangsynth92.py` PRESENT 14194 B and `acpi/HANGSYNTH92-AUDIT.md` PRESENT 106085 B at prerun/end (not in this run list).
- `scripts/test-release100.py` — ABSENT-SKIP: script ABSENT at prerun/turn (not run), PRESENT 16599 B at end; `RELEASE100-AUDIT.md` PRESENT 28594 B at prerun/end. Predecessor `scripts/test-release98.py` PRESENT 15588 B and `RELEASE98-AUDIT.md` PRESENT 28264 B at prerun/end (not in this run list).
- `scripts/test-assets118.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS118-AUDIT.md` ABSENT at prerun, PRESENT 30870 B at end. Predecessor `scripts/test-assets116.py` PRESENT 17014 B and `ASSETS116-AUDIT.md` PRESENT 28846 B at prerun/end (not in this run list).
- `scripts/test-tmpimage120.py` — PASS rc0: script PRESENT 4745 B at prerun/turn/end (run once); `TMPIMAGE120-AUDIT.md` PRESENT 19143 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status103.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS103-AUDIT.md` ABSENT at prerun/end. Predecessor `scripts/test-status101.py` PRESENT 15972 B and `STATUS101-AUDIT.md` PRESENT 45560 B at prerun/end (not in this run list).
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix69.py` — PASS rc0 substitute: script PRESENT 2476 B at prerun/turn/end; `SHAFIX69-AUDIT.md` PRESENT 4865 B at prerun/end; run once only; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS103 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status103.py` ABSENT at prerun/turn/end (not run); `STATUS103-AUDIT.md` ABSENT at prerun/end.
- RELEASE100 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release100.py` ABSENT at prerun/turn (not run), PRESENT 16599 B at end; `RELEASE100-AUDIT.md` PRESENT 28594 B at prerun/end.
- HANGSYNTH94 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth94.py` ABSENT at prerun/turn (not run), PRESENT 12150 B at end; `HANGSYNTH94-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH94-AUDIT.md` ABSENT at prerun, PRESENT 55257 B at end.
- ASSETS118 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets118.py` ABSENT at prerun/turn/end (not run); `ASSETS118-AUDIT.md` ABSENT at prerun, PRESENT 30870 B at end.
- TMPIMAGE120 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage120.py` PRESENT 4745 B at prerun/turn/end (run once, PASS); `TMPIMAGE120-AUDIT.md` PRESENT 19143 B at prerun/end.
- PITGATE18 — in flight per brief, listed here PASS rc0:
  `scripts/test-pitgate18.py` PRESENT 7511 B at prerun/turn/end (run once, PASS); `PITGATE18-AUDIT.md` PRESENT 8670 B at prerun/end.
- PUSH193 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push193.py` ABSENT at prerun/turn/end (not run); `PUSH193-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS103/RELEASE100/HANGSYNTH94/ASSETS118/TMPIMAGE120/PITGATE18/PUSH193 — state above each (HEAD `4eb0bd0302050585f76168a26bdf5b7940336770` per HEALTH129 end → HEALTH130 start/prerun `4eb0bd0302050585f76168a26bdf5b7940336770`, turns/end `67566c6d297be3c4ddb700d1294692d533bcf411`).

## Summary counts

- PASS: 7
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 1
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS, 0 present executed FAIL-STATE, 1 TRANSIENT-RACE, 5 ABSENT-SKIP at turn, 0 other)
+ 1 substitute row `scripts/test-shafix69.py` PASS run once;
8 executed runs, 0 FAIL-STATE among them.
PASS 7 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 1 +
ENV 0 + ABSENT 5 = 13.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (1): scripts/test-push192.py

## Delta vs HEALTH129 (PASS8/FAIL-STATE0/TRANSIENT-RACE0/ABSENT5/TOTAL13)

HEALTH129 was PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13 at HEAD start/prerun/turns
`977939417929662d845c80a97eacc12ce922d913` → end `4eb0bd0302050585f76168a26bdf5b7940336770` (5 ABSENT-SKIP at turn push192/hangsynth92/release98/assets116/status101; 0 FAIL; substitute shafix69
PASS extra row run once; all 5 landed present by end).
HEALTH130 is PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 1, ENV: 0, ABSENT: 5, TOTAL: 13, HEAD start/prerun
`4eb0bd0302050585f76168a26bdf5b7940336770` → turns/end `67566c6d297be3c4ddb700d1294692d533bcf411` (stable per HEALTH129 end start→prerun, moved mid-sweep by other-lane commit;
5 ABSENT-SKIP at turn push193/hangsynth94/release100/assets118/status103; 1 TRANSIENT-RACE push192; substitute shafix69
PASS extra row run once; hangsynth94/release100 landed present by end, assets118 audit only by end).
Delta vs HEALTH129 = PASS -1, FAIL-STATE 0, TRANSIENT-RACE +1,
ABSENT 0, TOTAL 0
(HEALTH129 TOTAL 13 incl. 1 substitute extra row shafix69, 12 listed;
HEALTH130 TOTAL 13 incl. 1 substitute extra row shafix69, 12 listed;
listed present 7→7 at turn, listed PASS 7→6, listed FAIL-STATE 0→0, listed TRANSIENT-RACE 0→1).

Overlap PASS→PASS both sweeps (listed): `test-health128.py`,
`test-safety1.py`.
Newly listed PASS here: `test-health129.py` (predecessor harness),
`test-pitgate18.py`, `test-stocksess19.py`,
`test-tmpimage120.py` (successor to tmpimage118 PASS there).
Now present but TRANSIENT-RACE here (ABSENT-SKIP there): `test-push192.py`.
Still ABSENT-SKIP both sweeps: none of the shared names overlap (successor slots differ).
Newly listed ABSENT-SKIP here: `test-push193.py` (successor to push192 there),
`test-hangsynth94.py` (successor to hangsynth92 ABSENT there),
`test-release100.py` (successor to release98 ABSENT there),
`test-assets118.py` (successor to assets116 ABSENT there),
`test-status103.py` (successor to status101 ABSENT there).
Not in this run list (in HEALTH129, no claim here): `test-health127.py`,
`scripts/test-push191.py`, `scripts/test-phoneready19.py`,
`scripts/test-photorec17.py`, `scripts/test-hangsynth92.py`,
`scripts/test-release98.py`, `scripts/test-assets116.py`,
`scripts/test-tmpimage118.py`, `scripts/test-status101.py`.

In-flight state changes since HEALTH129: HEAD `4eb0bd0302050585f76168a26bdf5b7940336770` HEALTH129 end →
`4eb0bd0302050585f76168a26bdf5b7940336770` HEALTH130 start/prerun, `67566c6d297be3c4ddb700d1294692d533bcf411` at turns/end (moved mid-sweep);
STATUS103 script+audit ABSENT at HEALTH130 prerun/turn/end, ABSENT-SKIP (successor to STATUS101 ABSENT-there, predecessor script PRESENT 15972 B + audit PRESENT 45560 B at HEALTH130 prerun/end);
RELEASE100 script ABSENT at HEALTH130 prerun/turn, ABSENT-SKIP, PRESENT 16599 B at end, audit PRESENT 28594 B at prerun/end (successor to RELEASE98 ABSENT-there, predecessor script PRESENT 15588 B + audit PRESENT 28264 B at HEALTH130 prerun/end);
HANGSYNTH94 script ABSENT at HEALTH130 prerun/turn, ABSENT-SKIP, PRESENT 12150 B at end, root audit ABSENT at prerun/end, `acpi/HANGSYNTH94-AUDIT.md` ABSENT at prerun → PRESENT 55257 B at end (successor to HANGSYNTH92 ABSENT-there, hangsynth92 script PRESENT 14194 B at HEALTH130 prerun/end);
ASSETS118 script ABSENT at HEALTH130 prerun/turn/end, ABSENT-SKIP, audit ABSENT at prerun → PRESENT 30870 B at end (successor to ASSETS116 ABSENT-there, predecessor script PRESENT 17014 B + audit PRESENT 28846 B at HEALTH130 prerun/end);
TMPIMAGE120 script PRESENT 4745 B + audit PRESENT 19143 B now, PASS rc0 (successor to TMPIMAGE118 PASS-there);
PITGATE18 script PRESENT 7511 B + audit PRESENT 8670 B now, PASS rc0;
PUSH193 script+audit ABSENT at HEALTH130 prerun/turn/end, ABSENT-SKIP;
PUSH192 script PRESENT 10389 B + audit PRESENT 4425 B at turn, TRANSIENT-RACE rc1 (was ABSENT-SKIP there);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health130.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 1`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`4eb0bd0302050585f76168a26bdf5b7940336770`,
  `67566c6d297be3c4ddb700d1294692d533bcf411`,
  `977939417929662d845c80a97eacc12ce922d913`,
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`,
  `OVERALL FAIL (1 fail)`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 50 checks`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`,
  `live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`,
  `live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-68 pattern).`,
  `seed: flipped count PASS: 7->5 rejected`,
  `seed: flipped count PASS: 8->6 rejected`,
  `seed: flipped count PASS: 5->6 rejected`,
  `seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`,
  `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`,
  `ok   seed: flipped CP-PRESENT: NO token rejected`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-shafix69.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status103.py`,
  `STATUS103-AUDIT.md`, `scripts/test-release100.py`, `RELEASE100-AUDIT.md`,
  `scripts/test-hangsynth94.py`, `HANGSYNTH94-AUDIT.md`, `acpi/HANGSYNTH94-AUDIT.md`,
  `scripts/test-assets118.py`, `ASSETS118-AUDIT.md`,
  `scripts/test-tmpimage120.py`, `TMPIMAGE120-AUDIT.md`,
  `scripts/test-pitgate18.py`, `PITGATE18-AUDIT.md`,
  `scripts/test-stocksess19.py`, `STOCKSESS19-AUDIT.md`,
  `scripts/test-push192.py`, `PUSH192-AUDIT.md`,
  `scripts/test-push193.py`, `PUSH193-AUDIT.md`,
  `scripts/test-health129.py`, `HEALTH129-AUDIT.md`,
  `scripts/test-health128.py`, `HEALTH128-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix69.py`, `SHAFIX69-AUDIT.md`,
  `scripts/test-hangsynth92.py`, `acpi/HANGSYNTH92-AUDIT.md`,
  `scripts/test-release98.py`, `RELEASE98-AUDIT.md`,
  `scripts/test-assets116.py`, `ASSETS116-AUDIT.md`,
  `scripts/test-status101.py`, `STATUS101-AUDIT.md`,
  `scripts/test-tmpimage118.py`, `TMPIMAGE118-AUDIT.md`,
  `scripts/test-push191.py`, `PUSH191-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health130/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health130-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health130-test-health130.log`).

## Cleanup

Scratch `tmp/phase-health130/` removed at lane end, verified absent
(`logs/phase-health130-cleanup.log`).
Deliverables only: `HEALTH130-AUDIT.md`, `scripts/test-health130.py`,
`logs/phase-health130-*.log`.
