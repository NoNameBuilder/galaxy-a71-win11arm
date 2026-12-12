# HEALTH227-AUDIT — harness health snapshot #227 (health226, health225, push282, push283, shafix90, photorec41, hangsynth169, release209, assets237, tmpimage247, status185, safety1; 12 listed, 9 executed PASS listed, 0 executed FAIL listed, 3 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH227 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health227/`, removed at end).
Evidence: `logs/phase-health227-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (none this sweep).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push282 executed PASS rc0 with
`PASS remote-eq-HEAD remote=5052183091236757247c70d546acdd4816f83e7a HEAD=5052183091236757247c70d546acdd4816f83e7a COMMIT=5052183091236757247c70d546acdd4816f83e7a`
and `OVERALL PASS (0 fail)` (`logs/phase-health227-test-push282.py.log`); push283 ABSENT-SKIP at turn
(`logs/phase-health227-test-push283.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH227 in-flight state: brief states in-flight
STATUS185/RELEASE209/HANGSYNTH169/ASSETS237/TMPIMAGE247/PHOTOREC41/PUSH282
(HEALTH226 HEAD b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a stable PASS10/ABSENT2 push282+hangsynth169; actual start governs).
HEAD start/headstart/prerun `5052183091236757247c70d546acdd4816f83e7a`, HEAD turns/endprobe `5052183091236757247c70d546acdd4816f83e7a` (actual start governs `5052183091236757247c70d546acdd4816f83e7a`).

## HEAD (start/end)

- HEAD start (headstart): `5052183091236757247c70d546acdd4816f83e7a`
  (`logs/phase-health227-headstart.log`).
