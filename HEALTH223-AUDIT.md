# HEALTH223-AUDIT — harness health snapshot #223 (health222, health221, push279, push280, shafix90, phoneready42, hangsynth167, release206, assets232, tmpimage242, status182, safety1; 12 listed, 10 executed PASS listed, 0 executed FAIL listed, 2 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH223 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health223/`, removed at end).
Evidence: `logs/phase-health223-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (none this sweep).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push279 executed PASS rc0 this
sweep, remote-eq-HEAD equal `PASS remote-eq-HEAD remote=b8c0526d6b57ea861315a1d973c8a16d2bd278f4 HEAD=b8c0526d6b57ea861315a1d973c8a16d2bd278f4 COMMIT=b8c0526d6b57ea861315a1d973c8a16d2bd278f4`
(`logs/phase-health223-test-push279.py.log`), no lag failure; push280 ABSENT-SKIP at turn.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH223 in-flight state: brief states in-flight
STATUS182/RELEASE206/HANGSYNTH167/ASSETS232/TMPIMAGE242/PHONEREADY42/PUSH279
(HEALTH222 HEAD 8b5323cad066a27b19a7bdfde76b8de566e48cd6 PASS11/ABSENT1-push279; actual start governs).
HEAD start/headstart/prerun `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`, HEAD turns/endprobe `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` (actual start governs `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`; parent per push279 log `PASS commit-parent 8b5323cad066`).

## HEAD (start/end)

- HEAD start (headstart): `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`
  (`logs/phase-health223-headstart.log`).
- HEAD prerun: `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`.
- HEAD turns: 12 listed + substitute at `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` (stable through sweep turns).
- HEAD end: see `logs/phase-health223-seed.log`, `logs/phase-health223-cleanup.log`, `logs/phase-health223-test-health223.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`.
- HEALTH222 HEAD start `8b5323cad066a27b19a7bdfde76b8de566e48cd6` → endprobe `8b5323cad066a27b19a7bdfde76b8de566e48cd6` (HEALTH222 PASS11/ABSENT1-push279); brief HEALTH223 context HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6` PASS11/ABSENT1-push279 (actual start governs `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`).
- ABSENT-SKIP: 2 at turn — `scripts/test-push280.py`, `scripts/test-hangsynth167.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health223-test-shafix71-substitute.log`).
  `scripts/test-health222.py` PRESENT 3983 B at prerun/turn/endprobe; `HEALTH222-AUDIT.md` PRESENT 21725 B at prerun/endprobe;
  `scripts/test-health221.py` PRESENT 4130 B at prerun/turn/endprobe; `HEALTH221-AUDIT.md` PRESENT 20204 B at prerun/endprobe;
  `scripts/test-push279.py` PRESENT 10500 B at prerun/turn/endprobe; `PUSH279-AUDIT.md` ABSENT at prerun, PRESENT 4345 B at endprobe;
  `scripts/test-push280.py` ABSENT at prerun/turn/endprobe; `PUSH280-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-phoneready42.py` PRESENT 11399 B at prerun/turn/endprobe; `PHONEREADY42-AUDIT.md` PRESENT 12609 B at prerun/endprobe;
  `scripts/test-hangsynth167.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH167-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release206.py` PRESENT 15158 B at prerun/turn/endprobe; `RELEASE206-AUDIT.md` PRESENT 30745 B at prerun/endprobe;
  `scripts/test-assets232.py` PRESENT 18753 B at prerun/turn/endprobe; `ASSETS232-AUDIT.md` PRESENT 34986 B at prerun/endprobe;
  `scripts/test-tmpimage242.py` PRESENT 4258 B at prerun/turn/endprobe; `TMPIMAGE242-AUDIT.md` PRESENT 20460 B at prerun/endprobe;
  `scripts/test-status182.py` PRESENT 18542 B at prerun/turn/endprobe; `STATUS182-AUDIT.md` PRESENT 60001 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 2 ABSENT-SKIP at turn, 1 substitute extra; 10 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health222.py | 0 | (none) | logs/phase-health223-test-health222.py.log |
 | scripts/test-health221.py | 0 | (none) | logs/phase-health223-test-health221.py.log |
 | scripts/test-push279.py | 0 | (none) | logs/phase-health223-test-push279.py.log |
 | scripts/test-push280.py | ABSENT-SKIP | (none) | logs/phase-health223-test-push280.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health223-test-shafix90.py.log |
 | scripts/test-phoneready42.py | 0 | (none) | logs/phase-health223-test-phoneready42.py.log |
 | scripts/test-hangsynth167.py | ABSENT-SKIP | (none) | logs/phase-health223-test-hangsynth167.py.log |
 | scripts/test-release206.py | 0 | (none) | logs/phase-health223-test-release206.py.log |
 | scripts/test-assets232.py | 0 | (none) | logs/phase-health223-test-assets232.py.log |
 | scripts/test-tmpimage242.py | 0 | (none) | logs/phase-health223-test-tmpimage242.py.log |
 | scripts/test-status182.py | 0 | (none) | logs/phase-health223-test-status182.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health223-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health223-test-shafix71-substitute.log |

