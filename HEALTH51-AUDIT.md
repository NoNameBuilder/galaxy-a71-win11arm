# HEALTH51-AUDIT — harness health snapshot #51 (health50, health49, push113, push114, stocksess1, stocksess2, devsess2, hangsynth29, release26, assets29, tmpimage17, status34; 11 of 12 listed present at run turns, 1 ABSENT-SKIP push114, substitute safety1 run PASS)

Lane HEALTH51 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health51/`, removed at end). Evidence:
`logs/phase-health51-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

## HEAD (start/end)

- HEAD start: `89853522153b77d73100e099cfa066f9b43da329`
  (`logs/phase-health51-prerun.log`, 2026-12-12T02:41:09+02:00). Brief
  expected start `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` (PUSH113
  commit) — does NOT match: HEAD start is already ahead at
  `89853522153b77d73100e099cfa066f9b43da329`.
- HEAD end: `89853522153b77d73100e099cfa066f9b43da329`
  (`logs/phase-health51-excluded-end.log`, 2026-12-12T02:41:54+02:00).
  HEAD unchanged start → sweep-end. PUSH114 may land: noted — its script
  was absent at prerun, at its run turn, and at end; no HEAD move during
  the sweep verifies a landing here.
  `remote-eq-HEAD` PASS for push113 at HEAD `89853522153b77d73100e099cfa066f9b43da329` (line below).
- ABSENT-SKIP: 1 — `scripts/test-push114.py` ABSENT at prerun, run turn,
  and end; substitute `scripts/test-safety1.py` run PASS rc0 (present
  10359 B at prerun and end). No retry (>1 cap respected; each harness
  run once).

## Results (13 table rows: 12 listed + 1 substitute; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health50.py | 0 | (none) | logs/phase-health51-test-health50.py.log |
| scripts/test-health49.py | 0 | (none) | logs/phase-health51-test-health49.py.log |
| scripts/test-push113.py | 0 | (none) | logs/phase-health51-test-push113.py.log |
| scripts/test-push114.py | ABSENT | ABSENT-SKIP scripts/test-push114.py | logs/phase-health51-test-push114.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health51-test-safety1.py.log |
| scripts/test-stocksess1.py | 0 | (none) | logs/phase-health51-test-stocksess1.py.log |
| scripts/test-stocksess2.py | 0 | (none) | logs/phase-health51-test-stocksess2.py.log |
| scripts/test-devsess2.py | 0 | (none) | logs/phase-health51-test-devsess2.py.log |
| scripts/test-hangsynth29.py | 0 | (none) | logs/phase-health51-test-hangsynth29.py.log |
| scripts/test-release26.py | 0 | (none) | logs/phase-health51-test-release26.py.log |
| scripts/test-assets29.py | 0 | (none) | logs/phase-health51-test-assets29.py.log |
| scripts/test-tmpimage17.py | 0 | (none) | logs/phase-health51-test-tmpimage17.py.log |
| scripts/test-status34.py | 0 | (none) | logs/phase-health51-test-status34.py.log |

