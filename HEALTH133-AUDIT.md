# HEALTH133-AUDIT — harness health snapshot #133 (health132, health131, push195, push196, stocksess20, stockready19, hangsynth97, release103, assets122, tmpimage125, status105, safety1, substitute shafix69; 12 listed, 9 executed PASS listed, 2 executed FAIL-STATE listed, 0 TRANSIENT-RACE listed, 10 executed PASS incl. substitute, 1 ABSENT at turn)

Lane HEALTH133 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health133/`, removed at end).
Evidence: `logs/phase-health133-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH132-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
NOT call FAIL-STATE for pure HEAD-move lag. Occurred 0 times this sweep:
push195 PASS remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=329b31ec857478b29510eb0e336f76d547dc5f0b HEAD=329b31ec857478b29510eb0e336f76d547dc5f0b COMMIT=2833b38d51106d1894d5cb548f5fa50b9e0f9c24`
`OVERALL PASS (0 fail)`.
push196 ABSENT-SKIP at turn (not in executed push lines; script landed present by end).
Classified TRANSIENT-RACE: 0 this sweep.
Predecessor push192 TRANSIENT-RACE from HEALTH130 (not in this run list, quoted not re-run):
`FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`
`OVERALL FAIL (1 fail)`.

NOTE predecessor hangsynth90/health128 FAIL-STATE resolved SHAFIX69
TRANSIENT-RACE no-edit (quoted from HEALTH132, not re-run here):
`audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-68 pattern).`
`live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`;
`live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`;
`live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51`.

NOTE HEALTH133 in-flight state: brief states in-flight
STATUS105/RELEASE103/HANGSYNTH97/ASSETS122/TMPIMAGE125/STOCKSESS20/PUSH196
at HEAD `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` stable per HEALTH132;
state at prerun/turn/end below. HEAD at this lane
start: `329b31ec857478b29510eb0e336f76d547dc5f0b` (moved since HEALTH132
end `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` by other lanes before this
lane; stable start→prerun→turns→end here, no commit by this lane).

## HEAD (start/prerun/turns/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `329b31ec857478b29510eb0e336f76d547dc5f0b`.
- HEAD prerun: `329b31ec857478b29510eb0e336f76d547dc5f0b`
  (`logs/phase-health133-prerun.log` HEAD-start
  `329b31ec857478b29510eb0e336f76d547dc5f0b`).
- HEAD turns: all 12 listed + substitute at
  `329b31ec857478b29510eb0e336f76d547dc5f0b` (runner HEAD-at-turn captures
  per log; stable turns, no move).
- HEAD end: `329b31ec857478b29510eb0e336f76d547dc5f0b`
  (`logs/phase-health133-end.log` HEAD-end
  `329b31ec857478b29510eb0e336f76d547dc5f0b`). HEAD
  start→prerun→turns→end:
  `329b31ec857478b29510eb0e336f76d547dc5f0b` → `329b31ec857478b29510eb0e336f76d547dc5f0b`
  (stable throughout; turn classifications unaffected).
- ABSENT-SKIP: 1 at turn — `scripts/test-push196.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-shafix69.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slot).
- Presence churn prerun→turn→end: in-flight landings after prerun —
  `scripts/test-push196.py` ABSENT at prerun/turn → PRESENT 10139 B at end,
  `PUSH196-AUDIT.md` ABSENT at prerun → PRESENT 4224 B at end;
  `scripts/test-hangsynth97.py` ABSENT at prerun → PRESENT 9888 B at turn/end,
  `acpi/HANGSYNTH97-AUDIT.md` PRESENT 43018 B at prerun → PRESENT 43355 B at end;
  `scripts/test-status105.py` PRESENT 18152 B at prerun → PRESENT 18125 B at end,
  `STATUS105-AUDIT.md` PRESENT 49557 B at prerun → PRESENT 49923 B at end
  (`logs/phase-health133-prerun.log` vs `logs/phase-health133-end.log`).
  All other listed presence/sizes unchanged prerun→end. ABSENT-SKIP at turn stands (not run when absent).

