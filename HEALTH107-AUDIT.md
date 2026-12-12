# HEALTH107-AUDIT — harness health snapshot #107 (health106, health105, push177 ABSENT-SKIP, push178 ABSENT-SKIP, phoneready14, photorec12, hangsynth75 FAIL, release77, assets96 ABSENT-SKIP, tmpimage94 ABSENT-SKIP, status84 ABSENT-SKIP, safety1, substitute stockready2; 12 listed, 6 executed PASS listed, 1 executed FAIL listed, 5 ABSENT-SKIP at turn, 8 executed runs incl. substitute, 7 PASS incl. substitute)

Lane HEALTH107 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health107/`, removed at end).
Evidence: `logs/phase-health107-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH106-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins were intentionally
flipped); health sweeps must classify them OBSOLETE-BY-DESIGN, not
FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. The brief
never-run/create instruction for that file was obeyed (short name only here).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push177 and push178 both ABSENT-SKIP at turn (not run, no lag line).
Classified TRANSIENT-RACE: 0.

## HEAD (start/end)

- HEAD first capture this lane (initial probe, pre-prerun):
  `af53e403713e7e749e434890088656a83caba748` (brief-noted HEAD af53e403…
  stable per HEALTH106). HEAD moved before prerun (in-flight commit landed
  between initial probe and prerun; no commit by this lane).
- HEAD prerun/turns/end/final: `a98e535f2469e7af21b3d5e37414e3c68392b586`
  (`logs/phase-health107-prerun.log` HEAD
  `a98e535f2469e7af21b3d5e37414e3c68392b586`; runner HEAD-at-turn captures
  same at every turn; `logs/phase-health107-end.log` HEAD-end
  `a98e535f2469e7af21b3d5e37414e3c68392b586`; final rev-parse capture after
  runner same `a98e535f2469e7af21b3d5e37414e3c68392b586`). HEAD unchanged
  prerun→turns→end→final.
- ABSENT-SKIP: 5 at turn — `scripts/test-push177.py`,
  `scripts/test-push178.py`, `scripts/test-assets96.py`,
  `scripts/test-tmpimage94.py`, `scripts/test-status84.py` ABSENT at turn
  (not run). Substitute: `scripts/test-stockready2.py` run once PASS rc0 as
  substitute extra row (not in listed 12).
- Presence churn initial-probe→prerun (before any run): HEAD
  `af53e403713e7e749e434890088656a83caba748` → `a98e535f2469e7af21b3d5e37414e3c68392b586`;
  `scripts/test-hangsynth75.py` ABSENT at initial probe, PRESENT 19832 B at
  prerun/turn/end (executed FAIL rc1); `TMPIMAGE94-AUDIT.md` ABSENT at
  initial probe, PRESENT 19882 B at prerun/end. Runner prerun→turn→end:
  all watch items stable (sizes identical prerun/end).
- Post-turn churn at final check (capture immediately before audit write,
  after runner end; NOT run — ABSENT-SKIP at turn stands, one run each,
  no retry): `scripts/test-push177.py` ABSENT at turn → PRESENT 10138 B,
  `PUSH177-AUDIT.md` ABSENT → PRESENT 4027 B; `scripts/test-assets96.py`
  ABSENT at turn → PRESENT 11876 B, `ASSETS96-AUDIT.md` ABSENT → PRESENT
  17756 B; `scripts/test-tmpimage94.py` ABSENT at turn → PRESENT 5468 B;
  `scripts/test-status84.py` ABSENT at turn → PRESENT 15996 B,
  `STATUS84-AUDIT.md` ABSENT → PRESENT 45781 B;
  `scripts/test-hangsynth75.py` 19832 B at turn → 19827 B;
  `acpi/HANGSYNTH75-AUDIT.md` 56920 B at end → 57174 B;
  `scripts/test-push178.py` and `PUSH178-AUDIT.md` still ABSENT at final
  check. HEAD still `a98e535f2469e7af21b3d5e37414e3c68392b586` at final check
  (arrivals uncommitted/other-lane working-tree files).