- HEAD prerun: `5052183091236757247c70d546acdd4816f83e7a`.
- HEAD turns: 12 listed + substitute at `5052183091236757247c70d546acdd4816f83e7a` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `5052183091236757247c70d546acdd4816f83e7a` (stable through sweep turns).
- HEAD end: see `logs/phase-health227-seed.log`, `logs/phase-health227-cleanup.log`, `logs/phase-health227-test-health227.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `5052183091236757247c70d546acdd4816f83e7a`.
- HEALTH226 HEAD start `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` → endprobe `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` (HEALTH226 PASS10/ABSENT2-push282,hangsynth169); brief HEALTH227 context HEAD `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` PASS10/ABSENT2 (actual start governs `5052183091236757247c70d546acdd4816f83e7a`).
- ABSENT-SKIP: 3 at turn — `scripts/test-push283.py`, `scripts/test-tmpimage247.py`, `scripts/test-status185.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health227-test-shafix71-substitute.log`).
  `scripts/test-health226.py` PRESENT 3777 B at prerun/turn/endprobe; `HEALTH226-AUDIT.md` PRESENT 20241 B at prerun/endprobe;
  `scripts/test-health225.py` PRESENT 3978 B at prerun/turn/endprobe; `HEALTH225-AUDIT.md` PRESENT 20240 B at prerun/endprobe;
  `scripts/test-push282.py` PRESENT 10345 B at prerun/turn/endprobe; `PUSH282-AUDIT.md` PRESENT 4374 B at prerun/endprobe;
  `scripts/test-push283.py` ABSENT at prerun/turn/endprobe; `PUSH283-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-photorec41.py` PRESENT 7404 B at prerun/turn/endprobe; `PHOTOREC41-AUDIT.md` PRESENT 12280 B at prerun/endprobe;
  `scripts/test-hangsynth169.py` PRESENT 14573 B at prerun/turn/endprobe; `HANGSYNTH169-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release209.py` PRESENT 15190 B at prerun/turn/endprobe; `RELEASE209-AUDIT.md` PRESENT 30647 B at prerun/endprobe;
  `scripts/test-assets237.py` PRESENT 26427 B at prerun/turn/endprobe; `ASSETS237-AUDIT.md` PRESENT 41507 B at prerun/endprobe;
  `scripts/test-tmpimage247.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE247-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status185.py` ABSENT at prerun/turn/endprobe; `STATUS185-AUDIT.md` PRESENT 64058 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn, 1 substitute extra; 9 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health226.py | 0 | (none) | logs/phase-health227-test-health226.py.log |
 | scripts/test-health225.py | 0 | (none) | logs/phase-health227-test-health225.py.log |
 | scripts/test-push282.py | 0 | (none) | logs/phase-health227-test-push282.py.log |
 | scripts/test-push283.py | ABSENT-SKIP | (none) | logs/phase-health227-test-push283.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health227-test-shafix90.py.log |
 | scripts/test-photorec41.py | 0 | (none) | logs/phase-health227-test-photorec41.py.log |
 | scripts/test-hangsynth169.py | 0 | (none) | logs/phase-health227-test-hangsynth169.py.log |
 | scripts/test-release209.py | 0 | (none) | logs/phase-health227-test-release209.py.log |
 | scripts/test-assets237.py | 0 | (none) | logs/phase-health227-test-assets237.py.log |
 | scripts/test-tmpimage247.py | ABSENT-SKIP | (none) | logs/phase-health227-test-tmpimage247.py.log |
 | scripts/test-status185.py | ABSENT-SKIP | (none) | logs/phase-health227-test-status185.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health227-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health227-test-shafix71-substitute.log |

Per-log overall lines: health226 `PASS`;
health225 `PASS`;
push282 `OVERALL PASS (0 fail)`;
push283 `ABSENT-SKIP scripts/test-push283.py absent at turn`;
shafix90 `PASS`;
photorec41 `OVERALL PASS` (`RESULT passes=84 fails=0 scratch_absent=True`);
hangsynth169 `RESULT PASS`;
release209 `RESULT PASS`;
assets237 `RESULT PASS`;
tmpimage247 `ABSENT-SKIP scripts/test-tmpimage247.py absent at turn`;
status185 `ABSENT-SKIP scripts/test-status185.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push282 PASS rc0 remote-eq-HEAD equal this sweep, push283 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push282 PASS remote-eq-HEAD equal, push283 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (none).
- ABSENT: 3 — `scripts/test-push283.py`, `scripts/test-tmpimage247.py`, `scripts/test-status185.py` absent at turn.
- `scripts/test-health226.py` — PASS rc0: script PRESENT 3777 B; `HEALTH226-AUDIT.md` PRESENT 20241 B; `PASS`; seed line `ok   seed: flipped count PASS: 10->9 rejected`.
- `scripts/test-health225.py` — PASS rc0: script PRESENT 3978 B; `HEALTH225-AUDIT.md` PRESENT 20240 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->9 rejected`.
- `scripts/test-push282.py` — PASS rc0: script PRESENT 10345 B; `PUSH282-AUDIT.md` PRESENT 4374 B; overall `OVERALL PASS (0 fail)`; remote line `PASS remote-eq-HEAD remote=5052183091236757247c70d546acdd4816f83e7a HEAD=5052183091236757247c70d546acdd4816f83e7a COMMIT=5052183091236757247c70d546acdd4816f83e7a`.
- `scripts/test-push283.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH283-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276 (per SHAFIX90 audit), actual start governs `5052183091236757247c70d546acdd4816f83e7a`.
- `scripts/test-photorec41.py` — PASS rc0: script PRESENT 7404 B; `PHOTOREC41-AUDIT.md` PRESENT 12280 B; overall `OVERALL PASS`; result line `RESULT passes=84 fails=0 scratch_absent=True`.
- `scripts/test-hangsynth169.py` — PASS rc0: script PRESENT 14573 B at prerun/turn/endprobe; `HANGSYNTH169-AUDIT.md` ABSENT at prerun/endprobe; overall `RESULT PASS`; line `snapshot-or-absent PRESENT: RELEASE208-AUDIT.md`.
- `scripts/test-release209.py` — PASS rc0: script PRESENT 15190 B; `RELEASE209-AUDIT.md` PRESENT 30647 B; overall `RESULT PASS`.
- `scripts/test-assets237.py` — PASS rc0: script PRESENT 26427 B; `ASSETS237-AUDIT.md` PRESENT 41507 B; overall `RESULT PASS`.
- `scripts/test-tmpimage247.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE247-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status185.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS185-AUDIT.md` PRESENT 64058 B at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS185 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status185.py` ABSENT at prerun/turn/endprobe; `STATUS185-AUDIT.md` PRESENT 64058 B at prerun/endprobe.
- RELEASE209 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-release209.py` PRESENT 15190 B at prerun/turn/endprobe; `RELEASE209-AUDIT.md` PRESENT 30647 B at prerun/endprobe.
- HANGSYNTH169 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-hangsynth169.py` PRESENT 14573 B at prerun/turn/endprobe; `HANGSYNTH169-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS237 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-assets237.py` PRESENT 26427 B at prerun/turn/endprobe; `ASSETS237-AUDIT.md` PRESENT 41507 B at prerun/endprobe.
- TMPIMAGE247 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage247.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE247-AUDIT.md` ABSENT at prerun/endprobe.
- PHOTOREC41 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-photorec41.py` PRESENT 7404 B at prerun/turn/endprobe; `PHOTOREC41-AUDIT.md` PRESENT 12280 B at prerun/endprobe.
- PUSH282 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-push282.py` PRESENT 10345 B at prerun/turn/endprobe; `PUSH282-AUDIT.md` PRESENT 4374 B at prerun/endprobe.
  PUSH283 successor slot listed here ABSENT-SKIP: `scripts/test-push283.py` ABSENT at prerun/turn/endprobe; `PUSH283-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS185/RELEASE209/HANGSYNTH169/ASSETS237/TMPIMAGE247/PHOTOREC41/PUSH282 — state above each (HEALTH226 HEAD b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a stable PASS10/ABSENT2 push282+hangsynth169; actual start governs `5052183091236757247c70d546acdd4816f83e7a` headstart/prerun/turns/endprobe).

## Summary counts

- PASS: 9
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 3 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
9 listed executed PASS runs + substitute, 0 FAIL-STATE among listed.
PASS 9 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)
FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (3): scripts/test-push283.py, scripts/test-tmpimage247.py, scripts/test-status185.py

## Delta vs HEALTH226 (PASS10/ABSENT2)

HEALTH226 counts: PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13. HEALTH227 counts:
PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 3, TOTAL: 13. PASS count 10 → 9, FAIL-STATE 0 → 0,
ABSENT 2 → 3, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS10/ABSENT2
Full prior: PASS10/FAIL-STATE0/ABSENT2-push282,hangsynth169
Full now: PASS9/FAIL-STATE0/ABSENT3-push283,tmpimage247,status185
Compact prior: PASS10/FAIL-STATE0/ABSENT2-push282,hangsynth169
Compact now: PASS9/FAIL-STATE0/ABSENT3-push283,tmpimage247,status185
Shorthand now: PASS9/ABSENT3

Overlap PASS→PASS both sweeps (exact scripts): `test-health225.py`, `test-shafix90.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health226.py` (predecessor harness), `test-photorec41.py` (new listed slot), `test-hangsynth169.py` (ABSENT HEALTH226 → PASS here, same script), `test-push282.py` (ABSENT HEALTH226 → PASS here, same script), `test-release209.py` (successor of release208 PASS HEALTH226 → PASS here), `test-assets237.py` (successor of assets236 PASS HEALTH226 → PASS here).
Dropped from list here (PASS HEALTH226, no claim here): `test-health224.py`, `test-push281.py`, `test-devsess43.py`, `test-release208.py`, `test-assets236.py`, `test-tmpimage245.py`, `test-status184.py`.
Successor slot changes here: `test-push282.py` (ABSENT HEALTH226 → PASS here), `test-push283.py` (new successor slot here ABSENT-SKIP), `test-photorec41.py` (new listed slot here PASS; dropped slot `test-devsess43.py` PASS HEALTH226 not listed here), `test-hangsynth169.py` (ABSENT HEALTH226 → PASS here), `test-release209.py` (successor of release208 PASS HEALTH226 → PASS here), `test-assets237.py` (successor of assets236 PASS HEALTH226 → PASS here), `test-tmpimage247.py` (successor of tmpimage245 PASS HEALTH226 → ABSENT-SKIP here), `test-status185.py` (successor of status184 PASS HEALTH226 → ABSENT-SKIP here).
Not in this run list (in HEALTH226, no claim here): `test-health224.py`,
`test-push281.py`, `test-devsess43.py`,
`test-release208.py`, `test-assets236.py`, `test-tmpimage245.py`, `test-status184.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): (none)
Newly listed ABSENT here (successor/new slots): `test-push283.py`, `test-tmpimage247.py`, `test-status185.py`.
Dropped ABSENT here (PASS here): `test-push282.py` ABSENT HEALTH226 → PASS here, `test-hangsynth169.py` ABSENT HEALTH226 → PASS here.

