# HEALTH229-AUDIT — harness health snapshot #229 (health228, health227, push283, push284, shafix90, stocksess45, hangsynth171, release211, assets239, tmpimage248, status186, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH229 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health229/`, removed at end).
Evidence: `logs/phase-health229-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (none this sweep).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push283 PASS rc0
(`PASS remote-eq-HEAD remote=e49d1e39c00f724de7ab3d487144a3ec11a6e409 HEAD=e49d1e39c00f724de7ab3d487144a3ec11a6e409 COMMIT=e49d1e39c00f724de7ab3d487144a3ec11a6e409`, `OVERALL PASS (0 fail)`);
push284 ABSENT-SKIP at turn (`logs/phase-health229-test-push284.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH229 in-flight state: brief states in-flight
STATUS186/RELEASE211/HANGSYNTH171/ASSETS239/TMPIMAGE248/STOCKSESS45/PUSH283
(HEALTH228 HEAD 5052183091236757247c70d546acdd4816f83e7a→e49d1e39c00f724de7ab3d487144a3ec11a6e409 moved post-sweep PASS8/ABSENT4; actual start governs).
HEAD start/headstart/prerun `e49d1e39c00f724de7ab3d487144a3ec11a6e409`, HEAD turns/endprobe `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (actual start governs `e49d1e39c00f724de7ab3d487144a3ec11a6e409`).

## HEAD (start/end)

- HEAD start (headstart): `e49d1e39c00f724de7ab3d487144a3ec11a6e409`
  (`logs/phase-health229-headstart.log`).
- HEAD prerun: `e49d1e39c00f724de7ab3d487144a3ec11a6e409`.
- HEAD turns: 12 listed + substitute at `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (stable through sweep turns).
- HEAD end: see `logs/phase-health229-seed.log`, `logs/phase-health229-cleanup.log`, `logs/phase-health229-test-health229.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `e49d1e39c00f724de7ab3d487144a3ec11a6e409`.
- HEALTH228 HEAD start `5052183091236757247c70d546acdd4816f83e7a` → endprobe `5052183091236757247c70d546acdd4816f83e7a` (HEALTH228 PASS8/ABSENT4-push283,push284,stockready46,assets238); brief HEALTH229 context HEAD `5052183091236757247c70d546acdd4816f83e7a`→`e49d1e39c00f724de7ab3d487144a3ec11a6e409` PASS8/ABSENT4 (actual start governs `e49d1e39c00f724de7ab3d487144a3ec11a6e409`).
- ABSENT-SKIP: 6 at turn — `scripts/test-push284.py`, `scripts/test-stocksess45.py`, `scripts/test-hangsynth171.py`, `scripts/test-release211.py`, `scripts/test-assets239.py`, `scripts/test-status186.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health229-test-shafix71-substitute.log`).
  `scripts/test-health228.py` PRESENT 4102 B at prerun/turn/endprobe; `HEALTH228-AUDIT.md` PRESENT 20500 B at prerun/endprobe;
  `scripts/test-health227.py` PRESENT 4104 B at prerun/turn/endprobe; `HEALTH227-AUDIT.md` PRESENT 20402 B at prerun/endprobe;
  `scripts/test-push283.py` PRESENT 10534 B at prerun/turn/endprobe; `PUSH283-AUDIT.md` PRESENT 4562 B at prerun/endprobe;
  `scripts/test-push284.py` ABSENT at prerun/turn/endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-stocksess45.py` ABSENT at prerun/turn/endprobe; `STOCKSESS45-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth171.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH171-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release211.py` ABSENT at prerun/turn/endprobe; `RELEASE211-AUDIT.md` PRESENT 30549 B at prerun/endprobe;
  `scripts/test-assets239.py` ABSENT at prerun/turn/endprobe; `ASSETS239-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage248.py` PRESENT 4264 B at prerun/turn/endprobe; `TMPIMAGE248-AUDIT.md` PRESENT 20596 B at prerun/endprobe;
  `scripts/test-status186.py` ABSENT at prerun/turn/endprobe; `STATUS186-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health228.py | 0 | (none) | logs/phase-health229-test-health228.py.log |
 | scripts/test-health227.py | 0 | (none) | logs/phase-health229-test-health227.py.log |
 | scripts/test-push283.py | 0 | (none) | logs/phase-health229-test-push283.py.log |
 | scripts/test-push284.py | ABSENT-SKIP | (none) | logs/phase-health229-test-push284.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health229-test-shafix90.py.log |
 | scripts/test-stocksess45.py | ABSENT-SKIP | (none) | logs/phase-health229-test-stocksess45.py.log |
 | scripts/test-hangsynth171.py | ABSENT-SKIP | (none) | logs/phase-health229-test-hangsynth171.py.log |
 | scripts/test-release211.py | ABSENT-SKIP | (none) | logs/phase-health229-test-release211.py.log |
 | scripts/test-assets239.py | ABSENT-SKIP | (none) | logs/phase-health229-test-assets239.py.log |
 | scripts/test-tmpimage248.py | 0 | (none) | logs/phase-health229-test-tmpimage248.py.log |
 | scripts/test-status186.py | ABSENT-SKIP | (none) | logs/phase-health229-test-status186.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health229-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health229-test-shafix71-substitute.log |

Per-log overall lines: health228 `PASS`;
health227 `PASS`;
push283 `OVERALL PASS (0 fail)`;
push284 `ABSENT-SKIP scripts/test-push284.py absent at turn`;
shafix90 `PASS`;
stocksess45 `ABSENT-SKIP scripts/test-stocksess45.py absent at turn`;
hangsynth171 `ABSENT-SKIP scripts/test-hangsynth171.py absent at turn`;
release211 `ABSENT-SKIP scripts/test-release211.py absent at turn`;
assets239 `ABSENT-SKIP scripts/test-assets239.py absent at turn`;
tmpimage248 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status186 `ABSENT-SKIP scripts/test-status186.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push283 PASS rc0 remote-eq-HEAD equal at `e49d1e39c00f724de7ab3d487144a3ec11a6e409`, push284 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push283 PASS remote-eq equal, push284 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (none).
- ABSENT: 6 — `scripts/test-push284.py`, `scripts/test-stocksess45.py`, `scripts/test-hangsynth171.py`, `scripts/test-release211.py`, `scripts/test-assets239.py`, `scripts/test-status186.py` absent at turn.
- `scripts/test-health228.py` — PASS rc0: script PRESENT 4102 B; `HEALTH228-AUDIT.md` PRESENT 20500 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-health227.py` — PASS rc0: script PRESENT 4104 B; `HEALTH227-AUDIT.md` PRESENT 20402 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->8 rejected`.
- `scripts/test-push283.py` — PASS rc0: script PRESENT 10534 B; `PUSH283-AUDIT.md` PRESENT 4562 B; `OVERALL PASS (0 fail)`; `PASS remote-eq-HEAD remote=e49d1e39c00f724de7ab3d487144a3ec11a6e409 HEAD=e49d1e39c00f724de7ab3d487144a3ec11a6e409 COMMIT=e49d1e39c00f724de7ab3d487144a3ec11a6e409`.
- `scripts/test-push284.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok   live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276 (per SHAFIX90 audit), actual start governs `e49d1e39c00f724de7ab3d487144a3ec11a6e409`.
- `scripts/test-stocksess45.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STOCKSESS45-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-hangsynth171.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH171-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release211.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE211-AUDIT.md` PRESENT 30549 B at prerun/endprobe.
- `scripts/test-assets239.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS239-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage248.py` — PASS rc0: script PRESENT 4264 B; `TMPIMAGE248-AUDIT.md` PRESENT 20596 B; overall `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status186.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS186-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS186 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status186.py` ABSENT at prerun/turn/endprobe; `STATUS186-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE211 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release211.py` ABSENT at prerun/turn/endprobe; `RELEASE211-AUDIT.md` PRESENT 30549 B at prerun/endprobe.
- HANGSYNTH171 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth171.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH171-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS239 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets239.py` ABSENT at prerun/turn/endprobe; `ASSETS239-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE248 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-tmpimage248.py` PRESENT 4264 B at prerun/turn/endprobe; `TMPIMAGE248-AUDIT.md` PRESENT 20596 B at prerun/endprobe.
- STOCKSESS45 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-stocksess45.py` ABSENT at prerun/turn/endprobe; `STOCKSESS45-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH283 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-push283.py` PRESENT 10534 B at prerun/turn/endprobe; `PUSH283-AUDIT.md` PRESENT 4562 B at prerun/endprobe.
  PUSH284 successor slot listed here ABSENT-SKIP: `scripts/test-push284.py` ABSENT at prerun/turn/endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS186/RELEASE211/HANGSYNTH171/ASSETS239/TMPIMAGE248/STOCKSESS45/PUSH283 — state above each (HEALTH228 HEAD 5052183091236757247c70d546acdd4816f83e7a→e49d1e39c00f724de7ab3d487144a3ec11a6e409 moved post-sweep PASS8/ABSENT4; actual start governs `e49d1e39c00f724de7ab3d487144a3ec11a6e409` headstart/prerun/turns/endprobe).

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
6 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 6 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 6 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)
FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (6): scripts/test-push284.py, scripts/test-stocksess45.py, scripts/test-hangsynth171.py, scripts/test-release211.py, scripts/test-assets239.py, scripts/test-status186.py

## Delta vs HEALTH228 (PASS8/ABSENT4 push283/push284/stockready46/assets238)

HEALTH228 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH229 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 8 → 6, FAIL-STATE 0 → 0,
ABSENT 4 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS8/ABSENT4
Full prior: PASS8/FAIL-STATE0/ABSENT4-push283,push284,stockready46,assets238
Full now: PASS6/FAIL-STATE0/ABSENT6-push284,stocksess45,hangsynth171,release211,assets239,status186
Compact prior: PASS8/FAIL-STATE0/ABSENT4-push283,push284,stockready46,assets238
Compact now: PASS6/FAIL-STATE0/ABSENT6-push284,stocksess45,hangsynth171,release211,assets239,status186
Shorthand now: PASS6/ABSENT6

Overlap PASS→PASS both sweeps (exact scripts): `test-health227.py`, `test-shafix90.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health228.py` (predecessor harness), `test-push283.py` (ABSENT HEALTH228 → PASS here, same script), `test-tmpimage248.py` (successor of tmpimage247 PASS HEALTH228 → PASS here).
Dropped from list here (PASS HEALTH228, no claim here): `test-health226.py`, `test-stockready46.py` successor slot replaced by `test-stocksess45.py`, `test-hangsynth170.py`, `test-release210.py`, `test-assets238.py`, `test-tmpimage247.py`, `test-status185.py`.
Successor slot changes here: `test-push283.py` (ABSENT HEALTH228 → PASS here), `test-push284.py` (ABSENT HEALTH228 → ABSENT-SKIP here), `test-stocksess45.py` (new listed slot here ABSENT-SKIP; prior slot `test-stockready46.py` ABSENT HEALTH228 not listed here), `test-hangsynth171.py` (successor of hangsynth170 PASS HEALTH228 → ABSENT-SKIP here), `test-release211.py` (successor of release210 PASS HEALTH228 → ABSENT-SKIP here), `test-assets239.py` (successor of assets238 ABSENT HEALTH228 → ABSENT-SKIP here), `test-tmpimage248.py` (successor of tmpimage247 PASS HEALTH228 → PASS here), `test-status186.py` (successor of status185 PASS HEALTH228 → ABSENT-SKIP here).
Not in this run list (in HEALTH228, no claim here): `test-health226.py`,
`test-stockready46.py`, `test-hangsynth170.py`,
`test-release210.py`, `test-assets238.py`, `test-tmpimage247.py`, `test-status185.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): `test-push284.py`.
Newly listed ABSENT here (successor/new slots): `test-stocksess45.py`, `test-hangsynth171.py`, `test-release211.py`, `test-assets239.py`, `test-status186.py`.
Dropped ABSENT here (PASS here): `test-push283.py` ABSENT HEALTH228 → PASS here.

