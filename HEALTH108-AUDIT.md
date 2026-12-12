# HEALTH108-AUDIT — harness health snapshot #108 (health107, health106, push177, push178, stocksess14, stockready13, hangsynth76, release79, assets97, tmpimage96, status85, safety1, substitute stockready2; 12 listed, 12 executed PASS listed, 13 executed runs incl. substitute, 0 ABSENT at turn)

Lane HEALTH108 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health108/`, removed at end).
Evidence: `logs/phase-health108-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH107-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins were intentionally
flipped); health sweeps must classify them OBSOLETE-BY-DESIGN, not
FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. The brief
never-run/create instruction for that file was obeyed (short name only here).

NOTE HEALTH107 hangsynth75 FAIL was harness-tail race (SHAFIX66 rc0 STOP no-edit):
HEALTH107 recorded `scripts/test-hangsynth75.py` rc1 FAIL-STATE `RESULT FAIL: 7`;
brief classifies that FAIL harness-tail race (SHAFIX66 rc0 STOP no-edit), not a
live regression. Successor `scripts/test-hangsynth76.py` here PASS rc0 `RESULT PASS`.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push177 and push178 both PASS with remote-eq-HEAD equal at turn (quoted below).
Classified TRANSIENT-RACE: 0.

## HEAD (start/end)

- HEAD first capture this lane (initial probe, pre-prerun):
  `edfd92234d65c254de5f243a84cb297ac6d8d1f9` (brief-noted HEAD
  `a98e535f2469e7af21b3d5e37414e3c68392b586` per ASSETS96 / HEALTH107 end;
  HEAD moved `a98e535f2469e7af21b3d5e37414e3c68392b586` →
  `edfd92234d65c254de5f243a84cb297ac6d8d1f9` before this lane first capture,
  no commit by this lane).
- HEAD prerun/turns/end: `edfd92234d65c254de5f243a84cb297ac6d8d1f9`
  (`logs/phase-health108-prerun.log` HEAD
  `edfd92234d65c254de5f243a84cb297ac6d8d1f9`; runner HEAD-at-turn captures
  same at every turn; `logs/phase-health108-end.log` HEAD-end
  `edfd92234d65c254de5f243a84cb297ac6d8d1f9`). HEAD unchanged
  prerun→turns→end. Post-end churn: HEAD
  `8f8701d67909d456afa73c868cc72b939420fab1` at final capture in
  `logs/phase-health108-cleanup.log` (other-lane commit landed after end
  capture; no commit by this lane, no rerun).
- ABSENT-SKIP: 0 at turn — all 12 listed scripts PRESENT at their turn
  (not run: none). Substitute: `scripts/test-stockready2.py` run once PASS rc0 as
  substitute extra row (not in listed 12; condition met at prerun, push178
  ABSENT at prerun, PRESENT at turn).
- Presence churn initial-probe→prerun (before any run): HEAD stable
  `edfd92234d65c254de5f243a84cb297ac6d8d1f9`;
  `scripts/test-tmpimage96.py` ABSENT at initial probe, PRESENT 4941 B at
  prerun/turn/end (executed PASS rc0).
- Presence churn prerun→turn/end (before/during runs, one run each, no retry):
  `scripts/test-push178.py` ABSENT at prerun, PRESENT 10172 B at turn/end
  (executed PASS rc0); `PUSH178-AUDIT.md` ABSENT at prerun, PRESENT 4176 B at end;
  `scripts/test-release79.py` 15408 B at prerun → 15388 B at end,
  `RELEASE79-AUDIT.md` 28489 B at prerun → 28373 B at end (executed PASS rc0 once).

