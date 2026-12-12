# HEALTH222-AUDIT — harness health snapshot #222 (health221, health220, push278, push279, shafix90, devsess42, hangsynth165, release205, assets231, tmpimage241, status181, safety1; 12 listed, 11 executed PASS listed, 0 executed FAIL listed, 1 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH222 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health222/`, removed at end).
Evidence: `logs/phase-health222-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (none this sweep).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push278 executed PASS rc0 this
sweep, remote-eq-HEAD equal `PASS remote-eq-HEAD remote=8b5323cad066a27b19a7bdfde76b8de566e48cd6 HEAD=8b5323cad066a27b19a7bdfde76b8de566e48cd6 COMMIT=8b5323cad066a27b19a7bdfde76b8de566e48cd6`
(`logs/phase-health222-test-push278.py.log`), no lag failure; push279 ABSENT-SKIP at turn.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH222 in-flight state: brief states in-flight
STATUS181/RELEASE205/HANGSYNTH165/ASSETS231/TMPIMAGE241/DEVSESS42/PUSH278
(HEALTH221 HEAD 812d238c0b2a8b1291003bcd96236df9684fac51 stable PASS6/ABSENT6; actual start governs).
HEAD first-observed `812d238c0b2a8b1291003bcd96236df9684fac51`, HEAD headstart/prerun `8b5323cad066a27b19a7bdfde76b8de566e48cd6`, HEAD turns/endprobe `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (actual start governs `8b5323cad066a27b19a7bdfde76b8de566e48cd6` headstart; first-observed pre-headstart `812d238c0b2a8b1291003bcd96236df9684fac51` parent of `8b5323cad066a27b19a7bdfde76b8de566e48cd6` per push278 log `PASS commit-parent 812d238c0b2a`).

## HEAD (start/end)

- HEAD start (first-observed, pre-headstart): `812d238c0b2a8b1291003bcd96236df9684fac51`
- HEAD start (headstart): `8b5323cad066a27b19a7bdfde76b8de566e48cd6`
  (`logs/phase-health222-headstart.log`).
- HEAD prerun: `8b5323cad066a27b19a7bdfde76b8de566e48cd6`.
- HEAD turns: 12 listed + substitute at `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (stable through sweep turns).
- HEAD end: see `logs/phase-health222-seed.log`, `logs/phase-health222-cleanup.log`, `logs/phase-health222-test-health222.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `8b5323cad066a27b19a7bdfde76b8de566e48cd6`.
- HEALTH221 HEAD start `812d238c0b2a8b1291003bcd96236df9684fac51` → endprobe `812d238c0b2a8b1291003bcd96236df9684fac51` (HEALTH221 PASS6/ABSENT6); brief HEALTH222 context HEAD `812d238c0b2a8b1291003bcd96236df9684fac51` stable PASS6/ABSENT6 (actual start governs `8b5323cad066a27b19a7bdfde76b8de566e48cd6`).
- ABSENT-SKIP: 1 at turn — `scripts/test-push279.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health222-test-shafix71-substitute.log`).
  `scripts/test-health221.py` PRESENT 4130 B at prerun/turn/endprobe; `HEALTH221-AUDIT.md` PRESENT 20204 B at prerun/endprobe;
  `scripts/test-health220.py` PRESENT 4275 B at prerun/turn/endprobe; `HEALTH220-AUDIT.md` PRESENT 21810 B at prerun/endprobe;
  `scripts/test-push278.py` ABSENT at prerun, PRESENT 10394 B at turn/endprobe (landed mid-sweep by concurrent lane, not this lane); `PUSH278-AUDIT.md` ABSENT at prerun, PRESENT 4223 B at endprobe;
  `scripts/test-push279.py` ABSENT at prerun/turn/endprobe; `PUSH279-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-devsess42.py` PRESENT 6940 B at prerun/turn/endprobe; `DEVSESS42-AUDIT.md` PRESENT 20015 B at prerun/endprobe;
  `scripts/test-hangsynth165.py` PRESENT 14325 B at prerun/turn/endprobe; `HANGSYNTH165-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release205.py` ABSENT at prerun, PRESENT 14760 B at turn/endprobe (landed mid-sweep by concurrent lane, not this lane); `RELEASE205-AUDIT.md` ABSENT at prerun, PRESENT 30578 B at endprobe;
  `scripts/test-assets231.py` ABSENT at prerun, PRESENT 18740 B at turn/endprobe (landed mid-sweep by concurrent lane, not this lane); `ASSETS231-AUDIT.md` ABSENT at prerun, PRESENT 34723 B at endprobe;
  `scripts/test-tmpimage241.py` ABSENT at prerun, PRESENT 4169 B at turn/endprobe (landed mid-sweep by concurrent lane, not this lane); `TMPIMAGE241-AUDIT.md` ABSENT at prerun, PRESENT 20139 B at endprobe;
  `scripts/test-status181.py` ABSENT at prerun, PRESENT 19625 B at turn/endprobe (landed mid-sweep by concurrent lane, not this lane); `STATUS181-AUDIT.md` PRESENT 60731 B at prerun, PRESENT 61197 B at endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 1 ABSENT-SKIP at turn, 1 substitute extra; 11 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health221.py | 0 | (none) | logs/phase-health222-test-health221.py.log |
 | scripts/test-health220.py | 0 | (none) | logs/phase-health222-test-health220.py.log |
 | scripts/test-push278.py | 0 | (none) | logs/phase-health222-test-push278.py.log |
 | scripts/test-push279.py | ABSENT-SKIP | (none) | logs/phase-health222-test-push279.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health222-test-shafix90.py.log |
 | scripts/test-devsess42.py | 0 | (none) | logs/phase-health222-test-devsess42.py.log |
 | scripts/test-hangsynth165.py | 0 | (none) | logs/phase-health222-test-hangsynth165.py.log |
 | scripts/test-release205.py | 0 | (none) | logs/phase-health222-test-release205.py.log |
 | scripts/test-assets231.py | 0 | (none) | logs/phase-health222-test-assets231.py.log |
 | scripts/test-tmpimage241.py | 0 | (none) | logs/phase-health222-test-tmpimage241.py.log |
 | scripts/test-status181.py | 0 | (none) | logs/phase-health222-test-status181.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health222-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health222-test-shafix71-substitute.log |

