# HEALTH225-AUDIT — harness health snapshot #225 (health224, health223, push281, push282, shafix90, pitgate40, hangsynth168, release208, assets235, tmpimage245, status183, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH225 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health225/`, removed at end).
Evidence: `logs/phase-health225-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (none this sweep).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push281 and push282 both
ABSENT-SKIP at turn (`logs/phase-health225-test-push281.py.log`,
`logs/phase-health225-test-push282.py.log`), no remote-eq-HEAD line executed,
no lag failure.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH225 in-flight state: brief states in-flight
STATUS183/RELEASE208/HANGSYNTH168/ASSETS235/TMPIMAGE245/PITGATE40/PUSH280
(HEALTH224 HEAD 48c0dff12bbf47398384741b8a6b48fd0dbf271b stable PASS6/ABSENT6; actual start governs).
HEAD start/headstart/prerun `48c0dff12bbf47398384741b8a6b48fd0dbf271b`, HEAD turns/endprobe `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (actual start governs `48c0dff12bbf47398384741b8a6b48fd0dbf271b`).

## HEAD (start/end)

- HEAD start (headstart): `48c0dff12bbf47398384741b8a6b48fd0dbf271b`
  (`logs/phase-health225-headstart.log`).
- HEAD prerun: `48c0dff12bbf47398384741b8a6b48fd0dbf271b`.
- HEAD turns: 12 listed + substitute at `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (stable through sweep turns).
- HEAD end: see `logs/phase-health225-seed.log`, `logs/phase-health225-cleanup.log`, `logs/phase-health225-test-health225.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `48c0dff12bbf47398384741b8a6b48fd0dbf271b`.
- HEALTH224 HEAD start `48c0dff12bbf47398384741b8a6b48fd0dbf271b` → endprobe `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (HEALTH224 PASS6/ABSENT6-push280,push281,stocksess44,hangsynth168,tmpimage244,status183); brief HEALTH225 context HEAD `48c0dff12bbf47398384741b8a6b48fd0dbf271b` PASS6/ABSENT6 (actual start governs `48c0dff12bbf47398384741b8a6b48fd0dbf271b`). Prior HEALTH223 HEAD `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` noted for chain.
- ABSENT-SKIP: 4 at turn — `scripts/test-push281.py`, `scripts/test-push282.py`, `scripts/test-release208.py`, `scripts/test-tmpimage245.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health225-test-shafix71-substitute.log`).
  `scripts/test-health224.py` PRESENT 4084 B at prerun/turn/endprobe; `HEALTH224-AUDIT.md` PRESENT 20508 B at prerun/endprobe;
  `scripts/test-health223.py` PRESENT 4076 B at prerun/turn/endprobe; `HEALTH223-AUDIT.md` PRESENT 20697 B at prerun/endprobe;
  `scripts/test-push281.py` ABSENT at prerun/turn/endprobe; `PUSH281-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push282.py` ABSENT at prerun/turn/endprobe; `PUSH282-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-pitgate40.py` PRESENT 8176 B at prerun/turn/endprobe; `PITGATE40-AUDIT.md` PRESENT 9719 B at prerun/endprobe;
  `scripts/test-hangsynth168.py` PRESENT 18102 B at prerun/turn/endprobe; `HANGSYNTH168-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release208.py` ABSENT at prerun/turn/endprobe; `RELEASE208-AUDIT.md` ABSENT at prerun, PRESENT 31268 B at endprobe;
  `scripts/test-assets235.py` PRESENT 21558 B at prerun/turn/endprobe; `ASSETS235-AUDIT.md` PRESENT 39498 B at prerun/endprobe;
  `scripts/test-tmpimage245.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE245-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status183.py` PRESENT 19391 B at prerun/turn/endprobe; `STATUS183-AUDIT.md` PRESENT 64232 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 8 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health224.py | 0 | (none) | logs/phase-health225-test-health224.py.log |
 | scripts/test-health223.py | 0 | (none) | logs/phase-health225-test-health223.py.log |
 | scripts/test-push281.py | ABSENT-SKIP | (none) | logs/phase-health225-test-push281.py.log |
 | scripts/test-push282.py | ABSENT-SKIP | (none) | logs/phase-health225-test-push282.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health225-test-shafix90.py.log |
 | scripts/test-pitgate40.py | 0 | (none) | logs/phase-health225-test-pitgate40.py.log |
 | scripts/test-hangsynth168.py | 0 | (none) | logs/phase-health225-test-hangsynth168.py.log |
 | scripts/test-release208.py | ABSENT-SKIP | (none) | logs/phase-health225-test-release208.py.log |
 | scripts/test-assets235.py | 0 | (none) | logs/phase-health225-test-assets235.py.log |
 | scripts/test-tmpimage245.py | ABSENT-SKIP | (none) | logs/phase-health225-test-tmpimage245.py.log |
 | scripts/test-status183.py | 0 | (none) | logs/phase-health225-test-status183.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health225-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health225-test-shafix71-substitute.log |

Per-log overall lines: health224 `PASS`;
health223 `PASS`;
push281 `ABSENT-SKIP scripts/test-push281.py absent at turn`;
push282 `ABSENT-SKIP scripts/test-push282.py absent at turn`;
shafix90 `PASS`;
pitgate40 `RESULT PASS: 0 failure(s), 67 checks`;
hangsynth168 `RESULT PASS`;
release208 `ABSENT-SKIP scripts/test-release208.py absent at turn`;
assets235 `RESULT PASS`;
tmpimage245 `ABSENT-SKIP scripts/test-tmpimage245.py absent at turn`;
status183 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push281/push282 ABSENT-SKIP at turn this sweep, no remote-eq-HEAD line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push281 ABSENT-SKIP at turn, push282 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried (none).
- ABSENT: 4 — `scripts/test-push281.py`, `scripts/test-push282.py`, `scripts/test-release208.py`, `scripts/test-tmpimage245.py` absent at turn.
- `scripts/test-health224.py` — PASS rc0: script PRESENT 4084 B; `HEALTH224-AUDIT.md` PRESENT 20508 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->9 rejected`.
- `scripts/test-health223.py` — PASS rc0: script PRESENT 4076 B; `HEALTH223-AUDIT.md` PRESENT 20697 B; `PASS`; seed line `ok   seed: flipped count PASS: 10->9 rejected`.
- `scripts/test-push281.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH281-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push282.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH282-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276 (per SHAFIX90 audit), actual start governs `48c0dff12bbf47398384741b8a6b48fd0dbf271b`.
- `scripts/test-pitgate40.py` — PASS rc0: script PRESENT 8176 B; `PITGATE40-AUDIT.md` PRESENT 9719 B; overall `RESULT PASS: 0 failure(s), 67 checks`.
- `scripts/test-hangsynth168.py` — PASS rc0: script PRESENT 18102 B; `HANGSYNTH168-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-release208.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE208-AUDIT.md` ABSENT at prerun, PRESENT 31268 B at endprobe.
- `scripts/test-assets235.py` — PASS rc0: script PRESENT 21558 B; `ASSETS235-AUDIT.md` PRESENT 39498 B; overall `RESULT PASS`.
- `scripts/test-tmpimage245.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE245-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status183.py` — PASS rc0: script PRESENT 19391 B; `STATUS183-AUDIT.md` PRESENT 64232 B; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS183 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-status183.py` PRESENT 19391 B at prerun/turn/endprobe; `STATUS183-AUDIT.md` PRESENT 64232 B at prerun/endprobe.
- RELEASE208 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release208.py` ABSENT at prerun/turn/endprobe; `RELEASE208-AUDIT.md` ABSENT at prerun, PRESENT 31268 B at endprobe.
- HANGSYNTH168 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-hangsynth168.py` PRESENT 18102 B at prerun/turn/endprobe; `HANGSYNTH168-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS235 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-assets235.py` PRESENT 21558 B at prerun/turn/endprobe; `ASSETS235-AUDIT.md` PRESENT 39498 B at prerun/endprobe.
- TMPIMAGE245 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage245.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE245-AUDIT.md` ABSENT at prerun/endprobe.
- PITGATE40 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-pitgate40.py` PRESENT 8176 B at prerun/turn/endprobe; `PITGATE40-AUDIT.md` PRESENT 9719 B at prerun/endprobe.
- PUSH280 — in flight per brief (PUSH280-AUDIT.md slot noted, not listed here): PUSH281/PUSH282 successor push slots listed here ABSENT-SKIP: `scripts/test-push281.py` ABSENT at prerun/turn/endprobe; `PUSH281-AUDIT.md` ABSENT at prerun/endprobe; `scripts/test-push282.py` ABSENT at prerun/turn/endprobe; `PUSH282-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS183/RELEASE208/HANGSYNTH168/ASSETS235/TMPIMAGE245/PITGATE40/PUSH280 — state above each (HEALTH224 HEAD 48c0dff12bbf47398384741b8a6b48fd0dbf271b PASS6/ABSENT6-push280,push281,stocksess44,hangsynth168,tmpimage244,status183; actual start governs `48c0dff12bbf47398384741b8a6b48fd0dbf271b` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 8
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 4 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
8 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 8 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)
FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push281.py, scripts/test-push282.py, scripts/test-release208.py, scripts/test-tmpimage245.py

## Delta vs HEALTH224 (PASS6/ABSENT6)

HEALTH224 counts: PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13. HEALTH225 counts:
PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 6 → 8, FAIL-STATE 0 → 0,
ABSENT 6 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS6/ABSENT6
Full prior: PASS6/FAIL-STATE0/ABSENT6-push280,push281,stocksess44,hangsynth168,tmpimage244,status183
Full now: PASS8/FAIL-STATE0/ABSENT4-push281,push282,release208,tmpimage245
Compact prior: PASS6/FAIL-STATE0/ABSENT6-push280,push281,stocksess44,hangsynth168,tmpimage244,status183
Compact now: PASS8/FAIL-STATE0/ABSENT4-push281,push282,release208,tmpimage245
Shorthand now: PASS8/ABSENT4

Overlap PASS→PASS both sweeps (exact scripts): `test-health223.py`, `test-shafix90.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health224.py` (predecessor harness), `test-pitgate40.py` (new listed slot), `test-hangsynth168.py` (ABSENT HEALTH224 → PASS here, same script), `test-assets235.py` (successor of assets234 PASS HEALTH224 → PASS here), `test-status183.py` (ABSENT HEALTH224 → PASS here, same script).
Dropped from list here (PASS HEALTH224, no claim here): `test-health222.py`, `test-release207.py`, `test-assets234.py`, `test-stocksess44.py` (ABSENT HEALTH224, not listed here).
Successor slot changes here: `test-push282.py` (successor slot of push281 ABSENT HEALTH224 → ABSENT-SKIP here, push281 slot ABSENT HEALTH224 → ABSENT-SKIP here), `test-pitgate40.py` (new listed slot here PASS; dropped slot `test-stocksess44.py` ABSENT HEALTH224 not listed here), `test-release208.py` (successor of release207 PASS HEALTH224 → ABSENT-SKIP here, audit PRESENT endprobe), `test-assets235.py` (successor of assets234 PASS HEALTH224 → PASS here), `test-hangsynth168.py` (ABSENT HEALTH224 → PASS here), `test-status183.py` (ABSENT HEALTH224 → PASS here), `test-tmpimage245.py` (successor of tmpimage244 ABSENT HEALTH224 → ABSENT-SKIP here).
Not in this run list (in HEALTH224, no claim here): `test-health222.py`,
`test-push280.py`, `test-stocksess44.py`,
`test-release207.py`, `test-assets234.py`, `test-tmpimage244.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): `test-push281.py`.
Newly listed ABSENT here (successor/new slots): `test-push282.py`, `test-release208.py`, `test-tmpimage245.py`.
Dropped ABSENT here (PASS or successor here): `test-push280.py` ABSENT HEALTH224 not listed here, `test-stocksess44.py` ABSENT HEALTH224 not listed here, `test-hangsynth168.py` ABSENT HEALTH224 → PASS here, `test-tmpimage244.py` ABSENT HEALTH224 not listed here (successor tmpimage245 ABSENT-SKIP here), `test-status183.py` ABSENT HEALTH224 → PASS here.