Per-log overall lines: health50 `PASS`; health49 `PASS`; push113
`OVERALL PASS (0 fail)`; safety1 (substitute)
`RESULT PASS: 0 failure(s), 43 checks`; stocksess1 `PASS`; stocksess2
`PASS`; devsess2 `RESULT PASS: 0 failure(s), 37 checks`; hangsynth29
`RESULT PASS`; release26 `RESULT PASS`; assets29 `RESULT PASS 147/147`;
tmpimage17
`PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status34 `RESULT PASS`.

FAIL classification:

- None. Zero FAIL asserts in all executed logs (`grep ^FAIL` empty),
  zero ENV (no rc 124/timeout), one run each, no retry (>1 cap respected).
- `scripts/test-push114.py` — ABSENT-SKIP at run turn: ABSENT at prerun,
  run turn and end (audit `PUSH114-AUDIT.md` ABSENT at prerun and end).
  Substitute `scripts/test-safety1.py` PASS rc0:
  `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-push113.py` — PASS rc0 at run turn:
  `remote-eq-HEAD remote=89853522153b77d73100e099cfa066f9b43da329 HEAD=89853522153b77d73100e099cfa066f9b43da329 COMMIT=379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`.
  Script PRESENT 9518 B at prerun and end; `PUSH113-AUDIT.md` PRESENT 6639 B.
- `scripts/test-health50.py` — PASS rc0 (new sweep's own predecessor):
  script PRESENT 2875 B at prerun and end, sha256
  `1a798455d8abc64b01f12157285631140c695eaec59fe277b7fcaa4213b47e2a`
  at end capture; `HEALTH50-AUDIT.md` PRESENT 13129 B.
- `scripts/test-health49.py` — PASS rc0: script PRESENT 2865 B at
  prerun and end.
- `scripts/test-stocksess1.py` — PASS rc0: script PRESENT 5253 B at
  prerun and end; `STOCKSESS1-AUDIT.md` present.
- `scripts/test-stocksess2.py` — PASS rc0: script PRESENT 6230 B at
  prerun and end; `STOCKSESS2-AUDIT.md` PRESENT 10133 B.
- `scripts/test-devsess2.py` — PASS rc0: script PRESENT 4050 B at
  prerun and end; `DEVSESS2-AUDIT.md` present.
- `scripts/test-hangsynth29.py` — PASS rc0: script PRESENT 18434 B,
  sha256 `8397bffa5201fcef41433c1dd5c385421f342d2c0328fa6ddb32e5f5ca373bad`
  at end capture (no mid-run edit claim beyond end capture);
  `HANGSYNTH29-AUDIT.md` ABSENT at root (prior lane state); `acpi/HANGSYNTH29-AUDIT.md` present in prior lane.
- `scripts/test-release26.py` — PASS rc0: script PRESENT 22340 B at
  prerun and end; `RELEASE26-AUDIT.md` PRESENT 34243 B.
- `scripts/test-assets29.py` — PASS rc0: script PRESENT 11540 B at
  prerun and end; `ASSETS29-AUDIT.md` PRESENT 18089 B.
- `scripts/test-tmpimage17.py` — PASS rc0: script PRESENT 3382 B at
  prerun and end; `TMPIMAGE17-AUDIT.md` PRESENT 16210 B.
- `scripts/test-status34.py` — PASS rc0: script PRESENT 15818 B at
  prerun and end; `STATUS34-AUDIT.md` PRESENT 39606 B.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS35 — in flight (listed harness here is status34, run PASS above):
  `scripts/test-status35.py` ABSENT at prerun and end;
  `STATUS35-AUDIT.md` ABSENT at prerun and end. Not run.
- RELEASE27 — in flight (listed harness here is release26, run PASS above):
  `scripts/test-release27.py` ABSENT at prerun and end;
  `RELEASE27-AUDIT.md` ABSENT at prerun, PRESENT at end (32833 B). Not run.
- HANGSYNTH30 — in flight (listed harness here is hangsynth29, run PASS above):
  `scripts/test-hangsynth30.py` PRESENT at prerun and end (21004 B);
  `HANGSYNTH30-AUDIT.md` ABSENT at root at prerun and end;
  `acpi/HANGSYNTH30-AUDIT.md` PRESENT at prerun and end (34224 B). Not run.
- ASSETS30 — in flight (listed harness here is assets29, run PASS above):
  `scripts/test-assets30.py` ABSENT at prerun and end;
  `ASSETS30-AUDIT.md` ABSENT at prerun and end. Not run.
- TMPIMAGE18 — in flight (listed harness here is tmpimage17, run PASS above):
  `scripts/test-tmpimage18.py` ABSENT at prerun and end;
  `TMPIMAGE18-AUDIT.md` ABSENT at prerun and end. Not run.
- WEBSTOCK2 — in flight (no listed webstock harness here):
  `scripts/test-webstock2.py` ABSENT at prerun and end;
  `WEBSTOCK2-AUDIT.md` ABSENT at prerun and end. Not run.
- PUSH114 — in flight and also listed here (ABSENT-SKIP above):
  `scripts/test-push114.py` ABSENT at prerun, run turn and end;
  `PUSH114-AUDIT.md` ABSENT at prerun and end. HEAD unchanged during sweep.

In-flight set per brief: STATUS35/RELEASE27/HANGSYNTH30/ASSETS30/TMPIMAGE18/WEBSTOCK2/PUSH114 — state above each.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 13 table rows: 12 executed runs (11 listed present PASS +
1 substitute safety1 PASS) + 1 ABSENT-SKIP (push114).
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH50 (clean 12/12 at 379080ff)

HEALTH50 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12 at HEAD start
`379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` → sweep-end
`379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`.
HEALTH51 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 1,
TOTAL: 13, HEAD start `89853522153b77d73100e099cfa066f9b43da329` → sweep-end
`89853522153b77d73100e099cfa066f9b43da329` (HEAD unchanged in sweep;
brief-expected start `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` does not
match — HEAD already ahead; push114 ABSENT-SKIP, substitute safety1 PASS).
Delta = PASS 0, FAIL-STATE 0, ABSENT +1, TOTAL +1 (executed runs 12 in
both sweeps).

Overlaps PASS→PASS rc0 (both sweeps, executed): `test-health49.py`,
`test-push113.py`, `test-stocksess1.py`, `test-devsess2.py`,
`test-hangsynth29.py`.
Newly listed here (in-flight in HEALTH50 or new): `test-health50.py`
PASS (new sweep's own predecessor); `test-push114.py` ABSENT-SKIP (was
in-flight in HEALTH51 brief); `test-stocksess2.py` PASS (was in-flight
in HEALTH50); `test-release26.py` PASS (was in-flight in HEALTH50);
`test-assets29.py` PASS (was in-flight in HEALTH50);
`test-tmpimage17.py` PASS (was in-flight in HEALTH50);
`test-status34.py` PASS (was in-flight in HEALTH50).
Not in this run list (in HEALTH50, no claim here): `test-health48.py`,
`test-push112.py`, `test-release25.py`, `test-assets28.py`,
`test-tmpimage16.py`, `test-status33.py`, `test-guide42.py`.

In-flight state changes since HEALTH50 captures: STATUS35/RELEASE27/
HANGSYNTH30/ASSETS30/TMPIMAGE18/WEBSTOCK2/PUSH114 now the in-flight set
(above); STATUS34/RELEASE26/ASSETS29/TMPIMAGE17/STOCKSESS2 no longer in
flight as such (scripts+audit run here PASS, except stocksess2 audit
present); PUSH114 script+audit ABSENT, HEAD already at
`89853522153b77d73100e099cfa066f9b43da329` (push113
`COMMIT=379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`,
`remote-eq-HEAD` holding at new HEAD); RELEASE27 audit ABSENT at
prerun→PRESENT at end (32833 B), script ABSENT; HANGSYNTH30 script
PRESENT (21004 B), root audit ABSENT, acpi audit PRESENT (34224 B);
STATUS35/ASSETS30/TMPIMAGE18/WEBSTOCK2 script+audit ABSENT; excluded
obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health51.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`89853522153b77d73100e099cfa066f9b43da329` sweep,
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` HEALTH50 sweep/brief-expected),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`,
  every table harness name incl. `scripts/test-safety1.py` (substitute
  run statement),
  each excluded name, and each in-flight name (`scripts/test-status35.py`,
  `STATUS35-AUDIT.md`, `scripts/test-release27.py`, `RELEASE27-AUDIT.md`,
  `scripts/test-hangsynth30.py`, `HANGSYNTH30-AUDIT.md`,
  `acpi/HANGSYNTH30-AUDIT.md`, `scripts/test-assets30.py`, `ASSETS30-AUDIT.md`,
  `scripts/test-tmpimage18.py`, `TMPIMAGE18-AUDIT.md`,
  `scripts/test-webstock2.py`, `WEBSTOCK2-AUDIT.md`,
  `scripts/test-push114.py`, `PUSH114-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health51/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health51-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health51-test-health51.py.log`).

## Cleanup

Scratch `tmp/phase-health51/` removed at lane end, verified absent
(`logs/phase-health51-cleanup.log`).
Deliverables only: `HEALTH51-AUDIT.md`, `scripts/test-health51.py`,
`logs/phase-health51-*.log`.
