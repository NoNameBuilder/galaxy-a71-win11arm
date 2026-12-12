# HEALTH76-AUDIT — harness health snapshot #76 (health75, health74, push142, push143, statusrc3, shafix55 ABSENT-SKIP, status54, pitgate5, hangsynth48, release46, assets58, tmpimage51, substitute stockready2; 11 of 12 listed present at turn, 1 ABSENT-SKIP + substitute stockready2 once; 12 executed runs)

Lane HEALTH76 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `timeout 60`, sequential, one run each, no retry;
wrapped runs use `nice -n 10 timeout 60`; scratch only
`tmp/phase-health76/`, removed at end). Evidence:
`logs/phase-health76-*.log`, never staged by this lane.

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
push142 and push143 both PASS with remote-eq-HEAD verbatim below.
Classified TRANSIENT-RACE: 0.

NOTE HEALTH75 status54 FAIL was audit-truncation race (per brief:
SHAFIX55/STATUSRC3 rc0 there) — expect PASS, record actual: status54
PASS rc0 here, `RESULT PASS`; statusrc3 PASS rc0 with
`STATUS54 token_count=1 size=50870 line251='- RELEASE40 sibling carried: RELEASE40-AUDIT.md PRESENT committed'`
(backticks around filename in log line). Race resolved this sweep.

## HEAD (start/end)

- HEAD start: `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26`
  (brief stated HEAD a1ac6c99 PUSH142 per HEALTH75 end; actual start
  differed — confirmed at first probe, prerun
  `logs/phase-health76-prerun.log`, substitute run, and every listed
  harness turn header).
- HEAD end: `7d50c6777875c35514fdb660418dac860ac672c1`
  (`logs/phase-health76-end.log` recaptured at sweep end; every executed
  turn log `HEAD-at-end=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26`, so
  multiple in-flight lanes landed after the executed runs; no executed
  turn saw the new HEAD).
- ABSENT-SKIP: 1 at run turn — `scripts/test-shafix55.py` ABSENT at
  prerun/turn/sweep-end; substitute `scripts/test-stockready2.py`
  PRESENT 8236 B at prerun/end, run once PASS rc0. All other 11 listed
  PRESENT at their turn. No retry (each harness run once).