## Results (13 table rows: 12 listed, 0 ABSENT-SKIP at turn + 1 substitute; 13 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health107.py | 0 | (none) | logs/phase-health108-test-health107.log |
| scripts/test-health106.py | 0 | (none) | logs/phase-health108-test-health106.log |
| scripts/test-push177.py | 0 | (none) | logs/phase-health108-test-push177.log |
| scripts/test-push178.py | 0 | (none) | logs/phase-health108-test-push178.log |
| scripts/test-stocksess14.py | 0 | (none) | logs/phase-health108-test-stocksess14.log |
| scripts/test-stockready13.py | 0 | (none) | logs/phase-health108-test-stockready13.log |
| scripts/test-hangsynth76.py | 0 | (none) | logs/phase-health108-test-hangsynth76.log |
| scripts/test-release79.py | 0 | (none) | logs/phase-health108-test-release79.log |
| scripts/test-assets97.py | 0 | (none) | logs/phase-health108-test-assets97.log |
| scripts/test-tmpimage96.py | 0 | (none) | logs/phase-health108-test-tmpimage96.log |
| scripts/test-status85.py | 0 | (none) | logs/phase-health108-test-status85.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health108-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health108-test-stockready2.log |

Per-log overall lines: health107 `PASS`;
health106 `PASS`;
push177 `OVERALL PASS (0 fail)`;
push178 `OVERALL PASS (0 fail)`;
stocksess14 `PASS`;
stockready13 `PASS`;
hangsynth76 `RESULT PASS`;
release79 `RESULT PASS`;
assets97 `RESULT PASS 160/160`;
tmpimage96 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status85 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.
No FAIL assert lines in any executed log.
Push remote-eq-HEAD lines verbatim:
`PASS remote-eq-HEAD remote=edfd92234d65c254de5f243a84cb297ac6d8d1f9 HEAD=edfd92234d65c254de5f243a84cb297ac6d8d1f9 COMMIT=a98e535f2469e7af21b3d5e37414e3c68392b586` (push177);
`PASS remote-eq-HEAD remote=edfd92234d65c254de5f243a84cb297ac6d8d1f9 HEAD=edfd92234d65c254de5f243a84cb297ac6d8d1f9 COMMIT=edfd92234d65c254de5f243a84cb297ac6d8d1f9` (push178).

FAIL classification:

- FAIL-STATE: 0 (no rc1, no Traceback, no timeout); one run each, no retry.
  HEALTH107 hangsynth75 FAIL reclassified per brief: harness-tail race
  (SHAFIX66 rc0 STOP no-edit), counted here only as delta history.
- TRANSIENT-RACE: 0 — no occurrence; push177/push178 PASS remote-eq-HEAD
  equal at turn, per brief push remote-eq-HEAD lag = TRANSIENT-RACE class
  quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 0 — none of the 12 listed absent at turn (push178 was ABSENT at
  prerun, PRESENT at turn, executed PASS; substitute stockready2 PASS, run once).
- `scripts/test-health107.py` — PASS rc0: script PRESENT 3174 B at prerun/turn/end; `HEALTH107-AUDIT.md` PRESENT 18405 B at prerun/end; `PASS`.
- `scripts/test-health106.py` — PASS rc0: script PRESENT 3098 B at prerun/turn/end; `HEALTH106-AUDIT.md` PRESENT 15455 B at prerun/end; `PASS`.
- `scripts/test-push177.py` — PASS rc0: script PRESENT 10138 B at prerun/turn/end; `PUSH177-AUDIT.md` PRESENT 4027 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push178.py` — PASS rc0: script ABSENT at prerun, PRESENT 10172 B at turn/end (executed once); `PUSH178-AUDIT.md` ABSENT at prerun, PRESENT 4176 B at end; `OVERALL PASS (0 fail)`.
- `scripts/test-stocksess14.py` — PASS rc0: script PRESENT 9955 B at prerun/turn/end; `STOCKSESS14-AUDIT.md` PRESENT 11837 B at prerun/end; `PASS`.
- `scripts/test-stockready13.py` — PASS rc0: script PRESENT 8903 B at prerun/turn/end; `STOCKREADY13-AUDIT.md` PRESENT 8652 B at prerun/end; `PASS`.
- `scripts/test-hangsynth76.py` — PASS rc0: script PRESENT 18924 B at prerun/turn/end; `HANGSYNTH76-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH76-AUDIT.md` PRESENT 55344 B at prerun/end; `RESULT PASS`.
- `scripts/test-release79.py` — PASS rc0: script PRESENT 15408 B at prerun → 15388 B at end; `RELEASE79-AUDIT.md` PRESENT 28489 B at prerun → 28373 B at end; `RESULT PASS`.
- `scripts/test-assets97.py` — PASS rc0: script PRESENT 12399 B at prerun/turn/end; `ASSETS97-AUDIT.md` PRESENT 18202 B at prerun/end; `RESULT PASS 160/160`.
- `scripts/test-tmpimage96.py` — PASS rc0: script ABSENT at initial probe, PRESENT 4941 B at prerun/turn/end (executed once); `TMPIMAGE96-AUDIT.md` PRESENT 19676 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status85.py` — PASS rc0: script PRESENT 16762 B at prerun/turn/end; `STATUS85-AUDIT.md` PRESENT 47711 B at prerun/end; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS85 — in flight per brief, listed here executed PASS:
  `scripts/test-status85.py` PRESENT 16762 B at prerun/turn/end (run once PASS rc0); `STATUS85-AUDIT.md` PRESENT 47711 B at prerun/end.
