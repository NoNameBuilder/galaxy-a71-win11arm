# HEALTH208-AUDIT — harness health snapshot #208 (health207, health206, push266, push267, shafix87, devsess39, hangsynth156, release193, assets216, tmpimage226, status173, safety1; 12 listed, 6 executed PASS listed, 1 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH208 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health208/`, removed at end).
Evidence: `logs/phase-health208-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push266 ABSENT-SKIP at turn,
push267 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep
(no push harness executed this sweep).
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH208 in-flight state: brief states in-flight
STATUS173/RELEASE193/HANGSYNTH156/ASSETS216/TMPIMAGE226/DEVSESS39/PUSH266
(HEALTH207 HEAD feb60d108e2e7c20cf703b6fd4b6ed97dd92158b stable PASS6/ABSENT6; actual start governs).
HEAD start/prerun `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`, HEAD turns/endprobe `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` (HEAD moved between prerun and first turn; actual start governs `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`).

## HEAD (start/end)

- HEAD start (headstart): `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`
  (`logs/phase-health208-headstart.log`, `logs/phase-health208-prerun.log`).
- HEAD prerun: `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`.
- HEAD turns: 12 listed + substitute at `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` (HEAD-at-turn in each log; HEAD moved feb60d108e2e7c20cf703b6fd4b6ed97dd92158b → 8aa079a3f3e44afeeba4351f2322b1c39e68e6ea between prerun and first turn, stable through sweep turns).
- HEAD endprobe: `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea`
  (`logs/phase-health208-endprobe.log`; stable through sweep turns).
- HEAD end: see `logs/phase-health208-seed.log`, `logs/phase-health208-cleanup.log`, `logs/phase-health208-test-health208.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea`.
- HEALTH207 HEAD start/end `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (stable through HEALTH207 sweep, PASS6/ABSENT6); brief HEAD `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (HEALTH207 HEAD feb60d108e2e7c20cf703b6fd4b6ed97dd92158b stable PASS6/ABSENT6; actual start governs). Actual HEALTH208 start governs `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` quoted for delta history.
- ABSENT-SKIP: 5 at turn — `scripts/test-push266.py`, `scripts/test-push267.py`, `scripts/test-assets216.py`, `scripts/test-tmpimage226.py`, `scripts/test-status173.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health208-test-shafix71-substitute.log`).
  `scripts/test-health207.py` PRESENT 4342 B at prerun/turn/endprobe; `HEALTH207-AUDIT.md` PRESENT 20657 B at prerun/endprobe;
  `scripts/test-health206.py` PRESENT 4181 B at prerun/turn/endprobe; `HEALTH206-AUDIT.md` PRESENT 20285 B at prerun/endprobe;
  `scripts/test-push266.py` ABSENT at prerun/turn, PRESENT 10367 B at endprobe; `PUSH266-AUDIT.md` ABSENT at prerun, PRESENT 4045 B at endprobe;
  `scripts/test-push267.py` ABSENT at prerun/turn/endprobe; `PUSH267-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix87.py` PRESENT 3338 B at prerun/turn/endprobe; `SHAFIX87-AUDIT.md` PRESENT 4188 B at prerun/endprobe;
  `scripts/test-devsess39.py` ABSENT at prerun, PRESENT 6769 B at turn/endprobe; `DEVSESS39-AUDIT.md` ABSENT at prerun, PRESENT 19589 B at endprobe;
  `scripts/test-hangsynth156.py` PRESENT 12384 B at prerun/turn/endprobe; `HANGSYNTH156-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release193.py` ABSENT at prerun, PRESENT 15746 B at turn, PRESENT 15829 B at endprobe; `RELEASE193-AUDIT.md` ABSENT at prerun, PRESENT 29914 B at endprobe;
  `scripts/test-assets216.py` ABSENT at prerun/turn/endprobe; `ASSETS216-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage226.py` ABSENT at prerun/turn, PRESENT 4202 B at endprobe; `TMPIMAGE226-AUDIT.md` ABSENT at prerun, PRESENT 21161 B at endprobe;
  `scripts/test-status173.py` ABSENT at prerun/turn/endprobe; `STATUS173-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.
  `scripts/test-release192.py` PRESENT 15737 B at prerun/endprobe; `RELEASE192-AUDIT.md` PRESENT 29569 B at prerun/endprobe; `scripts/test-tmpimage225.py` PRESENT 4075 B at prerun/endprobe; `TMPIMAGE225-AUDIT.md` PRESENT 21207 B at prerun/endprobe; `scripts/test-push265.py` PRESENT 10617 B at prerun/endprobe; `PUSH265-AUDIT.md` PRESENT 4258 B at prerun/endprobe (prior-slot context).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 1 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health207.py | 0 | (none) | logs/phase-health208-test-health207.py.log |
 | scripts/test-health206.py | 0 | (none) | logs/phase-health208-test-health206.py.log |
 | scripts/test-push266.py | ABSENT-SKIP | (none) | logs/phase-health208-test-push266.py.log |
 | scripts/test-push267.py | ABSENT-SKIP | (none) | logs/phase-health208-test-push267.py.log |
 | scripts/test-shafix87.py | 0 | (none) | logs/phase-health208-test-shafix87.py.log |
 | scripts/test-devsess39.py | 0 | (none) | logs/phase-health208-test-devsess39.py.log |
 | scripts/test-hangsynth156.py | 0 | (none) | logs/phase-health208-test-hangsynth156.py.log |
 | scripts/test-release193.py | 1 | FAIL token 'f84f38cf356fcb10d8dc0ec121b129b1e02f12b5' present; FAIL token 'f84f38c' present | logs/phase-health208-test-release193.py.log |
 | scripts/test-assets216.py | ABSENT-SKIP | (none) | logs/phase-health208-test-assets216.py.log |
 | scripts/test-tmpimage226.py | ABSENT-SKIP | (none) | logs/phase-health208-test-tmpimage226.py.log |
 | scripts/test-status173.py | ABSENT-SKIP | (none) | logs/phase-health208-test-status173.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health208-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health208-test-shafix71-substitute.log |

