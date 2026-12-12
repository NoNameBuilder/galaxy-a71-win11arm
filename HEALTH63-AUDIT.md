# HEALTH63-AUDIT — harness health snapshot #63 (health62, health61, push129, push130, outcome3, guide46, photorec3, hangsynth39, release35, assets44, tmpimage33, status44; 10 of 12 listed present at turn, 2 ABSENT-SKIP push130/photorec3, substitute safety1 run PASS once)

Lane HEALTH63 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health63/`, removed at end). Evidence:
`logs/phase-health63-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push129 PASS rc0 with verbatim
`PASS remote-eq-HEAD remote=ff56483d7290681bc24d6e169fa31a1ce10124b4 HEAD=ff56483d7290681bc24d6e169fa31a1ce10124b4 COMMIT=ff56483d7290681bc24d6e169fa31a1ce10124b4`.
Classified TRANSIENT-RACE: 0, below.

## HEAD (start/end)

- HEAD start (first probe and prerun this turn,
  `logs/phase-health63-prerun.log`, 2026-12-12T03:14:01+02:00):
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` (= HEAD post-sweep cleanup
  capture per HEALTH62 end, per brief). Every listed harness turn and
  safety1 substitute turn HEAD=ff56483d7290681bc24d6e169fa31a1ce10124b4;
  HEAD end (sweep, `logs/phase-health63-end.log`,
  2026-12-12T03:14:11+02:00):
  `ff56483d7290681bc24d6e169fa31a1ce10124b4`.
  HEAD then moved post-sweep to
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` at cleanup capture
  (`logs/phase-health63-cleanup.log`); recorded, not re-run.
  HEAD start/end are rev-parse only, no claim about commit contents.
- PUSH129 landing verification: `scripts/test-push129.py` PRESENT
  (10310 B) at prerun/turn/end; `PUSH129-AUDIT.md` PRESENT (3917 B) at
  prerun/end. Executed PASS rc0 (remote-eq-HEAD verbatim above). No retry.
- ABSENT-SKIP: 2 at run turn — `scripts/test-push130.py` ABSENT at
  prerun/turn/end and `scripts/test-photorec3.py` ABSENT at
  prerun/turn/end; substitute `scripts/test-safety1.py` run once PASS rc0
  (present 10359 B at prerun and end), counted once for the absent slots
  (HEALTH62 precedent: one substitute run for absent slots). No retry
  (>1 cap respected; each harness run once). Both absent scripts still
  ABSENT at end capture; recorded in end log, not re-run.
- Prior HEAD `18c2c157e88fc3a32bead2d06fbc8dc8801627df` (HEALTH62
  start/prerun/turns/end) recorded for delta only.

## Results (13 table rows: 12 listed + 1 substitute; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health62.py | 0 | (none) | logs/phase-health63-test-health62.py.log |
| scripts/test-health61.py | 0 | (none) | logs/phase-health63-test-health61.py.log |
| scripts/test-push129.py | 0 | (none) | logs/phase-health63-test-push129.py.log |
| scripts/test-push130.py | ABSENT | ABSENT-SKIP scripts/test-push130.py | logs/phase-health63-test-push130.py.log |
| scripts/test-outcome3.py | 0 | (none) | logs/phase-health63-test-outcome3.py.log |
| scripts/test-guide46.py | 0 | (none) | logs/phase-health63-test-guide46.py.log |
| scripts/test-photorec3.py | ABSENT | ABSENT-SKIP scripts/test-photorec3.py | logs/phase-health63-test-photorec3.py.log |
| scripts/test-hangsynth39.py | 0 | (none) | logs/phase-health63-test-hangsynth39.py.log |
| scripts/test-release35.py | 0 | (none) | logs/phase-health63-test-release35.py.log |
| scripts/test-assets44.py | 0 | (none) | logs/phase-health63-test-assets44.py.log |
| scripts/test-tmpimage33.py | 0 | (none) | logs/phase-health63-test-tmpimage33.py.log |
| scripts/test-status44.py | 0 | (none) | logs/phase-health63-test-status44.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health63-test-safety1.py.log |

Per-log overall lines: health62 `PASS`; health61 `PASS`; push129
`OVERALL PASS (0 fail)`; outcome3
`RESULT passes=24 fails=0 scratch_absent=True` / `OVERALL PASS`;
guide46 `RESULT passes=9 fails=0 scratch_absent=True` / `OVERALL PASS`;
hangsynth39 `RESULT PASS`; release35 `RESULT PASS`;
assets44 `RESULT PASS 187/187`; tmpimage33
`PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status44 `RESULT PASS`; safety1 (substitute)
`RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- FAIL-STATE: 0 — no rc1 executed harness this sweep.
- TRANSIENT-RACE: 0 — no occurrence; push129 remote-eq-HEAD PASS
  verbatim above (remote=HEAD=ff56483d, COMMIT=ff56483d), per brief
  not FAIL-STATE in any case.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- `scripts/test-push130.py` — ABSENT-SKIP at run turn: ABSENT at
  prerun/turn/end; `PUSH130-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-photorec3.py` — ABSENT-SKIP at run turn: ABSENT at
  prerun/turn/end; `PHOTOREC3-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-health62.py` — PASS rc0 (own predecessor): script
  PRESENT 3428 B at prerun and end; `HEALTH62-AUDIT.md` PRESENT
  14546 B at prerun and end.