## Results (13 table rows: 12 listed, 1 ABSENT-SKIP at turn + 1 substitute; 12 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health132.py | 0 | (none) | logs/phase-health133-test-health132.log |
| scripts/test-health131.py | 0 | (none) | logs/phase-health133-test-health131.log |
| scripts/test-push195.py | 0 | (none) | logs/phase-health133-test-push195.log |
| scripts/test-push196.py | ABSENT-SKIP | (not run) | logs/phase-health133-test-push196.log |
| scripts/test-stocksess20.py | 0 | (none) | logs/phase-health133-test-stocksess20.log |
| scripts/test-stockready19.py | 0 | (none) | logs/phase-health133-test-stockready19.log |
| scripts/test-hangsynth97.py | 1 | FAIL (9 MISSING tokens, verbatim below) | logs/phase-health133-test-hangsynth97.log |
| scripts/test-release103.py | 0 | (none) | logs/phase-health133-test-release103.log |
| scripts/test-assets122.py | 0 | (none) | logs/phase-health133-test-assets122.log |
| scripts/test-tmpimage125.py | 0 | (none) | logs/phase-health133-test-tmpimage125.log |
| scripts/test-status105.py | 1 | RESULT FAIL (5 fails), 5 FAIL lines verbatim below | logs/phase-health133-test-status105.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health133-test-safety1.log |
| scripts/test-shafix69.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health133-test-shafix69.log |

Per-log overall lines: health132 `PASS`;
health131 `PASS`;
push195 `OVERALL PASS (0 fail)`;
stocksess20 `PASS`;
stockready19 `PASS`;
hangsynth97 `FAIL`;
release103 `RESULT PASS`;
assets122 `RESULT PASS 558/558`;
tmpimage125 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status105 `RESULT FAIL (5 fails)`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix69 (substitute) `PASS`. No Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL tokens inside predecessor health132/health131/shafix69 logs).
Traceback count: 0.
Push remote-eq-HEAD lines this sweep: push195 PASS line verbatim above;
push196 ABSENT-SKIP at turn (not run).

hangsynth97 FAIL asserts verbatim:
`FAIL`
`- MISSING token: STOCKSESS20-AUDIT.md`
`- MISSING token: DEVSESS20-FOLDED-SPEC-CURRENT-67566C6-STALE0-FLASH-STOP-UNCHANGED`
`- MISSING token: DEVSESS20-AUDIT.md`
`- MISSING token: test-devsess20.py`
`- MISSING token: STOCKSESS19-FOLDED-SPEC-CURRENT-4EB0BD0-STALE0-FLASH-STOP-UNCHANGED`
`- MISSING token: No `STALE` DEVSESS1 token to list`
`- MISSING token: logs/phase-hangsynth96-*.log`
`- MISSING token: 63367 B`
`- MISSING token: 12895 B`

status105 FAIL asserts verbatim:
`FAIL audit token missing: 'DELTA-ROWS: 1'`
`FAIL audit token missing: 'scripts/test-release100.py'`
`FAIL audit token missing: 'scripts/test-hangsynth94.py'`
`FAIL audit token missing: 'scripts/test-pitgate17.py'`
`FAIL source token missing PUSH194-AUDIT.md: '4eb0bd0302050585f76168a26bdf5b7940336770'`
`RESULT FAIL (5 fails)`

FAIL classification:

- FAIL-STATE: 2 — `scripts/test-hangsynth97.py` rc1 (9 MISSING tokens verbatim
  above), `scripts/test-status105.py` rc1 (`RESULT FAIL (5 fails)`, 5 FAIL
  lines verbatim above); one run each, no retry.
