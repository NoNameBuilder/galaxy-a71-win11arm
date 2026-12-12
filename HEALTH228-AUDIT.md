# HEALTH228-AUDIT — harness health snapshot #228 (health227, health226, push283, push284, shafix90, stockready46, hangsynth170, release210, assets238, tmpimage247, status185, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH228 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health228/`, removed at end).
Evidence: `logs/phase-health228-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (none this sweep).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push283 ABSENT-SKIP at turn
(`logs/phase-health228-test-push283.py.log`) and push284 ABSENT-SKIP at turn
(`logs/phase-health228-test-push284.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH228 in-flight state: brief states in-flight
STATUS185/RELEASE210/HANGSYNTH170/ASSETS238/TMPIMAGE247/STOCKREADY46/PUSH283
(HEALTH227 HEAD 5052183091236757247c70d546acdd4816f83e7a stable PASS9/ABSENT3 push283+tmpimage247+status185; actual start governs).
HEAD start/headstart/prerun `5052183091236757247c70d546acdd4816f83e7a`, HEAD turns/endprobe `5052183091236757247c70d546acdd4816f83e7a` (actual start governs `5052183091236757247c70d546acdd4816f83e7a`).

## HEAD (start/end)

- HEAD start (headstart): `5052183091236757247c70d546acdd4816f83e7a`
  (`logs/phase-health228-headstart.log`).
- HEAD prerun: `5052183091236757247c70d546acdd4816f83e7a`.
- HEAD turns: 12 listed + substitute at `5052183091236757247c70d546acdd4816f83e7a` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `5052183091236757247c70d546acdd4816f83e7a` (stable through sweep turns).
- HEAD end: see `logs/phase-health228-seed.log`, `logs/phase-health228-cleanup.log`, `logs/phase-health228-test-health228.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `5052183091236757247c70d546acdd4816f83e7a`.
- HEALTH227 HEAD start `5052183091236757247c70d546acdd4816f83e7a` → endprobe `5052183091236757247c70d546acdd4816f83e7a` (HEALTH227 PASS9/ABSENT3-push283,tmpimage247,status185); brief HEALTH228 context HEAD `5052183091236757247c70d546acdd4816f83e7a` PASS9/ABSENT3 (actual start governs `5052183091236757247c70d546acdd4816f83e7a`).
- ABSENT-SKIP: 4 at turn — `scripts/test-push283.py`, `scripts/test-push284.py`, `scripts/test-stockready46.py`, `scripts/test-assets238.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health228-test-shafix71-substitute.log`).
  `scripts/test-health227.py` PRESENT 4104 B at prerun/turn/endprobe; `HEALTH227-AUDIT.md` PRESENT 20402 B at prerun/endprobe;
  `scripts/test-health226.py` PRESENT 3777 B at prerun/turn/endprobe; `HEALTH226-AUDIT.md` PRESENT 20241 B at prerun/endprobe;
  `scripts/test-push283.py` ABSENT at prerun/turn/endprobe; `PUSH283-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push284.py` ABSENT at prerun/turn/endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-stockready46.py` ABSENT at prerun/turn/endprobe; `STOCKREADY46-AUDIT.md` PRESENT 9594 B at prerun/endprobe;
  `scripts/test-hangsynth170.py` PRESENT 12929 B at prerun/turn/endprobe; `HANGSYNTH170-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release210.py` PRESENT 15759 B at prerun/turn/endprobe; `RELEASE210-AUDIT.md` PRESENT 30323 B at prerun/endprobe;
  `scripts/test-assets238.py` ABSENT at prerun/turn/endprobe; `ASSETS238-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage247.py` PRESENT 4151 B at prerun/turn/endprobe; `TMPIMAGE247-AUDIT.md` PRESENT 20203 B at prerun/endprobe;
  `scripts/test-status185.py` PRESENT 19705 B at prerun/turn/endprobe; `STATUS185-AUDIT.md` PRESENT 64058 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health227.py | 0 | (none) | logs/phase-health228-test-health227.py.log |
 | scripts/test-health226.py | 0 | (none) | logs/phase-health228-test-health226.py.log |
 | scripts/test-push283.py | ABSENT-SKIP | (none) | logs/phase-health228-test-push283.py.log |
 | scripts/test-push284.py | ABSENT-SKIP | (none) | logs/phase-health228-test-push284.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health228-test-shafix90.py.log |
 | scripts/test-stockready46.py | ABSENT-SKIP | (none) | logs/phase-health228-test-stockready46.py.log |
 | scripts/test-hangsynth170.py | 0 | (none) | logs/phase-health228-test-hangsynth170.py.log |
 | scripts/test-release210.py | 0 | (none) | logs/phase-health228-test-release210.py.log |
 | scripts/test-assets238.py | ABSENT-SKIP | (none) | logs/phase-health228-test-assets238.py.log |
 | scripts/test-tmpimage247.py | 0 | (none) | logs/phase-health228-test-tmpimage247.py.log |
 | scripts/test-status185.py | 0 | (none) | logs/phase-health228-test-status185.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health228-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health228-test-shafix71-substitute.log |