## Results (13 table rows: 12 listed incl. 1 ABSENT-SKIP + 1 substitute = 12 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health75.py | 0 | (none) | logs/phase-health76-test-health75.py.log |
| scripts/test-health74.py | 0 | (none) | logs/phase-health76-test-health74.py.log |
| scripts/test-push142.py | 0 | (none) | logs/phase-health76-test-push142.py.log |
| scripts/test-push143.py | 0 | (none) | logs/phase-health76-test-push143.py.log |
| scripts/test-statusrc3.py | 0 | (none) | logs/phase-health76-test-statusrc3.py.log |
| scripts/test-shafix55.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix55.py` absent at prerun/turn/sweep-end (not run); substitute `scripts/test-stockready2.py` run once below | logs/phase-health76-test-shafix55.py.log |
| scripts/test-status54.py | 0 | (none) | logs/phase-health76-test-status54.py.log |
| scripts/test-pitgate5.py | 0 | (none) | logs/phase-health76-test-pitgate5.py.log |
| scripts/test-hangsynth48.py | 0 | (none) | logs/phase-health76-test-hangsynth48.py.log |
| scripts/test-release46.py | 0 | (none) | logs/phase-health76-test-release46.py.log |
| scripts/test-assets58.py | 0 | (none) | logs/phase-health76-test-assets58.py.log |
| scripts/test-tmpimage51.py | 0 | (none) | logs/phase-health76-test-tmpimage51.py.log |
| scripts/test-stockready2.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health76-test-stockready2.py.log |

Per-log overall lines: health75 `PASS`; health74 `PASS`;
push142 `PASS remote-eq-HEAD remote=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 HEAD=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 COMMIT=a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` + `OVERALL PASS (0 fail)`;
push143 `PASS remote-eq-HEAD remote=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 HEAD=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 COMMIT=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` + `OVERALL PASS (0 fail)`;
statusrc3 `RESULT PASS`;
status54 `RESULT PASS`;
pitgate5 `RESULT PASS: 0 failure(s), 50 checks`;
hangsynth48 `RESULT PASS`; release46 `RESULT PASS`;
assets58 `RESULT PASS 165/165`;
tmpimage51 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 0 — none; status54 PASS rc0 this sweep (see NOTE above).
- TRANSIENT-RACE: 0 — no occurrence; push142/push143 remote-eq-HEAD
  PASS verbatim above, per brief not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 1 — `scripts/test-shafix55.py` (substitute stockready2 PASS,
  run once).
- `scripts/test-health75.py` — PASS rc0 (own predecessor): script
  PRESENT 3408 B at prerun/turn/end; `HEALTH75-AUDIT.md` PRESENT 15058 B at prerun/end.
- `scripts/test-health74.py` — PASS rc0: script PRESENT 3285 B at
  prerun/turn/end; `HEALTH74-AUDIT.md` PRESENT 14866 B at prerun/end.
- `scripts/test-push142.py` — PASS rc0: script PRESENT 9768 B at
  prerun/turn/end; `PUSH142-AUDIT.md` PRESENT 3808 B at prerun/end.
- `scripts/test-push143.py` — PASS rc0: script PRESENT 9817 B at
  prerun/turn/end; `PUSH143-AUDIT.md` PRESENT 3824 B at prerun/end.
- `scripts/test-statusrc3.py` — PASS rc0: script PRESENT 2704 B at
  prerun/turn/end; `STATUSRC3-AUDIT.md` PRESENT 5035 B at prerun/end.
- `scripts/test-shafix55.py` — ABSENT-SKIP: script ABSENT at
  prerun/turn/end; `SHAFIX55-AUDIT.md` PRESENT 4987 B at prerun/end.
- `scripts/test-status54.py` — PASS rc0: script PRESENT 18566 B at
  prerun/turn/end; `STATUS54-AUDIT.md` PRESENT 50870 B at prerun/end.
- `scripts/test-pitgate5.py` — PASS rc0: script PRESENT 7623 B at
  prerun/turn/end; `PITGATE5-AUDIT.md` PRESENT 8025 B at prerun/end.
- `scripts/test-hangsynth48.py` — PASS rc0: script PRESENT 18293 B at
  prerun/turn/end; `HANGSYNTH48-AUDIT.md` ABSENT,
  `acpi/HANGSYNTH48-AUDIT.md` PRESENT 84357 B at prerun/end.
- `scripts/test-release46.py` — PASS rc0: script PRESENT 19667 B at
  prerun/turn/end; `RELEASE46-AUDIT.md` PRESENT 36815 B at prerun/end.
- `scripts/test-assets58.py` — PASS rc0: script PRESENT 12317 B at
  prerun/turn/end; `ASSETS58-AUDIT.md` PRESENT 19315 B at prerun/end.
- `scripts/test-tmpimage51.py` — PASS rc0: script PRESENT 4242 B at
  prerun/turn/end; `TMPIMAGE51-AUDIT.md` PRESENT 18291 B at prerun/end.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT
  8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file present at end check (4826 B), not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS56 — in flight per brief, NOT listed here: `scripts/test-status56.py` ABSENT at prerun, PRESENT 13619 B at end; `STATUS56-AUDIT.md` ABSENT at prerun, PRESENT 48484 B at end. Not run.
- RELEASE47 — in flight per brief, NOT listed here (release46 listed):
  `scripts/test-release47.py` PRESENT 19642 B at prerun, 19813 B at end;
  `RELEASE47-AUDIT.md` PRESENT 36490 B at prerun/end. Not run.
- HANGSYNTH48 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth48.py` PRESENT 18293 B at prerun/turn/end;
  `HANGSYNTH48-AUDIT.md` ABSENT, `acpi/HANGSYNTH48-AUDIT.md` PRESENT 84357 B at prerun/end. Executed above.
- ASSETS59 — in flight per brief, NOT listed here (assets58 listed):
  `scripts/test-assets59.py` PRESENT 10556 B at prerun/end;
  `ASSETS59-AUDIT.md` PRESENT 15864 B at prerun/end. Not run.
- TMPIMAGE52 — in flight per brief, NOT listed here (tmpimage51 listed):
  `scripts/test-tmpimage52.py` ABSENT at prerun, PRESENT 4291 B at end;
  `TMPIMAGE52-AUDIT.md` PRESENT 18255 B at prerun/end. Not run.
- DEVSESS7 — in flight per brief, NOT listed here: `scripts/test-devsess7.py` ABSENT at prerun, PRESENT 4497 B at end; `DEVSESS7-AUDIT.md` ABSENT at prerun, PRESENT 18105 B at end. Not run.
- PUSH143 — in flight per brief, listed here executed PASS:
  `scripts/test-push143.py` PRESENT 9817 B at prerun/turn/end;
  `PUSH143-AUDIT.md` PRESENT 3824 B at prerun/end. Executed above.

In-flight set per brief: STATUS56/RELEASE47/HANGSYNTH48/ASSETS59/TMPIMAGE52/DEVSESS7/PUSH143 (HEAD a1ac6c99 PUSH142 per brief) — state above each. Actual HEAD start `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26`, HEAD end `7d50c6777875c35514fdb660418dac860ac672c1`.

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
ABSENT-SKIP (`scripts/test-shafix55.py`).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH75 (PASS11/FAILSTATE1-status54-race/ABSENT1-push142)