## Results (13 table rows: 12 listed incl. 5 ABSENT-SKIP at turn + 1 substitute; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health106.py | 0 | (none) | logs/phase-health107-test-health106.log |
| scripts/test-health105.py | 0 | (none) | logs/phase-health107-test-health105.log |
| scripts/test-push177.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push177.py` absent at turn (not run) | logs/phase-health107-test-push177.log |
| scripts/test-push178.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push178.py` absent at turn (not run) | logs/phase-health107-test-push178.log |
| scripts/test-phoneready14.py | 0 | (none) | logs/phase-health107-test-phoneready14.log |
| scripts/test-photorec12.py | 0 | (none) | logs/phase-health107-test-photorec12.log |
| scripts/test-hangsynth75.py | 1 | FAIL  audit: token 'logs/phase-pitgate11-*'; FAIL  audit: token 'tmp/phase-pitgate11'; FAIL  audit: token 'PITGATE11-folded-v74 (D74-01)'; FAIL  audit: token 'PITGATE10-AUDIT.md` agrees'; FAIL  audit: token '15983 B'; FAIL  audit: token 'logs/phase-release74-*'; FAIL  live: HANGSYNTH74 base PASS-L5 live; RESULT FAIL: 7 | logs/phase-health107-test-hangsynth75.log |
| scripts/test-release77.py | 0 | (none) | logs/phase-health107-test-release77.log |
| scripts/test-assets96.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-assets96.py` absent at turn (not run) | logs/phase-health107-test-assets96.log |
| scripts/test-tmpimage94.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-tmpimage94.py` absent at turn (not run) | logs/phase-health107-test-tmpimage94.log |
| scripts/test-status84.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status84.py` absent at turn (not run) | logs/phase-health107-test-status84.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health107-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health107-test-stockready2.log |

Per-log overall lines: health106 `PASS`;
health105 `PASS`;
phoneready14 `RESULT passes=115 fails=0 scratch_absent=True` / `OVERALL PASS`;
photorec12 `RESULT passes=87 fails=0 scratch_absent=True` / `OVERALL PASS`;
hangsynth75 `RESULT FAIL: 7`;
release77 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.
FAIL lines only in hangsynth75 log (verbatim below).

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-hangsynth75.py` rc1 `RESULT FAIL: 7` (no
  Traceback, no timeout); one run each, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push177/push178 ABSENT-SKIP not run,
  per brief push remote-eq-HEAD lag = TRANSIENT-RACE class quoted, not
  FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 5 — `scripts/test-push177.py`, `scripts/test-push178.py`,
  `scripts/test-assets96.py`, `scripts/test-tmpimage94.py`,
  `scripts/test-status84.py` at turn (substitute stockready2 PASS, run once).
- `scripts/test-health106.py` — PASS rc0: script PRESENT 3098 B at prerun/turn/end; `HEALTH106-AUDIT.md` PRESENT 15455 B at prerun/end; `PASS`.
- `scripts/test-health105.py` — PASS rc0: script PRESENT 3102 B at prerun/turn/end; `HEALTH105-AUDIT.md` PRESENT 16369 B at prerun/end; `PASS`.
- `scripts/test-push177.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH177-AUDIT.md` ABSENT at prerun/end (present 4027 B only at post-turn final check, not run).
- `scripts/test-push178.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end/final-check (not run); `PUSH178-AUDIT.md` ABSENT at prerun/end/final-check.
- `scripts/test-phoneready14.py` — PASS rc0: script PRESENT 10224 B at prerun/turn/end; `PHONEREADY14-AUDIT.md` PRESENT 9286 B at prerun/end; `RESULT passes=115 fails=0 scratch_absent=True` / `OVERALL PASS`.
- `scripts/test-photorec12.py` — PASS rc0: script PRESENT 7228 B at prerun/turn/end; `PHOTOREC12-AUDIT.md` PRESENT 13213 B at prerun/end; `RESULT passes=87 fails=0 scratch_absent=True` / `OVERALL PASS`.
- `scripts/test-hangsynth75.py` — FAIL rc1 FAIL-STATE: script ABSENT at initial probe, PRESENT 19832 B at prerun/turn/end (19827 B at post-turn final check; executed once); `HANGSYNTH75-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH75-AUDIT.md` PRESENT 56920 B at prerun/end; `RESULT FAIL: 7`. Fails verbatim:
  ```
  FAIL  audit: token 'logs/phase-pitgate11-*'
  FAIL  audit: token 'tmp/phase-pitgate11'
  FAIL  audit: token 'PITGATE11-folded-v74 (D74-01)'
  FAIL  audit: token 'PITGATE10-AUDIT.md` agrees'
  FAIL  audit: token '15983 B'
  FAIL  audit: token 'logs/phase-release74-*'
  FAIL  live: HANGSYNTH74 base PASS-L5 live
  RESULT FAIL: 7
  ```
- `scripts/test-release77.py` — PASS rc0: script PRESENT 15542 B at prerun/turn/end; `RELEASE77-AUDIT.md` PRESENT 29714 B at prerun/end; `RESULT PASS`.
- `scripts/test-assets96.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS96-AUDIT.md` ABSENT at prerun/end (both present only at post-turn final check, not run).
- `scripts/test-tmpimage94.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run; present 5468 B only at post-turn final check); `TMPIMAGE94-AUDIT.md` ABSENT at initial probe, PRESENT 19882 B at prerun/end.
- `scripts/test-status84.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run; present 15996 B only at post-turn final check); `STATUS84-AUDIT.md` ABSENT at prerun/end (present 45781 B only at post-turn final check).
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS84 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status84.py` ABSENT at prerun/turn/end (not run; present
  15996 B only at post-turn final check); `STATUS84-AUDIT.md` ABSENT at
  prerun/end (present 45781 B only at post-turn final check).
