# HEALTH144-AUDIT — harness health snapshot #144 (health143, health142, push207, push208, shafix72, stockready24, hangsynth107, release116, assets137, tmpimage140, status115, safety1; 12 listed, 8 executed PASS listed, 1 executed FAIL-STATE listed, 3 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH144 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health144/`, removed at end).
Evidence: `logs/phase-health144-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. Occurred 0 times this sweep:
push207 and push208 both ABSENT-SKIP at turn, so no remote-eq-HEAD line
this sweep. HEAD stable `8418d2bc6359b623c503d46559228c1565f6ea1f` at every
turn and at end probe; HEAD moved after turns to
`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` by inter-lane commit at cleanup
(no commit by this lane). Classified TRANSIENT-RACE: 0 this sweep.

NOTE HEALTH144 in-flight state: brief states in-flight
STATUS115/RELEASE116/HANGSYNTH107/ASSETS137/TMPIMAGE140/STOCKREADY24/PUSH207
at HEAD `8418d2bc6359b623c503d46559228c1565f6ea1f` (stable per HEALTH143).
HEAD at this lane start/prerun/turns/endprobe:
`8418d2bc6359b623c503d46559228c1565f6ea1f` (stable through turns, no commit
by this lane; inter-lane commit to
`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` landed after endprobe, at cleanup).

## HEAD (start/end)

- HEAD start: `8418d2bc6359b623c503d46559228c1565f6ea1f`
  (`logs/phase-health144-headstart.log`).
- HEAD prerun: `8418d2bc6359b623c503d46559228c1565f6ea1f`
  (`logs/phase-health144-prerun.log`).
- HEAD turns: all 12 listed + substitute at
  `8418d2bc6359b623c503d46559228c1565f6ea1f` (HEAD-at-turn in each log).
- HEAD endprobe: `8418d2bc6359b623c503d46559228c1565f6ea1f`
  (`logs/phase-health144-end.log`, also `logs/phase-health144-endprobe.log`).
- HEAD final (cleanup/post-cleanup): `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`
  (`logs/phase-health144-cleanup.log`, `logs/phase-health144-test-health144.py.log`;
  inter-lane commit landed after turns/endprobe, no commit by this lane).
- ABSENT-SKIP: 3 at turn — `scripts/test-push207.py`,
  `scripts/test-push208.py`, `scripts/test-hangsynth107.py`
  (all still ABSENT at end probe).
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health144-test-shafix71-substitute.log`).
- Landing note: `scripts/test-tmpimage140.py` ABSENT at prerun, PRESENT
  5456 B at turn (landed mid-sweep, run once PASS rc0);
  `RELEASE116-AUDIT.md` ABSENT at release116 turn (RESULT BLOCKED rc2),
  PRESENT 28417 B at end probe; `acpi/HANGSYNTH107-AUDIT.md` ABSENT at
  prerun, PRESENT 5170 B at end probe (script still ABSENT at turn/end).

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn, 1 substitute extra; 10 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health143.py | 0 | (none) | logs/phase-health144-test-health143.py.log |
| scripts/test-health142.py | 0 | (none) | logs/phase-health144-test-health142.py.log |
| scripts/test-push207.py | ABSENT-SKIP | (none) | logs/phase-health144-test-push207.py.log |
| scripts/test-push208.py | ABSENT-SKIP | (none) | logs/phase-health144-test-push208.py.log |
| scripts/test-shafix72.py | 0 | (none) | logs/phase-health144-test-shafix72.py.log |
| scripts/test-stockready24.py | 0 | (none) | logs/phase-health144-test-stockready24.py.log |
| scripts/test-hangsynth107.py | ABSENT-SKIP | (none) | logs/phase-health144-test-hangsynth107.py.log |
| scripts/test-release116.py | 2 | RESULT BLOCKED (audit missing) | logs/phase-health144-test-release116.py.log |
| scripts/test-assets137.py | 0 | (none) | logs/phase-health144-test-assets137.py.log |
| scripts/test-tmpimage140.py | 0 | (none) | logs/phase-health144-test-tmpimage140.py.log |
| scripts/test-status115.py | 0 | (none) | logs/phase-health144-test-status115.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health144-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health144-test-shafix71-substitute.log |