Per-log overall lines: health222 `PASS`;
health221 `PASS`;
push279 `OVERALL PASS (0 fail)`;
push280 `ABSENT-SKIP scripts/test-push280.py absent at turn`;
shafix90 `PASS`;
phoneready42 `OVERALL PASS`;
hangsynth167 `ABSENT-SKIP scripts/test-hangsynth167.py absent at turn`;
release206 `RESULT PASS`;
assets232 `RESULT PASS`;
tmpimage242 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status182 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push279 executed PASS rc0 with remote-eq-HEAD equal this sweep (TRANSIENT-RACE count 0): `PASS remote-eq-HEAD remote=b8c0526d6b57ea861315a1d973c8a16d2bd278f4 HEAD=b8c0526d6b57ea861315a1d973c8a16d2bd278f4 COMMIT=b8c0526d6b57ea861315a1d973c8a16d2bd278f4`.

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push279 PASS remote-eq-HEAD equal, push280 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried (none).
- ABSENT: 2 — `scripts/test-push280.py`, `scripts/test-hangsynth167.py` absent at turn.
- `scripts/test-health222.py` — PASS rc0: script PRESENT 3983 B; `HEALTH222-AUDIT.md` PRESENT 21725 B; `PASS`; seed line `ok   seed: flipped count PASS: 11->10 rejected`.
- `scripts/test-health221.py` — PASS rc0: script PRESENT 4130 B; `HEALTH221-AUDIT.md` PRESENT 20204 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->5 rejected`.
- `scripts/test-push279.py` — PASS rc0: script PRESENT 10500 B at prerun/turn/endprobe; `PUSH279-AUDIT.md` ABSENT at prerun, PRESENT 4345 B at endprobe; `OVERALL PASS (0 fail)`; remote-eq-HEAD line verbatim `PASS remote-eq-HEAD remote=b8c0526d6b57ea861315a1d973c8a16d2bd278f4 HEAD=b8c0526d6b57ea861315a1d973c8a16d2bd278f4 COMMIT=b8c0526d6b57ea861315a1d973c8a16d2bd278f4`.
- `scripts/test-push280.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH280-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; audit landed after HEALTH219 turn; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276, actual start governs `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`.
- `scripts/test-phoneready42.py` — PASS rc0: script PRESENT 11399 B at prerun/turn/endprobe; `PHONEREADY42-AUDIT.md` PRESENT 12609 B at prerun/endprobe; overall `OVERALL PASS`; count line `RESULT passes=183 fails=0 scratch_absent=True`.
- `scripts/test-hangsynth167.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH167-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release206.py` — PASS rc0: script PRESENT 15158 B at prerun/turn/endprobe; `RELEASE206-AUDIT.md` PRESENT 30745 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets232.py` — PASS rc0: script PRESENT 18753 B at prerun/turn/endprobe; `ASSETS232-AUDIT.md` PRESENT 34986 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage242.py` — PASS rc0: script PRESENT 4258 B at prerun/turn/endprobe; `TMPIMAGE242-AUDIT.md` PRESENT 20460 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status182.py` — PASS rc0: script PRESENT 18542 B at prerun/turn/endprobe; `STATUS182-AUDIT.md` PRESENT 60001 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS182 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-status182.py` PRESENT 18542 B at prerun/turn/endprobe; `STATUS182-AUDIT.md` PRESENT 60001 B at prerun/endprobe.
- RELEASE206 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-release206.py` PRESENT 15158 B at prerun/turn/endprobe; `RELEASE206-AUDIT.md` PRESENT 30745 B at prerun/endprobe.
- HANGSYNTH167 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth167.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH167-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS232 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-assets232.py` PRESENT 18753 B at prerun/turn/endprobe; `ASSETS232-AUDIT.md` PRESENT 34986 B at prerun/endprobe.
- TMPIMAGE242 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-tmpimage242.py` PRESENT 4258 B at prerun/turn/endprobe; `TMPIMAGE242-AUDIT.md` PRESENT 20460 B at prerun/endprobe.
- PHONEREADY42 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-phoneready42.py` PRESENT 11399 B at prerun/turn/endprobe; `PHONEREADY42-AUDIT.md` PRESENT 12609 B at prerun/endprobe.
- PUSH279 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-push279.py` PRESENT 10500 B at prerun/turn/endprobe; `PUSH279-AUDIT.md` ABSENT at prerun, PRESENT 4345 B at endprobe.
  PUSH280 successor push slot listed here ABSENT-SKIP: `scripts/test-push280.py` ABSENT at prerun/turn/endprobe; `PUSH280-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS182/RELEASE206/HANGSYNTH167/ASSETS232/TMPIMAGE242/PHONEREADY42/PUSH279 — state above each (HEALTH222 HEAD 8b5323cad066a27b19a7bdfde76b8de566e48cd6 PASS11/ABSENT1-push279; actual start governs `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (2): scripts/test-push280.py, scripts/test-hangsynth167.py

## Delta vs HEALTH222 (PASS11/ABSENT1-push279)

HEALTH222 counts: PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13. HEALTH223 counts:
PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 2, TOTAL: 13. PASS count 11 → 10, FAIL-STATE 0 → 0,
ABSENT 1 → 2, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS11/ABSENT1-push279
Full prior: PASS11/FAIL-STATE0/ABSENT1-push279
Full now: PASS10/FAIL-STATE0/ABSENT2-push280,hangsynth167
Compact prior: PASS11/FAIL-STATE0/ABSENT1-push279
Compact now: PASS10/FAIL-STATE0/ABSENT2-push280,hangsynth167
Shorthand now: PASS10/ABSENT2

Overlap PASS→PASS both sweeps (exact scripts): `test-health221.py`, `test-shafix90.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health222.py` (predecessor harness), `test-push279.py` (ABSENT HEALTH222 → PASS here), `test-phoneready42.py` (successor of devsess42 PASS HEALTH222 → PASS here), `test-release206.py` (successor of release205 PASS HEALTH222 → PASS here), `test-assets232.py` (successor of assets231 PASS HEALTH222 → PASS here), `test-tmpimage242.py` (successor of tmpimage241 PASS HEALTH222 → PASS here), `test-status182.py` (successor of status181 PASS HEALTH222 → PASS here).
Dropped from list here (PASS HEALTH222, no claim here): `test-health220.py`, `test-devsess42.py`.
Successor slot changes here: `test-push280.py` (successor slot of push279 ABSENT HEALTH222 → ABSENT-SKIP here, push279 slot ABSENT HEALTH222 → PASS here), `test-phoneready42.py` (successor of devsess42 PASS HEALTH222 → PASS here), `test-release206.py` (successor of release205 PASS HEALTH222 → PASS here), `test-assets232.py` (successor of assets231 PASS HEALTH222 → PASS here), `test-hangsynth167.py` (successor of hangsynth165 PASS HEALTH222 → ABSENT-SKIP here), `test-status182.py` (successor of status181 PASS HEALTH222 → PASS here), `test-tmpimage242.py` (successor of tmpimage241 PASS HEALTH222 → PASS here).
Not in this run list (in HEALTH222, no claim here): `test-health220.py`,
`test-push278.py`, `test-devsess42.py`, `test-hangsynth165.py`,
`test-release205.py`, `test-assets231.py`, `test-tmpimage241.py`,
`test-status181.py` (`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): (none).
Newly listed ABSENT here (successor/new slots): `test-push280.py`, `test-hangsynth167.py`.
Dropped ABSENT here (PASS or successor here): `test-push279.py` ABSENT HEALTH222 → PASS here.

