# HEALTH226-AUDIT — harness health snapshot #226 (health225, health224, push281, push282, shafix90, devsess43, hangsynth169, release208, assets236, tmpimage245, status184, safety1; 12 listed, 10 executed PASS listed, 0 executed FAIL listed, 2 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH226 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health226/`, removed at end).
Evidence: `logs/phase-health226-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (none this sweep).
Note: `scripts/test-health225.py` first invocation output was lost to a runner log-path bug before any log write; the logged rerun is the sole counted run (1 retry, no FAIL retry).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) pre-existing 3673 B at prerun/endprobe, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push281 executed PASS rc0 with
`PASS remote-eq-HEAD remote=b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a HEAD=b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a COMMIT=b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`
and `OVERALL PASS (0 fail)` (`logs/phase-health226-test-push281.py.log`); push282 ABSENT-SKIP at turn
(`logs/phase-health226-test-push282.py.log`), no remote-eq-HEAD line executed there.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH226 in-flight state: brief states in-flight
STATUS184/RELEASE208/HANGSYNTH169/ASSETS236/TMPIMAGE245/DEVSESS43/PUSH281
(HEALTH225 HEAD 48c0dff12bbf47398384741b8a6b48fd0dbf271b stable PASS8/ABSENT4; actual start governs).
HEAD start/headstart/prerun `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`, HEAD turns/endprobe `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` (actual start governs `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`).

## HEAD (start/end)

- HEAD start (headstart): `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`
  (`logs/phase-health226-headstart.log`).
- HEAD prerun: `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`.
- HEAD turns: 12 listed + substitute at `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` (HEAD-at-turn in each log; stable through sweep turns).
- HEAD endprobe: `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` (stable through sweep turns).
- HEAD end: see `logs/phase-health226-seed.log`, `logs/phase-health226-cleanup.log`, `logs/phase-health226-test-health226.py.log` at audit write; actual end governs there. Endprobe HEAD quoted above `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`.
- HEALTH225 HEAD start `48c0dff12bbf47398384741b8a6b48fd0dbf271b` → endprobe `48c0dff12bbf47398384741b8a6b48fd0dbf271b` (HEALTH225 PASS8/ABSENT4-push281,push282,release208,tmpimage245); brief HEALTH226 context HEAD `48c0dff12bbf47398384741b8a6b48fd0dbf271b` PASS8/ABSENT4 (actual start governs `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`). Prior HEALTH224 HEAD `48c0dff12bbf47398384741b8a6b48fd0dbf271b` noted for chain.
- ABSENT-SKIP: 2 at turn — `scripts/test-push282.py`, `scripts/test-hangsynth169.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health226-test-shafix71-substitute.log`).
  `scripts/test-health225.py` PRESENT 3978 B at prerun/turn/endprobe; `HEALTH225-AUDIT.md` PRESENT 20240 B at prerun/endprobe;
  `scripts/test-health224.py` PRESENT 4084 B at prerun/turn/endprobe; `HEALTH224-AUDIT.md` PRESENT 20508 B at prerun/endprobe;
  `scripts/test-push281.py` PRESENT 10437 B at prerun/turn/endprobe; `PUSH281-AUDIT.md` PRESENT 4361 B at prerun/endprobe;
  `scripts/test-push282.py` ABSENT at prerun/turn/endprobe; `PUSH282-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix90.py` PRESENT 3393 B at prerun/turn/endprobe; `SHAFIX90-AUDIT.md` PRESENT 3894 B at prerun/endprobe;
  `scripts/test-devsess43.py` PRESENT 7117 B at prerun/turn/endprobe; `DEVSESS43-AUDIT.md` PRESENT 20497 B at prerun/endprobe;
  `scripts/test-hangsynth169.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH169-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release208.py` PRESENT 15289 B at prerun/turn/endprobe; `RELEASE208-AUDIT.md` PRESENT 31372 B at prerun/endprobe;
  `scripts/test-assets236.py` PRESENT 25887 B at prerun/turn/endprobe; `ASSETS236-AUDIT.md` PRESENT 40733 B at prerun/endprobe;
  `scripts/test-tmpimage245.py` PRESENT 4173 B at prerun/turn/endprobe; `TMPIMAGE245-AUDIT.md` PRESENT 20371 B at prerun/endprobe;
  `scripts/test-status184.py` PRESENT 19674 B at prerun/turn/endprobe; `STATUS184-AUDIT.md` PRESENT 63064 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/turn/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/turn/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 2 ABSENT-SKIP at turn, 1 substitute extra; 10 executed listed runs PASS + 0 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health225.py | 0 | (none) | logs/phase-health226-test-health225.py.log |
 | scripts/test-health224.py | 0 | (none) | logs/phase-health226-test-health224.py.log |
 | scripts/test-push281.py | 0 | (none) | logs/phase-health226-test-push281.py.log |
 | scripts/test-push282.py | ABSENT-SKIP | (none) | logs/phase-health226-test-push282.py.log |
 | scripts/test-shafix90.py | 0 | (none) | logs/phase-health226-test-shafix90.py.log |
 | scripts/test-devsess43.py | 0 | (none) | logs/phase-health226-test-devsess43.py.log |
 | scripts/test-hangsynth169.py | ABSENT-SKIP | (none) | logs/phase-health226-test-hangsynth169.py.log |
 | scripts/test-release208.py | 0 | (none) | logs/phase-health226-test-release208.py.log |
 | scripts/test-assets236.py | 0 | (none) | logs/phase-health226-test-assets236.py.log |
 | scripts/test-tmpimage245.py | 0 | (none) | logs/phase-health226-test-tmpimage245.py.log |
 | scripts/test-status184.py | 0 | (none) | logs/phase-health226-test-status184.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health226-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health226-test-shafix71-substitute.log |

Per-log overall lines: health225 `PASS`;
health224 `PASS`;
push281 `OVERALL PASS (0 fail)`;
push282 `ABSENT-SKIP scripts/test-push282.py absent at turn`;
shafix90 `PASS`;
devsess43 `RESULT PASS: 0 failure(s), 108 checks`;
hangsynth169 `ABSENT-SKIP scripts/test-hangsynth169.py absent at turn`;
release208 `RESULT PASS`;
assets236 `RESULT PASS`;
tmpimage245 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status184 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push281 PASS rc0 remote-eq-HEAD equal this sweep, push282 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — none this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push281 PASS remote-eq-HEAD equal, push282 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (none).
- ABSENT: 2 — `scripts/test-push282.py`, `scripts/test-hangsynth169.py` absent at turn.
- `scripts/test-health225.py` — PASS rc0: script PRESENT 3978 B; `HEALTH225-AUDIT.md` PRESENT 20240 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->9 rejected`.
- `scripts/test-health224.py` — PASS rc0: script PRESENT 4084 B; `HEALTH224-AUDIT.md` PRESENT 20508 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->9 rejected`.
- `scripts/test-push281.py` — PASS rc0: script PRESENT 10437 B; `PUSH281-AUDIT.md` PRESENT 4361 B; overall `OVERALL PASS (0 fail)`; remote line `PASS remote-eq-HEAD remote=b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a HEAD=b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a COMMIT=b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`.
- `scripts/test-push282.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH282-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix90.py` — PASS rc0: script PRESENT 3393 B; `SHAFIX90-AUDIT.md` PRESENT 3894 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `live hangsynth163 PASS-live rc=0 PASS=True`; verdict verbatim `Verdict: TRANSIENT-RACE-STOP-no-edit`. HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now; HEAD a46b3071d168a57264537c157d3ee805ef354f69 PUSH276 (per SHAFIX90 audit), actual start governs `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`.
- `scripts/test-devsess43.py` — PASS rc0: script PRESENT 7117 B; `DEVSESS43-AUDIT.md` PRESENT 20497 B; overall `RESULT PASS: 0 failure(s), 108 checks`.
- `scripts/test-hangsynth169.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH169-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-release208.py` — PASS rc0: script PRESENT 15289 B; `RELEASE208-AUDIT.md` PRESENT 31372 B; overall `RESULT PASS`.
- `scripts/test-assets236.py` — PASS rc0: script PRESENT 25887 B; `ASSETS236-AUDIT.md` PRESENT 40733 B; overall `RESULT PASS`.
- `scripts/test-tmpimage245.py` — PASS rc0: script PRESENT 4173 B; `TMPIMAGE245-AUDIT.md` PRESENT 20371 B; overall `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status184.py` — PASS rc0: script PRESENT 19674 B; `STATUS184-AUDIT.md` PRESENT 63064 B; overall `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B at prerun/endprobe, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS184 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-status184.py` PRESENT 19674 B at prerun/turn/endprobe; `STATUS184-AUDIT.md` PRESENT 63064 B at prerun/endprobe.
- RELEASE208 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-release208.py` PRESENT 15289 B at prerun/turn/endprobe; `RELEASE208-AUDIT.md` PRESENT 31372 B at prerun/endprobe.
- HANGSYNTH169 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth169.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH169-AUDIT.md` ABSENT at prerun/endprobe.
- ASSETS236 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-assets236.py` PRESENT 25887 B at prerun/turn/endprobe; `ASSETS236-AUDIT.md` PRESENT 40733 B at prerun/endprobe.
- TMPIMAGE245 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-tmpimage245.py` PRESENT 4173 B at prerun/turn/endprobe; `TMPIMAGE245-AUDIT.md` PRESENT 20371 B at prerun/endprobe.
- DEVSESS43 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-devsess43.py` PRESENT 7117 B at prerun/turn/endprobe; `DEVSESS43-AUDIT.md` PRESENT 20497 B at prerun/endprobe.
- PUSH281 — in flight per brief, listed here PRESENT PASS:
  `scripts/test-push281.py` PRESENT 10437 B at prerun/turn/endprobe; `PUSH281-AUDIT.md` PRESENT 4361 B at prerun/endprobe.
  PUSH282 successor slot listed here ABSENT-SKIP: `scripts/test-push282.py` ABSENT at prerun/turn/endprobe; `PUSH282-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS184/RELEASE208/HANGSYNTH169/ASSETS236/TMPIMAGE245/DEVSESS43/PUSH281 — state above each (HEALTH225 HEAD 48c0dff12bbf47398384741b8a6b48fd0dbf271b stable PASS8/ABSENT4; actual start governs `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` headstart/prerun/turns/endprobe).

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
ABSENT harnesses (2): scripts/test-push282.py, scripts/test-hangsynth169.py

## Delta vs HEALTH225 (PASS8/ABSENT4)

HEALTH225 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH226 counts:
PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 2, TOTAL: 13. PASS count 8 → 10, FAIL-STATE 0 → 0,
ABSENT 4 → 2, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim (brief): PASS8/ABSENT4
Full prior: PASS8/FAIL-STATE0/ABSENT4-push281,push282,release208,tmpimage245
Full now: PASS10/FAIL-STATE0/ABSENT2-push282,hangsynth169
Compact prior: PASS8/FAIL-STATE0/ABSENT4-push281,push282,release208,tmpimage245
Compact now: PASS10/FAIL-STATE0/ABSENT2-push282,hangsynth169
Shorthand now: PASS10/ABSENT2

Overlap PASS→PASS both sweeps (exact scripts): `test-health224.py`, `test-shafix90.py`, `test-safety1.py`, `test-shafix71.py` substitute extra PASS both sweeps.
Newly listed PASS here: `test-health225.py` (predecessor harness), `test-devsess43.py` (new listed slot), `test-release208.py` (ABSENT HEALTH225 → PASS here, same script), `test-assets236.py` (successor of assets235 PASS HEALTH225 → PASS here), `test-tmpimage245.py` (ABSENT HEALTH225 → PASS here, same script), `test-status184.py` (successor of status183 PASS HEALTH225 → PASS here), `test-push281.py` (ABSENT HEALTH225 → PASS here, same script).
Dropped from list here (PASS HEALTH225, no claim here): `test-health223.py`, `test-pitgate40.py`, `test-hangsynth168.py`, `test-assets235.py`, `test-status183.py`.
Successor slot changes here: `test-push282.py` (ABSENT HEALTH225 → ABSENT-SKIP here), `test-devsess43.py` (new listed slot here PASS; dropped slot `test-pitgate40.py` PASS HEALTH225 not listed here), `test-release208.py` (ABSENT HEALTH225 → PASS here), `test-assets236.py` (successor of assets235 PASS HEALTH225 → PASS here), `test-hangsynth169.py` (successor of hangsynth168 PASS HEALTH225 → ABSENT-SKIP here), `test-status184.py` (successor of status183 PASS HEALTH225 → PASS here), `test-tmpimage245.py` (ABSENT HEALTH225 → PASS here), `test-push281.py` (ABSENT HEALTH225 → PASS here).
Not in this run list (in HEALTH225, no claim here): `test-health223.py`,
`test-pitgate40.py`, `test-hangsynth168.py`,
`test-assets235.py`, `test-status183.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
ABSENT→ABSENT both sweeps (exact scripts): `test-push282.py`.
Newly listed ABSENT here (successor/new slots): `test-hangsynth169.py`.
Dropped ABSENT here (PASS or successor here): `test-push281.py` ABSENT HEALTH225 → PASS here, `test-release208.py` ABSENT HEALTH225 → PASS here, `test-tmpimage245.py` ABSENT HEALTH225 → PASS here.