In-flight state changes since HEALTH224: HEAD `48c0dff12bbf47398384741b8a6b48fd0dbf271b` → `48c0dff12bbf47398384741b8a6b48fd0dbf271b` headstart/prerun/turns/endprobe (stable; actual start governs headstart `48c0dff12bbf47398384741b8a6b48fd0dbf271b`);
STATUS183 → PASS here (script PRESENT, audit PRESENT);
RELEASE208 successor slot → ABSENT-SKIP here (script ABSENT, audit PRESENT endprobe);
HANGSYNTH168 → PASS here (script PRESENT, audit ABSENT);
ASSETS235 successor slot → PASS here (script PRESENT, audit PRESENT);
TMPIMAGE245 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
PITGATE40 listed slot → PASS here (script PRESENT, audit PRESENT);
PUSH281 → ABSENT-SKIP here; PUSH282 ABSENT-SKIP here;
SHAFIX90 PASS rc0 here; HEALTH223/HEALTH224 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH224; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health225.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHA
  (`48c0dff12bbf47398384741b8a6b48fd0dbf271b`),
  `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`,
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push281.py, scripts/test-push282.py, scripts/test-release208.py, scripts/test-tmpimage245.py`,
  `PASS6/ABSENT6`, `PASS8/ABSENT4`, `PASS6/FAIL-STATE0/ABSENT6-push280,push281,stocksess44,hangsynth168,tmpimage244,status183`, `PASS8/FAIL-STATE0/ABSENT4-push281,push282,release208,tmpimage245`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now`,
  `a46b3071d168a57264537c157d3ee805ef354f69`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `live hangsynth163 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 67 checks`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push281.py absent at turn`,
  `ABSENT-SKIP scripts/test-push282.py absent at turn`,
  `ABSENT-SKIP scripts/test-release208.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage245.py absent at turn`,
  `ok   seed: flipped count PASS: 8->9 rejected`, `ok   seed: flipped count PASS: 6->9 rejected`, `ok   seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS183/RELEASE208/HANGSYNTH168/ASSETS235/TMPIMAGE245/PITGATE40/PUSH280`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status183.py`,
  `STATUS183-AUDIT.md`, `scripts/test-release208.py`, `RELEASE208-AUDIT.md`,
  `scripts/test-hangsynth168.py`, `HANGSYNTH168-AUDIT.md`,
  `scripts/test-assets235.py`, `ASSETS235-AUDIT.md`,
  `scripts/test-tmpimage245.py`, `TMPIMAGE245-AUDIT.md`,
  `scripts/test-pitgate40.py`, `PITGATE40-AUDIT.md`,
  `scripts/test-push281.py`, `PUSH281-AUDIT.md`,
  `scripts/test-push282.py`, `PUSH282-AUDIT.md`,
  `PUSH280-AUDIT.md`,
  `scripts/test-health224.py`, `HEALTH224-AUDIT.md`,
  `scripts/test-health223.py`, `HEALTH223-AUDIT.md`,
  `scripts/test-shafix90.py`, `SHAFIX90-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health225/` with count token
  flipped (`PASS: 8` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health225-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 8->9 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health225-test-health225.py.log`).

## Cleanup

Scratch `tmp/phase-health225/` removed at lane end, verified absent
(`logs/phase-health225-cleanup.log`).
Deliverables only: `HEALTH225-AUDIT.md`, `scripts/test-health225.py`,
`logs/phase-health225-*.log`.