In-flight state changes since HEALTH222: HEAD `8b5323cad066a27b19a7bdfde76b8de566e48cd6` → `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` headstart/prerun/turns/endprobe (moved; actual start governs headstart `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`);
STATUS182 successor slot → PASS here (script PRESENT, audit PRESENT);
RELEASE206 successor slot → PASS here (script PRESENT, audit PRESENT);
HANGSYNTH167 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS232 successor slot → PASS here (script PRESENT, audit PRESENT);
TMPIMAGE242 successor slot → PASS here (script PRESENT, audit PRESENT);
PHONEREADY42 successor slot → PASS here (script PRESENT, audit PRESENT);
PUSH279 → PASS here; PUSH280 ABSENT-SKIP here;
SHAFIX90 PASS rc0 here; HEALTH221/HEALTH222 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH222; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health223.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHA
  (`b8c0526d6b57ea861315a1d973c8a16d2bd278f4`),
  `8b5323cad066a27b19a7bdfde76b8de566e48cd6`,
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (2): scripts/test-push280.py, scripts/test-hangsynth167.py`,
  `PASS11/ABSENT1`, `PASS10/ABSENT2`, `PASS11/FAIL-STATE0/ABSENT1-push279`, `PASS10/FAIL-STATE0/ABSENT2-push280,hangsynth167`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=b8c0526d6b57ea861315a1d973c8a16d2bd278f4 HEAD=b8c0526d6b57ea861315a1d973c8a16d2bd278f4 COMMIT=b8c0526d6b57ea861315a1d973c8a16d2bd278f4`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT passes=183 fails=0 scratch_absent=True`,
  `HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now`,
  `a46b3071d168a57264537c157d3ee805ef354f69`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `live hangsynth163 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push280.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth167.py absent at turn`,
  `ok   seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped count PASS: 11->10 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS182/RELEASE206/HANGSYNTH167/ASSETS232/TMPIMAGE242/PHONEREADY42/PUSH279`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status182.py`,
  `STATUS182-AUDIT.md`, `scripts/test-release206.py`, `RELEASE206-AUDIT.md`,
  `scripts/test-hangsynth167.py`, `HANGSYNTH167-AUDIT.md`,
  `scripts/test-assets232.py`, `ASSETS232-AUDIT.md`,
  `scripts/test-tmpimage242.py`, `TMPIMAGE242-AUDIT.md`,
  `scripts/test-phoneready42.py`, `PHONEREADY42-AUDIT.md`,
  `scripts/test-push279.py`, `PUSH279-AUDIT.md`,
  `scripts/test-push280.py`, `PUSH280-AUDIT.md`,
  `scripts/test-health222.py`, `HEALTH222-AUDIT.md`,
  `scripts/test-health221.py`, `HEALTH221-AUDIT.md`,
  `scripts/test-shafix90.py`, `SHAFIX90-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health223/` with count token
  flipped (`PASS: 10` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health223-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 10->9 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health223-test-health223.py.log`).

## Cleanup

Scratch `tmp/phase-health223/` removed at lane end, verified absent
(`logs/phase-health223-cleanup.log`).
Deliverables only: `HEALTH223-AUDIT.md`, `scripts/test-health223.py`,
`logs/phase-health223-*.log`.