Per-log overall lines: health221 `PASS`;
health220 `PASS`;
push278 `OVERALL PASS (0 fail)`;
push279 `ABSENT-SKIP scripts/test-push279.py absent at turn`;
shafix90 `PASS`;
devsess42 `RESULT PASS: 0 failure(s), 101 checks`;
hangsynth165 `RESULT PASS`;
release205 `RESULT PASS`;
assets231 `RESULT PASS`;
tmpimage241 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status181 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push278 executed PASS rc0 with remote-eq-HEAD equal this sweep (TRANSIENT-RACE count 0): `PASS remote-eq-HEAD remote=8b5323cad066a27b19a7bdfde76b8de566e48cd6 HEAD=8b5323cad066a27b19a7bdfde76b8de566e48cd6 COMMIT=8b5323cad066a27b19a7bdfde76b8de566e48cd6`.

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push278 PASS remote-eq-HEAD equal, push279 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried (none).
- ABSENT: 1 — `scripts/test-push279.py` absent at turn.
- `scripts/test-health221.py` — PASS rc0: script PRESENT 4130 B; `HEALTH221-AUDIT.md` PRESENT 20204 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-health220.py` — PASS rc0: script PRESENT 4275 B; `HEALTH220-AUDIT.md` PRESENT 21810 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 5->4 rejected`.
- `scripts/test-push278.py` — PASS rc0: script ABSENT at prerun, PRESENT 10394 B at turn/endprobe (landed mid-sweep by concurrent lane); `PUSH278-AUDIT.md` ABSENT at prerun, PRESENT 4223 B at endprobe; `OVERALL PASS (0 fail)`; remote-eq-HEAD line verbatim `PASS remote-eq-HEAD remote=8b5323cad066a27b19a7bdfde76b8de566e48cd6 HEAD=8b5323cad066a27b19a7bdfde76b8de566e48cd6 COMMIT=8b5323cad066a27b19a7bdfde76b8de566e48cd6`.
- `scripts/test-push279.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH279-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; audit landed after HEALTH219 turn; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276, actual start governs `8b5323cad066a27b19a7bdfde76b8de566e48cd6`.
- `scripts/test-devsess42.py` — PASS rc0: script PRESENT 6940 B at prerun/turn/endprobe; `DEVSESS42-AUDIT.md` PRESENT 20015 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 101 checks`.
- `scripts/test-hangsynth165.py` — PASS rc0: script PRESENT 14325 B at prerun/turn/endprobe; `HANGSYNTH165-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release205.py` — PASS rc0: script ABSENT at prerun, PRESENT 14760 B at turn/endprobe (landed mid-sweep by concurrent lane); `RELEASE205-AUDIT.md` ABSENT at prerun, PRESENT 30578 B at endprobe; overall `RESULT PASS`.
- `scripts/test-assets231.py` — PASS rc0: script ABSENT at prerun, PRESENT 18740 B at turn/endprobe (landed mid-sweep by concurrent lane); `ASSETS231-AUDIT.md` ABSENT at prerun, PRESENT 34723 B at endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage241.py` — PASS rc0: script ABSENT at prerun, PRESENT 4169 B at turn/endprobe (landed mid-sweep by concurrent lane); `TMPIMAGE241-AUDIT.md` ABSENT at prerun, PRESENT 20139 B at endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status181.py` — PASS rc0: script ABSENT at prerun, PRESENT 19625 B at turn/endprobe (landed mid-sweep by concurrent lane); `STATUS181-AUDIT.md` PRESENT 60731 B at prerun, PRESENT 61197 B at endprobe; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS181 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-status181.py` ABSENT at prerun, PRESENT 19625 B at turn/endprobe; `STATUS181-AUDIT.md` PRESENT 60731 B at prerun, PRESENT 61197 B at endprobe.
- RELEASE205 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-release205.py` ABSENT at prerun, PRESENT 14760 B at turn/endprobe; `RELEASE205-AUDIT.md` ABSENT at prerun, PRESENT 30578 B at endprobe.
- HANGSYNTH165 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-hangsynth165.py` PRESENT 14325 B at prerun/turn/endprobe; `HANGSYNTH165-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS231 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-assets231.py` ABSENT at prerun, PRESENT 18740 B at turn/endprobe; `ASSETS231-AUDIT.md` ABSENT at prerun, PRESENT 34723 B at endprobe.
- TMPIMAGE241 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-tmpimage241.py` ABSENT at prerun, PRESENT 4169 B at turn/endprobe; `TMPIMAGE241-AUDIT.md` ABSENT at prerun, PRESENT 20139 B at endprobe.
- DEVSESS42 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-devsess42.py` PRESENT 6940 B at prerun/turn/endprobe; `DEVSESS42-AUDIT.md` PRESENT 20015 B at prerun/endprobe.
- PUSH278 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-push278.py` ABSENT at prerun, PRESENT 10394 B at turn/endprobe; `PUSH278-AUDIT.md` ABSENT at prerun, PRESENT 4223 B at endprobe.
  PUSH279 listed here ABSENT-SKIP, successor push slot: `scripts/test-push279.py` ABSENT at prerun/turn/endprobe; `PUSH279-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS181/RELEASE205/HANGSYNTH165/ASSETS231/TMPIMAGE241/DEVSESS42/PUSH278 — state above each (HEALTH221 HEAD 812d238c0b2a8b1291003bcd96236df9684fac51 stable PASS6/ABSENT6; actual start governs `8b5323cad066a27b19a7bdfde76b8de566e48cd6` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 11
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 listed (11 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 1 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
11 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 11 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)
FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (1): scripts/test-push279.py

## Delta vs HEALTH221 (PASS6/ABSENT6)

HEALTH221 counts: PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13. HEALTH222 counts:
PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 1, TOTAL: 13. PASS count 6 → 11, FAIL-STATE 0 → 0,
ABSENT 6 → 1, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS6/ABSENT6
Full prior: PASS6/FAIL-STATE0/ABSENT6-push278,push279,devsess42,hangsynth165,assets230,status181
Full now: PASS11/FAIL-STATE0/ABSENT1-push279
Compact prior: PASS6/FAIL-STATE0/ABSENT6-push278,push279,devsess42,hangsynth165,assets230,status181
Compact now: PASS11/FAIL-STATE0/ABSENT1-push279
Shorthand now: PASS11/ABSENT1

Overlap PASS→PASS both sweeps (exact scripts): `test-health220.py`, `test-shafix90.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health221.py` (predecessor harness), `test-push278.py` (ABSENT HEALTH221 → PASS here), `test-devsess42.py` (ABSENT HEALTH221 → PASS here), `test-hangsynth165.py` (ABSENT HEALTH221 → PASS here), `test-release205.py` (successor of release204 PASS HEALTH221 → PASS here), `test-assets231.py` (successor of assets230 ABSENT HEALTH221 → PASS here), `test-tmpimage241.py` (successor of tmpimage240 PASS HEALTH221 → PASS here), `test-status181.py` (ABSENT HEALTH221 → PASS here).
Dropped from list here (PASS HEALTH221, no claim here): `test-health219.py`.
Successor slot changes here: `test-push279.py` (same slot ABSENT HEALTH221 → ABSENT-SKIP here, push278 slot ABSENT HEALTH221 → PASS here), `test-devsess42.py` (same slot ABSENT HEALTH221 → PASS here), `test-release205.py` (successor of release204 PASS HEALTH221 → PASS here), `test-assets231.py` (successor of assets230 ABSENT HEALTH221 → PASS here), `test-hangsynth165.py` (same slot ABSENT HEALTH221 → PASS here), `test-status181.py` (same slot ABSENT HEALTH221 → PASS here), `test-tmpimage241.py` (successor of tmpimage240 PASS HEALTH221 → PASS here).
Not in this run list (in HEALTH221, no claim here): `test-health219.py`,
`test-release204.py`, `test-assets230.py`, `test-tmpimage240.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): `test-push279.py`.
Newly listed ABSENT here (successor/new slots): (none — push279 was ABSENT both sweeps).
Dropped ABSENT here (PASS or successor here): `test-push278.py`, `test-devsess42.py`, `test-hangsynth165.py`, `test-status181.py` ABSENT HEALTH221 → PASS here; `test-assets230.py` ABSENT HEALTH221 → successor `test-assets231.py` PASS here, not listed here.

