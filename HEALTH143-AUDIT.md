# HEALTH143-AUDIT — harness health snapshot #143 (health142, health141, push206, push207, shafix72, phoneready23, hangsynth107, release115, assets137, tmpimage140, status115, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL-STATE listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH143 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health143/`, removed at end).
Evidence: `logs/phase-health143-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. Occurred 0 times this sweep:
push206 PASS remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=8418d2bc6359b623c503d46559228c1565f6ea1f HEAD=8418d2bc6359b623c503d46559228c1565f6ea1f COMMIT=8418d2bc6359b623c503d46559228c1565f6ea1f`
`OVERALL PASS (0 fail)`.
Classified TRANSIENT-RACE: 0 this sweep.

NOTE HEALTH143 in-flight state: brief states in-flight
STATUS115/RELEASE115/HANGSYNTH107/ASSETS137/TMPIMAGE140/PHONEREADY23/PUSH206
at HEAD `8418d2bc6359b623c503d46559228c1565f6ea1f` (stable per HEALTH142).
HEAD at this lane start/prerun/turns/end:
`8418d2bc6359b623c503d46559228c1565f6ea1f` (stable throughout, no commit
by this lane).

## HEAD (start/end)

- HEAD start: `8418d2bc6359b623c503d46559228c1565f6ea1f`
  (`logs/phase-health143-headstart.log`).
- HEAD prerun: `8418d2bc6359b623c503d46559228c1565f6ea1f`
  (`logs/phase-health143-prerun.log`).
- HEAD turns: all 12 listed + substitute at
  `8418d2bc6359b623c503d46559228c1565f6ea1f` (HEAD-at-turn in each log).
- HEAD end: `8418d2bc6359b623c503d46559228c1565f6ea1f`
  (`logs/phase-health143-end.log`, also `logs/phase-health143-endprobe.log`).
- ABSENT-SKIP: 5 at turn — `scripts/test-push207.py`,
  `scripts/test-hangsynth107.py`, `scripts/test-assets137.py`,
  `scripts/test-tmpimage140.py`, `scripts/test-status115.py`
  (all still ABSENT at end probe).
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health143-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health142.py | 0 | (none) | logs/phase-health143-test-health142.log |
| scripts/test-health141.py | 0 | (none) | logs/phase-health143-test-health141.log |
| scripts/test-push206.py | 0 | (none) | logs/phase-health143-test-push206.log |
| scripts/test-push207.py | ABSENT-SKIP | (none) | logs/phase-health143-test-push207.log |
| scripts/test-shafix72.py | 0 | (none) | logs/phase-health143-test-shafix72.log |
| scripts/test-phoneready23.py | 0 | (none) | logs/phase-health143-test-phoneready23.log |
| scripts/test-hangsynth107.py | ABSENT-SKIP | (none) | logs/phase-health143-test-hangsynth107.log |
| scripts/test-release115.py | 0 | (none) | logs/phase-health143-test-release115.log |
| scripts/test-assets137.py | ABSENT-SKIP | (none) | logs/phase-health143-test-assets137.log |
| scripts/test-tmpimage140.py | ABSENT-SKIP | (none) | logs/phase-health143-test-tmpimage140.log |
| scripts/test-status115.py | ABSENT-SKIP | (none) | logs/phase-health143-test-status115.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health143-test-safety1.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health143-test-shafix71-substitute.log |

