# HEALTH216-AUDIT — harness health snapshot #216 (health215, health214, push274, push275, shafix89, photorec39, hangsynth162, release200, assets225, tmpimage237, status179, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH216 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health216/`, removed at end).
Evidence: `logs/phase-health216-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push274 PASS rc0 this sweep,
push275 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.
Push remote-eq-HEAD line this sweep:
`PASS remote-eq-HEAD remote=303e82028936ecff8c1f0aa0588822cfece1d4ce HEAD=303e82028936ecff8c1f0aa0588822cfece1d4ce COMMIT=303e82028936ecff8c1f0aa0588822cfece1d4ce`.
Historical token from HEALTH213 sweep (push272 PASS):
`PASS remote-eq-HEAD remote=665422da681519d4ce2d3dd39496efdf21e08213 HEAD=665422da681519d4ce2d3dd39496efdf21e08213 COMMIT=665422da681519d4ce2d3dd39496efdf21e08213`.

NOTE HEALTH216 in-flight state: brief states in-flight
STATUS179/RELEASE200/HANGSYNTH162/ASSETS225/TMPIMAGE237/PHOTOREC39/PUSH274
(HEALTH215 HEAD 6fcbe888d16a76a77953317f0918697dbc47a608→303e82028936ecff8c1f0aa0588822cfece1d4ce PASS10/ABSENT2; actual start governs).
HEAD start/prerun `303e82028936ecff8c1f0aa0588822cfece1d4ce`, HEAD turns/endprobe `303e82028936ecff8c1f0aa0588822cfece1d4ce` (stable; actual start governs `303e82028936ecff8c1f0aa0588822cfece1d4ce`).

## HEAD (start/end)

- HEAD start (headstart): `303e82028936ecff8c1f0aa0588822cfece1d4ce`
  (`logs/phase-health216-headstart.log`).
- HEAD prerun: `303e82028936ecff8c1f0aa0588822cfece1d4ce`.
- HEAD turns: 12 listed + substitute at `303e82028936ecff8c1f0aa0588822cfece1d4ce` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `303e82028936ecff8c1f0aa0588822cfece1d4ce` (stable through sweep turns).
- HEAD end: see `logs/phase-health216-seed.log`, `logs/phase-health216-cleanup.log`, `logs/phase-health216-test-health216.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `303e82028936ecff8c1f0aa0588822cfece1d4ce`.
- HEALTH215 HEAD start/prerun/turns/endprobe `6fcbe888d16a76a77953317f0918697dbc47a608`, moved after endprobe to `303e82028936ecff8c1f0aa0588822cfece1d4ce` (HEALTH215 PASS10/ABSENT2); brief HEAD `6fcbe888d16a76a77953317f0918697dbc47a608`→`303e82028936ecff8c1f0aa0588822cfece1d4ce` (actual start governs). Actual HEALTH216 start governs `303e82028936ecff8c1f0aa0588822cfece1d4ce` quoted for delta history.
- ABSENT-SKIP: 6 at turn — `scripts/test-push275.py`, `scripts/test-photorec39.py`, `scripts/test-hangsynth162.py`, `scripts/test-assets225.py`, `scripts/test-tmpimage237.py`, `scripts/test-status179.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health216-test-shafix71-substitute.log`).
  `scripts/test-health215.py` PRESENT 4166 B at prerun/turn/endprobe; `HEALTH215-AUDIT.md` PRESENT 19866 B at prerun/endprobe;
  `scripts/test-health214.py` PRESENT 4476 B at prerun/turn/endprobe; `HEALTH214-AUDIT.md` PRESENT 21114 B at prerun/endprobe;
  `scripts/test-push274.py` PRESENT 10389 B at prerun/turn/endprobe; `PUSH274-AUDIT.md` PRESENT 4253 B at prerun/endprobe;
  `scripts/test-push275.py` ABSENT at prerun/turn/endprobe; `PUSH275-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix89.py` PRESENT 5221 B at prerun/turn/endprobe; `SHAFIX89-AUDIT.md` PRESENT 7308 B at prerun/endprobe;
  `scripts/test-photorec39.py` ABSENT at prerun/turn/endprobe; `PHOTOREC39-AUDIT.md` ABSENT at prerun, PRESENT 13722 B at endprobe;
  `scripts/test-hangsynth162.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH162-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release200.py` PRESENT 15119 B at prerun/turn/endprobe; `RELEASE200-AUDIT.md` PRESENT 29675 B at prerun/endprobe;
  `scripts/test-assets225.py` ABSENT at prerun/turn/endprobe; `ASSETS225-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage237.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE237-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status179.py` ABSENT at prerun/turn/endprobe; `STATUS179-AUDIT.md` PRESENT 52267 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health215.py | 0 | (none) | logs/phase-health216-test-health215.py.log |
 | scripts/test-health214.py | 0 | (none) | logs/phase-health216-test-health214.py.log |
 | scripts/test-push274.py | 0 | (none) | logs/phase-health216-test-push274.py.log |
 | scripts/test-push275.py | ABSENT-SKIP | (none) | logs/phase-health216-test-push275.py.log |
 | scripts/test-shafix89.py | 0 | (none) | logs/phase-health216-test-shafix89.py.log |
 | scripts/test-photorec39.py | ABSENT-SKIP | (none) | logs/phase-health216-test-photorec39.py.log |
 | scripts/test-hangsynth162.py | ABSENT-SKIP | (none) | logs/phase-health216-test-hangsynth162.py.log |
 | scripts/test-release200.py | 0 | (none) | logs/phase-health216-test-release200.py.log |
 | scripts/test-assets225.py | ABSENT-SKIP | (none) | logs/phase-health216-test-assets225.py.log |
 | scripts/test-tmpimage237.py | ABSENT-SKIP | (none) | logs/phase-health216-test-tmpimage237.py.log |
 | scripts/test-status179.py | ABSENT-SKIP | (none) | logs/phase-health216-test-status179.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health216-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health216-test-shafix71-substitute.log |