Per-log overall lines: health227 `PASS`;
health226 `PASS`;
push283 `ABSENT-SKIP scripts/test-push283.py absent at turn`;
push284 `ABSENT-SKIP scripts/test-push284.py absent at turn`;
shafix90 `PASS`;
stockready46 `ABSENT-SKIP scripts/test-stockready46.py absent at turn`;
hangsynth170 `RESULT PASS`;
release210 `RESULT PASS`;
assets238 `ABSENT-SKIP scripts/test-assets238.py absent at turn`;
tmpimage247 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status185 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push283 ABSENT-SKIP at turn, push284 ABSENT-SKIP at turn, no remote-eq-HEAD line executed, no remote-eq-HEAD lag failure (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push283 ABSENT-SKIP at turn, push284 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (none).
- ABSENT: 4 — `scripts/test-push283.py`, `scripts/test-push284.py`, `scripts/test-stockready46.py`, `scripts/test-assets238.py` absent at turn.
- `scripts/test-health227.py` — PASS rc0: script PRESENT 4104 B; `HEALTH227-AUDIT.md` PRESENT 20402 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->8 rejected`.
- `scripts/test-health226.py` — PASS rc0: script PRESENT 3777 B; `HEALTH226-AUDIT.md` PRESENT 20241 B; `PASS`; seed line `ok   seed: flipped count PASS: 10->9 rejected`.
- `scripts/test-push283.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH283-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push284.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276 (per SHAFIX90 audit), actual start governs `5052183091236757247c70d546acdd4816f83e7a`.
- `scripts/test-stockready46.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STOCKREADY46-AUDIT.md` PRESENT 9594 B at prerun/endprobe.
- `scripts/test-hangsynth170.py` — PASS rc0: script PRESENT 12929 B at prerun/turn/endprobe; `HANGSYNTH170-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`; line `snapshot-or-absent PRESENT: RELEASE209-AUDIT.md`.
- `scripts/test-release210.py` — PASS rc0: script PRESENT 15759 B; `RELEASE210-AUDIT.md` PRESENT 30323 B; overall `RESULT PASS`.
- `scripts/test-assets238.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS238-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage247.py` — PASS rc0: script PRESENT 4151 B; `TMPIMAGE247-AUDIT.md` PRESENT 20203 B; overall `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status185.py` — PASS rc0: script PRESENT 19705 B; `STATUS185-AUDIT.md` PRESENT 64058 B; overall `RESULT PASS`; lines `PHOTO_LIVE lines=48 N67108864=0`, `DL_CP_CSC_DXB1_COUNT=0`; log also carries snapshot-only disk-gate watch line `DISK_GATE_LIVE free=7311855616 gate=7441920000 margin=-130064384 verdict=FAIL (snapshot-only, not asserted; gate watch)` — not a harness FAIL (rc0, `RESULT PASS`).
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS185 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-status185.py` PRESENT 19705 B at prerun/turn/endprobe; `STATUS185-AUDIT.md` PRESENT 64058 B at prerun/endprobe.
- RELEASE210 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-release210.py` PRESENT 15759 B at prerun/turn/endprobe; `RELEASE210-AUDIT.md` PRESENT 30323 B at prerun/endprobe.
- HANGSYNTH170 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-hangsynth170.py` PRESENT 12929 B at prerun/turn/endprobe; `HANGSYNTH170-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS238 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets238.py` ABSENT at prerun/turn/endprobe; `ASSETS238-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE247 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-tmpimage247.py` PRESENT 4151 B at prerun/turn/endprobe; `TMPIMAGE247-AUDIT.md` PRESENT 20203 B at prerun/endprobe.
- STOCKREADY46 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-stockready46.py` ABSENT at prerun/turn/endprobe; `STOCKREADY46-AUDIT.md` PRESENT 9594 B at prerun/endprobe.
- PUSH283 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push283.py` ABSENT at prerun/turn/endprobe; `PUSH283-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH284 successor slot listed here ABSENT-SKIP: `scripts/test-push284.py` ABSENT at prerun/turn/endprobe; `PUSH284-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS185/RELEASE210/HANGSYNTH170/ASSETS238/TMPIMAGE247/STOCKREADY46/PUSH283 — state above each (HEALTH227 HEAD 5052183091236757247c70d546acdd4816f83e7a stable PASS9/ABSENT3 push283+tmpimage247+status185; actual start governs `5052183091236757247c70d546acdd4816f83e7a` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 8
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 4 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
8 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 8 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)
FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push283.py, scripts/test-push284.py, scripts/test-stockready46.py, scripts/test-assets238.py

## Delta vs HEALTH227 (PASS9/ABSENT3)

HEALTH227 counts: PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13. HEALTH228 counts:
PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 9 → 8, FAIL-STATE 0 → 0,
ABSENT 3 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS9/ABSENT3
Full prior: PASS9/FAIL-STATE0/ABSENT3-push283,tmpimage247,status185
Full now: PASS8/FAIL-STATE0/ABSENT4-push283,push284,stockready46,assets238
Compact prior: PASS9/FAIL-STATE0/ABSENT3-push283,tmpimage247,status185
Compact now: PASS8/FAIL-STATE0/ABSENT4-push283,push284,stockready46,assets238
Shorthand now: PASS8/ABSENT4

Overlap PASS→PASS both sweeps (exact scripts): `test-health226.py`, `test-shafix90.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health227.py` (predecessor harness), `test-hangsynth170.py` (successor of hangsynth169 PASS HEALTH227 → PASS here), `test-release210.py` (successor of release209 PASS HEALTH227 → PASS here), `test-tmpimage247.py` (ABSENT HEALTH227 → PASS here, same script), `test-status185.py` (ABSENT HEALTH227 → PASS here, same script).
Dropped from list here (PASS HEALTH227, no claim here): `test-health225.py`, `test-push282.py`, `test-photorec41.py`, `test-hangsynth169.py`, `test-release209.py`, `test-assets237.py`.
Successor slot changes here: `test-push283.py` (ABSENT HEALTH227 → ABSENT-SKIP here), `test-push284.py` (new successor slot here ABSENT-SKIP), `test-stockready46.py` (new listed slot here ABSENT-SKIP; dropped slot `test-photorec41.py` PASS HEALTH227 not listed here), `test-hangsynth170.py` (successor of hangsynth169 PASS HEALTH227 → PASS here), `test-release210.py` (successor of release209 PASS HEALTH227 → PASS here), `test-assets238.py` (successor of assets237 PASS HEALTH227 → ABSENT-SKIP here), `test-tmpimage247.py` (ABSENT HEALTH227 → PASS here), `test-status185.py` (ABSENT HEALTH227 → PASS here).
Not in this run list (in HEALTH227, no claim here): `test-health225.py`,
`test-push282.py`, `test-photorec41.py`,
`test-hangsynth169.py`, `test-release209.py`, `test-assets237.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): `test-push283.py`.
Newly listed ABSENT here (successor/new slots): `test-push284.py`, `test-stockready46.py`, `test-assets238.py`.
Dropped ABSENT here (PASS here): `test-tmpimage247.py` ABSENT HEALTH227 → PASS here, `test-status185.py` ABSENT HEALTH227 → PASS here.