- `scripts/test-health61.py` — PASS rc0: script PRESENT 3413 B at
  prerun and end; `HEALTH61-AUDIT.md` PRESENT 15023 B at prerun/end.
- `scripts/test-push129.py` — PASS rc0: script PRESENT 10310 B at
  prerun/turn/end; `PUSH129-AUDIT.md` PRESENT 3917 B at prerun/end.
- `scripts/test-outcome3.py` — PASS rc0: script PRESENT 4910 B at
  prerun/turn/end; `OUTCOME3-AUDIT.md` PRESENT 6277 B at prerun/end;
  `OUTCOME-AUDIT.md` PRESENT 29778 B at prerun/end;
  `OUTCOME2-AUDIT.md` PRESENT 13588 B at prerun/end.
- `scripts/test-guide46.py` — PASS rc0: script PRESENT 3702 B at
  prerun/turn/end; `GUIDE46-AUDIT.md` PRESENT 4518 B at prerun/end.
- `scripts/test-hangsynth39.py` — PASS rc0: script PRESENT 15569 B at
  prerun/turn/end; `acpi/HANGSYNTH39-AUDIT.md` PRESENT 54427 B at
  prerun/end; root `HANGSYNTH39-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release35.py` — PASS rc0: script PRESENT 26147 B at
  prerun/turn/end; `RELEASE35-AUDIT.md` PRESENT 36701 B at prerun/end.
- `scripts/test-assets44.py` — PASS rc0: script PRESENT 14073 B at
  prerun/turn/end; `ASSETS44-AUDIT.md` PRESENT 18931 B at prerun/end.
- `scripts/test-tmpimage33.py` — PASS rc0: script PRESENT 4577 B at
  prerun/turn/end; `TMPIMAGE33-AUDIT.md` PRESENT 18686 B at prerun/end.
- `scripts/test-status44.py` — PASS rc0: script PRESENT 15741 B at
  prerun/turn/end; `STATUS44-AUDIT.md` PRESENT 35904 B at prerun/end.
- `scripts/test-safety1.py` — PASS rc0 (substitute here, once):
  script PRESENT 10359 B at prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, sizes unchanged vs
  prerun); counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded,
  not executed).
- STATUS45 — in flight per brief, not listed/run here (status44 listed
  PASS): `scripts/test-status45.py` ABSENT at prerun/end;
  `STATUS45-AUDIT.md` ABSENT at prerun/end. Not run.
- RELEASE35 — in flight per brief, listed here executed PASS:
  `scripts/test-release35.py` PRESENT 26147 B at prerun/end;
  `RELEASE35-AUDIT.md` PRESENT 36701 B at prerun/end. Executed above.
- HANGSYNTH39 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth39.py` PRESENT 15569 B at prerun/end;
  `acpi/HANGSYNTH39-AUDIT.md` PRESENT 54427 B at prerun/end; root
  `HANGSYNTH39-AUDIT.md` ABSENT at prerun/end. Executed above.
- ASSETS44 — in flight per brief, listed here executed PASS:
  `scripts/test-assets44.py` PRESENT 14073 B at prerun/end;
  `ASSETS44-AUDIT.md` PRESENT 18931 B at prerun/end. Executed above.
- TMPIMAGE34 — in flight per brief, not listed/run here (tmpimage33
  listed PASS): `scripts/test-tmpimage34.py` ABSENT at prerun/end;
  `TMPIMAGE34-AUDIT.md` ABSENT at prerun/end. Not run.
- PHOTOREC3 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-photorec3.py` ABSENT at prerun/turn/end;
  `PHOTOREC3-AUDIT.md` ABSENT at prerun/end. Not run (absent).
- PUSH129-landing — in flight per brief, listed here executed PASS:
  `scripts/test-push129.py` PRESENT 10310 B at prerun/turn/end;
  `PUSH129-AUDIT.md` PRESENT 3917 B at prerun/end. Executed above.

In-flight set per brief: STATUS45/RELEASE35/HANGSYNTH39/ASSETS44/TMPIMAGE34/PHOTOREC3/PUSH129-landing (HEAD ff56483d per HEALTH62 end) — state above each.

## Summary counts

- PASS: 11
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 13 table rows: 12 listed (10 PASS + 0 FAIL-STATE +
0 TRANSIENT-RACE + 0 ENV + 2 ABSENT-SKIP) + 1 substitute (safety1 PASS,
run once for the absent slots).
PASS 11 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH62 (PASS12/ABSENT1-push129)