- TRANSIENT-RACE: 0 — no executed TRANSIENT-RACE this sweep; push195 remote-eq-HEAD PASS verbatim above (HEAD stable `329b31ec857478b29510eb0e336f76d547dc5f0b` throughout; push196 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 1 — `scripts/test-push196.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute shafix69 PASS, run once.
- `scripts/test-health132.py` — PASS rc0: script PRESENT 5562 B at prerun/turn/end; `HEALTH132-AUDIT.md` PRESENT 23841 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 11->9 rejected`. Prior HEAD `2833b38d51106d1894d5cb548f5fa50b9e0f9c24`, `afac6fd4f94dd2ead073879c58c213d6e3fff67b` and `67566c6d297be3c4ddb700d1294692d533bcf411` cited there.
- `scripts/test-health131.py` — PASS rc0: script PRESENT 4998 B at prerun/turn/end; `HEALTH131-AUDIT.md` PRESENT 22600 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 9->7 rejected`.
- `scripts/test-push195.py` — PASS rc0: script PRESENT 10274 B at prerun/turn/end (run once); `PUSH195-AUDIT.md` PRESENT 4271 B at prerun/end; `OVERALL PASS (0 fail)`; remote line verbatim above. Predecessor `scripts/test-push194.py` PRESENT 10335 B and `PUSH194-AUDIT.md` PRESENT 4331 B at prerun/end (not in this run list).
- `scripts/test-push196.py` — ABSENT-SKIP: script ABSENT at prerun/turn (not run), PRESENT 10139 B at end; `PUSH196-AUDIT.md` ABSENT at prerun, PRESENT 4224 B at end.
- `scripts/test-stocksess20.py` — PASS rc0: script PRESENT 10680 B at prerun/turn/end (run once); `STOCKSESS20-AUDIT.md` PRESENT 13762 B at prerun/end; `PASS`. Predecessor `scripts/test-stocksess19.py` PRESENT 10460 B and `STOCKSESS19-AUDIT.md` PRESENT 13238 B at prerun/end (not in this run list).
- `scripts/test-stockready19.py` — PASS rc0: script PRESENT 9523 B at prerun/turn/end (run once); `STOCKREADY19-AUDIT.md` PRESENT 9759 B at prerun/end; `PASS`. Predecessor `scripts/test-stockready18.py` PRESENT 9287 B and `STOCKREADY18-AUDIT.md` PRESENT 9370 B at prerun/end (not in this run list).
- `scripts/test-hangsynth97.py` — FAIL-STATE rc1: script ABSENT at prerun, PRESENT 9888 B at turn/end (run once, FAIL); `HANGSYNTH97-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH97-AUDIT.md` PRESENT 43018 B at prerun, PRESENT 43355 B at end; FAIL lines verbatim above. Predecessor `scripts/test-hangsynth96.py` PRESENT 9210 B and `acpi/HANGSYNTH96-AUDIT.md` PRESENT 38270 B at prerun/end (not in this run list).
- `scripts/test-release103.py` — PASS rc0: script PRESENT 16036 B at prerun/turn/end (run once); `RELEASE103-AUDIT.md` PRESENT 28334 B at prerun/end; `RESULT PASS`. Predecessor `scripts/test-release102.py` PRESENT 16761 B and `RELEASE102-AUDIT.md` PRESENT 28313 B at prerun/end (not in this run list).
- `scripts/test-assets122.py` — PASS rc0: script PRESENT 23815 B at prerun/turn/end (run once); `ASSETS122-AUDIT.md` PRESENT 35888 B at prerun/end; `RESULT PASS 558/558`. Predecessor `scripts/test-assets121.py` PRESENT 22988 B and `ASSETS121-AUDIT.md` PRESENT 35177 B at prerun/end (not in this run list).
- `scripts/test-tmpimage125.py` — PASS rc0: script PRESENT 5341 B at prerun/turn/end (run once); `TMPIMAGE125-AUDIT.md` PRESENT 20455 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`. Predecessors `scripts/test-tmpimage124.py` PRESENT 5112 B and `TMPIMAGE124-AUDIT.md` PRESENT 19844 B, `scripts/test-tmpimage123.py` PRESENT 4968 B and `TMPIMAGE123-AUDIT.md` PRESENT 19650 B, `scripts/test-tmpimage122.py` PRESENT 4839 B and `TMPIMAGE122-AUDIT.md` PRESENT 19651 B at prerun/end (not in this run list).
- `scripts/test-status105.py` — FAIL-STATE rc1: script PRESENT 18152 B at prerun, PRESENT 18125 B at end (run once, FAIL); `STATUS105-AUDIT.md` PRESENT 49557 B at prerun, PRESENT 49923 B at end; FAIL lines verbatim above. Predecessor `scripts/test-status104.py` PRESENT 18449 B and `STATUS104-AUDIT.md` PRESENT 50308 B at prerun/end (not in this run list).
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix69.py` — PASS rc0 substitute: script PRESENT 2476 B at prerun/turn/end; `SHAFIX69-AUDIT.md` PRESENT 4865 B at prerun/end; run once only; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS105 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-status105.py` PRESENT 18152 B at prerun, PRESENT 18125 B at end (run once, FAIL); `STATUS105-AUDIT.md` PRESENT 49557 B at prerun, PRESENT 49923 B at end.
- RELEASE103 — in flight per brief, listed here PASS rc0:
  `scripts/test-release103.py` PRESENT 16036 B at prerun/turn/end (run once, PASS); `RELEASE103-AUDIT.md` PRESENT 28334 B at prerun/end.
- HANGSYNTH97 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-hangsynth97.py` ABSENT at prerun, PRESENT 9888 B at turn/end (run once, FAIL); `HANGSYNTH97-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH97-AUDIT.md` PRESENT 43018 B at prerun, PRESENT 43355 B at end.
- ASSETS122 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets122.py` PRESENT 23815 B at prerun/turn/end (run once, PASS); `ASSETS122-AUDIT.md` PRESENT 35888 B at prerun/end.
- TMPIMAGE125 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage125.py` PRESENT 5341 B at prerun/turn/end (run once, PASS); `TMPIMAGE125-AUDIT.md` PRESENT 20455 B at prerun/end.
- STOCKSESS20 — in flight per brief, listed here PASS rc0:
  `scripts/test-stocksess20.py` PRESENT 10680 B at prerun/turn/end (run once, PASS); `STOCKSESS20-AUDIT.md` PRESENT 13762 B at prerun/end.
- PUSH196 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push196.py` ABSENT at prerun/turn (not run), PRESENT 10139 B at end; `PUSH196-AUDIT.md` ABSENT at prerun, PRESENT 4224 B at end.

In-flight set per brief: STATUS105/RELEASE103/HANGSYNTH97/ASSETS122/TMPIMAGE125/STOCKSESS20/PUSH196 — state above each (HEAD `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` stable per HEALTH132 → HEALTH133 start/prerun/turns/end `329b31ec857478b29510eb0e336f76d547dc5f0b`).

## Summary counts

- PASS: 10
- FAIL-STATE: 2
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed PASS, 2 present executed FAIL-STATE, 0 TRANSIENT-RACE, 1 ABSENT-SKIP at turn, 0 other)
+ 1 substitute row `scripts/test-shafix69.py` PASS run once;
12 executed runs, 2 FAIL-STATE among them.
PASS 10 + FAIL-STATE 2 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (2): scripts/test-hangsynth97.py, scripts/test-status105.py

