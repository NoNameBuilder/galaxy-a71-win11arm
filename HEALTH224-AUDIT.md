# HEALTH224-AUDIT — harness health snapshot #224 (health223, health222, push280, push281, shafix90, stocksess44, hangsynth168, release207, assets234, tmpimage244, status183, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH224 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health224/`, removed at end).
Evidence: `logs/phase-health224-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (none this sweep).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push280 and push281 both
ABSENT-SKIP at turn (`logs/phase-health224-test-push280.py.log`,
`logs/phase-health224-test-push281.py.log`), no remote-eq-HEAD line executed,
no lag failure.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH224 in-flight state: brief states in-flight
STATUS183/RELEASE207/HANGSYNTH168/ASSETS234/TMPIMAGE244/STOCKSESS44/PUSH280
(HEALTH223 HEAD b8c0526d6b57ea861315a1d973c8a16d2bd278f4 stable PASS10/ABSENT2; actual start governs).
HEAD start/headstart/prerun `48c0dff12bbf47398384741b8a6b48fd0dbf271b`, HEAD turns/endprobe `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (actual start governs `48c0dff12bbf47398384741b8a6b48fd0dbf271b`).

## HEAD (start/end)

- HEAD start (headstart): `48c0dff12bbf47398384741b8a6b48fd0dbf271b`
  (`logs/phase-health224-headstart.log`).
