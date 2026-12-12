# HEALTH142-AUDIT — harness health snapshot #142 (health141, health140, push205, push206, shafix72, devsess23, hangsynth106, release115, assets136, tmpimage138, status114, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL-STATE listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH142 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health142/`, removed at end).
Evidence: `logs/phase-health142-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. Occurred 0 times this sweep:
push205 PASS remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=8418d2bc6359b623c503d46559228c1565f6ea1f HEAD=8418d2bc6359b623c503d46559228c1565f6ea1f COMMIT=455ac0a32fe78e7f2d379f28f5c4575b286f9230`
`OVERALL PASS (0 fail)`.
Classified TRANSIENT-RACE: 0 this sweep.

NOTE HEALTH142 in-flight state: brief states in-flight
STATUS114/RELEASE115/HANGSYNTH106/ASSETS136/TMPIMAGE138/PHOTOREC21/PUSH206
at HEAD `455ac0a32fe78e7f2d379f28f5c4575b286f9230` (brief: HEAD 455ac0a3 per HEALTH141 end probe).
HEAD at this lane start/prerun/turns/end:
`8418d2bc6359b623c503d46559228c1565f6ea1f` (stable throughout, no commit
by this lane). Predecessor HEAD `ae81de85c30e2a5265484745f43c100df4dfb82a`
was HEALTH141 end per HEALTH141-AUDIT; SHAFIX72 recorded current HEAD
`455ac0a32fe78e7f2d379f28f5c4575b286f9230` after HEALTH141 (PUSH205 moved).

## HEAD (start/end)

- HEAD start: `8418d2bc6359b623c503d46559228c1565f6ea1f`
  (`logs/phase-health142-headstart.log`).
- HEAD prerun: `8418d2bc6359b623c503d46559228c1565f6ea1f`
  (`logs/phase-health142-prerun.log`).
- HEAD turns: all 12 listed + substitute at
  `8418d2bc6359b623c503d46559228c1565f6ea1f` (HEAD-at-turn in each log).
- HEAD end: `8418d2bc6359b623c503d46559228c1565f6ea1f`
  (`logs/phase-health142-end.log`).
- ABSENT-SKIP: 4 at turn — `scripts/test-push206.py`,
  `scripts/test-hangsynth106.py`, `scripts/test-release115.py`,
  `scripts/test-assets136.py` (all still ABSENT at end probe).
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health142-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 9 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health141.py | 0 | (none) | logs/phase-health142-test-health141.log |
| scripts/test-health140.py | 0 | (none) | logs/phase-health142-test-health140.log |
| scripts/test-push205.py | 0 | (none) | logs/phase-health142-test-push205.log |
| scripts/test-push206.py | ABSENT-SKIP | (none) | logs/phase-health142-test-push206.log |
| scripts/test-shafix72.py | 0 | (none) | logs/phase-health142-test-shafix72.log |
| scripts/test-devsess23.py | 0 | (none) | logs/phase-health142-test-devsess23.log |
| scripts/test-hangsynth106.py | ABSENT-SKIP | (none) | logs/phase-health142-test-hangsynth106.log |
| scripts/test-release115.py | ABSENT-SKIP | (none) | logs/phase-health142-test-release115.log |
| scripts/test-assets136.py | ABSENT-SKIP | (none) | logs/phase-health142-test-assets136.log |
| scripts/test-tmpimage138.py | 0 | (none) | logs/phase-health142-test-tmpimage138.log |
| scripts/test-status114.py | 0 | (none) | logs/phase-health142-test-status114.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health142-test-safety1.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health142-test-shafix71-substitute.log |

