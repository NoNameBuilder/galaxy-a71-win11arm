# HEALTH214-AUDIT — harness health snapshot #214 (health213, health212, push273, push274, shafix89, stocksess41, hangsynth161, release199, assets222, tmpimage234, status178, safety1; 12 listed, 4 executed PASS listed, 0 executed FAIL listed, 8 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH214 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health214/`, removed at end).
Evidence: `logs/phase-health214-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push273 and push274 both
ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.
Historical token from HEALTH213 sweep (push272 PASS):
`PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213`.
Historical token from HEALTH212 sweep:
`PASS remote-eq-HEAD remote=046a34b9228f93cce79e75a876f78657bfd7aa2c HEAD=046a34b9228f93cce79e75a876f78657bfd7aa2c COMMIT=046a34b9228f93cce79e75a876f78657bfd7aa2c`.

NOTE HEALTH214 in-flight state: brief states in-flight
STATUS178/RELEASE199/HANGSYNTH161/ASSETS222/TMPIMAGE234/STOCKSESS41/PUSH273
(HEALTH213 HEAD 665422da681519d4ce2d3dd39496efdf21e08213 stable PASS7/ABSENT5; actual start governs).
HEAD start/prerun `665422da681519d4ce2d3dd39496efdf21e08213`, HEAD turns/endprobe `665422da681519d4ce2d3dd39496efdf21e08213` (stable; actual start governs `665422da681519d4ce2d3dd39496efdf21e08213`).

## HEAD (start/end)

- HEAD start (headstart): `665422da681519d4ce2d3dd39496efdf21e08213`
  (`logs/phase-health214-headstart.log`).
- HEAD prerun: `665422da681519d4ce2d3dd39496efdf21e08213`.
- HEAD turns: 12 listed + substitute at `665422da681519d4ce2d3dd39496efdf21e08213` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `665422da681519d4ce2d3dd39496efdf21e08213` (stable through sweep turns).
- HEAD end: see `logs/phase-health214-seed.log`, `logs/phase-health214-cleanup.log`, `logs/phase-health214-test-health214.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `665422da681519d4ce2d3dd39496efdf21e08213`; HEAD moved after endprobe to `6fcbe888d16a76a77953317f0918697dbc47a608` (in `logs/phase-health214-seed.log`), start/turns/endprobe above remain `665422da681519d4ce2d3dd39496efdf21e08213`.
- HEALTH213 HEAD start/prerun/turns/endprobe `665422da681519d4ce2d3dd39496efdf21e08213` (HEALTH213 PASS7/ABSENT5); brief HEAD `665422da681519d4ce2d3dd39496efdf21e08213` stable (actual start governs). Actual HEALTH214 start governs `665422da681519d4ce2d3dd39496efdf21e08213` quoted for delta history.
- ABSENT-SKIP: 8 at turn — `scripts/test-push273.py`, `scripts/test-push274.py`, `scripts/test-stocksess41.py`, `scripts/test-hangsynth161.py`, `scripts/test-release199.py`, `scripts/test-assets222.py`, `scripts/test-tmpimage234.py`, `scripts/test-status178.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health214-test-shafix71-substitute.log`).
  `scripts/test-health213.py` PRESENT 4662 B at prerun/turn/endprobe; `HEALTH213-AUDIT.md` PRESENT 22617 B at prerun/endprobe;
  `scripts/test-health212.py` PRESENT 4443 B at prerun/turn/endprobe; `HEALTH212-AUDIT.md` PRESENT 20294 B at prerun/endprobe;
  `scripts/test-push273.py` ABSENT at prerun/turn/endprobe; `PUSH273-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push274.py` ABSENT at prerun/turn/endprobe; `PUSH274-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix89.py` PRESENT 5221 B at prerun/turn/endprobe; `SHAFIX89-AUDIT.md` PRESENT 7308 B at prerun/endprobe;
  `scripts/test-stocksess41.py` ABSENT at prerun/turn, PRESENT 10874 B at endprobe (landed after its turn, not rerun); `STOCKSESS41-AUDIT.md` PRESENT 14526 B at prerun/endprobe;
  `scripts/test-hangsynth161.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH161-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release199.py` ABSENT at prerun/turn/endprobe; `RELEASE199-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets222.py` ABSENT at prerun/turn/endprobe; `ASSETS222-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage234.py` ABSENT at prerun/turn, PRESENT 4226 B at endprobe (landed after its turn, not rerun); `TMPIMAGE234-AUDIT.md` ABSENT at prerun, PRESENT 22178 B at endprobe;
  `scripts/test-status178.py` ABSENT at prerun/turn/endprobe; `STATUS178-AUDIT.md` ABSENT at prerun, PRESENT 53344 B at endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 8 ABSENT-SKIP at turn, 1 substitute extra; 4 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health213.py | 0 | (none) | logs/phase-health214-test-health213.py.log |
 | scripts/test-health212.py | 0 | (none) | logs/phase-health214-test-health212.py.log |
 | scripts/test-push273.py | ABSENT-SKIP | (none) | logs/phase-health214-test-push273.py.log |
 | scripts/test-push274.py | ABSENT-SKIP | (none) | logs/phase-health214-test-push274.py.log |
 | scripts/test-shafix89.py | 0 | (none) | logs/phase-health214-test-shafix89.py.log |
 | scripts/test-stocksess41.py | ABSENT-SKIP | (none) | logs/phase-health214-test-stocksess41.py.log |
 | scripts/test-hangsynth161.py | ABSENT-SKIP | (none) | logs/phase-health214-test-hangsynth161.py.log |
 | scripts/test-release199.py | ABSENT-SKIP | (none) | logs/phase-health214-test-release199.py.log |
 | scripts/test-assets222.py | ABSENT-SKIP | (none) | logs/phase-health214-test-assets222.py.log |
 | scripts/test-tmpimage234.py | ABSENT-SKIP | (none) | logs/phase-health214-test-tmpimage234.py.log |
 | scripts/test-status178.py | ABSENT-SKIP | (none) | logs/phase-health214-test-status178.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health214-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health214-test-shafix71-substitute.log |

