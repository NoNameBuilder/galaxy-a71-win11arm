# HEALTH135-AUDIT — harness health snapshot #135 (health134, health133, push198, push199, stockready20, phoneready21, hangsynth100, release106, assets126, tmpimage129, status108, safety1, substitute shafix70; 12 listed, 8 executed PASS listed, 0 executed FAIL-STATE listed, 0 TRANSIENT-RACE listed, 9 executed PASS incl. substitute, 4 ABSENT at turn)

Lane HEALTH135 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health135/`, removed at end).
Evidence: `logs/phase-health135-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH134-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
NEVER run/create test-outcome4.py — obeyed (short name only here: outcome4).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. Occurred 0 times this sweep:
push198 PASS remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 HEAD=96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 COMMIT=3a13fea440d8c50295ae8aafbf9112c0821d7a5f`
`OVERALL PASS (0 fail)`.
Classified TRANSIENT-RACE: 0 this sweep.
Predecessor push192 TRANSIENT-RACE from HEALTH130 (not in this run list, quoted not re-run):
`FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`
`OVERALL FAIL (1 fail)`.
Predecessor push197 PASS line from HEALTH134 (quoted, not re-run here):
`PASS remote-eq-HEAD remote=3a13fea440d8c50295ae8aafbf9112c0821d7a5f HEAD=3a13fea440d8c50295ae8aafbf9112c0821d7a5f COMMIT=24df06a69a2937cf9f18dbc8788b46e7671af0f1`

NOTE predecessor HEALTH134 / SHAFIX70 disposition tokens carried verbatim:
`audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-69 pattern),`
``scripts/test-status105.py`: TRANSIENT-RACE / HEAD-move, no edit.`
`the HEALTH133 test log. Reruns rc0 twice on settled files.`
``scripts/test-hangsynth97.py`: TRANSIENT-RACE re HEALTH133, no edit.`
`live PITGATE19 present but audit states carried PITGATE18`
`status105 rc0 TRANSIENT`
`hangsynth97 PITGATE19-successor intentional`

NOTE HEALTH135 in-flight state: brief states in-flight
STATUS108/RELEASE106/HANGSYNTH100/ASSETS126/TMPIMAGE129/STOCKREADY20/PUSH199
at HEAD `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` stable per HEALTH134
(`3a13fea4` short).
HEAD at this lane first probe: `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`
(moved since HEALTH134 end same SHA, before prerun by other lanes;
prerun/turns/end stable at `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`, no commit
by this lane).

## HEAD (start/prerun/turns/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`.
- HEAD prerun: `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`
  (`logs/phase-health135-prerun.log` HEAD-start
  `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`).
- HEAD turns: all 12 listed + substitute at
  `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (runner HEAD-at-turn captures
  per log; stable turns, no move).
- HEAD end: `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`
  (`logs/phase-health135-end.log` HEAD-end
  `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`). HEAD
  start→prerun→turns→end:
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` → `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`
  (moved before prerun by other lanes; stable prerun→turns→end here, turn classifications unaffected).
