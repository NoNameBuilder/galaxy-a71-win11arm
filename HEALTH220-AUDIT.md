# HEALTH220-AUDIT — harness health snapshot #220 (health219, health218, push277, push278, shafix90, pitgate39, hangsynth165, release203, assets229, tmpimage240, status181, safety1; 12 listed, 5 executed PASS listed, 0 executed FAIL listed, 7 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH220 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health220/`, removed at end).
Evidence: `logs/phase-health220-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (none this sweep).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push277 ABSENT-SKIP at turn,
push278 ABSENT-SKIP at turn, no push harness executed, no remote-eq-HEAD
line this sweep, no lag failure.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH220 in-flight state: brief states in-flight
STATUS181/RELEASE203/HANGSYNTH165/ASSETS229/TMPIMAGE240/PITGATE39/PUSH277
(HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now, audit landed after HEALTH219 turn; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276; actual start governs).
HEAD start/prerun `812d238c0b2a8b1291003bcd96236df9684fac51`, HEAD turns/endprobe `812d238c0b2a8b1291003bcd96236df9684fac51` (stable; actual start governs `812d238c0b2a8b1291003bcd96236df9684fac51`).

## HEAD (start/end)

- HEAD start (headstart): `812d238c0b2a8b1291003bcd96236df9684fac51`
  (`logs/phase-health220-headstart.log`).
- HEAD prerun: `812d238c0b2a8b1291003bcd96236df9684fac51`.
- HEAD turns: 12 listed + substitute at `812d238c0b2a8b1291003bcd96236df9684fac51` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `812d238c0b2a8b1291003bcd96236df9684fac51` (stable through sweep turns).
- HEAD end: see `logs/phase-health220-seed.log`, `logs/phase-health220-cleanup.log`, `logs/phase-health220-test-health220.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `812d238c0b2a8b1291003bcd96236df9684fac51`.
- HEALTH219 HEAD start `b87a07d649c86db12d5c660d68a6fdccafe02101` → endprobe `b87a07d649c86db12d5c660d68a6fdccafe02101` (HEALTH219 PASS6/FAIL-STATE1/ABSENT5); brief HEALTH220 context HEAD `a46b3071d168a57264537c157d3ee805ef354f69` PUSH276 (actual start governs `812d238c0b2a8b1291003bcd96236df9684fac51`).
- ABSENT-SKIP: 7 at turn — `scripts/test-push277.py`, `scripts/test-push278.py`, `scripts/test-pitgate39.py`, `scripts/test-hangsynth165.py`, `scripts/test-release203.py`, `scripts/test-assets229.py`, `scripts/test-status181.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health220-test-shafix71-substitute.log`).
  `scripts/test-health219.py` PRESENT 4069 B at prerun/turn/endprobe; `HEALTH219-AUDIT.md` PRESENT 20202 B at prerun/endprobe;
  `scripts/test-health218.py` PRESENT 4224 B at prerun/turn/endprobe; `HEALTH218-AUDIT.md` PRESENT 20170 B at prerun/endprobe;
  `scripts/test-push277.py` ABSENT at prerun/turn/endprobe; `PUSH277-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push278.py` ABSENT at prerun/turn/endprobe; `PUSH278-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-pitgate39.py` ABSENT at prerun/turn, PRESENT 8113 B at endprobe; `PITGATE39-AUDIT.md` PRESENT 9517 B at endprobe;
  `scripts/test-hangsynth165.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH165-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release203.py` ABSENT at prerun/turn, PRESENT 15979 B at endprobe; `RELEASE203-AUDIT.md` PRESENT 34131 B at endprobe;
  `scripts/test-assets229.py` ABSENT at prerun/turn/endprobe; `ASSETS229-AUDIT.md` PRESENT 33898 B at endprobe;
  `scripts/test-tmpimage240.py` PRESENT 4116 B at prerun/turn/endprobe; `TMPIMAGE240-AUDIT.md` PRESENT 20099 B at prerun/endprobe;
  `scripts/test-status181.py` ABSENT at prerun/turn/endprobe; `STATUS181-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 7 ABSENT-SKIP at turn, 1 substitute extra; 5 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health219.py | 0 | (none) | logs/phase-health220-test-health219.py.log |
 | scripts/test-health218.py | 0 | (none) | logs/phase-health220-test-health218.py.log |
 | scripts/test-push277.py | ABSENT-SKIP | (none) | logs/phase-health220-test-push277.py.log |
 | scripts/test-push278.py | ABSENT-SKIP | (none) | logs/phase-health220-test-push278.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health220-test-shafix90.py.log |
 | scripts/test-pitgate39.py | ABSENT-SKIP | (none) | logs/phase-health220-test-pitgate39.py.log |
 | scripts/test-hangsynth165.py | ABSENT-SKIP | (none) | logs/phase-health220-test-hangsynth165.py.log |
 | scripts/test-release203.py | ABSENT-SKIP | (none) | logs/phase-health220-test-release203.py.log |
 | scripts/test-assets229.py | ABSENT-SKIP | (none) | logs/phase-health220-test-assets229.py.log |
 | scripts/test-tmpimage240.py | 0 | (none) | logs/phase-health220-test-tmpimage240.py.log |
 | scripts/test-status181.py | ABSENT-SKIP | (none) | logs/phase-health220-test-status181.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health220-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health220-test-shafix71-substitute.log |

Per-log overall lines: health219 `PASS`;
health218 `PASS`;
push277 `ABSENT-SKIP scripts/test-push277.py absent at turn`;
push278 `ABSENT-SKIP scripts/test-push278.py absent at turn`;
shafix90 `PASS`;
pitgate39 `ABSENT-SKIP scripts/test-pitgate39.py absent at turn`;
hangsynth165 `ABSENT-SKIP scripts/test-hangsynth165.py absent at turn`;
release203 `ABSENT-SKIP scripts/test-release203.py absent at turn`;
assets229 `ABSENT-SKIP scripts/test-assets229.py absent at turn`;
tmpimage240 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status181 `ABSENT-SKIP scripts/test-status181.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
No push harness executed this sweep (push277/push278 ABSENT-SKIP), so no remote-eq-HEAD line this sweep (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push277 ABSENT-SKIP, push278 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried (none).
- ABSENT: 7 — `scripts/test-push277.py`, `scripts/test-push278.py`, `scripts/test-pitgate39.py`, `scripts/test-hangsynth165.py`, `scripts/test-release203.py`, `scripts/test-assets229.py`, `scripts/test-status181.py` absent at turn.
- `scripts/test-health219.py` — PASS rc0: script PRESENT 4069 B; `HEALTH219-AUDIT.md` PRESENT 20202 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health218.py` — PASS rc0: script PRESENT 4224 B; `HEALTH218-AUDIT.md` PRESENT 20170 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-push277.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH277-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push278.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH278-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; audit landed after HEALTH219 turn; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276, actual start governs `812d238c0b2a8b1291003bcd96236df9684fac51`.
- `scripts/test-pitgate39.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 8113 B at endprobe; `PITGATE39-AUDIT.md` PRESENT 9517 B at endprobe (landed mid-sweep after its turn; ABSENT-SKIP at turn governs count).
- `scripts/test-hangsynth165.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH165-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release203.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 15979 B at endprobe; `RELEASE203-AUDIT.md` PRESENT 34131 B at endprobe (landed mid-sweep after its turn; ABSENT-SKIP at turn governs count).
- `scripts/test-assets229.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn/endprobe; `ASSETS229-AUDIT.md` PRESENT 33898 B at endprobe.
- `scripts/test-tmpimage240.py` — PASS rc0: script PRESENT 4116 B at prerun/turn/endprobe; `TMPIMAGE240-AUDIT.md` PRESENT 20099 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status181.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS181-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS181 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status181.py` ABSENT at prerun/turn/endprobe; `STATUS181-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE203 — in flight per brief, listed here ABSENT-SKIP at turn (PRESENT endprobe):
  `scripts/test-release203.py` ABSENT at prerun/turn, PRESENT 15979 B at endprobe; `RELEASE203-AUDIT.md` PRESENT 34131 B at endprobe.
- HANGSYNTH165 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth165.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH165-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS229 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets229.py` ABSENT at prerun/turn/endprobe; `ASSETS229-AUDIT.md` PRESENT 33898 B at endprobe.
- TMPIMAGE240 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-tmpimage240.py` PRESENT 4116 B at prerun/turn/endprobe; `TMPIMAGE240-AUDIT.md` PRESENT 20099 B at prerun/endprobe.
- PITGATE39 — in flight per brief, listed here ABSENT-SKIP at turn (PRESENT endprobe):
  `scripts/test-pitgate39.py` ABSENT at prerun/turn, PRESENT 8113 B at endprobe; `PITGATE39-AUDIT.md` PRESENT 9517 B at endprobe.
- PUSH277 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push277.py` ABSENT at prerun/turn/endprobe; `PUSH277-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH278 listed here ABSENT-SKIP, successor push slot: `scripts/test-push278.py` ABSENT at prerun/turn/endprobe; `PUSH278-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS181/RELEASE203/HANGSYNTH165/ASSETS229/TMPIMAGE240/PITGATE39/PUSH277 — state above each (HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276; actual start governs `812d238c0b2a8b1291003bcd96236df9684fac51` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 5
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 7
- TOTAL: 13

TOTAL 13 = 12 listed (5 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 7 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
5 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 5 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 7 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)
FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (7): scripts/test-push277.py, scripts/test-push278.py, scripts/test-pitgate39.py, scripts/test-hangsynth165.py, scripts/test-release203.py, scripts/test-assets229.py, scripts/test-status181.py

## Delta vs HEALTH219 (PASS6 FAIL-STATE1 hangsynth163 ABSENT5)

HEALTH219 counts: PASS: 6, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH220 counts:
PASS: 5, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 7, TOTAL: 13. PASS count 6 → 5, FAIL-STATE 1 → 0,
ABSENT 5 → 7, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS6/FAIL-STATE1/ABSENT5
Full prior: PASS6/FAIL-STATE1/ABSENT5-push276,push277,stocksess42,release202,tmpimage239
Full now: PASS5/FAIL-STATE0/ABSENT7-push277,push278,pitgate39,hangsynth165,release203,assets229,status181
Compact prior: PASS6/FAIL-STATE1/ABSENT5-push276,push277,stocksess42,release202,tmpimage239
Compact now: PASS5/FAIL-STATE0/ABSENT7-push277,push278,pitgate39,hangsynth165,release203,assets229,status181
Shorthand now: PASS5/ABSENT7

Overlap PASS→PASS both sweeps (exact scripts): `test-health218.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health219.py` (predecessor harness), `test-shafix90.py` (successor of shafix89 PASS HEALTH219), `test-tmpimage240.py` (successor of tmpimage239 ABSENT HEALTH219 → PASS here).
Dropped from list here (PASS HEALTH219, no claim here): `test-health217.py`, `test-shafix89.py`, `test-assets227.py`, `test-status180.py`.
FAIL-STATE→absent successor change: `test-hangsynth163.py` FAIL-STATE HEALTH219 → successor `test-hangsynth165.py` ABSENT-SKIP here; HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now, audit landed after HEALTH219 turn.
Successor slot changes here: `test-shafix90.py` (successor of shafix89 PASS HEALTH219 → PASS here), `test-pitgate39.py` (new slot → ABSENT-SKIP at turn, PRESENT endprobe), `test-hangsynth165.py` (successor of hangsynth163 FAIL-STATE HEALTH219 → ABSENT-SKIP here), `test-release203.py` (successor of release202 ABSENT HEALTH219 → ABSENT-SKIP at turn, PRESENT endprobe), `test-assets229.py` (successor of assets227 PASS HEALTH219 → ABSENT-SKIP here), `test-tmpimage240.py` (successor of tmpimage239 ABSENT HEALTH219 → PASS here), `test-status181.py` (successor of status180 PASS HEALTH219 → ABSENT-SKIP here), `test-push277.py` (same slot ABSENT HEALTH219 → ABSENT-SKIP here), `test-push278.py` (new successor push slot → ABSENT-SKIP here).
Not in this run list (in HEALTH219, no claim here): `test-health217.py`,
`test-push276.py`, `test-shafix89.py`, `test-stocksess42.py`,
`test-hangsynth163.py`, `test-release202.py`, `test-assets227.py`,
`test-tmpimage239.py`, `test-status180.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): `test-push277.py`.
Newly listed ABSENT here (successor/new slots): `test-push278.py` ABSENT-SKIP here (successor slot), `test-pitgate39.py` ABSENT-SKIP at turn here (new slot, PRESENT endprobe), `test-hangsynth165.py` ABSENT-SKIP here (successor slot), `test-release203.py` ABSENT-SKIP at turn here (successor slot, PRESENT endprobe), `test-assets229.py` ABSENT-SKIP here (successor slot), `test-status181.py` ABSENT-SKIP here (successor slot).