In-flight state changes since HEALTH226: HEAD `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` → `5052183091236757247c70d546acdd4816f83e7a` headstart/prerun/turns/endprobe (actual start governs headstart `5052183091236757247c70d546acdd4816f83e7a`);
STATUS185 successor slot → ABSENT-SKIP here (script ABSENT, audit PRESENT);
RELEASE209 successor slot → PASS here (script PRESENT, audit PRESENT);
HANGSYNTH169 → PASS here (script PRESENT, audit ABSENT);
ASSETS237 successor slot → PASS here (script PRESENT, audit PRESENT);
TMPIMAGE247 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
PHOTOREC41 listed slot → PASS here (script PRESENT, audit PRESENT);
PUSH282 → PASS here; PUSH283 ABSENT-SKIP here;
SHAFIX90 PASS rc0 here; HEALTH225/HEALTH226 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH226; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health227.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHA
  (`5052183091236757247c70d546acdd4816f83e7a`),
  `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`,
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (3): scripts/test-push283.py, scripts/test-tmpimage247.py, scripts/test-status185.py`,
  `PASS10/ABSENT2`, `PASS9/ABSENT3`, `PASS10/FAIL-STATE0/ABSENT2-push282,hangsynth169`, `PASS9/FAIL-STATE0/ABSENT3-push283,tmpimage247,status185`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now`,
  `a46b3071d168a57264537c157d3ee805ef354f69`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `live hangsynth163 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT passes=84 fails=0 scratch_absent=True`,
  `OVERALL PASS`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push283.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage247.py absent at turn`,
  `ABSENT-SKIP scripts/test-status185.py absent at turn`,
  `ok   seed: flipped count PASS: 9->8 rejected`, `ok   seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped count PASS: 8->9 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS185/RELEASE209/HANGSYNTH169/ASSETS237/TMPIMAGE247/PHOTOREC41/PUSH282`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  `PASS remote-eq-HEAD remote=5052183091236757247c70d546acdd4816f83e7a HEAD=5052183091236757247c70d546acdd4816f83e7a COMMIT=5052183091236757247c70d546acdd4816f83e7a`,
  `snapshot-or-absent PRESENT: RELEASE208-AUDIT.md`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status185.py`,
  `STATUS185-AUDIT.md`, `scripts/test-release209.py`, `RELEASE209-AUDIT.md`,
  `scripts/test-hangsynth169.py`, `HANGSYNTH169-AUDIT.md`,
  `scripts/test-assets237.py`, `ASSETS237-AUDIT.md`,
  `scripts/test-tmpimage247.py`, `TMPIMAGE247-AUDIT.md`,
  `scripts/test-photorec41.py`, `PHOTOREC41-AUDIT.md`,
  `scripts/test-push282.py`, `PUSH282-AUDIT.md`,
  `scripts/test-push283.py`, `PUSH283-AUDIT.md`,
  `scripts/test-health226.py`, `HEALTH226-AUDIT.md`,
  `scripts/test-health225.py`, `HEALTH225-AUDIT.md`,
  `scripts/test-shafix90.py`, `SHAFIX90-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health227/` with count token
  flipped (`PASS: 9` → `PASS: 8`) must FAIL rc1
  (`logs/phase-health227-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 9->8 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health227-test-health227.py.log`).

## Cleanup

Scratch `tmp/phase-health227/` removed at lane end, verified absent
(`logs/phase-health227-cleanup.log`).
Deliverables only: `HEALTH227-AUDIT.md`, `scripts/test-health227.py`,
`logs/phase-health227-*.log`.
