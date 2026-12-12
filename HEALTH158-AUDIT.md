# HEALTH158-AUDIT — harness health snapshot #158 (health157, health156, push219, push220, shafix77, photorec25, hangsynth118, release134, assets155, tmpimage162, status130, safety1; 12 listed, 8 executed PASS listed, 1 executed FAIL listed, 3 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH158 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health158/`, removed at end).
Evidence: `logs/phase-health158-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push219 executed PASS rc0 with
`PASS remote-eq-HEAD remote=2a64f82874cc876a5285328833c4f2f6d7e3f73a HEAD=2a64f82874cc876a5285328833c4f2f6d7e3f73a COMMIT=2a64f82874cc876a5285328833c4f2f6d7e3f73a`;
push220 ABSENT-SKIP at turn.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH158 in-flight state: brief states in-flight
STATUS130/RELEASE134/HANGSYNTH118/ASSETS155/TMPIMAGE162/PHOTOREC25/PUSH219
(HEALTH157 HEAD start debe2b90149ce9f3cb9ed2e55775b64c36700bc6, end 2a64f82874cc876a5285328833c4f2f6d7e3f73a moved after endprobe; actual start governs).
HEAD first probe, prerun and all listed turns this lane:
`2a64f82874cc876a5285328833c4f2f6d7e3f73a`; no move during listed turns or to endprobe.
ABSENT-SKIP scripts (push220, tmpimage162, status130) absent at prerun/turn; endprobe HEAD unchanged (see HEAD section).

## HEAD (start/end)

- HEAD first probe (start): `2a64f82874cc876a5285328833c4f2f6d7e3f73a`
  (`logs/phase-health158-headstart.log`, `logs/phase-health158-prerun.log`).
- HEAD prerun: `2a64f82874cc876a5285328833c4f2f6d7e3f73a`.
- HEAD turns: all 12 listed + substitute at
  `2a64f82874cc876a5285328833c4f2f6d7e3f73a` (HEAD-at-turn in each log).
- HEAD endprobe: `2a64f82874cc876a5285328833c4f2f6d7e3f73a`
  (`logs/phase-health158-endprobe.log`);
  no move first-probe→turns→endprobe this lane.
- HEAD move after endprobe, before seed: `2a64f82874cc876a5285328833c4f2f6d7e3f73a` → `ef72667ca6c1926331402b69b3ece30be2c56a0f` (in-flight landing by another lane; listed turns at old HEAD, seed + post-cleanup rerun at new HEAD).
- HEAD end: `ef72667ca6c1926331402b69b3ece30be2c56a0f`
  (`logs/phase-health158-end.log`); moved once after endprobe this lane, no move during listed turns.
  Post-move presence at end (see end log): `scripts/test-status130.py` PRESENT 15988 B, `scripts/test-tmpimage162.py` PRESENT 6771 B, `scripts/test-push220.py` PRESENT 10811 B (all ABSENT-SKIP at turn above; landed after turn, no retry).
- HEALTH157 noted HEAD `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` at its start/turns/endprobe, end `2a64f82874cc876a5285328833c4f2f6d7e3f73a` moved after endprobe; HEALTH158 actual start governs (`2a64f82874cc876a5285328833c4f2f6d7e3f73a`).
- Prior HEAD: HEALTH157 turns/endprobe `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`, end `2a64f82874cc876a5285328833c4f2f6d7e3f73a`;
  HEALTH156 end `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`;
  HEALTH155 end `e276c21e949809d542cccb3b30e7c306f558fbc9`;
  HEALTH154 end `15978e1ad645d28ea456b66d77dfd1746214739e`.
- ABSENT-SKIP: 3 at turn — `scripts/test-push220.py`,
  `scripts/test-tmpimage162.py`, `scripts/test-status130.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health158-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn, 1 substitute extra; 10 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health157.py | 0 | (none) | logs/phase-health158-test-health157.py.log |
| scripts/test-health156.py | 0 | (none) | logs/phase-health158-test-health156.py.log |
| scripts/test-push219.py | 0 | (none) | logs/phase-health158-test-push219.py.log |
| scripts/test-push220.py | ABSENT-SKIP | (none) | logs/phase-health158-test-push220.py.log |
| scripts/test-shafix77.py | 0 | (none) | logs/phase-health158-test-shafix77.py.log |
| scripts/test-photorec25.py | 0 | (none) | logs/phase-health158-test-photorec25.py.log |
| scripts/test-hangsynth118.py | 0 | (none) | logs/phase-health158-test-hangsynth118.py.log |
| scripts/test-release134.py | 0 | (none) | logs/phase-health158-test-release134.py.log |
| scripts/test-assets155.py | 1 | `FAIL {name} in audit :: missing {tok!r}`; `FAIL tmp/{d} PRESENT in audit`; `TypeError: cannot use 'set' as a set element (unhashable type: 'set')` | logs/phase-health158-test-assets155.py.log |
| scripts/test-tmpimage162.py | ABSENT-SKIP | (none) | logs/phase-health158-test-tmpimage162.py.log |
| scripts/test-status130.py | ABSENT-SKIP | (none) | logs/phase-health158-test-status130.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health158-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health158-test-shafix71-substitute.log |

