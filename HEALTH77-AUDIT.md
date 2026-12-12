# HEALTH77-AUDIT — harness health snapshot #77 (health76, health75, push143, push144, push145 ABSENT-SKIP, photorec5, outcomerc2, hangsynth49, release48, assets60, tmpimage53, status57, substitute stockready2; 11 of 12 listed present at turn, 1 ABSENT-SKIP + substitute stockready2 once; 12 executed runs)

Lane HEALTH77 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health77/`, removed at end). Evidence:
`logs/phase-health77-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push143 and push144 both PASS with remote-eq-HEAD verbatim below.
Classified TRANSIENT-RACE: 0.

NOTE mid-sweep landings this sweep: photorec5, release48, status57
scripts were ABSENT at prerun and PRESENT at their turn (executed PASS
rc0); hangsynth49 script grew 19369 B at prerun to 20444 B at turn;
HEAD moved during substitute stockready2 run (see HEAD below).

## HEAD (start/end)

- HEAD start: `7d50c6777875c35514fdb660418dac860ac672c1`
  (per HEALTH76 end; confirmed at first probe, prerun
  `logs/phase-health77-prerun.log`, and every listed harness turn header).
- HEAD end: `1012d9218b5cd65384d8b5bf00e735eff4133cba`
  (`logs/phase-health77-end.log` recaptured at sweep end; every executed
  turn `HEAD-at-end=7d50c6777875c35514fdb660418dac860ac672c1` except the
  substitute stockready2 turn, whose `HEAD-at-end=1012d9218b5cd65384d8b5bf00e735eff4133cba`,
  so in-flight lanes landed after the listed runs, during the substitute run).
- ABSENT-SKIP: 1 at run turn — `scripts/test-push145.py` ABSENT at
  prerun/turn, PRESENT 9828 B at sweep-end (landed after its turn, not
  run); substitute `scripts/test-stockready2.py`
  PRESENT 8236 B at prerun/turn/end, run once PASS rc0. All other 11 listed
  PRESENT at their turn (photorec5/release48/status57 landed between
  prerun and their turns, see below). No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health76.py | 0 | (none) | logs/phase-health77-test-health76.py.log |
| scripts/test-health75.py | 0 | (none) | logs/phase-health77-test-health75.py.log |
| scripts/test-push143.py | 0 | (none) | logs/phase-health77-test-push143.py.log |
| scripts/test-push144.py | 0 | (none) | logs/phase-health77-test-push144.py.log |
| scripts/test-push145.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push145.py` absent at prerun/turn (not run; present at sweep-end, see below); substitute `scripts/test-stockready2.py` run once below | logs/phase-health77-test-push145.py.log |
| scripts/test-photorec5.py | 0 | (none) | logs/phase-health77-test-photorec5.py.log |
| scripts/test-outcomerc2.py | 0 | (none) | logs/phase-health77-test-outcomerc2.py.log |
| scripts/test-hangsynth49.py | 0 | (none) | logs/phase-health77-test-hangsynth49.py.log |
| scripts/test-release48.py | 0 | (none) | logs/phase-health77-test-release48.py.log |
| scripts/test-assets60.py | 0 | (none) | logs/phase-health77-test-assets60.py.log |
| scripts/test-tmpimage53.py | 0 | (none) | logs/phase-health77-test-tmpimage53.py.log |
| scripts/test-status57.py | 0 | (none) | logs/phase-health77-test-status57.py.log |
| scripts/test-stockready2.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health77-test-stockready2.py.log |

Per-log overall lines: health76 `PASS`; health75 `PASS`;
push143 `PASS remote-eq-HEAD remote=7d50c6777875c35514fdb660418dac860ac672c1 HEAD=7d50c6777875c35514fdb660418dac860ac672c1 COMMIT=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` + `OVERALL PASS (0 fail)`;
push144 `PASS remote-eq-HEAD remote=7d50c6777875c35514fdb660418dac860ac672c1 HEAD=7d50c6777875c35514fdb660418dac860ac672c1 COMMIT=7d50c6777875c35514fdb660418dac860ac672c1` + `OVERALL PASS (0 fail)`;
photorec5 `RESULT passes=73 fails=0 scratch_absent=True` + `OVERALL PASS`;
outcomerc2 `RESULT passes=26 fails=0 scratch_absent=True` + `OVERALL PASS`;
hangsynth49 `RESULT PASS`; release48 `RESULT PASS`;
assets60 `RESULT PASS 118/118`;
tmpimage53 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`;
status57 `RESULT PASS`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no occurrence; push143/push144 remote-eq-HEAD
  PASS verbatim above, per brief not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 1 — `scripts/test-push145.py` (substitute stockready2 PASS,
  run once).
- `scripts/test-health76.py` — PASS rc0 (own predecessor): script
  PRESENT 3788 B at prerun/turn/end; `HEALTH76-AUDIT.md` PRESENT 15578 B at prerun/end.