Per-log overall lines: health143 `PASS`;
health142 `PASS`;
push207 `ABSENT-SKIP scripts/test-push207.py absent at turn`;
push208 `ABSENT-SKIP scripts/test-push208.py absent at turn`;
shafix72 `PASS`;
stockready24 `PASS`;
hangsynth107 `ABSENT-SKIP scripts/test-hangsynth107.py absent at turn`;
release116 `RESULT BLOCKED (audit missing)` rc2;
assets137 `RESULT PASS 969/969`;
tmpimage140 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status115 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback, no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD line this sweep: none (push207/push208 ABSENT-SKIP);
class definition verbatim above.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-release116.py` rc2 `RESULT BLOCKED (audit missing)` verbatim above (audit ABSENT at turn, PRESENT 28417 B at end probe; counted FAIL-STATE at turn, no retry).
- TRANSIENT-RACE: 0 — push207/push208 ABSENT-SKIP, no remote-eq-HEAD lag line this sweep (HEAD stable `8418d2bc6359b623c503d46559228c1565f6ea1f` start→prerun→turns→endprobe; moved to `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` after endprobe).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 3 — `scripts/test-push207.py`, `scripts/test-push208.py`, `scripts/test-hangsynth107.py` absent at turn and at end probe.
- `scripts/test-health143.py` — PASS rc0: script PRESENT 3545 B; `HEALTH143-AUDIT.md` PRESENT 14893 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health142.py` — PASS rc0: script PRESENT 3954 B; `HEALTH142-AUDIT.md` PRESENT 16881 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-push207.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PUSH207-AUDIT.md` ABSENT at end probe.
- `scripts/test-push208.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PUSH208-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix72.py` — PASS rc0: script PRESENT 3050 B; `SHAFIX72-AUDIT.md` PRESENT 6295 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-stockready24.py` — PASS rc0: script PRESENT 10065 B; `STOCKREADY24-AUDIT.md` PRESENT 11562 B; `PASS`; seed line `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
- `scripts/test-hangsynth107.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `HANGSYNTH107-AUDIT.md` ABSENT, `acpi/HANGSYNTH107-AUDIT.md` PRESENT 5170 B at end probe (landed after turn).
- `scripts/test-release116.py` — FAIL-STATE rc2 BLOCKED: script PRESENT 15118 B; `RELEASE116-AUDIT.md` ABSENT at turn, PRESENT 28417 B at end probe; `RESULT BLOCKED (audit missing)`.
- `scripts/test-assets137.py` — PASS rc0: script PRESENT 31316 B; `ASSETS137-AUDIT.md` PRESENT 45194 B; `RESULT PASS 969/969`.
- `scripts/test-tmpimage140.py` — PASS rc0: script ABSENT at prerun, PRESENT 5456 B at turn/end; `TMPIMAGE140-AUDIT.md` PRESENT 20704 B; tmpimage line verbatim above.
- `scripts/test-status115.py` — PASS rc0: script PRESENT 17358 B; `STATUS115-AUDIT.md` PRESENT 45045 B; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS115 — in flight per brief, listed here PASS rc0:
  `scripts/test-status115.py` PRESENT 17358 B; `STATUS115-AUDIT.md` PRESENT 45045 B.
- RELEASE116 — in flight per brief, listed here FAIL-STATE rc2 BLOCKED:
  `scripts/test-release116.py` PRESENT 15118 B; `RELEASE116-AUDIT.md` ABSENT at turn, PRESENT 28417 B at end probe.
- HANGSYNTH107 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth107.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH107-AUDIT.md` ABSENT, `acpi/HANGSYNTH107-AUDIT.md` PRESENT 5170 B at end probe.
- ASSETS137 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets137.py` PRESENT 31316 B; `ASSETS137-AUDIT.md` PRESENT 45194 B.
- TMPIMAGE140 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage140.py` ABSENT at prerun, PRESENT 5456 B at turn; `TMPIMAGE140-AUDIT.md` PRESENT 20704 B.
- STOCKREADY24 — in flight per brief, listed here PASS rc0:
  `scripts/test-stockready24.py` PRESENT 10065 B; `STOCKREADY24-AUDIT.md` PRESENT 11562 B.
- PUSH207 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push207.py` ABSENT at prerun/turn/end (not run); `PUSH207-AUDIT.md` ABSENT at end probe.

In-flight set per brief: STATUS115/RELEASE116/HANGSYNTH107/ASSETS137/TMPIMAGE140/STOCKREADY24/PUSH207 — state above each (HEAD `8418d2bc6359b623c503d46559228c1565f6ea1f` stable per HEALTH143 → observed HEALTH144 start/prerun/turns/endprobe `8418d2bc6359b623c503d46559228c1565f6ea1f` stable; final HEAD `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` after inter-lane commit).

## Summary counts