Per-log overall lines: health142 `PASS`;
health141 `PASS`;
push206 `OVERALL PASS (0 fail)`;
push207 `ABSENT-SKIP scripts/test-push207.py absent at turn`;
shafix72 `PASS`;
phoneready23 `OVERALL PASS`;
phoneready23 detail `RESULT passes=128 fails=0 scratch_absent=True`;
hangsynth107 `ABSENT-SKIP scripts/test-hangsynth107.py absent at turn`;
release115 `RESULT PASS`;
assets137 `ABSENT-SKIP scripts/test-assets137.py absent at turn`;
tmpimage140 `ABSENT-SKIP scripts/test-tmpimage140.py absent at turn`;
status115 `ABSENT-SKIP scripts/test-status115.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback, no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD line this sweep: push206 PASS line verbatim above.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — push206 remote-eq-HEAD PASS verbatim above (HEAD stable `8418d2bc6359b623c503d46559228c1565f6ea1f` start→prerun→turns→end).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push207.py`, `scripts/test-hangsynth107.py`, `scripts/test-assets137.py`, `scripts/test-tmpimage140.py`, `scripts/test-status115.py` absent at turn and at end probe.
- `scripts/test-health142.py` — PASS rc0: script PRESENT 3954 B; `HEALTH142-AUDIT.md` PRESENT 16881 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-health141.py` — PASS rc0: script PRESENT 3742 B; `HEALTH141-AUDIT.md` PRESENT 14969 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-push206.py` — PASS rc0: script PRESENT 10489 B; `PUSH206-AUDIT.md` PRESENT 4281 B; `OVERALL PASS (0 fail)`; remote line verbatim above.
- `scripts/test-push207.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PUSH207-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix72.py` — PASS rc0: script PRESENT 3050 B; `SHAFIX72-AUDIT.md` PRESENT 6295 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-phoneready23.py` — PASS rc0: script PRESENT 10655 B; `PHONEREADY23-AUDIT.md` PRESENT 9931 B; `OVERALL PASS`; `RESULT passes=128 fails=0 scratch_absent=True`.
- `scripts/test-hangsynth107.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `HANGSYNTH107-AUDIT.md` ABSENT, `acpi/HANGSYNTH107-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-release115.py` — PASS rc0: script PRESENT 15099 B; `RELEASE115-AUDIT.md` PRESENT 28320 B; `RESULT PASS`.
- `scripts/test-assets137.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `ASSETS137-AUDIT.md` ABSENT at end probe.
- `scripts/test-tmpimage140.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `TMPIMAGE140-AUDIT.md` ABSENT at end probe.
- `scripts/test-status115.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `STATUS115-AUDIT.md` ABSENT at end probe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS115 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status115.py` ABSENT at prerun/turn/end (not run); `STATUS115-AUDIT.md` ABSENT at end probe.
- RELEASE115 — in flight per brief, listed here PASS rc0:
  `scripts/test-release115.py` PRESENT 15099 B; `RELEASE115-AUDIT.md` PRESENT 28320 B.