Assets155 fail detail verbatim from log: `FAIL {name} in audit :: missing {tok!r}`
(126 lines), `FAIL tmp/{d} PRESENT in audit` (3 lines), then
`Traceback (most recent call last):` →
`TypeError: cannot use 'set' as a set element (unhashable type: 'set')`
(`scripts/test-assets155.py`, line 81, in verify). Script PRESENT 42063 B at
turn, 41965 B at end probe (in-flight edit during sweep; one run, no retry).

Per-log overall lines: health157 `PASS`;
health156 `PASS`;
push219 `OVERALL PASS (0 fail)`;
push220 `ABSENT-SKIP scripts/test-push220.py absent at turn`;
shafix77 `PASS`;
photorec25 `OVERALL PASS` (`RESULT passes=80 fails=0 scratch_absent=True`);
hangsynth118 `PASS hangsynth118: chain PASS-L5, D118-01 PITGATE24-folded gate words flash STOP unchanged, residuals/tree/obsolete confirmed`;
release134 `RESULT PASS`;
assets155 `FAIL {name} in audit :: missing {tok!r}` + Traceback TypeError above, rc=1;
tmpimage162 `ABSENT-SKIP scripts/test-tmpimage162.py absent at turn`;
status130 `ABSENT-SKIP scripts/test-status130.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 1 in assets155 log only, 0 in every other executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 1
Push remote-eq-HEAD line this sweep: `PASS remote-eq-HEAD remote=2a64f82874cc876a5285328833c4f2f6d7e3f73a HEAD=2a64f82874cc876a5285328833c4f2f6d7e3f73a COMMIT=2a64f82874cc876a5285328833c4f2f6d7e3f73a` (push219 PASS, no lag failure); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-assets155.py` rc1, fails verbatim above; one run, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push219 remote-eq-HEAD PASS at unchanged HEAD `2a64f82874cc876a5285328833c4f2f6d7e3f73a`; push220 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 3 — `scripts/test-push220.py`, `scripts/test-tmpimage162.py`, `scripts/test-status130.py` absent at turn.
- `scripts/test-health157.py` — PASS rc0: script PRESENT 4098 B; `HEALTH157-AUDIT.md` PRESENT 17738 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-health156.py` — PASS rc0: script PRESENT 4072 B; `HEALTH156-AUDIT.md` PRESENT 17764 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-push219.py` — PASS rc0: script PRESENT 10724 B; `PUSH219-AUDIT.md` PRESENT 4260 B; `OVERALL PASS (0 fail)`; remote line above.
- `scripts/test-push220.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `PUSH220-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-shafix77.py` — PASS rc0: script PRESENT 2994 B; `SHAFIX77-AUDIT.md` PRESENT 6055 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-photorec25.py` — PASS rc0: script PRESENT 7155 B; `PHOTOREC25-AUDIT.md` PRESENT 12122 B; `OVERALL PASS`; `RESULT passes=80 fails=0 scratch_absent=True`.
- `scripts/test-hangsynth118.py` — PASS rc0: script PRESENT 13106 B; `HANGSYNTH118-AUDIT.md` ABSENT at prerun/end probe; `PASS hangsynth118: chain PASS-L5, D118-01 PITGATE24-folded gate words flash STOP unchanged, residuals/tree/obsolete confirmed`.
- `scripts/test-release134.py` — PASS rc0: script PRESENT 14684 B; `RELEASE134-AUDIT.md` PRESENT 27160 B; `RESULT PASS`.
- `scripts/test-assets155.py` — FAIL-STATE rc1: script PRESENT 42063 B at turn (41965 B end probe); `ASSETS155-AUDIT.md` PRESENT 52665 B; fails verbatim above incl. `FAIL {name} in audit :: missing {tok!r}`, `FAIL tmp/{d} PRESENT in audit`, `TypeError: cannot use 'set' as a set element (unhashable type: 'set')`.
- `scripts/test-tmpimage162.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `TMPIMAGE162-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-status130.py` — ABSENT-SKIP: script ABSENT at prerun/turn; `STATUS130-AUDIT.md` ABSENT at prerun/end probe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

SHAFIX77 disposition (quoted verbatim from `SHAFIX77-AUDIT.md`):
`scripts/test-release129.py`: TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern).
Brief shorthand verbatim: rc0x2 TRANSIENT-RACE audit-tail, no edits.
Subject rerun line verbatim: `RESULT PASS`.
HEALTH153 subject fails verbatim quoted there: `RESULT BLOCKED (audit missing)` rc=2.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS130 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status130.py` ABSENT at turn; `STATUS130-AUDIT.md` ABSENT at prerun/end probe.
- RELEASE134 — in flight per brief, listed here PASS rc0:
  `scripts/test-release134.py` PRESENT 14684 B; `RELEASE134-AUDIT.md` PRESENT 27160 B.