- `scripts/test-health75.py` — PASS rc0: script PRESENT 3408 B at prerun/turn/end; `HEALTH75-AUDIT.md` PRESENT 15058 B at prerun/end.
- `scripts/test-push143.py` — PASS rc0: script PRESENT 9817 B at prerun/turn/end; `PUSH143-AUDIT.md` PRESENT 3824 B at prerun/end.
- `scripts/test-push144.py` — PASS rc0: script PRESENT 9932 B at prerun/turn/end; `PUSH144-AUDIT.md` PRESENT 3899 B at prerun/end.
- `scripts/test-push145.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn, PRESENT 9828 B at end (landed after its turn, not run);
  `PUSH145-AUDIT.md` ABSENT at prerun, PRESENT 3941 B at end.
- `scripts/test-photorec5.py` — PASS rc0: script ABSENT at prerun,
  PRESENT 6759 B at turn/end; `PHOTOREC5-AUDIT.md` ABSENT at prerun,
  PRESENT 10996 B at end.
- `scripts/test-outcomerc2.py` — PASS rc0: script PRESENT 4982 B at prerun/turn/end; `OUTCOMERC2-AUDIT.md` PRESENT 5927 B at prerun/end.
- `scripts/test-hangsynth49.py` — PASS rc0: script PRESENT 19369 B at
  prerun, 20444 B at turn/end; `HANGSYNTH49-AUDIT.md` ABSENT,
  `acpi/HANGSYNTH49-AUDIT.md` PRESENT 92428 B at prerun/end.
- `scripts/test-release48.py` — PASS rc0: script ABSENT at prerun,
  PRESENT 19410 B at turn/end; `RELEASE48-AUDIT.md` ABSENT at prerun,
  PRESENT 36687 B at end.
- `scripts/test-assets60.py` — PASS rc0: script PRESENT 9693 B at prerun/turn/end; `ASSETS60-AUDIT.md` PRESENT 14947 B at prerun/end.
- `scripts/test-tmpimage53.py` — PASS rc0: script PRESENT 4245 B at prerun/turn/end; `TMPIMAGE53-AUDIT.md` PRESENT 18335 B at prerun/end.
- `scripts/test-status57.py` — PASS rc0: script ABSENT at prerun,
  PRESENT 14024 B at turn/end; `STATUS57-AUDIT.md` ABSENT at prerun,
  PRESENT 48149 B at end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT
  8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at end check (3673 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS57 — in flight per brief, listed here executed PASS:
  `scripts/test-status57.py` ABSENT at prerun, PRESENT 14024 B at turn/end; `STATUS57-AUDIT.md` ABSENT at prerun, PRESENT 48149 B at end. Executed above (landed mid-sweep).
- RELEASE48 — in flight per brief, listed here executed PASS:
  `scripts/test-release48.py` ABSENT at prerun, PRESENT 19410 B at turn/end; `RELEASE48-AUDIT.md` ABSENT at prerun, PRESENT 36687 B at end. Executed above (landed mid-sweep).
- HANGSYNTH49 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth49.py` PRESENT 19369 B at prerun, 20444 B at turn/end; `HANGSYNTH49-AUDIT.md` ABSENT, `acpi/HANGSYNTH49-AUDIT.md` PRESENT 92428 B at prerun/end. Executed above.
- ASSETS61 — in flight per brief, NOT listed here (assets60 listed):
  `scripts/test-assets61.py` ABSENT at prerun, PRESENT 9661 B at end;
  `ASSETS61-AUDIT.md` ABSENT at prerun, PRESENT 14675 B at end. Not run.
- TMPIMAGE53 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage53.py` PRESENT 4245 B at prerun/turn/end;
  `TMPIMAGE53-AUDIT.md` PRESENT 18335 B at prerun/end. Executed above.
- PHOTOREC5 — in flight per brief, listed here executed PASS:
  `scripts/test-photorec5.py` ABSENT at prerun, PRESENT 6759 B at turn/end; `PHOTOREC5-AUDIT.md` ABSENT at prerun, PRESENT 10996 B at end. Executed above (landed mid-sweep).
- PUSH144-landing — in flight per brief, listed here executed PASS:
  `scripts/test-push144.py` PRESENT 9932 B at prerun/turn/end;
  `PUSH144-AUDIT.md` PRESENT 3899 B at prerun/end; `PASS remote-eq-HEAD remote=7d50c6777875c35514fdb660418dac860ac672c1 HEAD=7d50c6777875c35514fdb660418dac860ac672c1 COMMIT=7d50c6777875c35514fdb660418dac860ac672c1`. Executed above.

In-flight set per brief: STATUS57/RELEASE48/HANGSYNTH49/ASSETS61/TMPIMAGE53/PHOTOREC5/PUSH144-landing (HEAD 7d50c67 per HEALTH76 end) — state above each. Actual HEAD start `7d50c6777875c35514fdb660418dac860ac672c1`, HEAD end `1012d9218b5cd65384d8b5bf00e735eff4133cba`.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 executed runs (11 listed present + substitute
`scripts/test-stockready2.py`, run once for the absent slot) + 1
ABSENT-SKIP (`scripts/test-push145.py`).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH76 (PASS12/ABSENT1-shafix55-skip)

HEALTH76 was PASS twelve, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start
`4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` end
`7d50c6777875c35514fdb660418dac860ac672c1` (1 ABSENT-SKIP shafix55 +
substitute stockready2 PASS; push142/push143 PASS remote-eq-HEAD;
status54 PASS, audit-truncation race resolved there).
HEALTH77 is PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start
`7d50c6777875c35514fdb660418dac860ac672c1` end
`1012d9218b5cd65384d8b5bf00e735eff4133cba` (1 ABSENT-SKIP push145 +
substitute stockready2 PASS; push143/push144 PASS remote-eq-HEAD
verbatim; photorec5/release48/status57 landed mid-sweep PASS).
Delta = PASS 0, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT 0, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 11→11, PASS listed 11→11).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health75.py`, `test-push143.py`;
substitute both sweeps: `test-stockready2.py`.
Newly listed PASS here: `test-health76.py` (own predecessor),
`test-push144.py`, `test-photorec5.py`, `test-outcomerc2.py`,
`test-hangsynth49.py`, `test-release48.py`, `test-assets60.py`,
`test-tmpimage53.py`, `test-status57.py`.
Newly listed ABSENT-SKIP here: `test-push145.py` (not listed there).
Not in this run list (in HEALTH76, no claim here): `test-health74.py`,
`test-push142.py`, `test-statusrc3.py`, `test-shafix55.py`,
`test-status54.py`, `test-pitgate5.py`, `test-hangsynth48.py`,
`test-release46.py`, `test-assets58.py`, `test-tmpimage51.py`.

