# HEALTH215-AUDIT — harness health snapshot #215 (health214, health213, push274, push275, shafix89, pitgate38, hangsynth161, release199, assets223, tmpimage235, status178, safety1; 12 listed, 10 executed PASS listed, 0 executed FAIL listed, 2 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH215 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health215/`, removed at end).
Evidence: `logs/phase-health215-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push274 and push275 both
ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.
Historical token from HEALTH213 sweep (push272 PASS):
`PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213`.
Historical token from HEALTH212 sweep:
`PASS remote-eq-HEAD remote=046a34b9228f93cce79e75a876f78657bfd7aa2c HEAD=046a34b9228f93cce79e75a876f78657bfd7aa2c COMMIT=046a34b9228f93cce79e75a876f78657bfd7aa2c`.

NOTE HEALTH215 in-flight state: brief states in-flight
STATUS178/RELEASE199/HANGSYNTH161/ASSETS223/TMPIMAGE235/PITGATE38/PUSH274
(HEALTH214 HEAD 665422da681519d4ce2d3dd39496efdf21e08213→6fcbe888d16a76a77953317f0918697dbc47a608 PASS4/ABSENT8; actual start governs).
HEAD start/prerun `6fcbe888d16a76a77953317f0918697dbc47a608`, HEAD turns/endprobe `6fcbe888d16a76a77953317f0918697dbc47a608` (stable; actual start governs `6fcbe888d16a76a77953317f0918697dbc47a608`).

## HEAD (start/end)

- HEAD start (headstart): `6fcbe888d16a76a77953317f0918697dbc47a608`
  (`logs/phase-health215-headstart.log`).
- HEAD prerun: `6fcbe888d16a76a77953317f0918697dbc47a608`.
- HEAD turns: 12 listed + substitute at `6fcbe888d16a76a77953317f0918697dbc47a608` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `6fcbe888d16a76a77953317f0918697dbc47a608` (stable through sweep turns).
- HEAD end: see `logs/phase-health215-seed.log`, `logs/phase-health215-cleanup.log`, `logs/phase-health215-test-health215.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `6fcbe888d16a76a77953317f0918697dbc47a608`.
- HEALTH214 HEAD start/prerun/turns/endprobe `665422da681519d4ce2d3dd39496efdf21e08213`, moved after endprobe to `6fcbe888d16a76a77953317f0918697dbc47a608` (HEALTH214 PASS4/ABSENT8); brief HEAD `665422da681519d4ce2d3dd39496efdf21e08213`→`6fcbe888d16a76a77953317f0918697dbc47a608` (actual start governs). Actual HEALTH215 start governs `6fcbe888d16a76a77953317f0918697dbc47a608` quoted for delta history.
- ABSENT-SKIP: 2 at turn — `scripts/test-push274.py`, `scripts/test-push275.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health215-test-shafix71-substitute.log`).
  `scripts/test-health214.py` PRESENT 4476 B at prerun/turn/endprobe; `HEALTH214-AUDIT.md` PRESENT 21114 B at prerun/endprobe;
  `scripts/test-health213.py` PRESENT 4662 B at prerun/turn/endprobe; `HEALTH213-AUDIT.md` PRESENT 22617 B at prerun/endprobe;
  `scripts/test-push274.py` ABSENT at prerun/turn/endprobe; `PUSH274-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push275.py` ABSENT at prerun/turn/endprobe; `PUSH275-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix89.py` PRESENT 5221 B at prerun/turn/endprobe; `SHAFIX89-AUDIT.md` PRESENT 7308 B at prerun/endprobe;
  `scripts/test-pitgate38.py` PRESENT 7987 B at prerun/turn/endprobe; `PITGATE38-AUDIT.md` PRESENT 9560 B at prerun/endprobe;
  `scripts/test-hangsynth161.py` PRESENT 12098 B at prerun/turn/endprobe; `HANGSYNTH161-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release199.py` PRESENT 15868 B at prerun/turn/endprobe; `RELEASE199-AUDIT.md` PRESENT 31414 B at prerun/endprobe;
  `scripts/test-assets223.py` PRESENT 16916 B at prerun/turn/endprobe; `ASSETS223-AUDIT.md` PRESENT 33164 B at prerun/endprobe;
  `scripts/test-tmpimage235.py` PRESENT 4399 B at prerun/turn/endprobe; `TMPIMAGE235-AUDIT.md` PRESENT 21547 B at prerun/endprobe;
  `scripts/test-status178.py` PRESENT 17922 B at prerun/turn/endprobe; `STATUS178-AUDIT.md` PRESENT 53482 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 2 ABSENT-SKIP at turn, 1 substitute extra; 10 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health214.py | 0 | (none) | logs/phase-health215-test-health214.py.log |
 | scripts/test-health213.py | 0 | (none) | logs/phase-health215-test-health213.py.log |
 | scripts/test-push274.py | ABSENT-SKIP | (none) | logs/phase-health215-test-push274.py.log |
 | scripts/test-push275.py | ABSENT-SKIP | (none) | logs/phase-health215-test-push275.py.log |
 | scripts/test-shafix89.py | 0 | (none) | logs/phase-health215-test-shafix89.py.log |
 | scripts/test-pitgate38.py | 0 | (none) | logs/phase-health215-test-pitgate38.py.log |
 | scripts/test-hangsynth161.py | 0 | (none) | logs/phase-health215-test-hangsynth161.py.log |
 | scripts/test-release199.py | 0 | (none) | logs/phase-health215-test-release199.py.log |
 | scripts/test-assets223.py | 0 | (none) | logs/phase-health215-test-assets223.py.log |
 | scripts/test-tmpimage235.py | 0 | (none) | logs/phase-health215-test-tmpimage235.py.log |
 | scripts/test-status178.py | 0 | (none) | logs/phase-health215-test-status178.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health215-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health215-test-shafix71-substitute.log |