- PASS: 8
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (8 present executed PASS, 1 present executed FAIL-STATE, 0 TRANSIENT-RACE, 3 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
10 executed runs, 1 FAIL-STATE among them.
PASS 8 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-release116.py

FAIL-STATE harnesses (1): scripts/test-release116.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (3): scripts/test-push207.py, scripts/test-push208.py, scripts/test-hangsynth107.py

## Delta vs HEALTH143 (PASS7/ABSENT5-push207,hangsynth107,assets137,tmpimage140,status115)

HEALTH143 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH144 counts:
PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 3, TOTAL: 13. PASS count 7 → 8, FAIL-STATE 0 → 1,
ABSENT 5 → 3, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS7/ABSENT5-push207,hangsynth107,assets137,tmpimage140,status115 HEALTH143 → PASS8/FAIL-STATE1/ABSENT3 HEALTH144.

Overlap PASS→PASS both sweeps (listed): `test-health142.py`, `test-shafix72.py`, `test-safety1.py` PASS both sweeps; `test-health143.py` is new here (predecessor harness, PASS here).
Overlap ABSENT→PASS here: `test-assets137.py`, `test-tmpimage140.py`, `test-status115.py` (ABSENT HEALTH143 → PASS here).
Overlap ABSENT→ABSENT both sweeps: `test-push207.py`, `test-hangsynth107.py`.
Overlap PASS→FAIL-STATE here: (none).
Newly listed PASS here: `test-health143.py` (predecessor harness), `test-stockready24.py`.
Newly listed FAIL-STATE here: `test-release116.py` rc2 BLOCKED (successor to RELEASE115 PASS-there, not listed here).
Newly listed ABSENT-SKIP here: `test-push208.py`.
Not in this run list (in HEALTH143, no claim here): `test-health141.py`,
`test-push206.py`, `test-phoneready23.py`, `test-release115.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH143: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 3 ABSENT at turn).

In-flight state changes since HEALTH143: HEAD `8418d2bc6359b623c503d46559228c1565f6ea1f` HEALTH143 start→end stable → `8418d2bc6359b623c503d46559228c1565f6ea1f` HEALTH144 start→endprobe stable (final `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` after inter-lane commit);
STATUS115 listed here PASS rc0 (ABSENT-there);
RELEASE116 new listed here FAIL-STATE rc2 BLOCKED (successor to RELEASE115 PASS-there; RELEASE116-AUDIT.md landed after turn);
HANGSYNTH107 listed here ABSENT-SKIP (ABSENT-there; acpi audit landed after turn);
ASSETS137 listed here PASS rc0 (ABSENT-there);
TMPIMAGE140 listed here PASS rc0 (ABSENT-there; landed mid-sweep);
STOCKREADY24 listed here PASS rc0;
PUSH207 listed here ABSENT-SKIP (ABSENT-there; PUSH208 new listed ABSENT here);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health144.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHA
  (`8418d2bc6359b623c503d46559228c1565f6ea1f`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-release116.py`,
  `FAIL-STATE harnesses (1): scripts/test-release116.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (3): scripts/test-push207.py, scripts/test-push208.py, scripts/test-hangsynth107.py`,
  `PASS7/ABSENT5-push207,hangsynth107,assets137,tmpimage140,status115`, `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT BLOCKED (audit missing)`,
  `RESULT PASS 969/969`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `ABSENT-SKIP scripts/test-push207.py absent at turn`,
  `ABSENT-SKIP scripts/test-push208.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth107.py absent at turn`,
  `seed: flipped count PASS: 8->6 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status115.py`,
  `STATUS115-AUDIT.md`, `scripts/test-release116.py`, `RELEASE116-AUDIT.md`,
  `scripts/test-hangsynth107.py`, `HANGSYNTH107-AUDIT.md`, `acpi/HANGSYNTH107-AUDIT.md`,
  `scripts/test-assets137.py`, `ASSETS137-AUDIT.md`,
  `scripts/test-tmpimage140.py`, `TMPIMAGE140-AUDIT.md`,
  `scripts/test-stockready24.py`, `STOCKREADY24-AUDIT.md`,
  `scripts/test-push206.py` predecessor note,
  `scripts/test-push207.py`, `PUSH207-AUDIT.md`,
  `scripts/test-push208.py`, `PUSH208-AUDIT.md`,
  `scripts/test-health143.py`, `HEALTH143-AUDIT.md`,
  `scripts/test-health142.py`, `HEALTH142-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix72.py`, `SHAFIX72-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health144/` with count token
  flipped (`PASS: 8` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health144-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health144-test-health144.py.log`).

## Cleanup

Scratch `tmp/phase-health144/` removed at lane end, verified absent
(`logs/phase-health144-cleanup.log`).
Deliverables only: `HEALTH144-AUDIT.md`, `scripts/test-health144.py`,
`logs/phase-health144-*.log`.