Per-log overall lines: health141 `PASS`;
health140 `PASS`;
push205 `OVERALL PASS (0 fail)`;
push206 `ABSENT-SKIP scripts/test-push206.py absent at turn`;
shafix72 `PASS`;
devsess23 `RESULT PASS: 0 failure(s), 65 checks`;
hangsynth106 `ABSENT-SKIP scripts/test-hangsynth106.py absent at turn`;
release115 `ABSENT-SKIP scripts/test-release115.py absent at turn`;
assets136 `ABSENT-SKIP scripts/test-assets136.py absent at turn`;
tmpimage138 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status114 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback, no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD line this sweep: push205 PASS line verbatim above.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — push205 remote-eq-HEAD PASS verbatim above (HEAD stable `8418d2bc6359b623c503d46559228c1565f6ea1f` start→prerun→turns→end).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 4 — `scripts/test-push206.py`, `scripts/test-hangsynth106.py`, `scripts/test-release115.py`, `scripts/test-assets136.py` absent at turn and at end probe.
- `scripts/test-health141.py` — PASS rc0: script PRESENT 3742 B; `HEALTH141-AUDIT.md` PRESENT 14969 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health140.py` — PASS rc0: script PRESENT 6552 B; `HEALTH140-AUDIT.md` PRESENT 26587 B; `PASS`; seed line `ok   seed: flipped count PASS: 10->8 rejected`.
- `scripts/test-push205.py` — PASS rc0: script PRESENT 10547 B; `PUSH205-AUDIT.md` PRESENT 4112 B; `OVERALL PASS (0 fail)`; remote line verbatim above.
- `scripts/test-push206.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PUSH206-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix72.py` — PASS rc0: script PRESENT 3050 B; `SHAFIX72-AUDIT.md` PRESENT 6295 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`. Disposition quoted verbatim below.
- `scripts/test-devsess23.py` — PASS rc0: script PRESENT 3915 B; `DEVSESS23-AUDIT.md` PRESENT 18632 B; `RESULT PASS: 0 failure(s), 65 checks`.
- `scripts/test-hangsynth106.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `HANGSYNTH106-AUDIT.md` ABSENT, `acpi/HANGSYNTH106-AUDIT.md` PRESENT 58953 B at prerun probe.
- `scripts/test-release115.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `RELEASE115-AUDIT.md` ABSENT at end probe.
- `scripts/test-assets136.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `ASSETS136-AUDIT.md` ABSENT at end probe.
- `scripts/test-tmpimage138.py` — PASS rc0: script PRESENT 5206 B; `TMPIMAGE138-AUDIT.md` PRESENT 19954 B; `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status114.py` — PASS rc0: script PRESENT 17080 B; `STATUS114-AUDIT.md` PRESENT 45274 B; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## SHAFIX72 disposition (quoted verbatim from SHAFIX72-AUDIT.md)

`scripts/test-release113.py`: TRANSIENT-RACE / audit-tail or HEAD-move, no edit (SHAFIX53-71 pattern).

Rerun table verbatim:

| `scripts/test-release113.py` | 1 (STEP0) | 1 | `logs/phase-shafix72-rerun1.log` | `RESULT FAIL: 1 checks failed` |
| `scripts/test-release113.py` | 2 (STEP0) | 0 | `logs/phase-shafix72-rerun2.log` | `RESULT PASS` |
| `scripts/test-release113.py` | stable-1 (post-poll) | 0 | `logs/phase-shafix72-stable1.log` | `RESULT PASS` |
| `scripts/test-release113.py` | stable-2 (post-poll) | 0 | `logs/phase-shafix72-stable2.log` | `RESULT PASS` |

STEP0 rerun-1 sole fail verbatim:
`FAIL  token '3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb' present`
`RESULT FAIL: 1 checks failed`

Straddle explanation verbatim:
"That rerun straddled the final script edit: its log mtime_ns
`1797049748503638093` is ~9 ms after the final script mtime_ns
`1797049748494638003` (below) — it ran pre-edit bytecode in memory; the
immediate rerun-2 loaded the final script and PASS rc0. On stable files
(poll below) the harness PASS rc0 twice. rc1 does NOT reproduce on stable
files + current HEAD `455ac0a32fe78e7f2d379f28f5c4575b286f9230`."

i.e. rerun1 rc1 straddle, rerun2+stable rc0×2 TRANSIENT-RACE audit-tail, no edits.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS114 — in flight per brief, listed here PASS rc0:
  `scripts/test-status114.py` PRESENT 17080 B; `STATUS114-AUDIT.md` PRESENT 45274 B.
- RELEASE115 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release115.py` ABSENT at prerun/turn/end (not run).
- HANGSYNTH106 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth106.py` ABSENT at prerun/turn/end (not run); `acpi/HANGSYNTH106-AUDIT.md` PRESENT 58953 B.
- ASSETS136 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets136.py` ABSENT at prerun/turn/end (not run).
- TMPIMAGE138 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage138.py` PRESENT 5206 B; `TMPIMAGE138-AUDIT.md` PRESENT 19954 B.
- PHOTOREC21 — in flight per brief, not in run list:
  `PHOTOREC21-AUDIT.md` PRESENT 12235 B at prerun/end probe (no harness run here).
- PUSH206 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push206.py` ABSENT at prerun/turn/end (not run); `PUSH206-AUDIT.md` ABSENT at end probe.

In-flight set per brief: STATUS114/RELEASE115/HANGSYNTH106/ASSETS136/TMPIMAGE138/PHOTOREC21/PUSH206 — state above each (HEAD `455ac0a32fe78e7f2d379f28f5c4575b286f9230` per brief/HEALTH141 end probe claim → observed HEALTH142 start/prerun/turns/end `8418d2bc6359b623c503d46559228c1565f6ea1f` stable).

## Summary counts

- PASS: 8
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 4 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
9 executed runs, 0 FAIL-STATE among them.
PASS 8 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push206.py, scripts/test-hangsynth106.py, scripts/test-release115.py, scripts/test-assets136.py

## Delta vs HEALTH141 (PASS7/FAIL-STATE1-release113/ABSENT4)

HEALTH141 counts: PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH142 counts:
PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 7 → 8, FAIL-STATE 1 → 0,
ABSENT 4 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS7/FAIL-STATE1-release113/ABSENT4 HEALTH141 → PASS8/ABSENT4 HEALTH142.