In-flight state changes since HEALTH227: HEAD `5052183091236757247c70d546acdd4816f83e7a` → `5052183091236757247c70d546acdd4816f83e7a` headstart/prerun/turns/endprobe (actual start governs headstart `5052183091236757247c70d546acdd4816f83e7a`);
STATUS185 → PASS here (script PRESENT, audit PRESENT);
RELEASE210 successor slot → PASS here (script PRESENT, audit PRESENT);
HANGSYNTH170 successor slot → PASS here (script PRESENT, audit ABSENT);
ASSETS238 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE247 → PASS here (script PRESENT, audit PRESENT);
STOCKREADY46 listed slot → ABSENT-SKIP here (script ABSENT, audit PRESENT);
PUSH283 → ABSENT-SKIP here; PUSH284 ABSENT-SKIP here;
SHAFIX90 PASS rc0 here; HEALTH226/HEALTH227 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH227; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health228.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHA
  (`5052183091236757247c70d546acdd4816f83e7a`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push283.py, scripts/test-push284.py, scripts/test-stockready46.py, scripts/test-assets238.py`,
  `PASS9/ABSENT3`, `PASS8/ABSENT4`, `PASS9/FAIL-STATE0/ABSENT3-push283,tmpimage247,status185`, `PASS8/FAIL-STATE0/ABSENT4-push283,push284,stockready46,assets238`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now`,
  `a46b3071d168a57264537c157d3ee805ef354f69`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `live hangsynth163 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PHOTO_LIVE lines=48 N67108864=0`,
  `DL_CP_CSC_DXB1_COUNT=0`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push283.py absent at turn`,
  `ABSENT-SKIP scripts/test-push284.py absent at turn`,
  `ABSENT-SKIP scripts/test-stockready46.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets238.py absent at turn`,
  `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped count PASS: 9->8 rejected`, `ok   seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS185/RELEASE210/HANGSYNTH170/ASSETS238/TMPIMAGE247/STOCKREADY46/PUSH283`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  `snapshot-or-absent PRESENT: RELEASE209-AUDIT.md`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status185.py`,
  `STATUS185-AUDIT.md`, `scripts/test-release210.py`, `RELEASE210-AUDIT.md`,
  `scripts/test-hangsynth170.py`, `HANGSYNTH170-AUDIT.md`,
  `scripts/test-assets238.py`, `ASSETS238-AUDIT.md`,
  `scripts/test-tmpimage247.py`, `TMPIMAGE247-AUDIT.md`,
  `scripts/test-stockready46.py`, `STOCKREADY46-AUDIT.md`,
  `scripts/test-push283.py`, `PUSH283-AUDIT.md`,
  `scripts/test-push284.py`, `PUSH284-AUDIT.md`,
  `scripts/test-health227.py`, `HEALTH227-AUDIT.md`,
  `scripts/test-health226.py`, `HEALTH226-AUDIT.md`,
  `scripts/test-shafix90.py`, `SHAFIX90-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health228/` with count token
  flipped (`PASS: 8` → `PASS: 7`) must FAIL rc1
  (`logs/phase-health228-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 8->7 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health228-test-health228.py.log`).

## Cleanup

Scratch `tmp/phase-health228/` removed at lane end, verified absent
(`logs/phase-health228-cleanup.log`).
Deliverables only: `HEALTH228-AUDIT.md`, `scripts/test-health228.py`,
`logs/phase-health228-*.log`.