- RELEASE77 — in flight per brief, listed here executed PASS:
  `scripts/test-release77.py` PRESENT 15542 B at prerun/turn/end (run once PASS rc0); `RELEASE77-AUDIT.md` PRESENT 29714 B at prerun/end.
- HANGSYNTH75 — in flight per brief, listed here executed FAIL:
  `scripts/test-hangsynth75.py` ABSENT at initial probe, PRESENT 19832 B at
  prerun/turn/end (run once FAIL rc1, `RESULT FAIL: 7`); `HANGSYNTH75-AUDIT.md`
  ABSENT at prerun/end, `acpi/HANGSYNTH75-AUDIT.md` PRESENT 56920 B at prerun/end.
- ASSETS96 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets96.py` ABSENT at prerun/turn/end (not run; present
  11876 B only at post-turn final check); `ASSETS96-AUDIT.md` ABSENT at
  prerun/end (present 17756 B only at post-turn final check).
- TMPIMAGE94 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage94.py` ABSENT at prerun/turn/end (not run; present
  5468 B only at post-turn final check); `TMPIMAGE94-AUDIT.md` PRESENT
  19882 B at prerun/end (ABSENT at initial probe).
- PHONEREADY14 — in flight per brief, listed here executed PASS:
  `scripts/test-phoneready14.py` PRESENT 10224 B at prerun/turn/end (run once PASS rc0); `PHONEREADY14-AUDIT.md` PRESENT 9286 B at prerun/end.
- PUSH177 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push177.py` ABSENT at prerun/turn/end (not run; present
  10138 B only at post-turn final check); `PUSH177-AUDIT.md` ABSENT at
  prerun/end (present 4027 B only at post-turn final check).

In-flight set per brief: STATUS84/RELEASE77/HANGSYNTH75/ASSETS96/TMPIMAGE94/PHONEREADY14/PUSH177 — state above each (HEAD `af53e403713e7e749e434890088656a83caba748` at HEALTH107 first capture → `a98e535f2469e7af21b3d5e37414e3c68392b586` at prerun/turns/end/final).

## Summary counts

- PASS: 7
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS + 1 present executed FAIL +
5 ABSENT-SKIP at turn: `scripts/test-push177.py`, `scripts/test-push178.py`,
`scripts/test-assets96.py`, `scripts/test-tmpimage94.py`,
`scripts/test-status84.py`) + 1 substitute row
`scripts/test-stockready2.py` PASS run once;
8 executed runs, 1 FAIL among them.
PASS 7 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 13.

FAIL harnesses (1): scripts/test-hangsynth75.py

## Delta vs HEALTH106 (PASS11/ABSENT2-push177,hangsynth75)

HEALTH106 was PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13 at HEAD start/prerun/turns/end
`af53e403713e7e749e434890088656a83caba748` (2 ABSENT-SKIP at turn push177 +
hangsynth75; substitute stockready2 PASS extra row run once;
11 PASS incl. substitute, 10 listed PASS).
HEALTH107 is PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13, HEAD first capture
`af53e403713e7e749e434890088656a83caba748` → prerun/turns/end/final
`a98e535f2469e7af21b3d5e37414e3c68392b586` (5 ABSENT-SKIP at turn push177 +
push178 + assets96 + tmpimage94 + status84; substitute stockready2 PASS
extra row run once).
Delta vs HEALTH106 = PASS -4, FAIL-STATE +1, TRANSIENT-RACE 0,
ABSENT +3, TOTAL 0
(both TOTAL 13 incl. 1 substitute extra row stockready2;
listed present 10→7 at turn, listed PASS 10→6, listed FAIL 0→1).

Overlap PASS→PASS both sweeps (listed): `test-health105.py`,
`test-photorec12.py`, `test-release77.py`, `test-safety1.py`;
`test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT-SKIP→FAIL here: `test-hangsynth75.py` (HEALTH106 ABSENT-SKIP at turn, now present executed FAIL rc1).
Newly listed PASS here: `test-health106.py` (own predecessor), `test-phoneready14.py`.
Still ABSENT-SKIP here: `test-push177.py` (ABSENT-SKIP both sweeps).
Newly listed ABSENT-SKIP here: `test-push178.py`, `test-assets96.py`,
`test-tmpimage94.py`, `test-status84.py`.
Not in this run list (in HEALTH106, no claim here): `test-health104.py`,
`test-push176.py`, `test-devsess14.py`, `test-assets94.py`,
`test-tmpimage93.py`, `test-status83.py`.