- RELEASE79 — in flight per brief, listed here executed PASS:
  `scripts/test-release79.py` PRESENT 15408 B at prerun → 15388 B at end (run once PASS rc0); `RELEASE79-AUDIT.md` PRESENT 28489 B at prerun → 28373 B at end.
- HANGSYNTH76 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth76.py` PRESENT 18924 B at prerun/turn/end (run once PASS rc0); `HANGSYNTH76-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH76-AUDIT.md` PRESENT 55344 B at prerun/end.
- ASSETS97 — in flight per brief, listed here executed PASS:
  `scripts/test-assets97.py` PRESENT 12399 B at prerun/turn/end (run once PASS rc0); `ASSETS97-AUDIT.md` PRESENT 18202 B at prerun/end.
- TMPIMAGE96 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage96.py` ABSENT at initial probe, PRESENT 4941 B at prerun/turn/end (run once PASS rc0); `TMPIMAGE96-AUDIT.md` PRESENT 19676 B at prerun/end.
- STOCKSESS14 — in flight per brief, listed here executed PASS:
  `scripts/test-stocksess14.py` PRESENT 9955 B at prerun/turn/end (run once PASS rc0); `STOCKSESS14-AUDIT.md` PRESENT 11837 B at prerun/end.
- PUSH178 — in flight per brief, listed here executed PASS:
  `scripts/test-push178.py` ABSENT at prerun, PRESENT 10172 B at turn/end (run once PASS rc0); `PUSH178-AUDIT.md` ABSENT at prerun, PRESENT 4176 B at end.

In-flight set per brief: STATUS85/RELEASE79/HANGSYNTH76/ASSETS97/TMPIMAGE96/STOCKSESS14/PUSH178 — state above each (HEAD `a98e535f2469e7af21b3d5e37414e3c68392b586` per ASSETS96 / HEALTH107 end → `edfd92234d65c254de5f243a84cb297ac6d8d1f9` at HEALTH108 first capture/prerun/turns/end).

## Summary counts

- PASS: 13
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 13

TOTAL 13 = 12 listed (12 present executed PASS + 0 ABSENT-SKIP at turn)
+ 1 substitute row `scripts/test-stockready2.py` PASS run once;
13 executed runs, 0 FAIL among them.
PASS 13 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 0 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH107 (PASS7/FAIL1-hangsynth75-race/ABSENT5)

HEALTH107 was PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13 at HEAD first capture
`af53e403713e7e749e434890088656a83caba748` → prerun/turns/end/final
`a98e535f2469e7af21b3d5e37414e3c68392b586` (5 ABSENT-SKIP at turn push177 +
push178 + assets96 + tmpimage94 + status84; substitute stockready2 PASS
extra row run once; 1 FAIL hangsynth75 rc1 `RESULT FAIL: 7`, reclassified
per brief harness-tail race (SHAFIX66 rc0 STOP no-edit)).
HEALTH108 is PASS: 13, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 13, HEAD first capture
`edfd92234d65c254de5f243a84cb297ac6d8d1f9` → prerun/turns/end
`edfd92234d65c254de5f243a84cb297ac6d8d1f9` (0 ABSENT-SKIP at turn;
substitute stockready2 PASS extra row run once).
Delta vs HEALTH107 = PASS +6, FAIL-STATE -1, TRANSIENT-RACE 0,
ABSENT -5, TOTAL 0
(both TOTAL 13 incl. 1 substitute extra row stockready2;
listed present 7→12 at turn, listed PASS 6→12, listed FAIL 1→0).