In-flight state changes since HEALTH221: HEAD first-observed `812d238c0b2a8b1291003bcd96236df9684fac51` → headstart/prerun/turns/endprobe `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (moved pre-headstart; actual start governs headstart `8b5323cad066a27b19a7bdfde76b8de566e48cd6`);
STATUS181 → PASS here (script ABSENT at prerun, PRESENT at turn, audit PRESENT);
RELEASE205 successor slot → PASS here (script ABSENT at prerun, PRESENT at turn, audit PRESENT at endprobe);
HANGSYNTH165 → PASS here (script PRESENT, audit ABSENT);
ASSETS231 successor slot → PASS here (script ABSENT at prerun, PRESENT at turn, audit PRESENT at endprobe);
TMPIMAGE241 successor slot → PASS here (script ABSENT at prerun, PRESENT at turn, audit PRESENT at endprobe);
DEVSESS42 → PASS here (script PRESENT, audit PRESENT);
PUSH278 → PASS here; PUSH279 ABSENT-SKIP here;
SHAFIX90 PASS rc0 here; HEALTH220/HEALTH221 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH221; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health222.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHA
  (`8b5323cad066a27b19a7bdfde76b8de566e48cd6`),
  `812d238c0b2a8b1291003bcd96236df9684fac51`,
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (1): scripts/test-push279.py`,
  `PASS6/ABSENT6`, `PASS11/ABSENT1`, `PASS6/FAIL-STATE0/ABSENT6-push278,push279,devsess42,hangsynth165,assets230,status181`, `PASS11/FAIL-STATE0/ABSENT1-push279`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=8b5323cad066a27b19a7bdfde76b8de566e48cd6 HEAD=8b5323cad066a27b19a7bdfde76b8de566e48cd6 COMMIT=8b5323cad066a27b19a7bdfde76b8de566e48cd6`,
  `OVERALL PASS (0 fail)`,
  `HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now`,
  `a46b3071d168a57264537c157d3ee805ef354f69`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `live hangsynth163 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 101 checks`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push279.py absent at turn`,
  `ok   seed: flipped count PASS: 11->10 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS181/RELEASE205/HANGSYNTH165/ASSETS231/TMPIMAGE241/DEVSESS42/PUSH278`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status181.py`,
  `STATUS181-AUDIT.md`, `scripts/test-release205.py`, `RELEASE205-AUDIT.md`,
  `scripts/test-hangsynth165.py`, `HANGSYNTH165-AUDIT.md`,
  `scripts/test-assets231.py`, `ASSETS231-AUDIT.md`,
  `scripts/test-tmpimage241.py`, `TMPIMAGE241-AUDIT.md`,
  `scripts/test-devsess42.py`, `DEVSESS42-AUDIT.md`,
  `scripts/test-push278.py`, `PUSH278-AUDIT.md`,
  `scripts/test-push279.py`, `PUSH279-AUDIT.md`,
  `scripts/test-health221.py`, `HEALTH221-AUDIT.md`,
  `scripts/test-health220.py`, `HEALTH220-AUDIT.md`,
  `scripts/test-shafix90.py`, `SHAFIX90-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health222/` with count token
  flipped (`PASS: 11` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health222-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 11->10 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health222-test-health222.py.log`).

## Cleanup

Scratch `tmp/phase-health222/` removed at lane end, verified absent
(`logs/phase-health222-cleanup.log`).
Deliverables only: `HEALTH222-AUDIT.md`, `scripts/test-health222.py`,
`logs/phase-health222-*.log`.