In-flight state changes since HEALTH106: PUSH177 script+audit ABSENT at turn/end (not run; present only at post-turn final check);
HANGSYNTH75 script PRESENT at prerun (19832 B), executed FAIL rc1 (was ABSENT-SKIP; root audit still ABSENT, acpi audit PRESENT);
RELEASE77 script+audit PRESENT, executed PASS (script 15541 B→15542 B, audit 29592 B→29714 B);
PHONEREADY14 script+audit PRESENT, executed PASS (newly listed);
ASSETS96 script+audit ABSENT at turn (not run, newly listed ABSENT-SKIP; present only at post-turn final check), successor to ASSETS94 PASS;
TMPIMAGE94 script ABSENT at turn (not run, newly listed ABSENT-SKIP; audit PRESENT 19882 B, script present only at post-turn final check), successor to TMPIMAGE93 PASS;
STATUS84 script+audit ABSENT at turn (not run, newly listed ABSENT-SKIP; present only at post-turn final check), successor to STATUS83 PASS;
PUSH178 script+audit ABSENT at turn/end/final-check (not run, newly listed ABSENT-SKIP), successor to PUSH176 PASS;
HEAD `af53e403713e7e749e434890088656a83caba748` HEALTH106 start/prerun/turns/end and HEALTH107 first capture → `a98e535f2469e7af21b3d5e37414e3c68392b586` HEALTH107 prerun/turns/end/final;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health107.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`a98e535f2469e7af21b3d5e37414e3c68392b586`,
  `af53e403713e7e749e434890088656a83caba748`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-hangsynth75.py`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT passes=115 fails=0 scratch_absent=True`,
  `OVERALL PASS`,
  `RESULT passes=87 fails=0 scratch_absent=True`,
  `FAIL  audit: token 'logs/phase-pitgate11-*'`,
  `FAIL  audit: token 'tmp/phase-pitgate11'`,
  `FAIL  audit: token 'PITGATE11-folded-v74 (D74-01)'`,
  `FAIL  audit: token 'PITGATE10-AUDIT.md` agrees'`,
  `FAIL  audit: token '15983 B'`,
  `FAIL  audit: token 'logs/phase-release74-*'`,
  `FAIL  live: HANGSYNTH74 base PASS-L5 live`,
  `RESULT FAIL: 7`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status84.py`,
  `STATUS84-AUDIT.md`, `scripts/test-release77.py`, `RELEASE77-AUDIT.md`,
  `scripts/test-hangsynth75.py`, `HANGSYNTH75-AUDIT.md`, `acpi/HANGSYNTH75-AUDIT.md`,
  `scripts/test-assets96.py`, `ASSETS96-AUDIT.md`,
  `scripts/test-tmpimage94.py`, `TMPIMAGE94-AUDIT.md`,
  `scripts/test-phoneready14.py`, `PHONEREADY14-AUDIT.md`,
  `scripts/test-push178.py`, `PUSH178-AUDIT.md`,
  `scripts/test-push177.py`, `PUSH177-AUDIT.md`,
  `scripts/test-health106.py`, `HEALTH106-AUDIT.md`,
  `scripts/test-health105.py`, `HEALTH105-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health107/` with count token
  flipped (`PASS: 7` → `PASS: 8`) must FAIL rc1
  (`logs/phase-health107-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health107-test-health107.log`).

## Cleanup

Scratch `tmp/phase-health107/` removed at lane end, verified absent
(`logs/phase-health107-cleanup.log`).
Deliverables only: `HEALTH107-AUDIT.md`, `scripts/test-health107.py`,
`logs/phase-health107-*.log`.