Overlap PASS→PASS both sweeps (listed): `test-health106.py`,
`test-safety1.py`; `test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT-SKIP→PASS here: `test-push177.py`, `test-push178.py` (ABSENT-SKIP at turn HEALTH107, now present executed PASS rc0 each).
Newly listed PASS here: `test-health107.py` (own predecessor), `test-push178.py`,
`test-stocksess14.py`, `test-stockready13.py`, `test-hangsynth76.py`,
`test-release79.py`, `test-assets97.py`, `test-tmpimage96.py`, `test-status85.py`.
FAIL→PASS successor here: `test-hangsynth75.py` HEALTH107 FAIL rc1
(reclassified harness-tail race (SHAFIX66 rc0 STOP no-edit)) → successor
`test-hangsynth76.py` PASS rc0 here.
Not in this run list (in HEALTH107, no claim here): `test-health105.py`,
`test-phoneready14.py`, `test-photorec12.py`, `test-hangsynth75.py`,
`test-release77.py`, `test-assets96.py`, `test-tmpimage94.py`, `test-status84.py`.

In-flight state changes since HEALTH107: PUSH178 script ABSENT at prerun, PRESENT at turn/end, executed PASS (audit PRESENT 4176 B at end);
HANGSYNTH76 script PRESENT at prerun, executed PASS (root audit still ABSENT, acpi audit PRESENT 55344 B), successor to HANGSYNTH75 FAIL-race;
RELEASE79 script+audit PRESENT, executed PASS (script 15408 B→15388 B, audit 28489 B→28373 B prerun→end);
STATUS85 script+audit PRESENT, executed PASS, successor to STATUS84 ABSENT-SKIP;
ASSETS97 script+audit PRESENT, executed PASS, successor to ASSETS96 ABSENT-SKIP;
TMPIMAGE96 script ABSENT at initial probe then PRESENT 4941 B at prerun/turn/end, executed PASS, successor to TMPIMAGE94 ABSENT-SKIP;
STOCKSESS14 script+audit PRESENT, executed PASS (newly listed);
HEAD `a98e535f2469e7af21b3d5e37414e3c68392b586` HEALTH107 prerun/turns/end/final →
`edfd92234d65c254de5f243a84cb297ac6d8d1f9` HEALTH108 first capture/prerun/turns/end;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health108.py` (stdlib): asserts count tokens
  (`PASS: 13`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 13`), HEAD SHAs
  (`edfd92234d65c254de5f243a84cb297ac6d8d1f9`,
  `a98e535f2469e7af21b3d5e37414e3c68392b586`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `harness-tail race (SHAFIX66 rc0 STOP no-edit)`,
  `RESULT PASS 160/160`,
  `OVERALL PASS (0 fail)`,
  `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status85.py`,
  `STATUS85-AUDIT.md`, `scripts/test-release79.py`, `RELEASE79-AUDIT.md`,
  `scripts/test-hangsynth76.py`, `HANGSYNTH76-AUDIT.md`, `acpi/HANGSYNTH76-AUDIT.md`,
  `scripts/test-assets97.py`, `ASSETS97-AUDIT.md`,
  `scripts/test-tmpimage96.py`, `TMPIMAGE96-AUDIT.md`,
  `scripts/test-stocksess14.py`, `STOCKSESS14-AUDIT.md`,
  `scripts/test-push178.py`, `PUSH178-AUDIT.md`,
  `scripts/test-stockready13.py`, `STOCKREADY13-AUDIT.md`,
  `scripts/test-push177.py`, `PUSH177-AUDIT.md`,
  `scripts/test-health107.py`, `HEALTH107-AUDIT.md`,
  `scripts/test-health106.py`, `HEALTH106-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health108/` with count token
  flipped (`PASS: 13` → `PASS: 14`) must FAIL rc1
  (`logs/phase-health108-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health108-test-health108.log`).

## Cleanup

Scratch `tmp/phase-health108/` removed at lane end, verified absent
(`logs/phase-health108-cleanup.log`).
Deliverables only: `HEALTH108-AUDIT.md`, `scripts/test-health108.py`,
`logs/phase-health108-*.log`.
