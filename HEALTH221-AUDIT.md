# HEALTH221-AUDIT — harness health snapshot #221 (health220, health219, push278, push279, shafix90, devsess42, hangsynth165, release204, assets230, tmpimage240, status181, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH221 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health221/`, removed at end).
Evidence: `logs/phase-health221-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (none this sweep).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push278 ABSENT-SKIP at turn,
push279 ABSENT-SKIP at turn, no push harness executed, no remote-eq-HEAD
line this sweep, no lag failure.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH221 in-flight state: brief states in-flight
STATUS181/RELEASE204/HANGSYNTH165/ASSETS230/TMPIMAGE240/DEVSESS42/PUSH278
(HEALTH220 HEAD 812d238c0b2a8b1291003bcd96236df9684fac51 stable PASS5/ABSENT7; actual start governs).
HEAD start/prerun `812d238c0b2a8b1291003bcd96236df9684fac51`, HEAD turns/endprobe `812d238c0b2a8b1291003bcd96236df9684fac51` (stable; actual start governs `812d238c0b2a8b1291003bcd96236df9684fac51`).

## HEAD (start/end)

- HEAD start (headstart): `812d238c0b2a8b1291003bcd96236df9684fac51`
  (`logs/phase-health221-headstart.log`).
- HEAD prerun: `812d238c0b2a8b1291003bcd96236df9684fac51`.
- HEAD turns: 12 listed + substitute at `812d238c0b2a8b1291003bcd96236df9684fac51` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `812d238c0b2a8b1291003bcd96236df9684fac51` (stable through sweep turns).
- HEAD end: see `logs/phase-health221-seed.log`, `logs/phase-health221-cleanup.log`, `logs/phase-health221-test-health221.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `812d238c0b2a8b1291003bcd96236df9684fac51`.
- HEALTH220 HEAD start `812d238c0b2a8b1291003bcd96236df9684fac51` → endprobe `812d238c0b2a8b1291003bcd96236df9684fac51` (HEALTH220 PASS5/ABSENT7); brief HEALTH221 context HEAD `812d238c0b2a8b1291003bcd96236df9684fac51` stable PASS5/ABSENT7 (actual start governs `812d238c0b2a8b1291003bcd96236df9684fac51`).
- ABSENT-SKIP: 6 at turn — `scripts/test-push278.py`, `scripts/test-push279.py`, `scripts/test-devsess42.py`, `scripts/test-hangsynth165.py`, `scripts/test-assets230.py`, `scripts/test-status181.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health221-test-shafix71-substitute.log`).
  `scripts/test-health220.py` PRESENT 4275 B at prerun/turn/endprobe; `HEALTH220-AUDIT.md` PRESENT 21810 B at prerun/endprobe;
  `scripts/test-health219.py` PRESENT 4069 B at prerun/turn/endprobe; `HEALTH219-AUDIT.md` PRESENT 20202 B at prerun/endprobe;
  `scripts/test-push278.py` ABSENT at prerun/turn/endprobe; `PUSH278-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push279.py` ABSENT at prerun/turn/endprobe; `PUSH279-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-devsess42.py` ABSENT at prerun/turn/endprobe; `DEVSESS42-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth165.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH165-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release204.py` PRESENT 15078 B at prerun/turn/endprobe; `RELEASE204-AUDIT.md` PRESENT 30692 B at prerun/endprobe;
  `scripts/test-assets230.py` ABSENT at prerun/turn/endprobe; `ASSETS230-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage240.py` PRESENT 4116 B at prerun/turn/endprobe; `TMPIMAGE240-AUDIT.md` PRESENT 20099 B at prerun/endprobe;
  `scripts/test-status181.py` ABSENT at prerun/turn/endprobe; `STATUS181-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health220.py | 0 | (none) | logs/phase-health221-test-health220.py.log |
 | scripts/test-health219.py | 0 | (none) | logs/phase-health221-test-health219.py.log |
 | scripts/test-push278.py | ABSENT-SKIP | (none) | logs/phase-health221-test-push278.py.log |
 | scripts/test-push279.py | ABSENT-SKIP | (none) | logs/phase-health221-test-push279.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health221-test-shafix90.py.log |
 | scripts/test-devsess42.py | ABSENT-SKIP | (none) | logs/phase-health221-test-devsess42.py.log |
 | scripts/test-hangsynth165.py | ABSENT-SKIP | (none) | logs/phase-health221-test-hangsynth165.py.log |
 | scripts/test-release204.py | 0 | (none) | logs/phase-health221-test-release204.py.log |
 | scripts/test-assets230.py | ABSENT-SKIP | (none) | logs/phase-health221-test-assets230.py.log |
 | scripts/test-tmpimage240.py | 0 | (none) | logs/phase-health221-test-tmpimage240.py.log |
 | scripts/test-status181.py | ABSENT-SKIP | (none) | logs/phase-health221-test-status181.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health221-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health221-test-shafix71-substitute.log |

Per-log overall lines: health220 `PASS`;
health219 `PASS`;
push278 `ABSENT-SKIP scripts/test-push278.py absent at turn`;
push279 `ABSENT-SKIP scripts/test-push279.py absent at turn`;
shafix90 `PASS`;
devsess42 `ABSENT-SKIP scripts/test-devsess42.py absent at turn`;
hangsynth165 `ABSENT-SKIP scripts/test-hangsynth165.py absent at turn`;
release204 `RESULT PASS`;
assets230 `ABSENT-SKIP scripts/test-assets230.py absent at turn`;
tmpimage240 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status181 `ABSENT-SKIP scripts/test-status181.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
No push harness executed this sweep (push278/push279 ABSENT-SKIP), so no remote-eq-HEAD line this sweep (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push278 ABSENT-SKIP, push279 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried (none).
- ABSENT: 6 — `scripts/test-push278.py`, `scripts/test-push279.py`, `scripts/test-devsess42.py`, `scripts/test-hangsynth165.py`, `scripts/test-assets230.py`, `scripts/test-status181.py` absent at turn.
- `scripts/test-health220.py` — PASS rc0: script PRESENT 4275 B; `HEALTH220-AUDIT.md` PRESENT 21810 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 5->4 rejected`.
- `scripts/test-health219.py` — PASS rc0: script PRESENT 4069 B; `HEALTH219-AUDIT.md` PRESENT 20202 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push278.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH278-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push279.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH279-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; audit landed after HEALTH219 turn; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276, actual start governs `812d238c0b2a8b1291003bcd96236df9684fac51`.
- `scripts/test-devsess42.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `DEVSESS42-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-hangsynth165.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH165-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release204.py` — PASS rc0: script PRESENT 15078 B at prerun/turn/endprobe; `RELEASE204-AUDIT.md` PRESENT 30692 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets230.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS230-AUDIT.md` ABSENT at prerun/endprobe.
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
- RELEASE204 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-release204.py` PRESENT 15078 B at prerun/turn/endprobe; `RELEASE204-AUDIT.md` PRESENT 30692 B at prerun/endprobe.
- HANGSYNTH165 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth165.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH165-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS230 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets230.py` ABSENT at prerun/turn/endprobe; `ASSETS230-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE240 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-tmpimage240.py` PRESENT 4116 B at prerun/turn/endprobe; `TMPIMAGE240-AUDIT.md` PRESENT 20099 B at prerun/endprobe.
- DEVSESS42 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-devsess42.py` ABSENT at prerun/turn/endprobe; `DEVSESS42-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH278 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push278.py` ABSENT at prerun/turn/endprobe; `PUSH278-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH279 listed here ABSENT-SKIP, successor push slot: `scripts/test-push279.py` ABSENT at prerun/turn/endprobe; `PUSH279-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS181/RELEASE204/HANGSYNTH165/ASSETS230/TMPIMAGE240/DEVSESS42/PUSH278 — state above each (HEALTH220 HEAD 812d238c0b2a8b1291003bcd96236df9684fac51 stable PASS5/ABSENT7; actual start governs `812d238c0b2a8b1291003bcd96236df9684fac51` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (6): scripts/test-push278.py, scripts/test-push279.py, scripts/test-devsess42.py, scripts/test-hangsynth165.py, scripts/test-assets230.py, scripts/test-status181.py

## Delta vs HEALTH220 (PASS5/ABSENT7)

HEALTH220 counts: PASS: 5, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 7, TOTAL: 13. HEALTH221 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 5 → 6, FAIL-STATE 0 → 0,
ABSENT 7 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS5/ABSENT7
Full prior: PASS5/FAIL-STATE0/ABSENT7-push277,push278,pitgate39,hangsynth165,release203,assets229,status181
Full now: PASS6/FAIL-STATE0/ABSENT6-push278,push279,devsess42,hangsynth165,assets230,status181
Compact prior: PASS5/FAIL-STATE0/ABSENT7-push277,push278,pitgate39,hangsynth165,release203,assets229,status181
Compact now: PASS6/FAIL-STATE0/ABSENT6-push278,push279,devsess42,hangsynth165,assets230,status181
Shorthand now: PASS6/ABSENT6

Overlap PASS→PASS both sweeps (exact scripts): `test-health219.py`, `test-shafix90.py`, `test-tmpimage240.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health220.py` (predecessor harness), `test-release204.py` (successor of release203 ABSENT-SKIP at turn HEALTH220 → PASS here).
Dropped from list here (PASS HEALTH220, no claim here): `test-health218.py`.
Successor slot changes here: `test-push279.py` (successor of push278 ABSENT HEALTH220 → ABSENT-SKIP here, push278 slot also ABSENT-SKIP here), `test-devsess42.py` (new slot → ABSENT-SKIP here), `test-release204.py` (successor of release203 ABSENT-SKIP at turn HEALTH220 → PASS here), `test-assets230.py` (successor of assets229 ABSENT HEALTH220 → ABSENT-SKIP here), `test-hangsynth165.py` (same slot ABSENT HEALTH220 → ABSENT-SKIP here), `test-status181.py` (same slot ABSENT HEALTH220 → ABSENT-SKIP here), `test-tmpimage240.py` (same slot PASS HEALTH220 → PASS here).
Not in this run list (in HEALTH220, no claim here): `test-health218.py`,
`test-push277.py`, `test-pitgate39.py`, `test-release203.py`,
`test-assets229.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): `test-push278.py`, `test-hangsynth165.py`, `test-status181.py`.
Newly listed ABSENT here (successor/new slots): `test-push279.py` ABSENT-SKIP here (successor slot), `test-devsess42.py` ABSENT-SKIP here (new slot), `test-assets230.py` ABSENT-SKIP here (successor slot).
Dropped ABSENT here (no claim here): `test-push277.py`, `test-pitgate39.py`, `test-release203.py`, `test-assets229.py` ABSENT HEALTH220 → not listed here.

In-flight state changes since HEALTH220: HEAD `812d238c0b2a8b1291003bcd96236df9684fac51` HEALTH220 start/endprobe → `812d238c0b2a8b1291003bcd96236df9684fac51` HEALTH221 start/prerun/turns/endprobe (stable; actual start governs);
STATUS181 → ABSENT-SKIP here (script ABSENT, audit ABSENT);
RELEASE204 successor slot → PASS here (script PRESENT 15078 B, audit PRESENT 30692 B);
HANGSYNTH165 → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS230 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE240 → PASS here (script PRESENT, audit PRESENT);
DEVSESS42 new slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
PUSH278 → ABSENT-SKIP here; PUSH279 ABSENT-SKIP here;
SHAFIX90 PASS rc0 here; HEALTH219/HEALTH220 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH220; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health221.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHA
  (`812d238c0b2a8b1291003bcd96236df9684fac51`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (6): scripts/test-push278.py, scripts/test-push279.py, scripts/test-devsess42.py, scripts/test-hangsynth165.py, scripts/test-assets230.py, scripts/test-status181.py`,
  `PASS5/ABSENT7`, `PASS6/ABSENT6`, `PASS5/FAIL-STATE0/ABSENT7-push277,push278,pitgate39,hangsynth165,release203,assets229,status181`, `PASS6/FAIL-STATE0/ABSENT6-push278,push279,devsess42,hangsynth165,assets230,status181`,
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
  `ABSENT-SKIP scripts/test-push278.py absent at turn`,
  `ABSENT-SKIP scripts/test-push279.py absent at turn`,
  `ABSENT-SKIP scripts/test-devsess42.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth165.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets230.py absent at turn`,
  `ABSENT-SKIP scripts/test-status181.py absent at turn`,
  `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS181/RELEASE204/HANGSYNTH165/ASSETS230/TMPIMAGE240/DEVSESS42/PUSH278`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status181.py`,
  `STATUS181-AUDIT.md`, `scripts/test-release204.py`, `RELEASE204-AUDIT.md`,
  `scripts/test-hangsynth165.py`, `HANGSYNTH165-AUDIT.md`,
  `scripts/test-assets230.py`, `ASSETS230-AUDIT.md`,
  `scripts/test-tmpimage240.py`, `TMPIMAGE240-AUDIT.md`,
  `scripts/test-devsess42.py`, `DEVSESS42-AUDIT.md`,
  `scripts/test-push278.py`, `PUSH278-AUDIT.md`,
  `scripts/test-push279.py`, `PUSH279-AUDIT.md`,
  `scripts/test-health220.py`, `HEALTH220-AUDIT.md`,
  `scripts/test-health219.py`, `HEALTH219-AUDIT.md`,
  `scripts/test-shafix90.py`, `SHAFIX90-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health221/` with count token
  flipped (`PASS: 6` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health221-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 6->5 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health221-test-health221.py.log`).

## Cleanup

Scratch `tmp/phase-health221/` removed at lane end, verified absent
(`logs/phase-health221-cleanup.log`).
Deliverables only: `HEALTH221-AUDIT.md`, `scripts/test-health221.py`,
`logs/phase-health221-*.log`.