Per-log overall lines: health213 `PASS`;
health212 `PASS`;
push273 `ABSENT-SKIP scripts/test-push273.py absent at turn`;
push274 `ABSENT-SKIP scripts/test-push274.py absent at turn`;
shafix89 `PASS`;
stocksess41 `ABSENT-SKIP scripts/test-stocksess41.py absent at turn`;
hangsynth161 `ABSENT-SKIP scripts/test-hangsynth161.py absent at turn`;
release199 `ABSENT-SKIP scripts/test-release199.py absent at turn`;
assets222 `ABSENT-SKIP scripts/test-assets222.py absent at turn`;
tmpimage234 `ABSENT-SKIP scripts/test-tmpimage234.py absent at turn`;
status178 `ABSENT-SKIP scripts/test-status178.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push273/push274 ABSENT-SKIP, TRANSIENT-RACE count 0). Historical token from HEALTH213 sweep: `PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213`.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push273/push274 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 8 — `scripts/test-push273.py`, `scripts/test-push274.py`, `scripts/test-stocksess41.py`, `scripts/test-hangsynth161.py`, `scripts/test-release199.py`, `scripts/test-assets222.py`, `scripts/test-tmpimage234.py`, `scripts/test-status178.py` absent at turn.
- `scripts/test-health213.py` — PASS rc0: script PRESENT 4662 B; `HEALTH213-AUDIT.md` PRESENT 22617 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-health212.py` — PASS rc0: script PRESENT 4443 B; `HEALTH212-AUDIT.md` PRESENT 20294 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-push273.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH273-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push274.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH274-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix89.py` — PASS rc0: script PRESENT 5221 B; `SHAFIX89-AUDIT.md` PRESENT 7308 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok    live release195 PASS-live rc=0 PASS=True`, `ok    live status174 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270, actual start governs.
- `scripts/test-stocksess41.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 10874 B at endprobe (landed after turn, not rerun, no retry); `STOCKSESS41-AUDIT.md` PRESENT 14526 B at prerun/endprobe.
- `scripts/test-hangsynth161.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH161-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release199.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE199-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets222.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS222-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage234.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 4226 B at endprobe (landed after turn, not rerun, no retry); `TMPIMAGE234-AUDIT.md` ABSENT at prerun, PRESENT 22178 B at endprobe.
- `scripts/test-status178.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS178-AUDIT.md` ABSENT at prerun, PRESENT 53344 B at endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS178 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status178.py` ABSENT at prerun/turn/endprobe; `STATUS178-AUDIT.md` ABSENT at prerun, PRESENT 53344 B at endprobe.
- RELEASE199 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release199.py` ABSENT at prerun/turn/endprobe; `RELEASE199-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH161 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth161.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH161-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS222 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets222.py` ABSENT at prerun/turn/endprobe; `ASSETS222-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE234 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-tmpimage234.py` ABSENT at prerun/turn, PRESENT 4226 B at endprobe; `TMPIMAGE234-AUDIT.md` ABSENT at prerun, PRESENT 22178 B at endprobe.
- STOCKSESS41 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-stocksess41.py` ABSENT at prerun/turn, PRESENT 10874 B at endprobe; `STOCKSESS41-AUDIT.md` PRESENT 14526 B at prerun/endprobe.
- PUSH273 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push273.py` ABSENT at prerun/turn/endprobe; `PUSH273-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH274 listed here ABSENT-SKIP, successor push slot.