Overlap PASS→PASS both sweeps (listed): `test-health141.py` is new here;
`test-health140.py`, `test-safety1.py` PASS both sweeps.
Overlap PASS→FAIL-STATE here: (none) — HEALTH141 FAIL-STATE release113 not listed here; its disposition is SHAFIX72 TRANSIENT-RACE audit-tail quoted above, and `test-shafix72.py` PASS rc0 here.
Newly listed PASS here: `test-health141.py` (predecessor harness),
`test-push205.py`, `test-shafix72.py`, `test-devsess23.py`, `test-tmpimage138.py`, `test-status114.py`.
Newly listed FAIL-STATE here: (none).
Newly listed ABSENT-SKIP here: `test-push206.py`, `test-hangsynth106.py`,
`test-release115.py`, `test-assets136.py`.
Not in this run list (in HEALTH141, no claim here): `test-health139.py`,
`test-push204.py`, `test-stockready23.py`, `test-stocksess23.py`,
`test-hangsynth105.py`, `test-release113.py`, `test-assets134.py`,
`test-tmpimage137.py`, `test-status112.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH141: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 4 ABSENT at turn).

In-flight state changes since HEALTH141: HEAD `ae81de85c30e2a5265484745f43c100df4dfb82a` HEALTH141 start→end stable → `455ac0a32fe78e7f2d379f28f5c4575b286f9230` per SHAFIX72/PUSH205 → `8418d2bc6359b623c503d46559228c1565f6ea1f` HEALTH142 start→end stable;
STATUS114 new listed here PRESENT 17080 B PASS rc0 (successor to STATUS112 PASS-there);
RELEASE115 new listed here ABSENT-SKIP (successor to RELEASE113 FAIL-STATE-there, resolved TRANSIENT-RACE audit-tail per SHAFIX72);
HANGSYNTH106 new listed here ABSENT-SKIP (successor to HANGSYNTH105 ABSENT-there);
ASSETS136 new listed here ABSENT-SKIP (successor to ASSETS134 ABSENT-there);
TMPIMAGE138 new listed here PRESENT 5206 B PASS rc0 (successor to TMPIMAGE137 ABSENT-there);
PHOTOREC21 in-flight here not listed, audit PRESENT 12235 B;
PUSH206 new listed here ABSENT-SKIP (successor to PUSH205 ABSENT-there, PASS rc0 here);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health142.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`8418d2bc6359b623c503d46559228c1565f6ea1f`,
  `ae81de85c30e2a5265484745f43c100df4dfb82a`,
  `455ac0a32fe78e7f2d379f28f5c4575b286f9230`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push206.py, scripts/test-hangsynth106.py, scripts/test-release115.py, scripts/test-assets136.py`,
  `PASS7/FAIL-STATE1-release113/ABSENT4`, `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=8418d2bc6359b623c503d46559228c1565f6ea1f HEAD=8418d2bc6359b623c503d46559228c1565f6ea1f COMMIT=455ac0a32fe78e7f2d379f28f5c4575b286f9230`,
  `OVERALL PASS (0 fail)`, `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 65 checks`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `ABSENT-SKIP scripts/test-push206.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth106.py absent at turn`,
  `ABSENT-SKIP scripts/test-release115.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets136.py absent at turn`,
  SHAFIX72 disposition verbatim (`TRANSIENT-RACE / audit-tail or HEAD-move, no edit (SHAFIX53-71 pattern)`, rerun1 rc1 straddle token `1797049748503638093`, `RESULT FAIL: 1 checks failed`, rerun2+stable rc0),
  `seed: flipped count PASS: 8->6 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status114.py`,
  `STATUS114-AUDIT.md`, `scripts/test-release115.py`, `RELEASE115-AUDIT.md`,
  `scripts/test-hangsynth106.py`, `HANGSYNTH106-AUDIT.md`, `acpi/HANGSYNTH106-AUDIT.md`,
  `scripts/test-assets136.py`, `ASSETS136-AUDIT.md`,
  `scripts/test-tmpimage138.py`, `TMPIMAGE138-AUDIT.md`,
  `scripts/test-devsess23.py`, `DEVSESS23-AUDIT.md`,
  `PHOTOREC21-AUDIT.md`,
  `scripts/test-push206.py`, `PUSH206-AUDIT.md`,
  `scripts/test-push205.py`, `PUSH205-AUDIT.md`,
  `scripts/test-health141.py`, `HEALTH141-AUDIT.md`,
  `scripts/test-health140.py`, `HEALTH140-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix72.py`, `SHAFIX72-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health142/` with count token
  flipped (`PASS: 8` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health142-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health142-test-health142.log`).

## Cleanup

Scratch `tmp/phase-health142/` removed at lane end, verified absent
(`logs/phase-health142-cleanup.log`).
Deliverables only: `HEALTH142-AUDIT.md`, `scripts/test-health142.py`,
`logs/phase-health142-*.log`.
