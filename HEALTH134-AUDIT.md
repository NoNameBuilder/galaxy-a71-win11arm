# HEALTH134-AUDIT — harness health snapshot #134 (health133, health132, push197, push198, photorec19, devsess21, hangsynth99, release105, assets126, tmpimage128, status107, safety1, substitute shafix70; 12 listed, 9 executed PASS listed, 0 executed FAIL-STATE listed, 0 TRANSIENT-RACE listed, 10 executed PASS incl. substitute, 3 ABSENT at turn)

Lane HEALTH134 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health134/`, removed at end).
Evidence: `logs/phase-health134-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH133-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
push197 PASS remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=3a13fea440d8c50295ae8aafbf9112c0821d7a5f HEAD=3a13fea440d8c50295ae8aafbf9112c0821d7a5f COMMIT=24df06a69a2937cf9f18dbc8788b46e7671af0f1`
`OVERALL PASS (0 fail)`.
push198 PASS remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=3a13fea440d8c50295ae8aafbf9112c0821d7a5f HEAD=3a13fea440d8c50295ae8aafbf9112c0821d7a5f COMMIT=3a13fea440d8c50295ae8aafbf9112c0821d7a5f`
`OVERALL PASS (0 fail)`.
Classified TRANSIENT-RACE: 0 this sweep.
Predecessor push192 TRANSIENT-RACE from HEALTH130 (not in this run list, quoted not re-run):
`FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`
`OVERALL FAIL (1 fail)`.