- ABSENT-SKIP: 4 at turn — `scripts/test-push199.py`,
  `scripts/test-stockready20.py`, `scripts/test-hangsynth100.py`,
  `scripts/test-status108.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-shafix70.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slots).
- Presence churn prerun→turn→end: none for probed set (prerun=end sizes identical).
  Landings before prerun (between first probe and prerun):
  `scripts/test-assets126.py` PRESENT 18954 B + `ASSETS126-AUDIT.md` PRESENT 36114 B at prerun/turn/end
  (ABSENT in HEALTH134);
  `scripts/test-tmpimage129.py` PRESENT 5967 B + `TMPIMAGE129-AUDIT.md` PRESENT 21004 B at prerun/turn/end;
  `scripts/test-status107.py` PRESENT 16595 B (ABSENT-SKIP in HEALTH134, not listed here);
  `scripts/test-hangsynth99.py` PRESENT 11868 B (ABSENT-SKIP in HEALTH134, not listed here);
  `acpi/HANGSYNTH99-AUDIT.md` PRESENT 49469 B at prerun/end.
  ABSENT-SKIP at turn stands (not run when absent).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn + 1 substitute; 9 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health134.py | 0 | (none) | logs/phase-health135-test-health134.log |
| scripts/test-health133.py | 0 | (none) | logs/phase-health135-test-health133.log |
| scripts/test-push198.py | 0 | (none) | logs/phase-health135-test-push198.log |
| scripts/test-push199.py | ABSENT-SKIP | (not run) | logs/phase-health135-test-push199.log |
| scripts/test-stockready20.py | ABSENT-SKIP | (not run) | logs/phase-health135-test-stockready20.log |
| scripts/test-phoneready21.py | 0 | (none) | logs/phase-health135-test-phoneready21.log |
| scripts/test-hangsynth100.py | ABSENT-SKIP | (not run) | logs/phase-health135-test-hangsynth100.log |
| scripts/test-release106.py | 0 | (none) | logs/phase-health135-test-release106.log |
| scripts/test-assets126.py | 0 | (none) | logs/phase-health135-test-assets126.log |
| scripts/test-tmpimage129.py | 0 | (none) | logs/phase-health135-test-tmpimage129.log |
| scripts/test-status108.py | ABSENT-SKIP | (not run) | logs/phase-health135-test-status108.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health135-test-safety1.log |
| scripts/test-shafix70.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health135-test-shafix70.log |

Per-log overall lines: health134 `PASS`;
health133 `PASS`;
push198 `OVERALL PASS (0 fail)`;
phoneready21 `OVERALL PASS`;
release106 `RESULT PASS`;
assets126 `RESULT PASS 656/656`;
tmpimage129 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix70 (substitute) `PASS`. No Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL tokens inside predecessor health134/health133/shafix70 logs).
Traceback count: 0.
Push remote-eq-HEAD lines this sweep: push198 PASS line verbatim above (push199 ABSENT-SKIP, not run).
Predecessor tmpimage128 line from HEALTH134: `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.

FAIL classification:

- FAIL-STATE: 0 — none of the 9 executed runs failed; one run each, no retry.
- TRANSIENT-RACE: 0 — no executed TRANSIENT-RACE this sweep; push198 remote-eq-HEAD PASS verbatim above (HEAD stable `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` prerun→turns→end).
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 4 — `scripts/test-push199.py`,
  `scripts/test-stockready20.py`, `scripts/test-hangsynth100.py`,
  `scripts/test-status108.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute shafix70 PASS, run once.
- `scripts/test-health134.py` — PASS rc0: script PRESENT 5497 B at prerun/turn/end; `HEALTH134-AUDIT.md` PRESENT 24112 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 10->8 rejected`. Prior HEAD `329b31ec857478b29510eb0e336f76d547dc5f0b`, `2833b38d51106d1894d5cb548f5fa50b9e0f9c24`, `afac6fd4f94dd2ead073879c58c213d6e3fff67b` and `67566c6d297be3c4ddb700d1294692d533bcf411` cited there.
- `scripts/test-health133.py` — PASS rc0: script PRESENT 5917 B at prerun/turn/end; `HEALTH133-AUDIT.md` PRESENT 24468 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 10->8 rejected`.
- `scripts/test-push198.py` — PASS rc0: script PRESENT 10202 B at prerun/turn/end (run once); `PUSH198-AUDIT.md` PRESENT 4367 B at prerun/end; `OVERALL PASS (0 fail)`; remote line verbatim above. Predecessor `scripts/test-push197.py` PRESENT 10039 B and `PUSH197-AUDIT.md` PRESENT 4107 B at prerun/end (not in this run list).
- `scripts/test-push199.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH199-AUDIT.md` ABSENT at prerun/end (not in run list beyond script).
- `scripts/test-stockready20.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STOCKREADY20-AUDIT.md` ABSENT at prerun/end. Predecessor `scripts/test-stockready19.py` PRESENT 9523 B and `STOCKREADY19-AUDIT.md` PRESENT 9759 B at prerun/end (not in this run list).
- `scripts/test-phoneready21.py` — PASS rc0: script PRESENT 10433 B at prerun/turn/end (run once); `PHONEREADY21-AUDIT.md` PRESENT 9563 B at prerun/end; `OVERALL PASS`. Predecessor `scripts/test-phoneready20.py` PRESENT 11248 B and `PHONEREADY20-AUDIT.md` PRESENT 10055 B at prerun/end (not in this run list).
- `scripts/test-hangsynth100.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `HANGSYNTH100-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH100-AUDIT.md` ABSENT at prerun/end. Predecessors `scripts/test-hangsynth99.py` PRESENT 11868 B and `acpi/HANGSYNTH99-AUDIT.md` PRESENT 49469 B, `scripts/test-hangsynth98.py` PRESENT 10420 B and `acpi/HANGSYNTH98-AUDIT.md` PRESENT 47685 B at prerun/end (not in this run list).
- `scripts/test-release106.py` — PASS rc0: script PRESENT 15118 B at prerun/turn/end (run once); `RELEASE106-AUDIT.md` PRESENT 27701 B at prerun/end; `RESULT PASS`. Predecessors `scripts/test-release105.py` PRESENT 14904 B and `RELEASE105-AUDIT.md` PRESENT 27107 B, `scripts/test-release103.py` PRESENT 16036 B and `RELEASE103-AUDIT.md` PRESENT 28334 B at prerun/end (not in this run list).
- `scripts/test-assets126.py` — PASS rc0: script PRESENT 18954 B at prerun/turn/end (run once, PASS; landed before prerun, ABSENT-SKIP in HEALTH134); `ASSETS126-AUDIT.md` PRESENT 36114 B at prerun/end; `RESULT PASS 656/656`. Predecessors `scripts/test-assets125.py` PRESENT 18681 B and `ASSETS125-AUDIT.md` PRESENT 39710 B, `scripts/test-assets122.py` PRESENT 23815 B and `ASSETS122-AUDIT.md` PRESENT 35888 B at prerun/end (not in this run list).
- `scripts/test-tmpimage129.py` — PASS rc0: script PRESENT 5967 B at prerun/turn/end (run once, PASS); `TMPIMAGE129-AUDIT.md` PRESENT 21004 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356`. Predecessors `scripts/test-tmpimage128.py` PRESENT 5757 B and `TMPIMAGE128-AUDIT.md` PRESENT 20853 B, `scripts/test-tmpimage127.py` PRESENT 5788 B and `TMPIMAGE127-AUDIT.md` PRESENT 21114 B, `scripts/test-tmpimage125.py` PRESENT 5341 B and `TMPIMAGE125-AUDIT.md` PRESENT 20455 B at prerun/end (not in this run list).
- `scripts/test-status108.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS108-AUDIT.md` ABSENT at prerun/end. Predecessors `scripts/test-status107.py` PRESENT 16595 B and `STATUS107-AUDIT.md` PRESENT 47117 B, `scripts/test-status106.py` PRESENT 19271 B and `STATUS106-AUDIT.md` PRESENT 52540 B, `scripts/test-status105.py` PRESENT 18125 B and `STATUS105-AUDIT.md` PRESENT 49923 B at prerun/end (not in this run list).
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix70.py` — PASS rc0 substitute: script PRESENT 3821 B at prerun/turn/end; `SHAFIX70-AUDIT.md` PRESENT 7601 B at prerun/end; run once only; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS108 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status108.py` ABSENT at prerun/turn/end (not run); `STATUS108-AUDIT.md` ABSENT at prerun/end.
- RELEASE106 — in flight per brief, listed here PASS rc0:
  `scripts/test-release106.py` PRESENT 15118 B at prerun/turn/end (run once, PASS); `RELEASE106-AUDIT.md` PRESENT 27701 B at prerun/end.
- HANGSYNTH100 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth100.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH100-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH100-AUDIT.md` ABSENT at prerun/end.
- ASSETS126 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets126.py` PRESENT 18954 B at prerun/turn/end (run once, PASS; ABSENT-SKIP in HEALTH134, landed before HEALTH135 prerun); `ASSETS126-AUDIT.md` PRESENT 36114 B at prerun/end.
- TMPIMAGE129 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage129.py` PRESENT 5967 B at prerun/turn/end (run once, PASS); `TMPIMAGE129-AUDIT.md` PRESENT 21004 B at prerun/end.
- STOCKREADY20 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-stockready20.py` ABSENT at prerun/turn/end (not run); `STOCKREADY20-AUDIT.md` ABSENT at prerun/end.
- PUSH199 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push199.py` ABSENT at prerun/turn/end (not run); `PUSH199-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS108/RELEASE106/HANGSYNTH100/ASSETS126/TMPIMAGE129/STOCKREADY20/PUSH199 — state above each (HEAD `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` stable per HEALTH134 → HEALTH135 first probe `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`, prerun/turns/end `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`).

## Summary counts

- PASS: 9
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 4 ABSENT-SKIP at turn, 0 other)
+ 1 substitute row `scripts/test-shafix70.py` PASS run once;
9 executed runs, 0 FAIL-STATE among them.
PASS 9 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 13.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)

## Delta vs HEALTH134 (PASS10/ABSENT3-hangsynth99,assets126,status107)

HEALTH134 counts: PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13. HEALTH135 counts:
PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 10 → 9, ABSENT 3 → 4.

Overlap PASS→PASS both sweeps (listed): `test-health133.py`,
`test-safety1.py`.
Successor-line PASS→PASS (predecessor PASS there, successor PASS here):
`test-release106.py` (successor to release105 PASS there),
`test-assets126.py` (ABSENT-SKIP there, PASS here — landed),
`test-tmpimage129.py` (successor to tmpimage128 PASS there),
`test-push198.py` (PASS there, PASS here, still listed).
Newly listed PASS here: `test-health134.py` (predecessor harness;
its lane PASS there), `test-phoneready21.py`.
Newly listed ABSENT-SKIP here: `test-push199.py`,
`test-stockready20.py`, `test-hangsynth100.py`, `test-status108.py`.
Resolved ABSENT there, not listed here: `test-hangsynth99.py`,
`test-status107.py` (both PRESENT at HEALTH135 prerun/end, not run here).
Not in this run list (in HEALTH134, no claim here): `test-health132.py`,
`test-push197.py`, `test-photorec19.py`, `test-devsess21.py`,
`test-hangsynth99.py`, `test-release105.py`, `test-tmpimage128.py`,
`test-status107.py`.

In-flight state changes since HEALTH134: HEAD `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` HEALTH134 end / HEALTH135 first probe →
`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` HEALTH135 prerun/turns/end (moved by other lanes before prerun, stable here; intermediate push198 COMMIT `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`);
STATUS108 script+audit ABSENT at prerun/turn/end, ABSENT-SKIP (predecessor status107 script PRESENT 16595 B + audit PRESENT 47117 B at prerun/end, ABSENT-SKIP there);
RELEASE106 script PRESENT 15118 B + audit PRESENT 27701 B now, PASS rc0 (successor to RELEASE105 PASS-there, predecessor script PRESENT 14904 B + audit PRESENT 27107 B at prerun/end);
HANGSYNTH100 script+audit ABSENT at prerun/turn/end, ABSENT-SKIP (predecessor hangsynth99 script PRESENT 11868 B + `acpi/HANGSYNTH99-AUDIT.md` PRESENT 49469 B at prerun/end, ABSENT visible-turn there);
ASSETS126 script PRESENT 18954 B + audit PRESENT 36114 B now, PASS rc0 (ABSENT-SKIP there, landed before prerun; predecessors assets125 PRESENT 18681 B + 39710 B, assets122 PRESENT 23815 B + 35888 B);
TMPIMAGE129 script PRESENT 5967 B + audit PRESENT 21004 B now, PASS rc0 (successor to TMPIMAGE128 PASS-there, predecessors 128/127/125 PRESENT at prerun/end);
STOCKREADY20 script+audit ABSENT at prerun/turn/end, ABSENT-SKIP (predecessor stockready19 script PRESENT 9523 B + audit PRESENT 9759 B at prerun/end);
PUSH199 script+audit ABSENT at prerun/turn/end, ABSENT-SKIP (predecessor push198 script PRESENT 10202 B + audit PRESENT 4367 B at prerun/end, PASS rc0 both sweeps);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health135.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`,
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`,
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
  `PASS10/ABSENT3-hangsynth99,assets126,status107`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `FAIL remote-eq-HEAD remote=4eb0bd0302050585f76168a26bdf5b7940336770 HEAD=67566c6d297be3c4ddb700d1294692d533bcf411 COMMIT=4eb0bd0302050585f76168a26bdf5b7940336770`,
  `PASS remote-eq-HEAD remote=96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 HEAD=96d31c0a3fe152080698bc9cd83d2ee00f9a65d2 COMMIT=3a13fea440d8c50295ae8aafbf9112c0821d7a5f`,
  `PASS remote-eq-HEAD remote=3a13fea440d8c50295ae8aafbf9112c0821d7a5f HEAD=3a13fea440d8c50295ae8aafbf9112c0821d7a5f COMMIT=24df06a69a2937cf9f18dbc8788b46e7671af0f1`,
  `OVERALL FAIL (1 fail)`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS 656/656`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  SHAFIX70 disposition tokens (`audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-69 pattern),`,
  ``scripts/test-status105.py`: TRANSIENT-RACE / HEAD-move, no edit.`,
  `the HEALTH133 test log. Reruns rc0 twice on settled files.`,
  ``scripts/test-hangsynth97.py`: TRANSIENT-RACE re HEALTH133, no edit.`,
  `live PITGATE19 present but audit states carried PITGATE18`,
  `status105 rc0 TRANSIENT`,
  `hangsynth97 PITGATE19-successor intentional`),
  `seed: flipped count PASS: 9->7 rejected`,
  `seed: flipped count PASS: 10->8 rejected`,
  `seed: flipped count PASS: 11->9 rejected`,
  `seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`,
  `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`,
  `ok   seed: flipped CP-PRESENT: NO token rejected`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-shafix70.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status108.py`,
  `STATUS108-AUDIT.md`, `scripts/test-release106.py`, `RELEASE106-AUDIT.md`,
  `scripts/test-hangsynth100.py`, `HANGSYNTH100-AUDIT.md`, `acpi/HANGSYNTH100-AUDIT.md`,
  `scripts/test-assets126.py`, `ASSETS126-AUDIT.md`,
  `scripts/test-tmpimage129.py`, `TMPIMAGE129-AUDIT.md`,
  `scripts/test-stockready20.py`, `STOCKREADY20-AUDIT.md`,
  `scripts/test-push199.py`, `PUSH199-AUDIT.md`,
  `scripts/test-push198.py`, `PUSH198-AUDIT.md`,
  `scripts/test-phoneready21.py`, `PHONEREADY21-AUDIT.md`,
  `scripts/test-health134.py`, `HEALTH134-AUDIT.md`,
  `scripts/test-health133.py`, `HEALTH133-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix70.py`, `SHAFIX70-AUDIT.md`,
  `scripts/test-hangsynth99.py`, `acpi/HANGSYNTH99-AUDIT.md`,
  `scripts/test-hangsynth98.py`, `acpi/HANGSYNTH98-AUDIT.md`,
  `scripts/test-release105.py`, `RELEASE105-AUDIT.md`,
  `scripts/test-release103.py`, `RELEASE103-AUDIT.md`,
  `scripts/test-assets125.py`, `ASSETS125-AUDIT.md`,
  `scripts/test-assets122.py`, `ASSETS122-AUDIT.md`,
  `scripts/test-tmpimage128.py`, `TMPIMAGE128-AUDIT.md`,
  `scripts/test-tmpimage127.py`, `TMPIMAGE127-AUDIT.md`,
  `scripts/test-tmpimage125.py`, `TMPIMAGE125-AUDIT.md`,
  `scripts/test-status107.py`, `STATUS107-AUDIT.md`,
  `scripts/test-status106.py`, `STATUS106-AUDIT.md`,
  `scripts/test-status105.py`, `STATUS105-AUDIT.md`,
  `scripts/test-stockready19.py`, `STOCKREADY19-AUDIT.md`,
  `scripts/test-phoneready20.py`, `PHONEREADY20-AUDIT.md`,
  `scripts/test-push197.py`, `PUSH197-AUDIT.md`,
  `scripts/test-health132.py`, `HEALTH132-AUDIT.md`,
  `scripts/test-push192.py`, `PUSH192-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health135/` with count token
  flipped (`PASS: 9` → `PASS: 7`) must FAIL rc1
  (`logs/phase-health135-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health135-test-health135.log`).

## Cleanup

Scratch `tmp/phase-health135/` removed at lane end, verified absent
(`logs/phase-health135-cleanup.log`).
Deliverables only: `HEALTH135-AUDIT.md`, `scripts/test-health135.py`,
`logs/phase-health135-*.log`.