HEALTH62 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start/prerun/
turns/end `18c2c157e88fc3a32bead2d06fbc8dc8801627df` (push129
ABSENT-SKIP at turn, substitute safety1 PASS once; push128 PASS
remote-eq-HEAD verbatim there; outcome2/guide46 PASS rc0 actual).
HEALTH63 is PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13, HEAD start/prerun/
turns/end `ff56483d7290681bc24d6e169fa31a1ce10124b4` (push130/photorec3
ABSENT-SKIP at turn, substitute safety1 PASS once; push129 PASS
remote-eq-HEAD verbatim above).
Delta = PASS -1, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT +1, TOTAL 0
(executed listed passes 11→10: push129 ABSENT→PASS replacing push128
slot executed PASS in HEALTH62; health62/outcome3/hangsynth39/
release35/assets44/tmpimage33 newly listed PASS, health60/push128/
outcome2/devsess4/hangsynth38/release34/assets43/tmpimage32 not in
this run list; ABSENT slots push129→push130+photorec3 successors).

Overlap PASS→PASS rc0 (both sweeps, executed): `test-health61.py`,
`test-guide46.py`, `test-status44.py` (plus `test-safety1.py` as
substitute, run once both sweeps).
Newly listed PASS here: `test-health62.py` (own predecessor),
`test-push129.py`, `test-outcome3.py`, `test-hangsynth39.py`,
`test-release35.py`, `test-assets44.py`, `test-tmpimage33.py`.
New ABSENT-SKIP here: `test-push130.py`, `test-photorec3.py`.
Not in this run list (in HEALTH62, no claim here): `test-health60.py`,
`test-push128.py`, `test-outcome2.py`, `test-devsess4.py`,
`test-hangsynth38.py`, `test-release34.py`, `test-assets43.py`,
`test-tmpimage32.py`.

In-flight state changes since HEALTH62 brief captures: STATUS44 stays
listed executed PASS, STATUS45 still in flight (script+audit ABSENT,
not run); RELEASE35 listed executed PASS (was ABSENT in HEALTH62);
HANGSYNTH39 listed executed PASS (was ABSENT in HEALTH62); ASSETS44
listed executed PASS (assets43 was listed in HEALTH62); TMPIMAGE34
still in flight (script+audit ABSENT, not run; tmpimage33 listed PASS);
PHOTOREC3 listed but ABSENT-SKIP (script+audit ABSENT); PUSH129-landing
landed and executed PASS (was ABSENT-SKIP in HEALTH62); HEAD
start/prerun/turns/end
`ff56483d7290681bc24d6e169fa31a1ce10124b4` (rev-parse only, was
`18c2c157e88fc3a32bead2d06fbc8dc8801627df` in HEALTH62); excluded
obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health63.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`ff56483d7290681bc24d6e169fa31a1ce10124b4` start/prerun/turns/end,
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` post-sweep cleanup capture,
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df` HEALTH62 start/prerun/turns/end),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `RESULT passes=24 fails=0 scratch_absent=True`,
  `RESULT passes=9 fails=0 scratch_absent=True`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS 187/187`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS remote-eq-HEAD remote=ff56483d7290681bc24d6e169fa31a1ce10124b4 HEAD=ff56483d7290681bc24d6e169fa31a1ce10124b4 COMMIT=ff56483d7290681bc24d6e169fa31a1ce10124b4`,
  every table harness name incl. `scripts/test-safety1.py`
  (substitute run statement),
  each excluded name, and each in-flight name (`scripts/test-status44.py`,
  `STATUS44-AUDIT.md`, `scripts/test-status45.py`, `STATUS45-AUDIT.md`,
  `scripts/test-release35.py`, `RELEASE35-AUDIT.md`,
  `scripts/test-hangsynth39.py`, `HANGSYNTH39-AUDIT.md`,
  `acpi/HANGSYNTH39-AUDIT.md`, `scripts/test-assets44.py`, `ASSETS44-AUDIT.md`,
  `scripts/test-tmpimage33.py`, `TMPIMAGE33-AUDIT.md`,
  `scripts/test-tmpimage34.py`, `TMPIMAGE34-AUDIT.md`,
  `scripts/test-photorec3.py`, `PHOTOREC3-AUDIT.md`,
  `scripts/test-push129.py`, `PUSH129-AUDIT.md`,
  `scripts/test-push130.py`, `PUSH130-AUDIT.md`,
  `scripts/test-outcome3.py`, `OUTCOME3-AUDIT.md`, `OUTCOME-AUDIT.md`,
  `OUTCOME2-AUDIT.md`, `GUIDE46-AUDIT.md`, `RELEASE34-AUDIT.md`,
  `acpi/HANGSYNTH38-AUDIT.md`, `HEALTH62-AUDIT.md`, `HEALTH61-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health63/` with count token
  flipped (`PASS: 11` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health63-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health63-test-health63.py.log`).

## Cleanup

Scratch `tmp/phase-health63/` removed at lane end, verified absent
(`logs/phase-health63-cleanup.log`).
Deliverables only: `HEALTH63-AUDIT.md`, `scripts/test-health63.py`,
`logs/phase-health63-*.log`.