- HANGSYNTH107 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth107.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH107-AUDIT.md` ABSENT, `acpi/HANGSYNTH107-AUDIT.md` ABSENT.
- ASSETS137 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets137.py` ABSENT at prerun/turn/end (not run); `ASSETS137-AUDIT.md` ABSENT at end probe.
- TMPIMAGE140 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage140.py` ABSENT at prerun/turn/end (not run); `TMPIMAGE140-AUDIT.md` ABSENT at end probe.
- PHONEREADY23 — in flight per brief, listed here PASS rc0:
  `scripts/test-phoneready23.py` PRESENT 10655 B; `PHONEREADY23-AUDIT.md` PRESENT 9931 B.
- PUSH206 — in flight per brief, listed here PASS rc0:
  `scripts/test-push206.py` PRESENT 10489 B; `PUSH206-AUDIT.md` PRESENT 4281 B.

In-flight set per brief: STATUS115/RELEASE115/HANGSYNTH107/ASSETS137/TMPIMAGE140/PHONEREADY23/PUSH206 — state above each (HEAD `8418d2bc6359b623c503d46559228c1565f6ea1f` stable per HEALTH142 → observed HEALTH143 start/prerun/turns/end `8418d2bc6359b623c503d46559228c1565f6ea1f` stable).

## Summary counts

- PASS: 7
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (7 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 5 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
8 executed runs, 0 FAIL-STATE among them.
PASS 7 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (5): scripts/test-push207.py, scripts/test-hangsynth107.py, scripts/test-assets137.py, scripts/test-tmpimage140.py, scripts/test-status115.py

## Delta vs HEALTH142 (PASS8/ABSENT4-push206,hangsynth106,release115,assets136)

HEALTH142 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH143 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 8 → 7, FAIL-STATE 0 → 0,
ABSENT 4 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS8/ABSENT4-push206,hangsynth106,release115,assets136 HEALTH142 → PASS7/ABSENT5 HEALTH143.

Overlap PASS→PASS both sweeps (listed): `test-health141.py`, `test-shafix72.py`, `test-safety1.py` PASS both sweeps; `test-health142.py` is new here (predecessor harness, PASS here).
Overlap PASS→FAIL-STATE here: (none).
Newly listed PASS here: `test-health142.py` (predecessor harness),
`test-push206.py` (ABSENT HEALTH142 → PASS here), `test-release115.py` (ABSENT HEALTH142 → PASS here), `test-phoneready23.py`.
Newly listed FAIL-STATE here: (none).
Newly listed ABSENT-SKIP here: `test-push207.py`, `test-hangsynth107.py`,
`test-assets137.py`, `test-tmpimage140.py`, `test-status115.py`.
Not in this run list (in HEALTH142, no claim here): `test-health140.py`,
`test-push205.py`, `test-devsess23.py`,
`test-hangsynth106.py`, `test-assets136.py`,
`test-tmpimage138.py`, `test-status114.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH142: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH142: HEAD `8418d2bc6359b623c503d46559228c1565f6ea1f` HEALTH142 start→end stable → `8418d2bc6359b623c503d46559228c1565f6ea1f` HEALTH143 start→end stable;
STATUS115 new listed here ABSENT-SKIP (successor to STATUS114 PASS-there);
RELEASE115 listed here PASS rc0 (ABSENT-there);
HANGSYNTH107 new listed here ABSENT-SKIP (successor to HANGSYNTH106 ABSENT-there);
ASSETS137 new listed here ABSENT-SKIP (successor to ASSETS136 ABSENT-there);
TMPIMAGE140 new listed here ABSENT-SKIP (successor to TMPIMAGE138 PASS-there);
PHONEREADY23 listed here PASS rc0;
PUSH206 listed here PASS rc0 (ABSENT-there, successor chain PUSH207 ABSENT here);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health143.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHA
  (`8418d2bc6359b623c503d46559228c1565f6ea1f`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push207.py, scripts/test-hangsynth107.py, scripts/test-assets137.py, scripts/test-tmpimage140.py, scripts/test-status115.py`,
  `PASS8/ABSENT4-push206,hangsynth106,release115,assets136`, `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=8418d2bc6359b623c503d46559228c1565f6ea1f HEAD=8418d2bc6359b623c503d46559228c1565f6ea1f COMMIT=8418d2bc6359b623c503d46559228c1565f6ea1f`,
  `OVERALL PASS (0 fail)`, `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT passes=128 fails=0 scratch_absent=True`,
  `ABSENT-SKIP scripts/test-push207.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth107.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets137.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage140.py absent at turn`,
  `ABSENT-SKIP scripts/test-status115.py absent at turn`,
  `seed: flipped count PASS: 7->5 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status115.py`,
  `STATUS115-AUDIT.md`, `scripts/test-release115.py`, `RELEASE115-AUDIT.md`,
  `scripts/test-hangsynth107.py`, `HANGSYNTH107-AUDIT.md`, `acpi/HANGSYNTH107-AUDIT.md`,
  `scripts/test-assets137.py`, `ASSETS137-AUDIT.md`,
  `scripts/test-tmpimage140.py`, `TMPIMAGE140-AUDIT.md`,
  `scripts/test-phoneready23.py`, `PHONEREADY23-AUDIT.md`,
  `scripts/test-push206.py`, `PUSH206-AUDIT.md`,
  `scripts/test-push207.py`, `PUSH207-AUDIT.md`,
  `scripts/test-health142.py`, `HEALTH142-AUDIT.md`,
  `scripts/test-health141.py`, `HEALTH141-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix72.py`, `SHAFIX72-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health143/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health143-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health143-test-health143.log`).

## Cleanup

Scratch `tmp/phase-health143/` removed at lane end, verified absent
(`logs/phase-health143-cleanup.log`).
Deliverables only: `HEALTH143-AUDIT.md`, `scripts/test-health143.py`,
`logs/phase-health143-*.log`.