In-flight state changes since HEALTH76 brief captures: PUSH144 landed
and executed PASS (script+audit PRESENT; push143 also listed PASS
remote-eq-HEAD at start HEAD 7d50c67);
PHOTOREC5 landed mid-sweep and executed PASS (script ABSENT→6759 B,
audit ABSENT→10996 B);
RELEASE48 landed mid-sweep and executed PASS (script ABSENT→19410 B,
audit ABSENT→36687 B; release46 listed PASS there);
HANGSYNTH49 landed and executed PASS (script 19369→20444 B, root
audit ABSENT, acpi audit PRESENT 92428 B; hangsynth48 listed PASS there);
STATUS57 landed mid-sweep and executed PASS (script ABSENT→14024 B,
audit ABSENT→48149 B);
ASSETS60 landed and executed PASS (script+audit PRESENT; assets58
listed PASS there);
TMPIMAGE53 in flight listed and executed PASS (script+audit PRESENT;
tmpimage51 listed PASS there);
ASSETS61 in flight (script ABSENT at prerun, PRESENT 9661 B at end,
audit ABSENT→PRESENT 14675 B at end, not run);
PUSH145 landed after its turn (script ABSENT at turn, PRESENT 9828 B
at end, not run);
HEAD start `7d50c6777875c35514fdb660418dac860ac672c1`, end
`1012d9218b5cd65384d8b5bf00e735eff4133cba` (move detected at end
capture / during substitute run, after listed runs);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health77.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`7d50c6777875c35514fdb660418dac860ac672c1`,
  `1012d9218b5cd65384d8b5bf00e735eff4133cba`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=7d50c6777875c35514fdb660418dac860ac672c1 HEAD=7d50c6777875c35514fdb660418dac860ac672c1 COMMIT=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26`,
  `PASS remote-eq-HEAD remote=7d50c6777875c35514fdb660418dac860ac672c1 HEAD=7d50c6777875c35514fdb660418dac860ac672c1 COMMIT=7d50c6777875c35514fdb660418dac860ac672c1`,
  `RESULT passes=26 fails=0 scratch_absent=True`,
  `RESULT passes=73 fails=0 scratch_absent=True`,
  `RESULT PASS 118/118`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status57.py`,
  `STATUS57-AUDIT.md`, `scripts/test-release48.py`, `RELEASE48-AUDIT.md`,
  `scripts/test-hangsynth49.py`, `HANGSYNTH49-AUDIT.md`,
  `acpi/HANGSYNTH49-AUDIT.md`,
  `scripts/test-assets61.py`, `ASSETS61-AUDIT.md`,
  `scripts/test-tmpimage53.py`, `TMPIMAGE53-AUDIT.md`,
  `scripts/test-photorec5.py`, `PHOTOREC5-AUDIT.md`,
  `scripts/test-push144.py`, `PUSH144-AUDIT.md`,
  `scripts/test-push145.py`, `PUSH145-AUDIT.md`,
  `scripts/test-push143.py`, `PUSH143-AUDIT.md`,
  `scripts/test-outcomerc2.py`, `OUTCOMERC2-AUDIT.md`,
  `scripts/test-assets60.py`, `ASSETS60-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `HEALTH76-AUDIT.md`, `HEALTH75-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health77/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health77-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health77-test-health77.py.log`).

## Cleanup

Scratch `tmp/phase-health77/` removed at lane end, verified absent
(`logs/phase-health77-cleanup.log`).
Deliverables only: `HEALTH77-AUDIT.md`, `scripts/test-health77.py`,
`logs/phase-health77-*.log`.
