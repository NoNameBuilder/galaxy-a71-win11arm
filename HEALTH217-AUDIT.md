# HEALTH217-AUDIT — harness health snapshot #217 (health216, health215, push275, push276, shafix89, phoneready41, hangsynth162, release201, assets226, tmpimage237, status180, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH217 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health217/`, removed at end).
Evidence: `logs/phase-health217-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

Run-list note: brief states 12 listed and enumerates 11 names (health216 first); predecessor `scripts/test-health215.py` included here as the 12th listed row per the HEALTH216 pattern (two predecessor health harnesses), reaching the stated 12.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push275 ABSENT-SKIP at turn,
push276 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.
Push remote-eq-HEAD line this sweep: (none — both push275 and push276 ABSENT-SKIP, no executed push harness).
Historical token from HEALTH216 sweep (push274 PASS):
`PASS remote-eq-HEAD remote=303e82028936ecff8c1f0aa0588822cfece1d4ce HEAD=303e82028936ecff8c1f0aa0588822cfece1d4ce COMMIT=303e82028936ecff8c1f0aa0588822cfece1d4ce`.

NOTE HEALTH217 in-flight state: brief states in-flight
STATUS180/RELEASE201/HANGSYNTH162/ASSETS226/TMPIMAGE237/PHONEREADY41/PUSH275
(HEALTH216 HEAD 303e82028936ecff8c1f0aa0588822cfece1d4ce stable PASS6/ABSENT6; actual start governs).
HEAD start/prerun `303e82028936ecff8c1f0aa0588822cfece1d4ce`, HEAD turns/endprobe `303e82028936ecff8c1f0aa0588822cfece1d4ce` (stable; actual start governs `303e82028936ecff8c1f0aa0588822cfece1d4ce`).

## HEAD (start/end)

- HEAD start (headstart): `303e82028936ecff8c1f0aa0588822cfece1d4ce`
  (`logs/phase-health217-headstart.log`).
- HEAD prerun: `303e82028936ecff8c1f0aa0588822cfece1d4ce`.
- HEAD turns: 12 listed + substitute at `303e82028936ecff8c1f0aa0588822cfece1d4ce` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `303e82028936ecff8c1f0aa0588822cfece1d4ce` (stable through sweep turns).
- HEAD end: see `logs/phase-health217-seed.log`, `logs/phase-health217-cleanup.log`, `logs/phase-health217-test-health217.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `303e82028936ecff8c1f0aa0588822cfece1d4ce`.
- HEALTH216 HEAD start/prerun/turns/endprobe `303e82028936ecff8c1f0aa0588822cfece1d4ce` (HEALTH216 PASS6/ABSENT6); brief HEAD `303e82028936ecff8c1f0aa0588822cfece1d4ce` (actual start governs). Actual HEALTH217 start governs `303e82028936ecff8c1f0aa0588822cfece1d4ce` quoted for delta history.
- ABSENT-SKIP: 6 at turn — `scripts/test-push275.py`, `scripts/test-push276.py`, `scripts/test-phoneready41.py`, `scripts/test-release201.py`, `scripts/test-assets226.py`, `scripts/test-status180.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health217-test-shafix71-substitute.log`).
  `scripts/test-health216.py` PRESENT 4347 B at prerun/turn/endprobe; `HEALTH216-AUDIT.md` PRESENT 20683 B at prerun/endprobe;
  `scripts/test-health215.py` PRESENT 4166 B at prerun/turn/endprobe; `HEALTH215-AUDIT.md` PRESENT 19866 B at prerun/endprobe;
  `scripts/test-push275.py` ABSENT at prerun/turn/endprobe; `PUSH275-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push276.py` ABSENT at prerun/turn/endprobe; `PUSH276-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix89.py` PRESENT 5221 B at prerun/turn/endprobe; `SHAFIX89-AUDIT.md` PRESENT 7308 B at prerun/endprobe;
  `scripts/test-phoneready41.py` ABSENT at prerun/turn/endprobe; `PHONEREADY41-AUDIT.md` PRESENT 11980 B at prerun/endprobe;
  `scripts/test-hangsynth162.py` PRESENT 12999 B at prerun/turn/endprobe; `HANGSYNTH162-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release201.py` ABSENT at prerun/turn/endprobe; `RELEASE201-AUDIT.md` PRESENT 30041 B at prerun/endprobe;
  `scripts/test-assets226.py` ABSENT at prerun/turn/endprobe; `ASSETS226-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage237.py` PRESENT 4203 B at prerun/turn/endprobe; `TMPIMAGE237-AUDIT.md` PRESENT 21241 B at prerun/endprobe;
  `scripts/test-status180.py` ABSENT at prerun/turn/endprobe; `STATUS180-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health216.py | 0 | (none) | logs/phase-health217-test-health216.py.log |
 | scripts/test-health215.py | 0 | (none) | logs/phase-health217-test-health215.py.log |
 | scripts/test-push275.py | ABSENT-SKIP | (none) | logs/phase-health217-test-push275.py.log |
 | scripts/test-push276.py | ABSENT-SKIP | (none) | logs/phase-health217-test-push276.py.log |
 | scripts/test-shafix89.py | 0 | (none) | logs/phase-health217-test-shafix89.py.log |
 | scripts/test-phoneready41.py | ABSENT-SKIP | (none) | logs/phase-health217-test-phoneready41.py.log |
 | scripts/test-hangsynth162.py | 0 | (none) | logs/phase-health217-test-hangsynth162.py.log |
 | scripts/test-release201.py | ABSENT-SKIP | (none) | logs/phase-health217-test-release201.py.log |
 | scripts/test-assets226.py | ABSENT-SKIP | (none) | logs/phase-health217-test-assets226.py.log |
 | scripts/test-tmpimage237.py | 0 | (none) | logs/phase-health217-test-tmpimage237.py.log |
 | scripts/test-status180.py | ABSENT-SKIP | (none) | logs/phase-health217-test-status180.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health217-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health217-test-shafix71-substitute.log |

Per-log overall lines: health216 `PASS`;
health215 `PASS`;
push275 `ABSENT-SKIP scripts/test-push275.py absent at turn`;
push276 `ABSENT-SKIP scripts/test-push276.py absent at turn`;
shafix89 `PASS`;
phoneready41 `ABSENT-SKIP scripts/test-phoneready41.py absent at turn`;
hangsynth162 `RESULT PASS`;
release201 `ABSENT-SKIP scripts/test-release201.py absent at turn`;
assets226 `ABSENT-SKIP scripts/test-assets226.py absent at turn`;
tmpimage237 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status180 `ABSENT-SKIP scripts/test-status180.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push275 and push276 both ABSENT-SKIP; TRANSIENT-RACE count 0).
Historical token from HEALTH216 sweep (push274 PASS): `PASS remote-eq-HEAD remote=303e82028936ecff8c1f0aa0588822cfece1d4ce HEAD=303e82028936ecff8c1f0aa0588822cfece1d4ce COMMIT=303e82028936ecff8c1f0aa0588822cfece1d4ce`.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push275 ABSENT-SKIP, push276 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 6 — `scripts/test-push275.py`, `scripts/test-push276.py`, `scripts/test-phoneready41.py`, `scripts/test-release201.py`, `scripts/test-assets226.py`, `scripts/test-status180.py` absent at turn.
- `scripts/test-health216.py` — PASS rc0: script PRESENT 4347 B; `HEALTH216-AUDIT.md` PRESENT 20683 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health215.py` — PASS rc0: script PRESENT 4166 B; `HEALTH215-AUDIT.md` PRESENT 19866 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 10->9 rejected`.
- `scripts/test-push275.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH275-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push276.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH276-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix89.py` — PASS rc0: script PRESENT 5221 B; `SHAFIX89-AUDIT.md` PRESENT 7308 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok    live release195 PASS-live rc=0 PASS=True`, `ok    live status174 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270, actual start governs.
- `scripts/test-phoneready41.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PHONEREADY41-AUDIT.md` PRESENT 11980 B at prerun/endprobe.
- `scripts/test-hangsynth162.py` — PASS rc0: script PRESENT 12999 B at prerun/turn/endprobe; `HANGSYNTH162-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release201.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE201-AUDIT.md` PRESENT 30041 B at prerun/endprobe.
- `scripts/test-assets226.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS226-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage237.py` — PASS rc0: script PRESENT 4203 B at prerun/turn/endprobe; `TMPIMAGE237-AUDIT.md` PRESENT 21241 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status180.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS180-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS180 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status180.py` ABSENT at prerun/turn/endprobe; `STATUS180-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE201 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release201.py` ABSENT at prerun/turn/endprobe; `RELEASE201-AUDIT.md` PRESENT 30041 B at prerun/endprobe.
- HANGSYNTH162 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-hangsynth162.py` PRESENT 12999 B at prerun/turn/endprobe; `HANGSYNTH162-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS226 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets226.py` ABSENT at prerun/turn/endprobe; `ASSETS226-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE237 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-tmpimage237.py` PRESENT 4203 B at prerun/turn/endprobe; `TMPIMAGE237-AUDIT.md` PRESENT 21241 B at prerun/endprobe.
- PHONEREADY41 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-phoneready41.py` ABSENT at prerun/turn/endprobe; `PHONEREADY41-AUDIT.md` PRESENT 11980 B at prerun/endprobe.
- PUSH275 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push275.py` ABSENT at prerun/turn/endprobe; `PUSH275-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH276 listed here ABSENT-SKIP, successor push slot: `scripts/test-push276.py` ABSENT at prerun/turn/endprobe; `PUSH276-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS180/RELEASE201/HANGSYNTH162/ASSETS226/TMPIMAGE237/PHONEREADY41/PUSH275 — state above each (HEALTH216 HEAD 303e82028936ecff8c1f0aa0588822cfece1d4ce stable PASS6/ABSENT6; actual start governs `303e82028936ecff8c1f0aa0588822cfece1d4ce` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (6): scripts/test-push275.py, scripts/test-push276.py, scripts/test-phoneready41.py, scripts/test-release201.py, scripts/test-assets226.py, scripts/test-status180.py

## Delta vs HEALTH216 (PASS6/ABSENT6)

HEALTH216 counts: PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13. HEALTH217 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 6 → 6, FAIL-STATE 0 → 0,
ABSENT 6 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS6/ABSENT6
Full prior: PASS6/FAIL-STATE0/ABSENT6-push275,photorec39,hangsynth162,assets225,tmpimage237,status179
Full now: PASS6/FAIL-STATE0/ABSENT6-push275,push276,phoneready41,release201,assets226,status180
Compact: PASS6/FAIL-STATE0/ABSENT6-push275,photorec39,hangsynth162,assets225,tmpimage237,status179
Compact now: PASS6/FAIL-STATE0/ABSENT6-push275,push276,phoneready41,release201,assets226,status180

Overlap PASS→PASS both sweeps (exact scripts): `test-health215.py`, `test-shafix89.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health216.py` (predecessor harness).
ABSENT→PRESENT change: `test-hangsynth162.py` ABSENT HEALTH216 → PASS here, `test-tmpimage237.py` ABSENT HEALTH216 → PASS here.
Dropped from list here (PASS HEALTH216, no claim here): `test-health214.py`, `test-push274.py`, `test-release200.py`.
Successor slot changes here: `test-status180.py` (successor of status179 ABSENT HEALTH216 → ABSENT-SKIP here), `test-release201.py` (successor of release200 PASS HEALTH216 → ABSENT-SKIP here), `test-assets226.py` (successor of assets225 ABSENT HEALTH216 → ABSENT-SKIP here), `test-phoneready41.py` (new slot replacing photorec39 ABSENT HEALTH216 → ABSENT-SKIP here), `test-push276.py` (successor slot push275 ABSENT HEALTH216 → both push275/push276 ABSENT-SKIP here), `test-hangsynth162.py` (same slot ABSENT HEALTH216 → PASS here), `test-tmpimage237.py` (same slot ABSENT HEALTH216 → PASS here).
Not in this run list (in HEALTH216, no claim here): `test-health214.py`,
`test-push274.py`, `test-photorec39.py`, `test-release200.py`,
`test-assets225.py`, `test-status179.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): `test-push275.py`.
Newly listed ABSENT here (no HEALTH216 slot): `test-push276.py` ABSENT-SKIP here, `test-phoneready41.py` ABSENT-SKIP here, `test-release201.py` ABSENT-SKIP here (successor slot), `test-assets226.py` ABSENT-SKIP here (successor slot), `test-status180.py` ABSENT-SKIP here (successor slot).

In-flight state changes since HEALTH216: HEAD `303e82028936ecff8c1f0aa0588822cfece1d4ce` HEALTH216 start/prerun/turns/endprobe → `303e82028936ecff8c1f0aa0588822cfece1d4ce` HEALTH217 start/prerun/turns/endprobe (stable; actual start governs);
STATUS180 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
RELEASE201 successor slot → ABSENT-SKIP here (script ABSENT, audit PRESENT);
HANGSYNTH162 → PASS here (script PRESENT, audit ABSENT);
ASSETS226 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE237 → PASS here (script PRESENT, audit PRESENT);
PHONEREADY41 → ABSENT-SKIP here (script ABSENT, audit PRESENT);
PUSH275 ABSENT-SKIP here; PUSH276 ABSENT-SKIP here;
SHAFIX89 PASS rc0 here; HEALTH215/HEALTH216 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH216; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health217.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHA
  (`303e82028936ecff8c1f0aa0588822cfece1d4ce`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (6): scripts/test-push275.py, scripts/test-push276.py, scripts/test-phoneready41.py, scripts/test-release201.py, scripts/test-assets226.py, scripts/test-status180.py`,
  `PASS6/ABSENT6`, `PASS6/FAIL-STATE0/ABSENT6-push275,photorec39,hangsynth162,assets225,tmpimage237,status179`, `PASS6/FAIL-STATE0/ABSENT6-push275,push276,phoneready41,release201,assets226,status180`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=303e82028936ecff8c1f0aa0588822cfece1d4ce HEAD=303e82028936ecff8c1f0aa0588822cfece1d4ce COMMIT=303e82028936ecff8c1f0aa0588822cfece1d4ce`,
  `HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release195 PASS-live rc=0 PASS=True`,
  `ok    live status174 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push275.py absent at turn`,
  `ABSENT-SKIP scripts/test-push276.py absent at turn`,
  `ABSENT-SKIP scripts/test-phoneready41.py absent at turn`,
  `ABSENT-SKIP scripts/test-release201.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets226.py absent at turn`,
  `ABSENT-SKIP scripts/test-status180.py absent at turn`,
  `seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS180/RELEASE201/HANGSYNTH162/ASSETS226/TMPIMAGE237/PHONEREADY41/PUSH275`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status180.py`,
  `STATUS180-AUDIT.md`, `scripts/test-release201.py`, `RELEASE201-AUDIT.md`,
  `scripts/test-hangsynth162.py`, `HANGSYNTH162-AUDIT.md`,
  `scripts/test-assets226.py`, `ASSETS226-AUDIT.md`,
  `scripts/test-tmpimage237.py`, `TMPIMAGE237-AUDIT.md`,
  `scripts/test-phoneready41.py`, `PHONEREADY41-AUDIT.md`,
  `scripts/test-push275.py`, `PUSH275-AUDIT.md`,
  `scripts/test-push276.py`, `PUSH276-AUDIT.md`,
  `scripts/test-health216.py`, `HEALTH216-AUDIT.md`,
  `scripts/test-health215.py`, `HEALTH215-AUDIT.md`,
  `scripts/test-shafix89.py`, `SHAFIX89-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health217/` with count token
  flipped (`PASS: 6` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health217-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 6->5 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health217-test-health217.py.log`).

## Cleanup

Scratch `tmp/phase-health217/` removed at lane end, verified absent
(`logs/phase-health217-cleanup.log`).
Deliverables only: `HEALTH217-AUDIT.md`, `scripts/test-health217.py`,
`logs/phase-health217-*.log`.