In-flight state changes since HEALTH219: HEAD `b87a07d649c86db12d5c660d68a6fdccafe02101` HEALTH219 start/endprobe → `812d238c0b2a8b1291003bcd96236df9684fac51` HEALTH220 start/prerun/turns/endprobe (stable; actual start governs; brief context HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276);
STATUS181 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
RELEASE203 successor slot → ABSENT-SKIP at turn here (script PRESENT endprobe, audit PRESENT endprobe);
HANGSYNTH165 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT); HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now;
ASSETS229 successor slot → ABSENT-SKIP here (script ABSENT, audit PRESENT);
TMPIMAGE240 successor slot → PASS here (script PRESENT, audit PRESENT);
PITGATE39 new slot → ABSENT-SKIP at turn here (script PRESENT endprobe, audit PRESENT endprobe);
PUSH277 → ABSENT-SKIP here; PUSH278 ABSENT-SKIP here;
SHAFIX90 PASS rc0 here; HEALTH218/HEALTH219 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 1 FAIL-STATE HEALTH219 (`scripts/test-hangsynth163.py` rc1, reclassified TRANSIENT-RACE per SHAFIX90 rc0 now); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health220.py` (stdlib): asserts count tokens
  (`PASS: 5`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 7`, `TOTAL: 13`), HEAD SHA
  (`812d238c0b2a8b1291003bcd96236df9684fac51`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (7): scripts/test-push277.py, scripts/test-push278.py, scripts/test-pitgate39.py, scripts/test-hangsynth165.py, scripts/test-release203.py, scripts/test-assets229.py, scripts/test-status181.py`,
  `PASS6/FAIL-STATE1/ABSENT5`, `PASS5/ABSENT7`, `PASS6/FAIL-STATE1/ABSENT5-push276,push277,stocksess42,release202,tmpimage239`, `PASS5/FAIL-STATE0/ABSENT7-push277,push278,pitgate39,hangsynth165,release203,assets229,status181`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now`,
  `a46b3071d168a57264537c157d3ee805ef354f69`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `live hangsynth163 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push277.py absent at turn`,
  `ABSENT-SKIP scripts/test-push278.py absent at turn`,
  `ABSENT-SKIP scripts/test-pitgate39.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth165.py absent at turn`,
  `ABSENT-SKIP scripts/test-release203.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets229.py absent at turn`,
  `ABSENT-SKIP scripts/test-status181.py absent at turn`,
  `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS181/RELEASE203/HANGSYNTH165/ASSETS229/TMPIMAGE240/PITGATE39/PUSH277`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status181.py`,
  `STATUS181-AUDIT.md`, `scripts/test-release203.py`, `RELEASE203-AUDIT.md`,
  `scripts/test-hangsynth165.py`, `HANGSYNTH165-AUDIT.md`,
  `scripts/test-assets229.py`, `ASSETS229-AUDIT.md`,
  `scripts/test-tmpimage240.py`, `TMPIMAGE240-AUDIT.md`,
  `scripts/test-pitgate39.py`, `PITGATE39-AUDIT.md`,
  `scripts/test-push277.py`, `PUSH277-AUDIT.md`,
  `scripts/test-push278.py`, `PUSH278-AUDIT.md`,
  `scripts/test-health219.py`, `HEALTH219-AUDIT.md`,
  `scripts/test-health218.py`, `HEALTH218-AUDIT.md`,
  `scripts/test-shafix90.py`, `SHAFIX90-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health220/` with count token
  flipped (`PASS: 5` → `PASS: 4`) must FAIL rc1
  (`logs/phase-health220-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 5->4 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health220-test-health220.py.log`).

## Cleanup

Scratch `tmp/phase-health220/` removed at lane end, verified absent
(`logs/phase-health220-cleanup.log`).
Deliverables only: `HEALTH220-AUDIT.md`, `scripts/test-health220.py`,
`logs/phase-health220-*.log`.