Per-log overall lines: health207 `PASS`;
health206 `PASS`;
push266 `ABSENT-SKIP scripts/test-push266.py absent at turn`;
push267 `ABSENT-SKIP scripts/test-push267.py absent at turn`;
shafix87 `PASS`;
devsess39 `RESULT PASS: 0 failure(s), 94 checks`;
hangsynth156 `RESULT PASS`;
release193 `RESULT FAIL: 2 checks failed`;
assets216 `ABSENT-SKIP scripts/test-assets216.py absent at turn`;
tmpimage226 `ABSENT-SKIP scripts/test-tmpimage226.py absent at turn`;
status173 `ABSENT-SKIP scripts/test-status173.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
release193 fail asserts verbatim: `FAIL  token 'f84f38cf356fcb10d8dc0ec121b129b1e02f12b5' present`, `FAIL  token 'f84f38c' present`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none executed — push266/push267 ABSENT-SKIP at turn; class definition verbatim above; TRANSIENT-RACE count 0). Token quoted by predecessor harnesses only: `PASS remote-eq-HEAD remote=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b HEAD=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b COMMIT=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (not a this-sweep push run).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-release193.py` rc1.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (no push harness executed; push266/push267 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried.
- ABSENT: 5 — `scripts/test-push266.py`, `scripts/test-push267.py`, `scripts/test-assets216.py`, `scripts/test-tmpimage226.py`, `scripts/test-status173.py` absent at turn.
- `scripts/test-health207.py` — PASS rc0: script PRESENT 4342 B; `HEALTH207-AUDIT.md` PRESENT 20657 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-health206.py` — PASS rc0: script PRESENT 4181 B; `HEALTH206-AUDIT.md` PRESENT 20285 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-push266.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 10367 B at endprobe; `PUSH266-AUDIT.md` ABSENT at prerun, PRESENT 4045 B at endprobe.
- `scripts/test-push267.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH267-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix87.py` — PASS rc0: script PRESENT 3338 B; `SHAFIX87-AUDIT.md` PRESENT 4188 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok    live release190 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH205 release190 FAIL was TRANSIENT-RACE per SHAFIX87 rc0 now.
- `scripts/test-devsess39.py` — PASS rc0: script ABSENT at prerun, PRESENT 6769 B at turn/endprobe; `DEVSESS39-AUDIT.md` ABSENT at prerun, PRESENT 19589 B at endprobe; overall `RESULT PASS: 0 failure(s), 94 checks`.
- `scripts/test-hangsynth156.py` — PASS rc0: script PRESENT 12384 B at prerun/turn/endprobe; `HANGSYNTH156-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release193.py` — FAIL-STATE rc1: script ABSENT at prerun, PRESENT 15746 B at turn, 15829 B at endprobe; `RELEASE193-AUDIT.md` ABSENT at prerun, PRESENT 29914 B at endprobe; overall `RESULT FAIL: 2 checks failed`; fail asserts verbatim `FAIL  token 'f84f38cf356fcb10d8dc0ec121b129b1e02f12b5' present`, `FAIL  token 'f84f38c' present`. Not retried.
- `scripts/test-assets216.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS216-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage226.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 4202 B at endprobe; `TMPIMAGE226-AUDIT.md` ABSENT at prerun, PRESENT 21161 B at endprobe.
- `scripts/test-status173.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS173-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS173 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status173.py` ABSENT at prerun/turn/endprobe; `STATUS173-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE193 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-release193.py` ABSENT at prerun, PRESENT 15746 B at turn, 15829 B at endprobe; `RELEASE193-AUDIT.md` ABSENT at prerun, PRESENT 29914 B at endprobe.
- HANGSYNTH156 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth156.py` PRESENT 12384 B at prerun/turn/endprobe; `HANGSYNTH156-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS216 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets216.py` ABSENT at prerun/turn/endprobe; `ASSETS216-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE226 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage226.py` ABSENT at prerun/turn, PRESENT 4202 B at endprobe; `TMPIMAGE226-AUDIT.md` ABSENT at prerun, PRESENT 21161 B at endprobe.
- DEVSESS39 — in flight per brief, listed here PASS rc0:
  `scripts/test-devsess39.py` ABSENT at prerun, PRESENT 6769 B at turn/endprobe; `DEVSESS39-AUDIT.md` ABSENT at prerun, PRESENT 19589 B at endprobe.