- HANGSYNTH118 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth118.py` PRESENT 13106 B; `HANGSYNTH118-AUDIT.md` ABSENT at prerun/end probe.
- ASSETS155 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-assets155.py` PRESENT 42063 B at turn, 41965 B end probe; `ASSETS155-AUDIT.md` PRESENT 52665 B.
- TMPIMAGE162 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage162.py` ABSENT at turn; `TMPIMAGE162-AUDIT.md` ABSENT at prerun/end probe.
- PHOTOREC25 — in flight per brief, listed here PASS rc0:
  `scripts/test-photorec25.py` PRESENT 7155 B; `PHOTOREC25-AUDIT.md` PRESENT 12122 B.
- PUSH219 — in flight per brief, listed here PASS rc0:
  `scripts/test-push219.py` PRESENT 10724 B; `PUSH219-AUDIT.md` PRESENT 4260 B; push220 successor ABSENT-SKIP here.

In-flight set per brief: STATUS130/RELEASE134/HANGSYNTH118/ASSETS155/TMPIMAGE162/PHOTOREC25/PUSH219 — state above each (HEALTH157 HEAD start debe2b90149ce9f3cb9ed2e55775b64c36700bc6 all turns, end 2a64f82874cc876a5285328833c4f2f6d7e3f73a moved after endprobe; actual HEALTH158 start `2a64f82874cc876a5285328833c4f2f6d7e3f73a` governs, stable prerun→turns→endprobe).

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

FAIL harnesses (1): scripts/test-assets155.py

FAIL-STATE harnesses (1): scripts/test-assets155.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (3): scripts/test-push220.py, scripts/test-tmpimage162.py, scripts/test-status130.py

## Delta vs HEALTH157 (PASS8/ABSENT4-push219,devsess27,hangsynth118,status129)

HEALTH157 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH158 counts:
PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 3, TOTAL: 13. PASS count 8 → 8, FAIL-STATE 0 → 1,
ABSENT 4 → 3, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS8/FAIL0/ABSENT4-push219,devsess27,hangsynth118,status129 HEALTH157 → PASS8/FAIL1/ABSENT3-push220,tmpimage162,status130 HEALTH158.
Compact: PASS8/ABSENT4-push219,devsess27,hangsynth118,status129
Compact now: PASS8/ABSENT3-push220,tmpimage162,status130

Overlap PASS→PASS both sweeps (listed): `test-health156.py`, `test-shafix77.py`, `test-safety1.py` PASS both sweeps; `test-health157.py` is new here (predecessor harness, PASS here).
Successor-slot ABSENT→PASS here: `test-push219.py` ABSENT-SKIP HEALTH157 → PASS rc0 here; `test-hangsynth118.py` ABSENT-SKIP HEALTH157 → PASS rc0 here.
Successor-slot PASS→PASS here: `test-push218.py` PASS HEALTH157 → `test-push219.py` PASS rc0 here; `test-release133.py` PASS HEALTH157 → `test-release134.py` PASS rc0 here.
Successor-slot PASS→FAIL-STATE here: `test-assets154.py` PASS HEALTH157 → `test-assets155.py` FAIL-STATE rc1 here.
Successor-slot ABSENT→ABSENT here: `test-status129.py` ABSENT-SKIP HEALTH157 → `test-status130.py` ABSENT-SKIP here.
Successor-slot PASS→ABSENT here: `test-tmpimage160.py` PASS HEALTH157 → `test-tmpimage162.py` ABSENT-SKIP here.
Newly listed PASS here: `test-health157.py` (predecessor harness), `test-push219.py`, `test-photorec25.py`, `test-hangsynth118.py`, `test-release134.py`.
Newly listed FAIL-STATE here: `test-assets155.py`.
Newly listed ABSENT here: `test-push220.py`, `test-tmpimage162.py`, `test-status130.py`.
Not in this run list (in HEALTH157, no claim here): `test-health155.py`,
`test-push218.py`, `test-devsess27.py`,
`test-release133.py`, `test-assets154.py`, `test-tmpimage160.py`,
`test-status129.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH157: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 3 ABSENT at turn).