NOTE predecessor HEALTH133 FAIL-STATE pair resolved SHAFIX70
TRANSIENT-RACE no-edit (quoted from `SHAFIX70-AUDIT.md`, not re-run here
except substitute shafix70 itself), verbatim:
`audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-69 pattern),`
`- `scripts/test-status105.py`: TRANSIENT-RACE / HEAD-move, no edit.`
`the HEALTH133 test log. Reruns rc0 twice on settled files.`
`- `scripts/test-hangsynth97.py`: TRANSIENT-RACE re HEALTH133, no edit.`
`followed. Current reruns rc1 twice on a NEW fail (successor`
`snapshot-or-absent guard, identical predecessor logic, bug NOT`
``FAIL` + `- live PITGATE19 present but audit states carried PITGATE18` ``
`# PITGATE19: snapshot-or-absent; if present now, newest would supersede carried PITGATE18 — flag mismatch`
``errs.append("live PITGATE19 present but audit states carried PITGATE18")`.``
Disposition in brief form: status105 rc0 TRANSIENT (pre-final tail race,
final pair landed ~5-8 s after HEALTH133 log, reruns rc0), hangsynth97
PITGATE19-successor intentional (successor PITGATE19 landed ~9 s after
v97 post-cleanup PASS; snapshot-or-absent guard flags stale PITGATE18
claim, identical predecessor logic, bug NOT proven, a v98 fold not a
v97 harness bug).

NOTE HEALTH134 in-flight state: brief states in-flight
STATUS107/RELEASE105/HANGSYNTH99/ASSETS126/TMPIMAGE128/PHOTOREC19/PUSH198
at HEAD `24df06a69a2937cf9f18dbc8788b46e7671af0f1` per ASSETS124
(`24df06a6` short); PUSH198 may land — it did (script present by prerun,
audit present by end, see HEAD section). State at prerun/turn/end below.
HEAD at this lane start: `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`
(moved since HEALTH133 end `329b31ec857478b29510eb0e336f76d547dc5f0b`
and since ASSETS124 `24df06a69a2937cf9f18dbc8788b46e7671af0f1` by other
lanes before this lane; stable start→prerun→turns→end here, no commit
by this lane).

## HEAD (start/prerun/turns/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`.
- HEAD prerun: `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`
  (`logs/phase-health134-prerun.log` HEAD-start
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`).
- HEAD turns: all 12 listed + substitute at
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` (runner HEAD-at-turn captures
  per log; stable turns, no move).
- HEAD end: `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`
  (`logs/phase-health134-end.log` HEAD-end
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`). HEAD
  start→prerun→turns→end:
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` → `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`
  (stable throughout; turn classifications unaffected).
- ABSENT-SKIP: 3 at turn — `scripts/test-hangsynth99.py`,
  `scripts/test-assets126.py`, `scripts/test-status107.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-shafix70.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slots).
- Presence churn prerun→turn→end: in-flight landings after turn —
  `scripts/test-hangsynth99.py` ABSENT at prerun/turn → PRESENT 11818 B at end,
  `acpi/HANGSYNTH99-AUDIT.md` ABSENT at prerun → PRESENT 48169 B at end;
  `STATUS107-AUDIT.md` ABSENT at prerun → PRESENT 47061 B at end
  (script still ABSENT at end); `PUSH198-AUDIT.md` ABSENT at prerun →
  PRESENT 4367 B at end (script PRESENT 10202 B at prerun/turn/end,
  landed between first probe and prerun);
  `scripts/test-assets125.py` ABSENT at prerun → PRESENT 18681 B at end,
  `ASSETS125-AUDIT.md` ABSENT at prerun → PRESENT 39710 B at end
  (predecessor line, not listed; assets126 itself ABSENT at prerun/turn/end).
  All other listed presence/sizes unchanged prerun→end. ABSENT-SKIP at turn stands (not run when absent).

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn + 1 substitute; 10 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health133.py | 0 | (none) | logs/phase-health134-test-health133.log |
| scripts/test-health132.py | 0 | (none) | logs/phase-health134-test-health132.log |
| scripts/test-push197.py | 0 | (none) | logs/phase-health134-test-push197.log |
| scripts/test-push198.py | 0 | (none) | logs/phase-health134-test-push198.log |
| scripts/test-photorec19.py | 0 | (none) | logs/phase-health134-test-photorec19.log |
| scripts/test-devsess21.py | 0 | (none) | logs/phase-health134-test-devsess21.log |
| scripts/test-hangsynth99.py | ABSENT-SKIP | (not run) | logs/phase-health134-test-hangsynth99.log |
| scripts/test-release105.py | 0 | (none) | logs/phase-health134-test-release105.log |
| scripts/test-assets126.py | ABSENT-SKIP | (not run) | logs/phase-health134-test-assets126.log |
| scripts/test-tmpimage128.py | 0 | (none) | logs/phase-health134-test-tmpimage128.log |
| scripts/test-status107.py | ABSENT-SKIP | (not run) | logs/phase-health134-test-status107.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health134-test-safety1.log |
| scripts/test-shafix70.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health134-test-shafix70.log |

Per-log overall lines: health133 `PASS`;
health132 `PASS`;
push197 `OVERALL PASS (0 fail)`;
push198 `OVERALL PASS (0 fail)`;
photorec19 `OVERALL PASS`;
devsess21 `RESULT PASS: 0 failure(s), 64 checks`;
release105 `RESULT PASS`;
tmpimage128 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix70 (substitute) `PASS`. No Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL tokens inside predecessor health133/health132/shafix70 logs).
Traceback count: 0.
Push remote-eq-HEAD lines this sweep: push197 and push198 PASS lines verbatim above.

FAIL classification:

- FAIL-STATE: 0 — none of the 10 executed runs failed; one run each, no retry.
- TRANSIENT-RACE: 0 — no executed TRANSIENT-RACE this sweep; push197/push198 remote-eq-HEAD PASS verbatim above (HEAD stable `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` throughout).
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 3 — `scripts/test-hangsynth99.py`,
  `scripts/test-assets126.py`, `scripts/test-status107.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute shafix70 PASS, run once.
- `scripts/test-health133.py` — PASS rc0: script PRESENT 5917 B at prerun/turn/end; `HEALTH133-AUDIT.md` PRESENT 24468 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 10->8 rejected`. Prior HEAD `329b31ec857478b29510eb0e336f76d547dc5f0b`, `2833b38d51106d1894d5cb548f5fa50b9e0f9c24`, `afac6fd4f94dd2ead073879c58c213d6e3fff67b` and `67566c6d297be3c4ddb700d1294692d533bcf411` cited there.
- `scripts/test-health132.py` — PASS rc0: script PRESENT 5562 B at prerun/turn/end; `HEALTH132-AUDIT.md` PRESENT 23841 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 11->9 rejected`.
- `scripts/test-push197.py` — PASS rc0: script PRESENT 10039 B at prerun/turn/end (run once); `PUSH197-AUDIT.md` PRESENT 4107 B at prerun/end; `OVERALL PASS (0 fail)`; remote line verbatim above. Predecessor `scripts/test-push196.py` PRESENT 10139 B and `PUSH196-AUDIT.md` PRESENT 4224 B at prerun/end (not in this run list).
- `scripts/test-push198.py` — PASS rc0: script ABSENT at first probe, PRESENT 10202 B at prerun/turn/end (run once); `PUSH198-AUDIT.md` ABSENT at prerun, PRESENT 4367 B at end; `OVERALL PASS (0 fail)`; remote line verbatim above.
- `scripts/test-photorec19.py` — PASS rc0: script PRESENT 7025 B at prerun/turn/end (run once); `PHOTOREC19-AUDIT.md` PRESENT 11859 B at prerun/end; `OVERALL PASS`. Predecessor `scripts/test-photorec18.py` PRESENT 7151 B and `PHOTOREC18-AUDIT.md` PRESENT 12608 B at prerun/end (not in this run list).
- `scripts/test-devsess21.py` — PASS rc0: script PRESENT 3894 B at prerun/turn/end (run once); `DEVSESS21-AUDIT.md` PRESENT 17763 B at prerun/end; `RESULT PASS: 0 failure(s), 64 checks`. Predecessor `scripts/test-devsess20.py` PRESENT 3894 B and `DEVSESS20-AUDIT.md` PRESENT 17498 B at prerun/end (not in this run list).
- `scripts/test-hangsynth99.py` — ABSENT-SKIP: script ABSENT at prerun/turn (not run), PRESENT 11818 B at end; `HANGSYNTH99-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH99-AUDIT.md` ABSENT at prerun, PRESENT 48169 B at end. Predecessors `scripts/test-hangsynth98.py` PRESENT 10420 B and `acpi/HANGSYNTH98-AUDIT.md` PRESENT 47685 B, `scripts/test-hangsynth97.py` PRESENT 9888 B and `acpi/HANGSYNTH97-AUDIT.md` PRESENT 43355 B at prerun/end (not in this run list).
- `scripts/test-release105.py` — PASS rc0: script PRESENT 14904 B at prerun/turn/end (run once); `RELEASE105-AUDIT.md` PRESENT 27107 B at prerun/end; `RESULT PASS`. Predecessor `scripts/test-release103.py` PRESENT 16036 B and `RELEASE103-AUDIT.md` PRESENT 28334 B at prerun/end (not in this run list).
- `scripts/test-assets126.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS126-AUDIT.md` ABSENT at prerun/end. Predecessors `scripts/test-assets125.py` ABSENT at prerun, PRESENT 18681 B at end and `ASSETS125-AUDIT.md` ABSENT at prerun, PRESENT 39710 B at end, `scripts/test-assets122.py` PRESENT 23815 B and `ASSETS122-AUDIT.md` PRESENT 35888 B at prerun/end (not in this run list).
- `scripts/test-tmpimage128.py` — PASS rc0: script ABSENT at first probe, PRESENT 5757 B at prerun/turn/end (run once, PASS); `TMPIMAGE128-AUDIT.md` PRESENT 20853 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`. Predecessors `scripts/test-tmpimage127.py` PRESENT 5788 B and `TMPIMAGE127-AUDIT.md` PRESENT 21114 B, `scripts/test-tmpimage125.py` PRESENT 5341 B and `TMPIMAGE125-AUDIT.md` PRESENT 20455 B at prerun/end (not in this run list).
- `scripts/test-status107.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS107-AUDIT.md` ABSENT at prerun, PRESENT 47061 B at end. Predecessors `scripts/test-status106.py` PRESENT 19271 B and `STATUS106-AUDIT.md` PRESENT 52540 B, `scripts/test-status105.py` PRESENT 18125 B and `STATUS105-AUDIT.md` PRESENT 49923 B at prerun/end (not in this run list).
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix70.py` — PASS rc0 substitute: script PRESENT 3821 B at prerun/turn/end; `SHAFIX70-AUDIT.md` PRESENT 7601 B at prerun/end; run once only; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS107 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status107.py` ABSENT at prerun/turn/end (not run); `STATUS107-AUDIT.md` ABSENT at prerun, PRESENT 47061 B at end.
- RELEASE105 — in flight per brief, listed here PASS rc0:
  `scripts/test-release105.py` PRESENT 14904 B at prerun/turn/end (run once, PASS); `RELEASE105-AUDIT.md` PRESENT 27107 B at prerun/end.
- HANGSYNTH99 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth99.py` ABSENT at prerun/turn (not run), PRESENT 11818 B at end; `HANGSYNTH99-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH99-AUDIT.md` ABSENT at prerun, PRESENT 48169 B at end.
- ASSETS126 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets126.py` ABSENT at prerun/turn/end (not run); `ASSETS126-AUDIT.md` ABSENT at prerun/end.
- TMPIMAGE128 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage128.py` PRESENT 5757 B at prerun/turn/end (run once, PASS; landed between first probe and prerun); `TMPIMAGE128-AUDIT.md` PRESENT 20853 B at prerun/end.
- PHOTOREC19 — in flight per brief, listed here PASS rc0:
  `scripts/test-photorec19.py` PRESENT 7025 B at prerun/turn/end (run once, PASS); `PHOTOREC19-AUDIT.md` PRESENT 11859 B at prerun/end.
- PUSH198 — in flight per brief, listed here PASS rc0:
  `scripts/test-push198.py` ABSENT at first probe, PRESENT 10202 B at prerun/turn/end (run once, PASS — landed, per brief may-land); `PUSH198-AUDIT.md` ABSENT at prerun, PRESENT 4367 B at end.

In-flight set per brief: STATUS107/RELEASE105/HANGSYNTH99/ASSETS126/TMPIMAGE128/PHOTOREC19/PUSH198 — state above each (HEAD `24df06a69a2937cf9f18dbc8788b46e7671af0f1` per ASSETS124 → HEALTH134 start/prerun/turns/end `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`).

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 3 ABSENT-SKIP at turn, 0 other)
+ 1 substitute row `scripts/test-shafix70.py` PASS run once;
10 executed runs, 0 FAIL-STATE among them.
PASS 10 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 13.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)