- HEAD prerun: `48c0dff12bbf47398384741b8a6b48fd0dbf271b`.
- HEAD turns: 12 listed + substitute at `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (stable through sweep turns).
- HEAD end: see `logs/phase-health224-seed.log`, `logs/phase-health224-cleanup.log`, `logs/phase-health224-test-health224.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `48c0dff12bbf47398384741b8a6b48fd0dbf271b`.
- HEALTH223 HEAD start `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` → endprobe `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` (HEALTH223 PASS10/ABSENT2-push280,hangsynth167); brief HEALTH224 context HEAD `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` PASS10/ABSENT2 (actual start governs `48c0dff12bbf47398384741b8a6b48fd0dbf271b`).
- ABSENT-SKIP: 6 at turn — `scripts/test-push280.py`, `scripts/test-push281.py`, `scripts/test-stocksess44.py`, `scripts/test-hangsynth168.py`, `scripts/test-tmpimage244.py`, `scripts/test-status183.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health224-test-shafix71-substitute.log`).
  `scripts/test-health223.py` PRESENT 4076 B at prerun/turn/endprobe; `HEALTH223-AUDIT.md` PRESENT 20697 B at prerun/endprobe;
  `scripts/test-health222.py` PRESENT 3983 B at prerun/turn/endprobe; `HEALTH222-AUDIT.md` PRESENT 21725 B at prerun/endprobe;
  `scripts/test-push280.py` ABSENT at prerun/turn, PRESENT 10553 B at endprobe; `PUSH280-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push281.py` ABSENT at prerun/turn/endprobe; `PUSH281-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-stocksess44.py` ABSENT at prerun/turn, PRESENT 11189 B at endprobe; `STOCKSESS44-AUDIT.md` PRESENT 14949 B at prerun/endprobe;
  `scripts/test-hangsynth168.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH168-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release207.py` PRESENT 15209 B at prerun, PRESENT 15546 B at turn/endprobe; `RELEASE207-AUDIT.md` PRESENT 31183 B at prerun/endprobe;
  `scripts/test-assets234.py` PRESENT 20228 B at prerun/turn/endprobe; `ASSETS234-AUDIT.md` PRESENT 37470 B at prerun/endprobe;
  `scripts/test-tmpimage244.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE244-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status183.py` ABSENT at prerun/turn/endprobe; `STATUS183-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health223.py | 0 | (none) | logs/phase-health224-test-health223.py.log |
 | scripts/test-health222.py | 0 | (none) | logs/phase-health224-test-health222.py.log |
 | scripts/test-push280.py | ABSENT-SKIP | (none) | logs/phase-health224-test-push280.py.log |
 | scripts/test-push281.py | ABSENT-SKIP | (none) | logs/phase-health224-test-push281.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health224-test-shafix90.py.log |
 | scripts/test-stocksess44.py | ABSENT-SKIP | (none) | logs/phase-health224-test-stocksess44.py.log |
 | scripts/test-hangsynth168.py | ABSENT-SKIP | (none) | logs/phase-health224-test-hangsynth168.py.log |
 | scripts/test-release207.py | 0 | (none) | logs/phase-health224-test-release207.py.log |
 | scripts/test-assets234.py | 0 | (none) | logs/phase-health224-test-assets234.py.log |
 | scripts/test-tmpimage244.py | ABSENT-SKIP | (none) | logs/phase-health224-test-tmpimage244.py.log |
 | scripts/test-status183.py | ABSENT-SKIP | (none) | logs/phase-health224-test-status183.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health224-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health224-test-shafix71-substitute.log |

Per-log overall lines: health223 `PASS`;
health222 `PASS`;
push280 `ABSENT-SKIP scripts/test-push280.py absent at turn`;
push281 `ABSENT-SKIP scripts/test-push281.py absent at turn`;
shafix90 `PASS`;
stocksess44 `ABSENT-SKIP scripts/test-stocksess44.py absent at turn`;
hangsynth168 `ABSENT-SKIP scripts/test-hangsynth168.py absent at turn`;
release207 `RESULT PASS`;
assets234 `RESULT PASS`;
tmpimage244 `ABSENT-SKIP scripts/test-tmpimage244.py absent at turn`;
status183 `ABSENT-SKIP scripts/test-status183.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push280/push281 ABSENT-SKIP at turn this sweep, no remote-eq-HEAD line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push280 ABSENT-SKIP at turn, push281 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one executed run each, FAIL not retried (none).
- ABSENT: 6 — `scripts/test-push280.py`, `scripts/test-push281.py`, `scripts/test-stocksess44.py`, `scripts/test-hangsynth168.py`, `scripts/test-tmpimage244.py`, `scripts/test-status183.py` absent at turn.
- `scripts/test-health223.py` — PASS rc0: script PRESENT 4076 B; `HEALTH223-AUDIT.md` PRESENT 20697 B; `PASS`; seed line `ok   seed: flipped count PASS: 10->9 rejected`.
- `scripts/test-health222.py` — PASS rc0: script PRESENT 3983 B; `HEALTH222-AUDIT.md` PRESENT 21725 B; `PASS`; seed line `ok   seed: flipped count PASS: 11->10 rejected`.
- `scripts/test-push280.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 10553 B at endprobe; `PUSH280-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push281.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH281-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276 (per SHAFIX90 audit), actual start governs `48c0dff12bbf47398384741b8a6b48fd0dbf271b`.
- `scripts/test-stocksess44.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 11189 B at endprobe; `STOCKSESS44-AUDIT.md` PRESENT 14949 B at prerun/endprobe.
- `scripts/test-hangsynth168.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH168-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release207.py` — PASS rc0: script PRESENT 15209 B at prerun, PRESENT 15546 B at turn/endprobe; `RELEASE207-AUDIT.md` PRESENT 31183 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-assets234.py` — PASS rc0: script PRESENT 20228 B at prerun/turn/endprobe; `ASSETS234-AUDIT.md` PRESENT 37470 B at prerun/endprobe; overall `RESULT PASS`.
- `scripts/test-tmpimage244.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE244-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status183.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS183-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS183 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status183.py` ABSENT at prerun/turn/endprobe; `STATUS183-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE207 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-release207.py` PRESENT 15209 B at prerun, PRESENT 15546 B at turn/endprobe; `RELEASE207-AUDIT.md` PRESENT 31183 B at prerun/endprobe.
- HANGSYNTH168 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth168.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH168-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS234 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-assets234.py` PRESENT 20228 B at prerun/turn/endprobe; `ASSETS234-AUDIT.md` PRESENT 37470 B at prerun/endprobe.
- TMPIMAGE244 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage244.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE244-AUDIT.md` ABSENT at prerun/endprobe.
- STOCKSESS44 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-stocksess44.py` ABSENT at prerun/turn, PRESENT 11189 B at endprobe; `STOCKSESS44-AUDIT.md` PRESENT 14949 B at prerun/endprobe.
- PUSH280 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push280.py` ABSENT at prerun/turn, PRESENT 10553 B at endprobe; `PUSH280-AUDIT.md` ABSENT at prerun/endprobe.
  PUSH281 successor push slot listed here ABSENT-SKIP: `scripts/test-push281.py` ABSENT at prerun/turn/endprobe; `PUSH281-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS183/RELEASE207/HANGSYNTH168/ASSETS234/TMPIMAGE244/STOCKSESS44/PUSH280 — state above each (HEALTH223 HEAD b8c0526d6b57ea861315a1d973c8a16d2bd278f4 PASS10/ABSENT2-push280,hangsynth167; actual start governs `48c0dff12bbf47398384741b8a6b48fd0dbf271b` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (6): scripts/test-push280.py, scripts/test-push281.py, scripts/test-stocksess44.py, scripts/test-hangsynth168.py, scripts/test-tmpimage244.py, scripts/test-status183.py

## Delta vs HEALTH223 (PASS10/ABSENT2-push280,hangsynth167)

HEALTH223 counts: PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13. HEALTH224 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 10 → 6, FAIL-STATE 0 → 0,
ABSENT 2 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS10/ABSENT2
Full prior: PASS10/FAIL-STATE0/ABSENT2-push280,hangsynth167
Full now: PASS6/FAIL-STATE0/ABSENT6-push280,push281,stocksess44,hangsynth168,tmpimage244,status183
Compact prior: PASS10/FAIL-STATE0/ABSENT2-push280,hangsynth167
Compact now: PASS6/FAIL-STATE0/ABSENT6-push280,push281,stocksess44,hangsynth168,tmpimage244,status183
Shorthand now: PASS6/ABSENT6

Overlap PASS→PASS both sweeps (exact scripts): `test-health222.py`, `test-shafix90.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health223.py` (predecessor harness), `test-release207.py` (successor of release206 PASS HEALTH223 → PASS here), `test-assets234.py` (successor of assets232 PASS HEALTH223 → PASS here).
Dropped from list here (PASS HEALTH223, no claim here): `test-health221.py`, `test-push279.py`, `test-phoneready42.py`.
Successor slot changes here: `test-push281.py` (successor slot of push280 ABSENT HEALTH223 → ABSENT-SKIP here, push280 slot ABSENT HEALTH223 → ABSENT-SKIP at turn here, PRESENT endprobe), `test-stocksess44.py` (new listed slot here ABSENT-SKIP at turn, PRESENT endprobe; dropped slot `test-phoneready42.py` PASS HEALTH223 not listed here), `test-release207.py` (successor of release206 PASS HEALTH223 → PASS here), `test-assets234.py` (successor of assets232 PASS HEALTH223 → PASS here), `test-hangsynth168.py` (successor of hangsynth167 ABSENT HEALTH223 → ABSENT-SKIP here), `test-status183.py` (successor of status182 PASS HEALTH223 → ABSENT-SKIP here), `test-tmpimage244.py` (successor of tmpimage242 PASS HEALTH223 → ABSENT-SKIP here).
Not in this run list (in HEALTH223, no claim here): `test-health221.py`,
`test-push279.py`, `test-phoneready42.py`, `test-hangsynth167.py`,
`test-release206.py`, `test-assets232.py`, `test-tmpimage242.py`,
`test-status182.py` (`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): `test-push280.py`.
Newly listed ABSENT here (successor/new slots): `test-push281.py`, `test-stocksess44.py`, `test-hangsynth168.py`, `test-tmpimage244.py`, `test-status183.py`.
Dropped ABSENT here (PASS or successor here): `test-hangsynth167.py` ABSENT HEALTH223 not listed here (successor hangsynth168 ABSENT-SKIP here).