In-flight state changes since HEALTH157: HEAD `2a64f82874cc876a5285328833c4f2f6d7e3f73a` HEALTH157 end → `2a64f82874cc876a5285328833c4f2f6d7e3f73a` HEALTH158 start (actual start governs, no move at start);
STATUS130 successor to STATUS129 ABSENT-SKIP HEALTH157, ABSENT-SKIP here;
RELEASE134 successor to RELEASE133 PASS HEALTH157, PASS rc0 here;
TMPIMAGE162 successor-slot to TMPIMAGE160 PASS HEALTH157, ABSENT-SKIP here;
HANGSYNTH118 ABSENT-SKIP HEALTH157 → PASS rc0 here;
ASSETS155 successor to ASSETS154 PASS HEALTH157, FAIL-STATE rc1 here;
PHOTOREC25 PASS rc0 here (newly listed);
PUSH219 ABSENT-SKIP HEALTH157 → PASS rc0 here; PUSH220 ABSENT-SKIP here (newly listed);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health158.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`ef72667ca6c1926331402b69b3ece30be2c56a0f`,
  `2a64f82874cc876a5285328833c4f2f6d7e3f73a`,
  `debe2b90149ce9f3cb9ed2e55775b64c36700bc6`,
  `e276c21e949809d542cccb3b30e7c306f558fbc9`,
  `15978e1ad645d28ea456b66d77dfd1746214739e`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-assets155.py`,
  `FAIL-STATE harnesses (1): scripts/test-assets155.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (3): scripts/test-push220.py, scripts/test-tmpimage162.py, scripts/test-status130.py`,
  `PASS8/FAIL0/ABSENT4-push219,devsess27,hangsynth118,status129`, `PASS8/FAIL1/ABSENT3-push220,tmpimage162,status130`, `PASS8/ABSENT4-push219,devsess27,hangsynth118,status129`, `PASS8/ABSENT3-push220,tmpimage162,status130`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT passes=80 fails=0 scratch_absent=True`,
  `PASS hangsynth118: chain PASS-L5, D118-01 PITGATE24-folded gate words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `FAIL {name} in audit :: missing {tok!r}`,
  `FAIL tmp/{d} PRESENT in audit`,
  `TypeError: cannot use 'set' as a set element (unhashable type: 'set')`,
  `Traceback count: 1`,
  `PASS remote-eq-HEAD remote=2a64f82874cc876a5285328833c4f2f6d7e3f73a HEAD=2a64f82874cc876a5285328833c4f2f6d7e3f73a COMMIT=2a64f82874cc876a5285328833c4f2f6d7e3f73a`,
  `RESULT BLOCKED (audit missing)`,
  `RESULT PASS`,
  `scripts/test-release129.py`: TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern).
  `rc0x2 TRANSIENT-RACE audit-tail, no edits`,
  `ABSENT-SKIP scripts/test-push220.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage162.py absent at turn`,
  `ABSENT-SKIP scripts/test-status130.py absent at turn`,
  `seed: flipped count PASS: 8->6 rejected`, `ok   seed: flipped count PASS: 8->6 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status130.py`,
  `STATUS130-AUDIT.md`, `scripts/test-release134.py`, `RELEASE134-AUDIT.md`,
  `scripts/test-hangsynth118.py`, `HANGSYNTH118-AUDIT.md`,
  `scripts/test-assets155.py`, `ASSETS155-AUDIT.md`,
  `scripts/test-tmpimage162.py`, `TMPIMAGE162-AUDIT.md`,
  `scripts/test-photorec25.py`, `PHOTOREC25-AUDIT.md`,
  `scripts/test-push219.py`, `PUSH219-AUDIT.md`,
  `scripts/test-push220.py`, `PUSH220-AUDIT.md`,
  `scripts/test-health157.py`, `HEALTH157-AUDIT.md`,
  `scripts/test-health156.py`, `HEALTH156-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix77.py`, `SHAFIX77-AUDIT.md`,
  `scripts/test-release129.py`, `RELEASE129-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health158/` with count token
  flipped (`PASS: 8` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health158-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health158-test-health158.py.log`).

## Cleanup

Scratch `tmp/phase-health158/` removed at lane end, verified absent
(`logs/phase-health158-cleanup.log`).
Deliverables only: `HEALTH158-AUDIT.md`, `scripts/test-health158.py`,
`logs/phase-health158-*.log`.