## Delta vs HEALTH133 (PASS10/FAIL-STATE2-hangsynth97,status105/ABSENT1-push196)

HEALTH133 counts: PASS: 10, FAIL-STATE: 2, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13. HEALTH134 counts:
PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 3, TOTAL: 13. PASS count unchanged (10 → 10) while
composition changed: FAIL-STATE 2 → 0, ABSENT 1 → 3.

Overlap PASS→PASS both sweeps (listed): `test-health132.py`,
`test-safety1.py`.
Successor-line PASS→PASS (predecessor PASS there, successor PASS here):
`test-release105.py` (successor to release103 PASS there),
`test-tmpimage128.py` (successor to tmpimage125 PASS there).
Newly listed PASS here: `test-health133.py` (predecessor harness;
its lane PASS there), `test-push197.py`, `test-push198.py`
(landed by prerun, PASS), `test-photorec19.py`, `test-devsess21.py`.
FAIL-STATE there resolved here by SHAFIX70 (verbatim disposition
above, not re-run as listed here): `test-status105.py` rc1 there →
rc0 TRANSIENT / HEAD-move, no edit (status105 rc0 TRANSIENT);
`test-hangsynth97.py` rc1 there → PITGATE19-successor intentional
rc1 on settled pair, snapshot-or-absent guard, no edit
(hangsynth97 PITGATE19-successor intentional).
Newly listed ABSENT-SKIP here: `test-hangsynth99.py`,
`test-assets126.py`, `test-status107.py`.
Not in this run list (in HEALTH133, no claim here): `test-health131.py`,
`test-push195.py`, `test-push196.py`, `test-stocksess20.py`,
`test-stockready19.py`, `test-hangsynth97.py`, `test-release103.py`,
`test-assets122.py`, `test-tmpimage125.py`, `test-status105.py`.