In-flight set per brief: STATUS178/RELEASE199/HANGSYNTH161/ASSETS222/TMPIMAGE234/STOCKSESS41/PUSH273 — state above each (HEALTH213 HEAD 665422da681519d4ce2d3dd39496efdf21e08213 stable PASS7/ABSENT5; actual start governs `665422da681519d4ce2d3dd39496efdf21e08213` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 4
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 8
- TOTAL: 13

TOTAL 13 = 12 listed (4 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 8 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
4 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 4 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 8 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)
FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (8): scripts/test-push273.py, scripts/test-push274.py, scripts/test-stocksess41.py, scripts/test-hangsynth161.py, scripts/test-release199.py, scripts/test-assets222.py, scripts/test-tmpimage234.py, scripts/test-status178.py

## Delta vs HEALTH213 (PASS7/ABSENT5)

HEALTH213 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH214 counts:
PASS: 4, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 8, TOTAL: 13. PASS count 7 → 4, FAIL-STATE 0 → 0,
ABSENT 5 → 8, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS7/ABSENT5
Full prior: PASS7/FAIL-STATE0/ABSENT5-push273,hangsynth161,release198,assets221,status178
Full now: PASS4/FAIL-STATE0/ABSENT8-push273,push274,stocksess41,hangsynth161,release199,assets222,tmpimage234,status178
Compact: PASS7/FAIL-STATE0/ABSENT5-push273,hangsynth161,release198,assets221,status178
Compact now: PASS4/FAIL-STATE0/ABSENT8-push273,push274,stocksess41,hangsynth161,release199,assets222,tmpimage234,status178

Overlap PASS→PASS both sweeps (exact scripts): `test-shafix89.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health213.py` (predecessor harness).
Dropped from list here (PASS HEALTH213, no claim here): `test-health211.py`, `test-push272.py`, `test-phoneready40.py`.
ABSENT→ABSENT both sweeps: `test-push273.py`, `test-hangsynth161.py`, `test-status178.py`.
Successor slot changes here: `test-release199.py` (successor of release198 ABSENT HEALTH213 → ABSENT-SKIP here), `test-assets222.py` (successor of assets221 ABSENT-at-turn HEALTH213 → ABSENT-SKIP here), `test-tmpimage234.py` (successor of tmpimage233 PASS HEALTH213 → ABSENT-SKIP at turn here, script/audit PRESENT endprobe, not rerun), `test-push274.py` (successor of push273 ABSENT HEALTH213 → ABSENT-SKIP here), `test-stocksess41.py` (newly listed → ABSENT-SKIP at turn here, script PRESENT endprobe, not rerun).
Not in this run list (in HEALTH213, no claim here): `test-health211.py`,
`test-push272.py`, `test-phoneready40.py`, `test-release198.py`, `test-assets221.py`, `test-tmpimage233.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH213: HEAD `665422da681519d4ce2d3dd39496efdf21e08213` HEALTH213 start/prerun/turns/endprobe (stable PASS7/ABSENT5) → `665422da681519d4ce2d3dd39496efdf21e08213` HEALTH214 start/prerun/turns/endprobe (stable; actual start governs);
STATUS178 → ABSENT-SKIP here (script ABSENT, audit PRESENT endprobe);
RELEASE199 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
HANGSYNTH161 → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS222 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE234 successor slot → ABSENT-SKIP at turn here (script PRESENT endprobe, audit PRESENT endprobe);
STOCKSESS41 → ABSENT-SKIP at turn here (script PRESENT endprobe, audit PRESENT);
PUSH273 → ABSENT-SKIP here; PUSH274 ABSENT-SKIP here;
SHAFIX89 PASS rc0 here; HEALTH212/HEALTH213 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH213; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health214.py` (stdlib): asserts count tokens
  (`PASS: 4`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 8`, `TOTAL: 13`), HEAD SHA
  (`665422da681519d4ce2d3dd39496efdf21e08213`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (8): scripts/test-push273.py, scripts/test-push274.py, scripts/test-stocksess41.py, scripts/test-hangsynth161.py, scripts/test-release199.py, scripts/test-assets222.py, scripts/test-tmpimage234.py, scripts/test-status178.py`,
  `PASS7/ABSENT5`, `PASS4/ABSENT8`, `PASS7/FAIL-STATE0/ABSENT5-push273,hangsynth161,release198,assets221,status178`, `PASS4/FAIL-STATE0/ABSENT8-push273,push274,stocksess41,hangsynth161,release199,assets222,tmpimage234,status178`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213`,
  `HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release195 PASS-live rc=0 PASS=True`,
  `ok    live status174 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push273.py absent at turn`,
  `ABSENT-SKIP scripts/test-push274.py absent at turn`,
  `ABSENT-SKIP scripts/test-stocksess41.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth161.py absent at turn`,
  `ABSENT-SKIP scripts/test-release199.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets222.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage234.py absent at turn`,
  `ABSENT-SKIP scripts/test-status178.py absent at turn`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS178/RELEASE199/HANGSYNTH161/ASSETS222/TMPIMAGE234/STOCKSESS41/PUSH273`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status178.py`,
  `STATUS178-AUDIT.md`, `scripts/test-release199.py`, `RELEASE199-AUDIT.md`,
  `scripts/test-hangsynth161.py`, `HANGSYNTH161-AUDIT.md`,
  `scripts/test-assets222.py`, `ASSETS222-AUDIT.md`,
  `scripts/test-tmpimage234.py`, `TMPIMAGE234-AUDIT.md`,
  `scripts/test-stocksess41.py`, `STOCKSESS41-AUDIT.md`,
  `scripts/test-push273.py`, `PUSH273-AUDIT.md`,
  `scripts/test-push274.py`, `PUSH274-AUDIT.md`,
  `scripts/test-health213.py`, `HEALTH213-AUDIT.md`,
  `scripts/test-health212.py`, `HEALTH212-AUDIT.md`,
  `scripts/test-shafix89.py`, `SHAFIX89-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health214/` with count token
  flipped (`PASS: 4` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health214-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 4->3 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health214-test-health214.py.log`).

## Cleanup

Scratch `tmp/phase-health214/` removed at lane end, verified absent
(`logs/phase-health214-cleanup.log`).
Deliverables only: `HEALTH214-AUDIT.md`, `scripts/test-health214.py`,
`logs/phase-health214-*.log`.