Per-log overall lines: health214 `PASS`;
health213 `PASS`;
push274 `ABSENT-SKIP scripts/test-push274.py absent at turn`;
push275 `ABSENT-SKIP scripts/test-push275.py absent at turn`;
shafix89 `PASS`;
pitgate38 `RESULT PASS: 0 failure(s), 61 checks`;
hangsynth161 `RESULT PASS`;
release199 `RESULT PASS`;
assets223 `RESULT PASS`;
tmpimage235 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status178 `RESULT PASS` (snapshot-only line `DISK_GATE_LIVE free=6860099584 gate=7441920000 margin=-581820416 verdict=FAIL (snapshot-only, not asserted; gate watch)` not asserted, rc0);
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push274/push275 ABSENT-SKIP, TRANSIENT-RACE count 0). Historical token from HEALTH213 sweep: `PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213`.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push274/push275 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 2 — `scripts/test-push274.py`, `scripts/test-push275.py` absent at turn.
- `scripts/test-health214.py` — PASS rc0: script PRESENT 4476 B; `HEALTH214-AUDIT.md` PRESENT 21114 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 4->3 rejected`.
- `scripts/test-health213.py` — PASS rc0: script PRESENT 4662 B; `HEALTH213-AUDIT.md` PRESENT 22617 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-push274.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH274-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push275.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH275-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix89.py` — PASS rc0: script PRESENT 5221 B; `SHAFIX89-AUDIT.md` PRESENT 7308 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok    live release195 PASS-live rc=0 PASS=True`, `ok    live status174 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270, actual start governs.
- `scripts/test-pitgate38.py` — PASS rc0: script PRESENT 7987 B; `PITGATE38-AUDIT.md` PRESENT 9560 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 61 checks`.
- `scripts/test-hangsynth161.py` — PASS rc0: script PRESENT 12098 B; `HANGSYNTH161-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release199.py` — PASS rc0: script PRESENT 15868 B; `RELEASE199-AUDIT.md` PRESENT 31414 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets223.py` — PASS rc0: script PRESENT 16916 B; `ASSETS223-AUDIT.md` PRESENT 33164 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage235.py` — PASS rc0: script PRESENT 4399 B; `TMPIMAGE235-AUDIT.md` PRESENT 21547 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status178.py` — PASS rc0: script PRESENT 17922 B; `STATUS178-AUDIT.md` PRESENT 53482 B at prerun/endprobe; overall `RESULT PASS`; snapshot-only not-asserted line `DISK_GATE_LIVE free=6860099584 gate=7441920000 margin=-581820416 verdict=FAIL (snapshot-only, not asserted; gate watch)`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS178 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-status178.py` PRESENT 17922 B at prerun/turn/endprobe; `STATUS178-AUDIT.md` PRESENT 53482 B at prerun/endprobe.
- RELEASE199 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-release199.py` PRESENT 15868 B at prerun/turn/endprobe; `RELEASE199-AUDIT.md` PRESENT 31414 B at prerun/endprobe.
- HANGSYNTH161 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-hangsynth161.py` PRESENT 12098 B at prerun/turn/endprobe; `HANGSYNTH161-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS223 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-assets223.py` PRESENT 16916 B at prerun/turn/endprobe; `ASSETS223-AUDIT.md` PRESENT 33164 B at prerun/endprobe.
- TMPIMAGE235 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-tmpimage235.py` PRESENT 4399 B at prerun/turn/endprobe; `TMPIMAGE235-AUDIT.md` PRESENT 21547 B at prerun/endprobe.
- PITGATE38 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-pitgate38.py` PRESENT 7987 B at prerun/turn/endprobe; `PITGATE38-AUDIT.md` PRESENT 9560 B at prerun/endprobe.
- PUSH274 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push274.py` ABSENT at prerun/turn/endprobe; `PUSH274-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH275 listed here ABSENT-SKIP, successor push slot.

In-flight set per brief: STATUS178/RELEASE199/HANGSYNTH161/ASSETS223/TMPIMAGE235/PITGATE38/PUSH274 — state above each (HEALTH214 HEAD 665422da681519d4ce2d3dd39496efdf21e08213→6fcbe888d16a76a77953317f0918697dbc47a608 PASS4/ABSENT8; actual start governs `6fcbe888d16a76a77953317f0918697dbc47a608` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 12 listed (10 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 2 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
10 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 10 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)
FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (2): scripts/test-push274.py, scripts/test-push275.py

## Delta vs HEALTH214 (PASS4/ABSENT8)

HEALTH214 counts: PASS: 4, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 8, TOTAL: 13. HEALTH215 counts:
PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 2, TOTAL: 13. PASS count 4 → 10, FAIL-STATE 0 → 0,
ABSENT 8 → 2, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS4/ABSENT8
Full prior: PASS4/FAIL-STATE0/ABSENT8-push273,push274,stocksess41,hangsynth161,release199,assets222,tmpimage234,status178
Full now: PASS10/FAIL-STATE0/ABSENT2-push274,push275
Compact: PASS4/FAIL-STATE0/ABSENT8-push273,push274,stocksess41,hangsynth161,release199,assets222,tmpimage234,status178
Compact now: PASS10/FAIL-STATE0/ABSENT2-push274,push275

Overlap PASS→PASS both sweeps (exact scripts): `test-shafix89.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health214.py` (predecessor harness), `test-pitgate38.py`.
Dropped from list here (PASS HEALTH214, no claim here): `test-health212.py`.
ABSENT→PASS both slots here: `test-hangsynth161.py`, `test-release199.py`, `test-status178.py` (ABSENT HEALTH214 → PASS here).
ABSENT→ABSENT both sweeps: `test-push274.py`.
Successor slot changes here: `test-assets223.py` (successor of assets222 ABSENT HEALTH214 → PASS here), `test-tmpimage235.py` (successor of tmpimage234 ABSENT-at-turn HEALTH214 → PASS here), `test-push275.py` (successor of push274 ABSENT HEALTH214 → ABSENT-SKIP here).
Not in this run list (in HEALTH214, no claim here): `test-health212.py`,
`test-push273.py`, `test-stocksess41.py`, `test-assets222.py`, `test-tmpimage234.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH214: HEAD `665422da681519d4ce2d3dd39496efdf21e08213` HEALTH214 start/prerun/turns/endprobe → `6fcbe888d16a76a77953317f0918697dbc47a608` HEALTH215 start/prerun/turns/endprobe (stable; actual start governs);
STATUS178 → PASS here (script PRESENT, audit PRESENT);
RELEASE199 → PASS here (script PRESENT, audit PRESENT);
HANGSYNTH161 → PASS here (script PRESENT, audit ABSENT);
ASSETS223 successor slot → PASS here (script PRESENT, audit PRESENT);
TMPIMAGE235 successor slot → PASS here (script PRESENT, audit PRESENT);
PITGATE38 → PASS here (script PRESENT, audit PRESENT);
PUSH274 → ABSENT-SKIP here; PUSH275 ABSENT-SKIP here;
SHAFIX89 PASS rc0 here; HEALTH213/HEALTH214 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH214; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health215.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHA
  (`6fcbe888d16a76a77953317f0918697dbc47a608`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (2): scripts/test-push274.py, scripts/test-push275.py`,
  `PASS4/ABSENT8`, `PASS10/ABSENT2`, `PASS4/FAIL-STATE0/ABSENT8-push273,push274,stocksess41,hangsynth161,release199,assets222,tmpimage234,status178`, `PASS10/FAIL-STATE0/ABSENT2-push274,push275`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213`,
  `HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release195 PASS-live rc=0 PASS=True`,
  `ok    live status174 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 61 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push274.py absent at turn`,
  `ABSENT-SKIP scripts/test-push275.py absent at turn`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS178/RELEASE199/HANGSYNTH161/ASSETS223/TMPIMAGE235/PITGATE38/PUSH274`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status178.py`,
  `STATUS178-AUDIT.md`, `scripts/test-release199.py`, `RELEASE199-AUDIT.md`,
  `scripts/test-hangsynth161.py`, `HANGSYNTH161-AUDIT.md`,
  `scripts/test-assets223.py`, `ASSETS223-AUDIT.md`,
  `scripts/test-tmpimage235.py`, `TMPIMAGE235-AUDIT.md`,
  `scripts/test-pitgate38.py`, `PITGATE38-AUDIT.md`,
  `scripts/test-push274.py`, `PUSH274-AUDIT.md`,
  `scripts/test-push275.py`, `PUSH275-AUDIT.md`,
  `scripts/test-health214.py`, `HEALTH214-AUDIT.md`,
  `scripts/test-health213.py`, `HEALTH213-AUDIT.md`,
  `scripts/test-shafix89.py`, `SHAFIX89-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health215/` with count token
  flipped (`PASS: 10` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health215-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 10->9 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health215-test-health215.py.log`).

## Cleanup

Scratch `tmp/phase-health215/` removed at lane end, verified absent
(`logs/phase-health215-cleanup.log`).
Deliverables only: `HEALTH215-AUDIT.md`, `scripts/test-health215.py`,
`logs/phase-health215-*.log`.