FAIL-STATE harnesses (2): scripts/test-hangsynth97.py, scripts/test-status105.py
TRANSIENT-RACE harnesses (0): (none)

## Delta vs HEALTH132 (PASS11/ABSENT2-assets121,status105)

HEALTH132 was PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13 at HEAD start/prerun/turns/end
`2833b38d51106d1894d5cb548f5fa50b9e0f9c24` (2 ABSENT-SKIP at turn assets121/status105; 0 TRANSIENT-RACE; substitute shafix69
PASS extra row run once; hangsynth96 landed present by turn, assets121 landed present by end, status105 still absent at end).
HEALTH133 is PASS: 10, FAIL-STATE: 2, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start/prerun/turns/end
`329b31ec857478b29510eb0e336f76d547dc5f0b` (stable start→end here, moved since HEALTH132 end `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` by other lanes;
1 ABSENT-SKIP at turn push196; 0 TRANSIENT-RACE; substitute shafix69
PASS extra row run once; hangsynth97 landed present by turn, push196 landed present by end).
Delta vs HEALTH132 = PASS -1, FAIL-STATE +2, TRANSIENT-RACE 0,
ABSENT -1, TOTAL 0
(HEALTH132 TOTAL 13 incl. 1 substitute extra row shafix69, 12 listed;
HEALTH133 TOTAL 13 incl. 1 substitute extra row shafix69, 12 listed;
listed present 10→11 at turn, listed PASS 10→9, listed FAIL-STATE 0→2, listed TRANSIENT-RACE 0→0).