In-flight state changes since HEALTH133: HEAD `329b31ec857478b29510eb0e336f76d547dc5f0b` HEALTH133 end →
`3a13fea440d8c50295ae8aafbf9112c0821d7a5f` HEALTH134 start/prerun/turns/end (moved by other lanes before this lane, stable here; intermediate `24df06a69a2937cf9f18dbc8788b46e7671af0f1` per ASSETS124/SHAFIX70);
STATUS107 script ABSENT at HEALTH134 prerun/turn/end, audit ABSENT at prerun → PRESENT 47061 B at end (predecessors status106 script PRESENT 19271 B + audit PRESENT 52540 B, status105 PRESENT 18125 B + 49923 B at prerun/end);
RELEASE105 script PRESENT 14904 B + audit PRESENT 27107 B now, PASS rc0 (successor to RELEASE103 PASS-there, predecessor script PRESENT 16036 B + audit PRESENT 28334 B at prerun/end);
HANGSYNTH99 script ABSENT at prerun/turn → PRESENT 11818 B at end, ABSENT-SKIP, root audit ABSENT at prerun/end, `acpi/HANGSYNTH99-AUDIT.md` ABSENT at prerun → PRESENT 48169 B at end (predecessors hangsynth98 script PRESENT 10420 B + `acpi/HANGSYNTH98-AUDIT.md` PRESENT 47685 B, hangsynth97 PRESENT 9888 B + 43355 B);
ASSETS126 script+audit ABSENT at prerun/turn/end, ABSENT-SKIP (successor to ASSETS125 script ABSENT at prerun → PRESENT 18681 B at end + audit PRESENT 39710 B at end; ASSETS122 script PRESENT 23815 B + audit PRESENT 35888 B at prerun/end);
TMPIMAGE128 script PRESENT 5757 B + audit PRESENT 20853 B now, PASS rc0 (landed between first probe and prerun; successor to TMPIMAGE125 PASS-there, predecessors 127/125 PRESENT at prerun/end);
PHOTOREC19 script PRESENT 7025 B + audit PRESENT 11859 B now, PASS rc0 (predecessor photorec18 script PRESENT 7151 B + audit PRESENT 12608 B at prerun/end);
PUSH198 script PRESENT 10202 B at prerun/turn/end, PASS rc0 (landed between first probe and prerun, per brief may-land), audit ABSENT at prerun → PRESENT 4367 B at end (predecessor push197 script PRESENT 10039 B + audit PRESENT 4107 B at prerun/end, PASS rc0; push196 ABSENT-there not listed here);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health134.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`3a13fea440d8c50295ae8aafbf9112c0821d7a5f`,
  `24df06a69a2937cf9f18dbc8788b46e7671af0f1`,
  `329b31ec857478b29510eb0e336f76d547dc5f0b`,
  `2833b38d51106d1894d5cb548f5fa50b9e0f9c24`,
  `afac6fd4f94dd2ead073879c58c213d6e3fff67b`,
  `67566c6d297be3c4ddb700d1294692d533bcf411`,
  `4eb0bd0302050585f76168a26bdf5b7940336770`,
  `977939417929662d845c80a97eacc12ce922d913`,
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `PASS10/FAIL-STATE2-hangsynth97,status105/ABSENT1-push196`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`,
  `PASS remote-eq-HEAD remote=3a13fea440d8c50295ae8aafbf9112c0821d7a5f HEAD=3a13fea440d8c50295ae8aafbf9112c0821d7a5f COMMIT=24df06a69a2937cf9f18dbc8788b46e7671af0f1`,
  `PASS remote-eq-HEAD remote=3a13fea440d8c50295ae8aafbf9112c0821d7a5f HEAD=3a13fea440d8c50295ae8aafbf9112c0821d7a5f COMMIT=3a13fea440d8c50295ae8aafbf9112c0821d7a5f`,
  `OVERALL FAIL (1 fail)`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 64 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  SHAFIX70 disposition tokens (`audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-69 pattern),`,
  ``scripts/test-status105.py`: TRANSIENT-RACE / HEAD-move, no edit.`,
  `the HEALTH133 test log. Reruns rc0 twice on settled files.`,
  ``scripts/test-hangsynth97.py`: TRANSIENT-RACE re HEALTH133, no edit.`,
  `live PITGATE19 present but audit states carried PITGATE18`,
  `status105 rc0 TRANSIENT`,
  `hangsynth97 PITGATE19-successor intentional`),
  `seed: flipped count PASS: 10->8 rejected`,
  `seed: flipped count PASS: 11->9 rejected`,
  `seed: flipped count PASS: 9->7 rejected`,
  `seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`,
  `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`,
  `ok   seed: flipped CP-PRESENT: NO token rejected`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-shafix70.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status107.py`,
  `STATUS107-AUDIT.md`, `scripts/test-release105.py`, `RELEASE105-AUDIT.md`,
  `scripts/test-hangsynth99.py`, `HANGSYNTH99-AUDIT.md`, `acpi/HANGSYNTH99-AUDIT.md`,
  `scripts/test-assets126.py`, `ASSETS126-AUDIT.md`,
  `scripts/test-tmpimage128.py`, `TMPIMAGE128-AUDIT.md`,
  `scripts/test-photorec19.py`, `PHOTOREC19-AUDIT.md`,
  `scripts/test-push198.py`, `PUSH198-AUDIT.md`,
  `scripts/test-push197.py`, `PUSH197-AUDIT.md`,
  `scripts/test-devsess21.py`, `DEVSESS21-AUDIT.md`,
  `scripts/test-health133.py`, `HEALTH133-AUDIT.md`,
  `scripts/test-health132.py`, `HEALTH132-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix70.py`, `SHAFIX70-AUDIT.md`,
  `scripts/test-hangsynth98.py`, `acpi/HANGSYNTH98-AUDIT.md`,
  `scripts/test-hangsynth97.py`, `acpi/HANGSYNTH97-AUDIT.md`,
  `scripts/test-release103.py`, `RELEASE103-AUDIT.md`,
  `scripts/test-assets125.py`, `ASSETS125-AUDIT.md`,
  `scripts/test-assets122.py`, `ASSETS122-AUDIT.md`,
  `scripts/test-tmpimage127.py`, `TMPIMAGE127-AUDIT.md`,
  `scripts/test-tmpimage125.py`, `TMPIMAGE125-AUDIT.md`,
  `scripts/test-status106.py`, `STATUS106-AUDIT.md`,
  `scripts/test-status105.py`, `STATUS105-AUDIT.md`,
  `scripts/test-photorec18.py`, `PHOTOREC18-AUDIT.md`,
  `scripts/test-devsess20.py`, `DEVSESS20-AUDIT.md`,
  `scripts/test-push196.py`, `PUSH196-AUDIT.md`,
  `scripts/test-push192.py`, `PUSH192-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health134/` with count token
  flipped (`PASS: 10` → `PASS: 8`) must FAIL rc1
  (`logs/phase-health134-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health134-test-health134.log`).

## Cleanup

Scratch `tmp/phase-health134/` removed at lane end, verified absent
(`logs/phase-health134-cleanup.log`).
Deliverables only: `HEALTH134-AUDIT.md`, `scripts/test-health134.py`,
`logs/phase-health134-*.log`.