In-flight state changes since HEALTH223: HEAD `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` → `48c0dff12bbf47398384741b8a6b48fd0dbf271b` headstart/prerun/turns/endprobe (moved; actual start governs headstart `48c0dff12bbf47398384741b8a6b48fd0dbf271b`);
STATUS183 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
RELEASE207 successor slot → PASS here (script PRESENT, audit PRESENT);
HANGSYNTH168 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS234 successor slot → PASS here (script PRESENT, audit PRESENT);
TMPIMAGE244 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
STOCKSESS44 listed slot → ABSENT-SKIP at turn here (script PRESENT endprobe, audit PRESENT);
PUSH280 → ABSENT-SKIP at turn here (script PRESENT endprobe); PUSH281 ABSENT-SKIP here;
SHAFIX90 PASS rc0 here; HEALTH222/HEALTH223 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH223; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health224.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHA
  (`48c0dff12bbf47398384741b8a6b48fd0dbf271b`),
  `b8c0526d6b57ea861315a1d973c8a16d2bd278f4`,
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (6): scripts/test-push280.py, scripts/test-push281.py, scripts/test-stocksess44.py, scripts/test-hangsynth168.py, scripts/test-tmpimage244.py, scripts/test-status183.py`,
  `PASS10/ABSENT2`, `PASS6/ABSENT6`, `PASS10/FAIL-STATE0/ABSENT2-push280,hangsynth167`, `PASS6/FAIL-STATE0/ABSENT6-push280,push281,stocksess44,hangsynth168,tmpimage244,status183`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now`,
  `a46b3071d168a57264537c157d3ee805ef354f69`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `live hangsynth163 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push280.py absent at turn`,
  `ABSENT-SKIP scripts/test-push281.py absent at turn`,
  `ABSENT-SKIP scripts/test-stocksess44.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth168.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage244.py absent at turn`,
  `ABSENT-SKIP scripts/test-status183.py absent at turn`,
  `ok   seed: flipped count PASS: 6->9 rejected`, `ok   seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped count PASS: 11->10 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS183/RELEASE207/HANGSYNTH168/ASSETS234/TMPIMAGE244/STOCKSESS44/PUSH280`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status183.py`,
  `STATUS183-AUDIT.md`, `scripts/test-release207.py`, `RELEASE207-AUDIT.md`,
  `scripts/test-hangsynth168.py`, `HANGSYNTH168-AUDIT.md`,
  `scripts/test-assets234.py`, `ASSETS234-AUDIT.md`,
  `scripts/test-tmpimage244.py`, `TMPIMAGE244-AUDIT.md`,
  `scripts/test-stocksess44.py`, `STOCKSESS44-AUDIT.md`,
  `scripts/test-push280.py`, `PUSH280-AUDIT.md`,
  `scripts/test-push281.py`, `PUSH281-AUDIT.md`,
  `scripts/test-health223.py`, `HEALTH223-AUDIT.md`,
  `scripts/test-health222.py`, `HEALTH222-AUDIT.md`,
  `scripts/test-shafix90.py`, `SHAFIX90-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health224/` with count token
  flipped (`PASS: 6` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health224-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 6->9 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health224-test-health224.py.log`).

## Cleanup

Scratch `tmp/phase-health224/` removed at lane end, verified absent
(`logs/phase-health224-cleanup.log`).
Deliverables only: `HEALTH224-AUDIT.md`, `scripts/test-health224.py`,
`logs/phase-health224-*.log`.