In-flight state changes since HEALTH228: HEAD `5052183091236757247c70d546acdd4816f83e7a` → `e49d1e39c00f724de7ab3d487144a3ec11a6e409` headstart/prerun/turns/endprobe (actual start governs headstart `e49d1e39c00f724de7ab3d487144a3ec11a6e409`);
STATUS186 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
RELEASE211 successor slot → ABSENT-SKIP here (script ABSENT, audit PRESENT);
HANGSYNTH171 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS239 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE248 successor slot → PASS here (script PRESENT, audit PRESENT);
STOCKSESS45 listed slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
PUSH283 → PASS here; PUSH284 ABSENT-SKIP here;
SHAFIX90 PASS rc0 here; HEALTH227/HEALTH228 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH228; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health229.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHA
  (`e49d1e39c00f724de7ab3d487144a3ec11a6e409`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (6): scripts/test-push284.py, scripts/test-stocksess45.py, scripts/test-hangsynth171.py, scripts/test-release211.py, scripts/test-assets239.py, scripts/test-status186.py`,
  `PASS8/ABSENT4`, `PASS6/ABSENT6`, `PASS8/FAIL-STATE0/ABSENT4-push283,push284,stockready46,assets238`, `PASS6/FAIL-STATE0/ABSENT6-push284,stocksess45,hangsynth171,release211,assets239,status186`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now`,
  `a46b3071d168a57264537c157d3ee805ef354f69`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `live hangsynth163 PASS-live rc=0 PASS=True`,
  `PASS remote-eq-HEAD remote=e49d1e39c00f724de7ab3d487144a3ec11a6e409 HEAD=e49d1e39c00f724de7ab3d487144a3ec11a6e409 COMMIT=e49d1e39c00f724de7ab3d487144a3ec11a6e409`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push284.py absent at turn`,
  `ABSENT-SKIP scripts/test-stocksess45.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth171.py absent at turn`,
  `ABSENT-SKIP scripts/test-release211.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets239.py absent at turn`,
  `ABSENT-SKIP scripts/test-status186.py absent at turn`,
  `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped count PASS: 9->8 rejected`, `ok   seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS186/RELEASE211/HANGSYNTH171/ASSETS239/TMPIMAGE248/STOCKSESS45/PUSH283`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status186.py`,
  `STATUS186-AUDIT.md`, `scripts/test-release211.py`, `RELEASE211-AUDIT.md`,
  `scripts/test-hangsynth171.py`, `HANGSYNTH171-AUDIT.md`,
  `scripts/test-assets239.py`, `ASSETS239-AUDIT.md`,
  `scripts/test-tmpimage248.py`, `TMPIMAGE248-AUDIT.md`,
  `scripts/test-stocksess45.py`, `STOCKSESS45-AUDIT.md`,
  `scripts/test-push283.py`, `PUSH283-AUDIT.md`,
  `scripts/test-push284.py`, `PUSH284-AUDIT.md`,
  `scripts/test-health228.py`, `HEALTH228-AUDIT.md`,
  `scripts/test-health227.py`, `HEALTH227-AUDIT.md`,
  `scripts/test-shafix90.py`, `SHAFIX90-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health229/` with count token
  flipped (`PASS: 6` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health229-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 6->5 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health229-test-health229.py.log`).

## Cleanup

Scratch `tmp/phase-health229/` removed at lane end, verified absent
(`logs/phase-health229-cleanup.log`).
Deliverables only: `HEALTH229-AUDIT.md`, `scripts/test-health229.py`,
`logs/phase-health229-*.log`.