- PUSH266 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push266.py` ABSENT at prerun/turn, PRESENT 10367 B at endprobe; `PUSH266-AUDIT.md` ABSENT at prerun, PRESENT 4045 B at endprobe.
  PUSH267 newly listed here also ABSENT-SKIP (script and audit ABSENT at prerun/turn/endprobe), continuing push slot.

In-flight set per brief: STATUS173/RELEASE193/HANGSYNTH156/ASSETS216/TMPIMAGE226/DEVSESS39/PUSH266 — state above each (HEALTH207 HEAD feb60d108e2e7c20cf703b6fd4b6ed97dd92158b stable PASS6/ABSENT6; actual start governs `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` headstart/prerun, turns/endprobe `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea`).

## Summary counts

- PASS: 6
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS, 1 present executed FAIL-STATE, 0 TRANSIENT-RACE, 5 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
6 listed executed PASS runs + substitute, 1 FAIL-STATE among listed.
PASS 6 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-release193.py
FAIL-STATE harnesses (1): scripts/test-release193.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (5): scripts/test-push266.py, scripts/test-push267.py, scripts/test-assets216.py, scripts/test-tmpimage226.py, scripts/test-status173.py

## Delta vs HEALTH207 (PASS6/ABSENT6-push266,hangsynth156,release192,assets216,tmpimage225,status173)

HEALTH207 counts: PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13. HEALTH208 counts:
PASS: 6, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 6 → 6, FAIL-STATE 0 → 1,
ABSENT 6 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS6/ABSENT6-push266,hangsynth156,release192,assets216,tmpimage225,status173
Full prior: PASS6/ABSENT6-push266,hangsynth156,release192,assets216,tmpimage225,status173
Full now: PASS6/FAIL-STATE1/ABSENT5-push266,push267,assets216,tmpimage226,status173
Compact: PASS6/ABSENT6-push266,hangsynth156,release192,assets216,tmpimage225,status173
Compact now: PASS6/FAIL-STATE1/ABSENT5-push266,push267,assets216,tmpimage226,status173

Overlap PASS→PASS both sweeps (listed slots): `test-health206.py`, `test-shafix87.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
ABSENT→PASS: `test-hangsynth156.py` (ABSENT HEALTH207 → PASS rc0 here, same slot).
ABSENT→ABSENT successor slots: `test-assets216.py` (ABSENT both), `test-status173.py` (ABSENT both), `test-push266.py` (ABSENT both, script PRESENT at endprobe here).
Successor slots ABSENT here: `test-tmpimage226.py` (successor of tmpimage225 ABSENT HEALTH207), `test-push267.py` (newly listed successor of push266 slot).
Successor slot FAIL here: `test-release193.py` (successor of release192 ABSENT HEALTH207 → FAIL-STATE rc1 here, 2 token fails `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`/`f84f38c`).
Newly listed PASS here: `test-health207.py` (predecessor harness), `test-devsess39.py`.
Not in this run list (in HEALTH207, no claim here): `test-health205.py`,
`test-push265.py`, `test-pitgate36.py`, `test-release192.py`,
`test-tmpimage225.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).

In-flight state changes since HEALTH207: HEAD `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` HEALTH207 stable → `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` HEALTH208 start/prerun, `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` turns/endprobe (HEAD moved between prerun and first turn; actual start governs);
STATUS173 slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
RELEASE193 successor slot → FAIL-STATE rc1 here (script PRESENT 15746 B at turn, audit PRESENT 29914 B at endprobe);
HANGSYNTH156 slot → PASS rc0 here (script PRESENT 12384 B, audit ABSENT);
ASSETS216 slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
TMPIMAGE226 successor slot → ABSENT-SKIP here (script ABSENT at turn, PRESENT 4202 B at endprobe, audit PRESENT 21161 B at endprobe);
DEVSESS39 newly listed → PASS rc0 here (script PRESENT 6769 B at turn, audit PRESENT 19589 B at endprobe);
PUSH266 slot → ABSENT-SKIP here (script PRESENT 10367 B at endprobe); PUSH267 ABSENT-SKIP here;
SHAFIX87 PASS rc0 here (same slot PASS HEALTH207); HEALTH206/HEALTH207 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH207; this sweep 1 FAIL-STATE (`scripts/test-release193.py`).

## Harness

- `scripts/test-health208.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`, `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-release193.py`,
  `FAIL-STATE harnesses (1): scripts/test-release193.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push266.py, scripts/test-push267.py, scripts/test-assets216.py, scripts/test-tmpimage226.py, scripts/test-status173.py`,
  `PASS6/ABSENT6-push266,hangsynth156,release192,assets216,tmpimage225,status173`, `PASS6/FAIL-STATE1/ABSENT5-push266,push267,assets216,tmpimage226,status173`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH207 HEAD feb60d108e2e7c20cf703b6fd4b6ed97dd92158b stable PASS6/ABSENT6; actual start governs`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `ok    live release190 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 94 checks`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT FAIL: 2 checks failed`,
  `FAIL  token 'f84f38cf356fcb10d8dc0ec121b129b1e02f12b5' present`,
  `FAIL  token 'f84f38c' present`,
  `RESULT PASS`,
  `PASS remote-eq-HEAD remote=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b HEAD=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b COMMIT=feb60d108e2e7c20cf703b6fd4b6ed97dd92158b`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push266.py absent at turn`,
  `ABSENT-SKIP scripts/test-push267.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets216.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage226.py absent at turn`,
  `ABSENT-SKIP scripts/test-status173.py absent at turn`,
  `seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS173/RELEASE193/HANGSYNTH156/ASSETS216/TMPIMAGE226/DEVSESS39/PUSH266`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status173.py`,
  `STATUS173-AUDIT.md`, `scripts/test-release193.py`, `RELEASE193-AUDIT.md`,
  `scripts/test-hangsynth156.py`, `HANGSYNTH156-AUDIT.md`,
  `scripts/test-assets216.py`, `ASSETS216-AUDIT.md`,
  `scripts/test-tmpimage226.py`, `TMPIMAGE226-AUDIT.md`,
  `scripts/test-devsess39.py`, `DEVSESS39-AUDIT.md`,
  `scripts/test-push266.py`, `PUSH266-AUDIT.md`,
  `scripts/test-push267.py`, `PUSH267-AUDIT.md`,
  `scripts/test-health207.py`, `HEALTH207-AUDIT.md`,
  `scripts/test-health206.py`, `HEALTH206-AUDIT.md`,
  `scripts/test-shafix87.py`, `SHAFIX87-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health208/` with count token
  flipped (`PASS: 6` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health208-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health208-test-health208.py.log`).

## Cleanup

Scratch `tmp/phase-health208/` removed at lane end, verified absent
(`logs/phase-health208-cleanup.log`).
Deliverables only: `HEALTH208-AUDIT.md`, `scripts/test-health208.py`,
`logs/phase-health208-*.log`.