HEALTH75 was PASS eleven, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start
`8544b4bd45734b124bad122a0ddce7279c72b3f9` end
`a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (1 ABSENT-SKIP push142 +
substitute stockready2 PASS; push141 PASS remote-eq-HEAD; status54
landed mid-sweep executed FAIL, audit-truncation race per brief).
HEALTH76 is PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start
`4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` end
`7d50c6777875c35514fdb660418dac860ac672c1` (1 ABSENT-SKIP shafix55 +
substitute stockready2 PASS; push142/push143 PASS remote-eq-HEAD
verbatim; status54 PASS rc0, race resolved).
Delta = PASS +1, FAIL-STATE -1, TRANSIENT-RACE 0, ABSENT 0, TOTAL 0
(substitute PASS unchanged at 1 run; listed present 11→11, PASS listed 10→11).

Overlap PASS→PASS rc0 (both sweeps, executed listed): `test-health74.py`;
substitute both sweeps: `test-stockready2.py`.
Carried FAIL-STATE → PASS here: `test-status54.py` (was
`FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'`, audit-truncation race).
Carried ABSENT-SKIP → PASS here: `test-push142.py`.
Newly listed PASS here: `test-health75.py` (own predecessor),
`test-push143.py`, `test-statusrc3.py`, `test-pitgate5.py`,
`test-hangsynth48.py`, `test-release46.py`, `test-assets58.py`,
`test-tmpimage51.py`.
Newly listed ABSENT-SKIP here: `test-shafix55.py` (not listed there).
Not in this run list (in HEALTH75, no claim here): `test-health73.py`,
`test-push141.py`, `test-stockready5.py`, `test-hangsynth47.py`,
`test-release45.py`, `test-assets56.py`, `test-tmpimage49.py`,
`test-safety1.py`, `test-phoneready6.py`.

In-flight state changes since HEALTH75 brief captures: PUSH142 landed
and executed PASS (script+audit PRESENT; push143 also listed PASS
remote-eq-HEAD at start HEAD 4b9aa4e6);
STATUS54 executed PASS (script PRESENT 18566 B, audit PRESENT 50870 B;
was FAIL there, audit-truncation race);
RELEASE46 landed and executed PASS (script+audit PRESENT; release45
listed PASS there);
HANGSYNTH48 landed and executed PASS (script PRESENT 18293 B, root
audit ABSENT, acpi audit PRESENT 84357 B; hangsynth47 listed PASS there);
ASSETS58 landed and executed PASS (script+audit PRESENT; assets56
listed PASS there, assets57 in-flight there);
TMPIMAGE51 landed and executed PASS (script+audit PRESENT; tmpimage49
listed PASS there);
STATUS56 in flight (script+audit ABSENT at prerun, PRESENT at end, not run);
RELEASE47 in flight growing (script 19642→19813 B at end, not run);
ASSETS59 in flight PRESENT (script+audit PRESENT, not run);
TMPIMAGE52 in flight (script ABSENT→PRESENT 4291 B at end, audit PRESENT, not run);
DEVSESS7 in flight (script+audit ABSENT→PRESENT at end, not run);
HEAD start `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26`, end
`7d50c6777875c35514fdb660418dac860ac672c1` (move detected only at end
capture, after last executed run);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health76.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26`,
  `7d50c6777875c35514fdb660418dac860ac672c1`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 HEAD=4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 COMMIT=a1ac6c99b64872cabd0f8de4dc9bfa31a1553161`,
  `STATUS54 token_count=1 size=50870`,
  `RESULT PASS 165/165`,
  `RESULT PASS: 0 failure(s), 50 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `OVERALL PASS (0 fail)`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status56.py`,
  `STATUS56-AUDIT.md`, `scripts/test-release47.py`, `RELEASE47-AUDIT.md`,
  `scripts/test-hangsynth48.py`, `HANGSYNTH48-AUDIT.md`,
  `acpi/HANGSYNTH48-AUDIT.md`,
  `scripts/test-assets59.py`, `ASSETS59-AUDIT.md`,
  `scripts/test-tmpimage52.py`, `TMPIMAGE52-AUDIT.md`,
  `scripts/test-devsess7.py`, `DEVSESS7-AUDIT.md`,
  `scripts/test-push143.py`, `PUSH143-AUDIT.md`,
  `scripts/test-status54.py`, `STATUS54-AUDIT.md`,
  `scripts/test-statusrc3.py`, `STATUSRC3-AUDIT.md`,
  `scripts/test-shafix55.py`, `SHAFIX55-AUDIT.md`,
  `scripts/test-pitgate5.py`, `PITGATE5-AUDIT.md`,
  `scripts/test-release46.py`, `RELEASE46-AUDIT.md`,
  `scripts/test-assets58.py`, `ASSETS58-AUDIT.md`,
  `scripts/test-tmpimage51.py`, `TMPIMAGE51-AUDIT.md`,
  `scripts/test-push142.py`, `PUSH142-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `HEALTH75-AUDIT.md`, `HEALTH74-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health76/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health76-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health76-test-health76.py.log`).

## Cleanup

Scratch `tmp/phase-health76/` removed at lane end, verified absent
(`logs/phase-health76-cleanup.log`).
Deliverables only: `HEALTH76-AUDIT.md`, `scripts/test-health76.py`,
`logs/phase-health76-*.log`.