Overlap PASS→PASS both sweeps (listed): `test-health131.py`,
`test-push195.py`, `test-stockready19.py`, `test-safety1.py`.
Newly listed PASS here: `test-health132.py` (predecessor harness),
`test-stocksess20.py`, `test-release103.py`, `test-assets122.py`,
`test-tmpimage125.py`.
Present PASS here (ABSENT-SKIP there): `test-assets122.py` successor line
(assets121 was ABSENT there, assets122 present here).
Newly listed FAIL-STATE here: `test-hangsynth97.py`, `test-status105.py`
(status105 was ABSENT-SKIP there, present FAIL here).
Newly listed ABSENT-SKIP here: `test-push196.py`.
Not in this run list (in HEALTH132, no claim here): `test-health130.py`,
`test-push194.py`, `test-phoneready20.py`, `test-hangsynth96.py`,
`test-release102.py`, `scripts/test-assets121.py`,
`scripts/test-tmpimage124.py`.

In-flight state changes since HEALTH132: HEAD `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` HEALTH132 end →
`329b31ec857478b29510eb0e336f76d547dc5f0b` HEALTH133 start/prerun/turns/end (moved by other lanes before this lane, stable here);
STATUS105 script PRESENT 18152 B at HEALTH133 prerun / 18125 B at end, FAIL-STATE rc1, audit PRESENT 49557 B at prerun → PRESENT 49923 B at end (was ABSENT-SKIP there; predecessor script PRESENT 18449 B + audit PRESENT 50308 B at HEALTH133 prerun/end);
RELEASE103 script PRESENT 16036 B + audit PRESENT 28334 B now, PASS rc0 (successor to RELEASE102 PASS-there, predecessor script PRESENT 16761 B + audit PRESENT 28313 B at HEALTH133 prerun/end);
HANGSYNTH97 script ABSENT at HEALTH133 prerun, PRESENT 9888 B at turn/end, FAIL-STATE rc1, root audit ABSENT at prerun/end, `acpi/HANGSYNTH97-AUDIT.md` PRESENT 43018 B at prerun → PRESENT 43355 B at end (hangsynth96 script PRESENT 9210 B at HEALTH133 prerun/end);
ASSETS122 script PRESENT 23815 B + audit PRESENT 35888 B now, PASS rc0 (successor to ASSETS121 ABSENT-there, predecessor script PRESENT 22988 B + audit PRESENT 35177 B at HEALTH133 prerun/end);
TMPIMAGE125 script PRESENT 5341 B + audit PRESENT 20455 B now, PASS rc0 (successor to TMPIMAGE124 PASS-there, predecessors 124/123/122 PRESENT at prerun/end);
STOCKSESS20 script PRESENT 10680 B + audit PRESENT 13762 B now, PASS rc0 (predecessor stocksess19 script PRESENT 10460 B + audit PRESENT 13238 B at HEALTH133 prerun/end);
PUSH196 script ABSENT at HEALTH133 prerun/turn, ABSENT-SKIP, PRESENT 10139 B at end, audit ABSENT at prerun → PRESENT 4224 B at end (predecessor push195 script PRESENT 10274 B + audit PRESENT 4271 B at HEALTH133 prerun/end, PASS rc0);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health133.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 2`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`329b31ec857478b29510eb0e336f76d547dc5f0b`,
  `2833b38d51106d1894d5cb548f5fa50b9e0f9c24`,
  `afac6fd4f94dd2ead073879c58c213d6e3fff67b`,
  `67566c6d297be3c4ddb700d1294692d533bcf411`,
  `4eb0bd0302050585f76168a26bdf5b7940336770`,
  `977939417929662d845c80a97eacc12ce922d913`,
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (2): scripts/test-hangsynth97.py, scripts/test-status105.py`,
  `FAIL-STATE harnesses (2): scripts/test-hangsynth97.py, scripts/test-status105.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `PASS11/ABSENT2-assets121,status105`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`,
  `PASS remote-eq-HEAD remote=329b31ec857478b29510eb0e336f76d547dc5f0b HEAD=329b31ec857478b29510eb0e336f76d547dc5f0b COMMIT=2833b38d51106d1894d5cb548f5fa50b9e0f9c24`,
  `OVERALL FAIL (1 fail)`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS 558/558`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT FAIL (5 fails)`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  hangsynth97 FAIL lines (`- MISSING token: STOCKSESS20-AUDIT.md`,
  `- MISSING token: DEVSESS20-FOLDED-SPEC-CURRENT-67566C6-STALE0-FLASH-STOP-UNCHANGED`,
  `- MISSING token: DEVSESS20-AUDIT.md`, `- MISSING token: test-devsess20.py`,
  `- MISSING token: STOCKSESS19-FOLDED-SPEC-CURRENT-4EB0BD0-STALE0-FLASH-STOP-UNCHANGED`,
  `- MISSING token: No `STALE` DEVSESS1 token to list`,
  `- MISSING token: logs/phase-hangsynth96-*.log`,
  `- MISSING token: 63367 B`, `- MISSING token: 12895 B`),
  status105 FAIL lines (`FAIL audit token missing: 'DELTA-ROWS: 1'`,
  `FAIL audit token missing: 'scripts/test-release100.py'`,
  `FAIL audit token missing: 'scripts/test-hangsynth94.py'`,
  `FAIL audit token missing: 'scripts/test-pitgate17.py'`,
  `FAIL source token missing PUSH194-AUDIT.md: '4eb0bd0302050585f76168a26bdf5b7940336770'`),
  `live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`,
  `live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`,
  `live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-68 pattern).`,
  `seed: flipped count PASS: 10->8 rejected`,
  `seed: flipped count PASS: 11->9 rejected`,
  `seed: flipped count PASS: 9->7 rejected`,
  `seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`,
  `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`,
  `ok   seed: flipped CP-PRESENT: NO token rejected`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-shafix69.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status105.py`,
  `STATUS105-AUDIT.md`, `scripts/test-release103.py`, `RELEASE103-AUDIT.md`,
  `scripts/test-hangsynth97.py`, `HANGSYNTH97-AUDIT.md`, `acpi/HANGSYNTH97-AUDIT.md`,
  `scripts/test-assets122.py`, `ASSETS122-AUDIT.md`,
  `scripts/test-tmpimage125.py`, `TMPIMAGE125-AUDIT.md`,
  `scripts/test-stocksess20.py`, `STOCKSESS20-AUDIT.md`,
  `scripts/test-push196.py`, `PUSH196-AUDIT.md`,
  `scripts/test-push195.py`, `PUSH195-AUDIT.md`,
  `scripts/test-stockready19.py`, `STOCKREADY19-AUDIT.md`,
  `scripts/test-health132.py`, `HEALTH132-AUDIT.md`,
  `scripts/test-health131.py`, `HEALTH131-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix69.py`, `SHAFIX69-AUDIT.md`,
  `scripts/test-hangsynth96.py`, `acpi/HANGSYNTH96-AUDIT.md`,
  `scripts/test-release102.py`, `RELEASE102-AUDIT.md`,
  `scripts/test-assets121.py`, `ASSETS121-AUDIT.md`,
  `scripts/test-tmpimage124.py`, `TMPIMAGE124-AUDIT.md`,
  `scripts/test-tmpimage123.py`, `TMPIMAGE123-AUDIT.md`,
  `scripts/test-tmpimage122.py`, `TMPIMAGE122-AUDIT.md`,
  `scripts/test-status104.py`, `STATUS104-AUDIT.md`,
  `scripts/test-stocksess19.py`, `STOCKSESS19-AUDIT.md`,
  `scripts/test-stockready18.py`, `STOCKREADY18-AUDIT.md`,
  `scripts/test-push194.py`, `PUSH194-AUDIT.md`,
  `scripts/test-push192.py`, `PUSH192-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health133/` with count token
  flipped (`PASS: 10` → `PASS: 8`) must FAIL rc1
  (`logs/phase-health133-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health133-test-health133.log`).

## Cleanup

Scratch `tmp/phase-health133/` removed at lane end, verified absent
(`logs/phase-health133-cleanup.log`).
Deliverables only: `HEALTH133-AUDIT.md`, `scripts/test-health133.py`,
`logs/phase-health133-*.log`.