Per-log overall lines: health215 `PASS`;
health214 `PASS`;
push274 `OVERALL PASS (0 fail)`;
push275 `ABSENT-SKIP scripts/test-push275.py absent at turn`;
shafix89 `PASS`;
photorec39 `ABSENT-SKIP scripts/test-photorec39.py absent at turn`;
hangsynth162 `ABSENT-SKIP scripts/test-hangsynth162.py absent at turn`;
release200 `RESULT PASS`;
assets225 `ABSENT-SKIP scripts/test-assets225.py absent at turn`;
tmpimage237 `ABSENT-SKIP scripts/test-tmpimage237.py absent at turn`;
status179 `ABSENT-SKIP scripts/test-status179.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=303e82028936ecff8c1f0aa0588822cfece1d4ce HEAD=303e82028936ecff8c1f0aa0588822cfece1d4ce COMMIT=303e82028936ecff8c1f0aa0588822cfece1d4ce` (push274 PASS; push275 ABSENT-SKIP, TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push274 PASS remote-eq-HEAD equal, push275 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 6 — `scripts/test-push275.py`, `scripts/test-photorec39.py`, `scripts/test-hangsynth162.py`, `scripts/test-assets225.py`, `scripts/test-tmpimage237.py`, `scripts/test-status179.py` absent at turn.
- `scripts/test-health215.py` — PASS rc0: script PRESENT 4166 B; `HEALTH215-AUDIT.md` PRESENT 19866 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 10->9 rejected`.
- `scripts/test-health214.py` — PASS rc0: script PRESENT 4476 B; `HEALTH214-AUDIT.md` PRESENT 21114 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 4->3 rejected`.
- `scripts/test-push274.py` — PASS rc0: script PRESENT 10389 B; `PUSH274-AUDIT.md` PRESENT 4253 B at prerun/endprobe; overall `OVERALL PASS (0 fail)`; `PASS remote-eq-HEAD remote=303e82028936ecff8c1f0aa0588822cfece1d4ce HEAD=303e82028936ecff8c1f0aa0588822cfece1d4ce COMMIT=303e82028936ecff8c1f0aa0588822cfece1d4ce`.
- `scripts/test-push275.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH275-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix89.py` — PASS rc0: script PRESENT 5221 B; `SHAFIX89-AUDIT.md` PRESENT 7308 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok    live release195 PASS-live rc=0 PASS=True`, `ok    live status174 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270, actual start governs.
- `scripts/test-photorec39.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PHOTOREC39-AUDIT.md` ABSENT at prerun, PRESENT 13722 B at endprobe.
- `scripts/test-hangsynth162.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH162-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release200.py` — PASS rc0: script PRESENT 15119 B; `RELEASE200-AUDIT.md` PRESENT 29675 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets225.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS225-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage237.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE237-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status179.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS179-AUDIT.md` PRESENT 52267 B at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS179 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status179.py` ABSENT at prerun/turn/endprobe; `STATUS179-AUDIT.md` PRESENT 52267 B at prerun/endprobe.
- RELEASE200 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-release200.py` PRESENT 15119 B at prerun/turn/endprobe; `RELEASE200-AUDIT.md` PRESENT 29675 B at prerun/endprobe.
- HANGSYNTH162 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth162.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH162-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS225 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets225.py` ABSENT at prerun/turn/endprobe; `ASSETS225-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE237 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage237.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE237-AUDIT.md` ABSENT at prerun/endprobe.
- PHOTOREC39 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-photorec39.py` ABSENT at prerun/turn/endprobe; `PHOTOREC39-AUDIT.md` ABSENT at prerun, PRESENT 13722 B at endprobe.
- PUSH274 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-push274.py` PRESENT 10389 B at prerun/turn/endprobe; `PUSH274-AUDIT.md` PRESENT 4253 B at prerun/endprobe.
  PUSH275 listed here ABSENT-SKIP, successor push slot.

In-flight set per brief: STATUS179/RELEASE200/HANGSYNTH162/ASSETS225/TMPIMAGE237/PHOTOREC39/PUSH274 — state above each (HEALTH215 HEAD 6fcbe888d16a76a77953317f0918697dbc47a608→303e82028936ecff8c1f0aa0588822cfece1d4ce PASS10/ABSENT2; actual start governs `303e82028936ecff8c1f0aa0588822cfece1d4ce` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (6): scripts/test-push275.py, scripts/test-photorec39.py, scripts/test-hangsynth162.py, scripts/test-assets225.py, scripts/test-tmpimage237.py, scripts/test-status179.py

## Delta vs HEALTH215 (PASS10/ABSENT2-push274,push275)

HEALTH215 counts: PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13. HEALTH216 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 10 → 6, FAIL-STATE 0 → 0,
ABSENT 2 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS10/ABSENT2
Full prior: PASS10/FAIL-STATE0/ABSENT2-push274,push275
Full now: PASS6/FAIL-STATE0/ABSENT6-push275,photorec39,hangsynth162,assets225,tmpimage237,status179
Compact: PASS10/FAIL-STATE0/ABSENT2-push274,push275
Compact now: PASS6/FAIL-STATE0/ABSENT6-push275,photorec39,hangsynth162,assets225,tmpimage237,status179

Overlap PASS→PASS both sweeps (exact scripts): `test-health214.py`, `test-shafix89.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health215.py` (predecessor harness), `test-push274.py` (ABSENT HEALTH215 → PASS here), `test-release200.py` (successor of release199 PASS HEALTH215 → PASS here).
Dropped from list here (PASS HEALTH215, no claim here): `test-health213.py`, `test-pitgate38.py`.
ABSENT→PRESENT change: `test-push274.py` ABSENT HEALTH215 → PASS here.
ABSENT→ABSENT both sweeps: `test-push275.py`.
Successor slot changes here: `test-release200.py` (successor of release199 PASS HEALTH215 → PASS here), `test-hangsynth162.py` (successor of hangsynth161 PASS HEALTH215 → ABSENT-SKIP here), `test-assets225.py` (successor of assets223 PASS HEALTH215 → ABSENT-SKIP here), `test-tmpimage237.py` (successor of tmpimage235 PASS HEALTH215 → ABSENT-SKIP here), `test-status179.py` (successor of status178 PASS HEALTH215 → ABSENT-SKIP here).
Not in this run list (in HEALTH215, no claim here): `test-health213.py`,
`test-pitgate38.py`, `test-hangsynth161.py`, `test-release199.py`,
`test-assets223.py`, `test-tmpimage235.py`, `test-status178.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Newly listed ABSENT here (no HEALTH215 slot): `test-photorec39.py` ABSENT-SKIP here.

In-flight state changes since HEALTH215: HEAD `6fcbe888d16a76a77953317f0918697dbc47a608` HEALTH215 start/prerun/turns/endprobe → `303e82028936ecff8c1f0aa0588822cfece1d4ce` HEALTH216 start/prerun/turns/endprobe (stable; actual start governs);
STATUS179 successor slot → ABSENT-SKIP here (script ABSENT, audit PRESENT);
RELEASE200 successor slot → PASS here (script PRESENT, audit PRESENT);
HANGSYNTH162 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS225 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE237 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
PHOTOREC39 → ABSENT-SKIP here (script ABSENT, audit ABSENT at prerun / PRESENT 13722 B at endprobe);
PUSH274 → PASS here; PUSH275 ABSENT-SKIP here;
SHAFIX89 PASS rc0 here; HEALTH214/HEALTH215 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH215; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health216.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHA
  (`303e82028936ecff8c1f0aa0588822cfece1d4ce`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (6): scripts/test-push275.py, scripts/test-photorec39.py, scripts/test-hangsynth162.py, scripts/test-assets225.py, scripts/test-tmpimage237.py, scripts/test-status179.py`,
  `PASS10/ABSENT2`, `PASS6/ABSENT6`, `PASS10/FAIL-STATE0/ABSENT2-push274,push275`, `PASS6/FAIL-STATE0/ABSENT6-push275,photorec39,hangsynth162,assets225,tmpimage237,status179`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=303e82028936ecff8c1f0aa0588822cfece1d4ce HEAD=303e82028936ecff8c1f0aa0588822cfece1d4ce COMMIT=303e82028936ecff8c1f0aa0588822cfece1d4ce`,
  `HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release195 PASS-live rc=0 PASS=True`,
  `ok    live status174 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push275.py absent at turn`,
  `ABSENT-SKIP scripts/test-photorec39.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth162.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets225.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage237.py absent at turn`,
  `ABSENT-SKIP scripts/test-status179.py absent at turn`,
  `seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped count PASS: 4->3 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS179/RELEASE200/HANGSYNTH162/ASSETS225/TMPIMAGE237/PHOTOREC39/PUSH274`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status179.py`,
  `STATUS179-AUDIT.md`, `scripts/test-release200.py`, `RELEASE200-AUDIT.md`,
  `scripts/test-hangsynth162.py`, `HANGSYNTH162-AUDIT.md`,
  `scripts/test-assets225.py`, `ASSETS225-AUDIT.md`,
  `scripts/test-tmpimage237.py`, `TMPIMAGE237-AUDIT.md`,
  `scripts/test-photorec39.py`, `PHOTOREC39-AUDIT.md`,
  `scripts/test-push274.py`, `PUSH274-AUDIT.md`,
  `scripts/test-push275.py`, `PUSH275-AUDIT.md`,
  `scripts/test-health215.py`, `HEALTH215-AUDIT.md`,
  `scripts/test-health214.py`, `HEALTH214-AUDIT.md`,
  `scripts/test-shafix89.py`, `SHAFIX89-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health216/` with count token
  flipped (`PASS: 6` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health216-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 6->5 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health216-test-health216.py.log`).

## Cleanup

Scratch `tmp/phase-health216/` removed at lane end, verified absent
(`logs/phase-health216-cleanup.log`).
Deliverables only: `HEALTH216-AUDIT.md`, `scripts/test-health216.py`,
`logs/phase-health216-*.log`.
