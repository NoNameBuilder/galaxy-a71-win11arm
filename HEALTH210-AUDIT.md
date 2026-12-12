# HEALTH210-AUDIT — harness health snapshot #210 (health209, health208, push270, push271, shafix89, devsess40, hangsynth160, release196, assets219, tmpimage231, status176, safety1; 12 listed, 5 executed PASS listed, 0 executed FAIL listed, 7 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH210 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health210/`, removed at end).
Evidence: `logs/phase-health210-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push270 executed PASS rc0 with
remote-eq-HEAD equal at turn, push271 ABSENT-SKIP at turn, no remote-eq-HEAD
lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH210 in-flight state: brief states in-flight
STATUS176/RELEASE196/HANGSYNTH160/ASSETS219/TMPIMAGE231/DEVSESS40/PUSH271
(HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270; actual start governs).
HEAD start/prerun `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`, HEAD turns/endprobe `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (stable; actual start governs `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`).

## HEAD (start/end)

- HEAD start (headstart): `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`
  (`logs/phase-health210-headstart.log`, `logs/phase-health210-prerun.log`).
- HEAD prerun: `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`.
- HEAD turns: 12 listed + substitute at `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`
  (`logs/phase-health210-endprobe.log`; stable through sweep turns).
- HEAD end: see `logs/phase-health210-seed.log`, `logs/phase-health210-cleanup.log`, `logs/phase-health210-test-health210.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`.
- HEALTH209 HEAD start `264f7b626ea32d810e3d61b95503499060a5b7e9`, turns/endprobe `264f7b626ea32d810e3d61b95503499060a5b7e9`, seed/end `45a46e7e0153881456d57857bda42b5ddef50dfe` (HEALTH209 PASS6/FAIL-STATE2/ABSENT4); brief HEAD `45a46e7e0153881456d57857bda42b5ddef50dfe` at HEALTH209 end / `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` PUSH270 (actual start governs). Actual HEALTH210 start governs `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` quoted for delta history.
- ABSENT-SKIP: 7 at turn — `scripts/test-push271.py`, `scripts/test-devsess40.py`, `scripts/test-hangsynth160.py`, `scripts/test-release196.py`, `scripts/test-assets219.py`, `scripts/test-tmpimage231.py`, `scripts/test-status176.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health210-test-shafix71-substitute.log`).
  `scripts/test-health209.py` PRESENT 5557 B at prerun/turn/endprobe; `HEALTH209-AUDIT.md` PRESENT 23457 B at prerun/endprobe;
  `scripts/test-health208.py` PRESENT 4401 B at prerun/turn/endprobe; `HEALTH208-AUDIT.md` PRESENT 21447 B at prerun/endprobe;
  `scripts/test-push270.py` PRESENT 10769 B at prerun/turn/endprobe; `PUSH270-AUDIT.md` PRESENT 4349 B at prerun/endprobe;
  `scripts/test-push271.py` ABSENT at prerun/turn/endprobe; `PUSH271-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix89.py` PRESENT 5221 B at prerun/turn/endprobe; `SHAFIX89-AUDIT.md` PRESENT 7308 B at prerun/endprobe;
  `scripts/test-devsess40.py` ABSENT at prerun/turn/endprobe; `DEVSESS40-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth160.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH160-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release196.py` ABSENT at prerun/turn/endprobe; `RELEASE196-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets219.py` ABSENT at prerun/turn/endprobe; `ASSETS219-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage231.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE231-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status176.py` ABSENT at prerun/turn/endprobe; `STATUS176-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.
  `scripts/test-release195.py` PRESENT 16620 B at prerun/endprobe; `RELEASE195-AUDIT.md` PRESENT 31919 B at prerun/endprobe; `scripts/test-status174.py` PRESENT 18593 B at prerun/endprobe; `STATUS174-AUDIT.md` PRESENT 52059 B at prerun/endprobe; `scripts/test-health207.py` PRESENT 4342 B at prerun/endprobe; `HEALTH207-AUDIT.md` PRESENT 20657 B at prerun/endprobe (prior-slot context).

## Results (13 table rows: 12 listed, 7 ABSENT-SKIP at turn, 1 substitute extra; 5 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health209.py | 0 | (none) | logs/phase-health210-test-health209.py.log |
 | scripts/test-health208.py | 0 | (none) | logs/phase-health210-test-health208.py.log |
 | scripts/test-push270.py | 0 | (none) | logs/phase-health210-test-push270.py.log |
 | scripts/test-push271.py | ABSENT-SKIP | (none) | logs/phase-health210-test-push271.py.log |
 | scripts/test-shafix89.py | 0 | (none) | logs/phase-health210-test-shafix89.py.log |
 | scripts/test-devsess40.py | ABSENT-SKIP | (none) | logs/phase-health210-test-devsess40.py.log |
 | scripts/test-hangsynth160.py | ABSENT-SKIP | (none) | logs/phase-health210-test-hangsynth160.py.log |
 | scripts/test-release196.py | ABSENT-SKIP | (none) | logs/phase-health210-test-release196.py.log |
 | scripts/test-assets219.py | ABSENT-SKIP | (none) | logs/phase-health210-test-assets219.py.log |
 | scripts/test-tmpimage231.py | ABSENT-SKIP | (none) | logs/phase-health210-test-tmpimage231.py.log |
 | scripts/test-status176.py | ABSENT-SKIP | (none) | logs/phase-health210-test-status176.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health210-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health210-test-shafix71-substitute.log |

Per-log overall lines: health209 `PASS`;
health208 `PASS`;
push270 `OVERALL PASS (0 fail)`;
push271 `ABSENT-SKIP scripts/test-push271.py absent at turn`;
shafix89 `PASS`;
devsess40 `ABSENT-SKIP scripts/test-devsess40.py absent at turn`;
hangsynth160 `ABSENT-SKIP scripts/test-hangsynth160.py absent at turn`;
release196 `ABSENT-SKIP scripts/test-release196.py absent at turn`;
assets219 `ABSENT-SKIP scripts/test-assets219.py absent at turn`;
tmpimage231 `ABSENT-SKIP scripts/test-tmpimage231.py absent at turn`;
status176 `ABSENT-SKIP scripts/test-status176.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 HEAD=cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 COMMIT=cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (push270 executed PASS rc0 at turn HEAD `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`; push271 ABSENT-SKIP at turn; TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push270 PASS remote-eq-HEAD equal; push271 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 7 — `scripts/test-push271.py`, `scripts/test-devsess40.py`, `scripts/test-hangsynth160.py`, `scripts/test-release196.py`, `scripts/test-assets219.py`, `scripts/test-tmpimage231.py`, `scripts/test-status176.py` absent at turn.
- `scripts/test-health209.py` — PASS rc0: script PRESENT 5557 B; `HEALTH209-AUDIT.md` PRESENT 23457 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-health208.py` — PASS rc0: script PRESENT 4401 B; `HEALTH208-AUDIT.md` PRESENT 21447 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-push270.py` — PASS rc0: script PRESENT 10769 B; `PUSH270-AUDIT.md` PRESENT 4349 B; overall `OVERALL PASS (0 fail)`; remote line verbatim above.
- `scripts/test-push271.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH271-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix89.py` — PASS rc0: script PRESENT 5221 B; `SHAFIX89-AUDIT.md` PRESENT 7308 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live lines `ok    live release195 PASS-live rc=0 PASS=True`, `ok    live status174 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270, actual start governs.
- `scripts/test-devsess40.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `DEVSESS40-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-hangsynth160.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH160-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release196.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE196-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets219.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS219-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage231.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE231-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status176.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS176-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS176 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status176.py` ABSENT at prerun/turn/endprobe; `STATUS176-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE196 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release196.py` ABSENT at prerun/turn/endprobe; `RELEASE196-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH160 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth160.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH160-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS219 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets219.py` ABSENT at prerun/turn/endprobe; `ASSETS219-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE231 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage231.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE231-AUDIT.md` ABSENT at prerun/endprobe.
- DEVSESS40 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-devsess40.py` ABSENT at prerun/turn/endprobe; `DEVSESS40-AUDIT.md` ABSENT at prerun/endprobe.
- PUSH271 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push271.py` ABSENT at prerun/turn/endprobe; `PUSH271-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH270 listed here PASS rc0, continuing push slot.

In-flight set per brief: STATUS176/RELEASE196/HANGSYNTH160/ASSETS219/TMPIMAGE231/DEVSESS40/PUSH271 — state above each (HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now; HEAD 45a46e7e0153881456d57857bda42b5ddef50dfe at HEALTH209 end / cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 PUSH270, actual start governs `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (7): scripts/test-push271.py, scripts/test-devsess40.py, scripts/test-hangsynth160.py, scripts/test-release196.py, scripts/test-assets219.py, scripts/test-tmpimage231.py, scripts/test-status176.py

## Delta vs HEALTH209 (PASS6 FAIL-STATE2 release195,status174 ABSENT4)

HEALTH209 counts: PASS: 6, FAIL-STATE: 2, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH210 counts:
PASS: 5, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 7, TOTAL: 13. PASS count 6 → 5, FAIL-STATE 2 → 0,
ABSENT 4 → 7, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS6 FAIL-STATE2 release195,status174 ABSENT4
Full prior: PASS6/FAIL-STATE2/ABSENT4-push269,push270,assets218,tmpimage229
Full now: PASS5/FAIL-STATE0/ABSENT7-push271,devsess40,hangsynth160,release196,assets219,tmpimage231,status176
Compact: PASS6/FAIL-STATE2/ABSENT4-push269,push270,assets218,tmpimage229
Compact now: PASS5/FAIL-STATE0/ABSENT7-push271,devsess40,hangsynth160,release196,assets219,tmpimage231,status176

Overlap PASS→PASS both sweeps (exact scripts): `test-health208.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health209.py` (predecessor harness), `test-push270.py` (successor slot, was ABSENT HEALTH209 → PASS rc0 here), `test-shafix89.py` (successor of shafix88 PASS).
ABSENT→ABSENT successor slots: `test-assets219.py` (successor of assets218 ABSENT both), `test-tmpimage231.py` (successor of tmpimage229 ABSENT both at turn).
Newly listed ABSENT here: `test-push271.py`, `test-devsess40.py`, `test-hangsynth160.py`, `test-release196.py`, `test-status176.py`.
Successor slot changes here: `test-release196.py` (successor of release195 FAIL-STATE HEALTH209 → ABSENT-SKIP here; HEALTH209 release195 FAIL was TRANSIENT-RACE per SHAFIX89 both rc0 now), `test-status176.py` (successor of status174 FAIL-STATE HEALTH209 → ABSENT-SKIP here; HEALTH209 status174 FAIL was TRANSIENT-RACE per SHAFIX89 both rc0 now), `test-hangsynth160.py` (successor of hangsynth158 PASS HEALTH209 → ABSENT-SKIP here), `test-devsess40.py` (successor slot of stocksess40 PASS HEALTH209 → ABSENT-SKIP here).
Not in this run list (in HEALTH209, no claim here): `test-health207.py`,
`test-push269.py`, `test-shafix88.py`, `test-stocksess40.py`,
`test-hangsynth158.py`, `test-release195.py`, `test-assets218.py`,
`test-tmpimage229.py`, `test-status174.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH209: HEAD `264f7b626ea32d810e3d61b95503499060a5b7e9` HEALTH209 start/prerun/turns/endprobe, `45a46e7e0153881456d57857bda42b5ddef50dfe` HEALTH209 seed/end → `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` HEALTH210 start/prerun/turns/endprobe (stable; actual start governs);
STATUS176 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
RELEASE196 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
HANGSYNTH160 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS219 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE231 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
DEVSESS40 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
PUSH271 successor slot → ABSENT-SKIP here; PUSH270 PASS rc0 here;
SHAFIX89 PASS rc0 here; HEALTH208/HEALTH209 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 2 FAIL-STATE HEALTH209 (`scripts/test-release195.py`, `scripts/test-status174.py`, later classified TRANSIENT-RACE per SHAFIX89 both rc0 now); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health210.py` (stdlib): asserts count tokens
  (`PASS: 5`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 7`, `TOTAL: 13`), HEAD SHAs
  (`cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`, `45a46e7e0153881456d57857bda42b5ddef50dfe`, `264f7b626ea32d810e3d61b95503499060a5b7e9`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (7): scripts/test-push271.py, scripts/test-devsess40.py, scripts/test-hangsynth160.py, scripts/test-release196.py, scripts/test-assets219.py, scripts/test-tmpimage231.py, scripts/test-status176.py`,
  `PASS6 FAIL-STATE2 release195,status174 ABSENT4`, `PASS6/FAIL-STATE2/ABSENT4-push269,push270,assets218,tmpimage229`, `PASS5/FAIL-STATE0/ABSENT7-push271,devsess40,hangsynth160,release196,assets219,tmpimage231,status176`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH209 release195+status174 FAILs were TRANSIENT-RACE per SHAFIX89 both rc0 now`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release195 PASS-live rc=0 PASS=True`,
  `ok    live status174 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS remote-eq-HEAD remote=cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 HEAD=cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502 COMMIT=cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push271.py absent at turn`,
  `ABSENT-SKIP scripts/test-devsess40.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth160.py absent at turn`,
  `ABSENT-SKIP scripts/test-release196.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets219.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage231.py absent at turn`,
  `ABSENT-SKIP scripts/test-status176.py absent at turn`,
  `seed: flipped count PASS: 5->3 rejected`, `ok   seed: flipped count PASS: 5->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS176/RELEASE196/HANGSYNTH160/ASSETS219/TMPIMAGE231/DEVSESS40/PUSH271`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status176.py`,
  `STATUS176-AUDIT.md`, `scripts/test-release196.py`, `RELEASE196-AUDIT.md`,
  `scripts/test-hangsynth160.py`, `HANGSYNTH160-AUDIT.md`,
  `scripts/test-assets219.py`, `ASSETS219-AUDIT.md`,
  `scripts/test-tmpimage231.py`, `TMPIMAGE231-AUDIT.md`,
  `scripts/test-devsess40.py`, `DEVSESS40-AUDIT.md`,
  `scripts/test-push271.py`, `PUSH271-AUDIT.md`,
  `scripts/test-push270.py`, `PUSH270-AUDIT.md`,
  `scripts/test-health209.py`, `HEALTH209-AUDIT.md`,
  `scripts/test-health208.py`, `HEALTH208-AUDIT.md`,
  `scripts/test-shafix89.py`, `SHAFIX89-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health210/` with count token
  flipped (`PASS: 5` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health210-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health210-test-health210.py.log`).

## Cleanup

Scratch `tmp/phase-health210/` removed at lane end, verified absent
(`logs/phase-health210-cleanup.log`).
Deliverables only: `HEALTH210-AUDIT.md`, `scripts/test-health210.py`,
`logs/phase-health210-*.log`.