In-flight state changes since HEALTH225: HEAD `48c0dff12bbf47398384741b8a6b48fd0dbf271b` → `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` headstart/prerun/turns/endprobe (actual start governs headstart `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`);
STATUS184 successor slot → PASS here (script PRESENT, audit PRESENT);
RELEASE208 → PASS here (script PRESENT, audit PRESENT);
HANGSYNTH169 successor slot → ABSENT-SKIP here (script ABSENT, audit ABSENT);
ASSETS236 successor slot → PASS here (script PRESENT, audit PRESENT);
TMPIMAGE245 → PASS here (script PRESENT, audit PRESENT);
DEVSESS43 listed slot → PASS here (script PRESENT, audit PRESENT);
PUSH281 → PASS here; PUSH282 ABSENT-SKIP here;
SHAFIX90 PASS rc0 here; HEALTH224/HEALTH225 predecessor harnesses PASS here; SAFETY1 PASS here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): 0 FAIL-STATE HEALTH225; this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health226.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHA
  (`b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a`),
  `48c0dff12bbf47398384741b8a6b48fd0dbf271b`,
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (2): scripts/test-push282.py, scripts/test-hangsynth169.py`,
  `PASS8/ABSENT4`, `PASS10/ABSENT2`, `PASS8/FAIL-STATE0/ABSENT4-push281,push282,release208,tmpimage245`, `PASS10/FAIL-STATE0/ABSENT2-push282,hangsynth169`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `HEALTH219 hangsynth163 FAIL was TRANSIENT-RACE per SHAFIX90 rc0 now`,
  `a46b3071d168a57264537c157d3ee805ef354f69`,
  `Verdict: TRANSIENT-RACE-STOP-no-edit`,
  `live hangsynth163 PASS-live rc=0 PASS=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 108 checks`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push282.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth169.py absent at turn`,
  `ok   seed: flipped count PASS: 10->9 rejected`, `ok   seed: flipped count PASS: 8->9 rejected`, `ok   seed: flipped count PASS: 6->9 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`,
  `STATUS184/RELEASE208/HANGSYNTH169/ASSETS236/TMPIMAGE245/DEVSESS43/PUSH281`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status184.py`,
  `STATUS184-AUDIT.md`, `scripts/test-release208.py`, `RELEASE208-AUDIT.md`,
  `scripts/test-hangsynth169.py`, `HANGSYNTH169-AUDIT.md`,
  `scripts/test-assets236.py`, `ASSETS236-AUDIT.md`,
  `scripts/test-tmpimage245.py`, `TMPIMAGE245-AUDIT.md`,
  `scripts/test-devsess43.py`, `DEVSESS43-AUDIT.md`,
  `scripts/test-push281.py`, `PUSH281-AUDIT.md`,
  `scripts/test-push282.py`, `PUSH282-AUDIT.md`,
  `scripts/test-health225.py`, `HEALTH225-AUDIT.md`,
  `scripts/test-health224.py`, `HEALTH224-AUDIT.md`,
  `scripts/test-shafix90.py`, `SHAFIX90-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health226/` with count token
  flipped (`PASS: 10` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health226-seed.log`).
  Seed line in harness output: `ok   seed: flipped count PASS: 10->9 rejected`.
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health226-test-health226.py.log`).

## Cleanup

Scratch `tmp/phase-health226/` removed at lane end, verified absent
(`logs/phase-health226-cleanup.log`).
Deliverables only: `HEALTH226-AUDIT.md`, `scripts/test-health226.py`,
`logs/phase-health226-*.log`.
