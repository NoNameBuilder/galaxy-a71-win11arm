# HEALTH146-AUDIT — harness health snapshot #146 (health145, health144, push209, push210, shafix74, devsess24, hangsynth109, release119, assets141, tmpimage143, status118, safety1; 12 listed, 9 executed PASS listed, 2 executed FAIL-STATE listed, 1 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH146 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health146/`, removed at end).
Evidence: `logs/phase-health146-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push209 PASS with
remote-eq-HEAD equal at turn (HEAD stable, no lag line as failure);
push210 ABSENT-SKIP at turn. TRANSIENT-RACE count 0 this sweep.
Push209 turn line verbatim: `PASS remote-eq-HEAD remote=a978ebad7b1bcfffa6ca84c35cf84f5949951e99 HEAD=a978ebad7b1bcfffa6ca84c35cf84f5949951e99 COMMIT=a978ebad7b1bcfffa6ca84c35cf84f5949951e99`.

NOTE HEALTH146 in-flight state: brief states in-flight
STATUS118/RELEASE119/HANGSYNTH109/ASSETS141/TMPIMAGE143/DEVSESS24/PUSH209
at HEAD `fba9b95da71113e90fa38c6813ecdde2b51949cd` (per ASSETS140).
HEAD first probe and prerun this lane: `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`;
HEAD stable `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` prerun→turns;
inter-lane commit to `253b0e49796818e2684e4449d04b18ab2a030281` landed
between turns and endprobe; HEAD endprobe/end
`253b0e49796818e2684e4449d04b18ab2a030281`, no commit by this lane.
Several in-flight harness scripts landed untracked between
first probe and prerun/turn (HEAD unchanged at that stage).

## HEAD (start/end)

- HEAD first probe (start): `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`
  (pre-prerun session probe; HEALTH145 final `fba9b95da71113e90fa38c6813ecdde2b51949cd`, inter-lane move after).
- HEAD prerun: `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`
  (`logs/phase-health146-prerun.log`, `logs/phase-health146-headstart.log`).
- HEAD turns: all 12 listed + substitute at
  `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` (HEAD-at-turn in each log).
- HEAD endprobe/end: `253b0e49796818e2684e4449d04b18ab2a030281`
  (`logs/phase-health146-endprobe.log`, `logs/phase-health146-end.log`);
  inter-lane move `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` →
  `253b0e49796818e2684e4449d04b18ab2a030281` between turns and endprobe.
- ABSENT-SKIP: 1 at turn — `scripts/test-push210.py`
  (still ABSENT at end probe).
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health146-test-shafix71-substitute.log`).
- Landing note: between first probe and prerun/turns (HEAD stable
  `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`)
  `scripts/test-push209.py`, `scripts/test-devsess24.py`,
  `scripts/test-release119.py`, `scripts/test-status118.py` landed untracked
  (all ABSENT at first probe, PRESENT at prerun/turn/end);
  `scripts/test-hangsynth109.py` and `scripts/test-assets141.py` landed
  between prerun and their turns (ABSENT at prerun, PRESENT at turn/end).

## Results (13 table rows: 12 listed, 1 ABSENT-SKIP at turn, 1 substitute extra; 11 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health145.py | 0 | (none) | logs/phase-health146-test-health145.py.log |
| scripts/test-health144.py | 0 | (none) | logs/phase-health146-test-health144.py.log |
| scripts/test-push209.py | 0 | (none) | logs/phase-health146-test-push209.py.log |
| scripts/test-push210.py | ABSENT-SKIP | (none) | logs/phase-health146-test-push210.py.log |
| scripts/test-shafix74.py | 0 | (none) | logs/phase-health146-test-shafix74.py.log |
| scripts/test-devsess24.py | 0 | (none) | logs/phase-health146-test-devsess24.py.log |
| scripts/test-hangsynth109.py | 1 | FAIL - MISSING token: STOCKSESS25-AUDIT.md; FAIL - MISSING token: DEVSESS23-CARRIED-V107-FOLDED-SPEC-CURRENT-455AC0A-STALE0-FLASH-STOP-UNCHANGED; FAIL - MISSING token: Execution stays gated (spec-ready ≠ executed) | logs/phase-health146-test-hangsynth109.py.log |
| scripts/test-release119.py | 0 | (none) | logs/phase-health146-test-release119.py.log |
| scripts/test-assets141.py | 1 | FAIL 139 start margin in audit :: missing '538951680'; FAIL 139 end margin in audit :: missing '542367744' | logs/phase-health146-test-assets141.py.log |
| scripts/test-tmpimage143.py | 0 | (none) | logs/phase-health146-test-tmpimage143.py.log |
| scripts/test-status118.py | 0 | (none) | logs/phase-health146-test-status118.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health146-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health146-test-shafix71-substitute.log |

Per-log overall lines: health145 `PASS`;
health144 `PASS`;
push209 `PASS remote-eq-HEAD remote=a978ebad7b1bcfffa6ca84c35cf84f5949951e99 HEAD=a978ebad7b1bcfffa6ca84c35cf84f5949951e99 COMMIT=a978ebad7b1bcfffa6ca84c35cf84f5949951e99 OVERALL PASS (0 fail)`;
push210 `ABSENT-SKIP scripts/test-push210.py absent at turn`;
shafix74 `PASS`;
devsess24 `RESULT PASS: 0 failure(s), 65 checks`;
hangsynth109 `FAIL - MISSING token: STOCKSESS25-AUDIT.md` rc1 (plus two further MISSING lines in table above);
release119 `RESULT PASS`;
assets141 `RESULT FAIL 1077/1079` rc1;
tmpimage143 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356`;
status118 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback exception, no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lag line this sweep: none as failure (push209 PASS
remote-eq-HEAD equal; push210 ABSENT-SKIP); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 2 — `scripts/test-hangsynth109.py` rc1 `MISSING token: STOCKSESS25-AUDIT.md` verbatim above (plus `MISSING token: DEVSESS23-CARRIED-V107-FOLDED-SPEC-CURRENT-455AC0A-STALE0-FLASH-STOP-UNCHANGED`, `MISSING token: Execution stays gated (spec-ready ≠ executed)`; counted FAIL-STATE at turn, no retry); `scripts/test-assets141.py` rc1 `FAIL 139 start margin in audit :: missing '538951680'` and `FAIL 139 end margin in audit :: missing '542367744'`, `RESULT FAIL 1077/1079` verbatim above (counted FAIL-STATE at turn, no retry).
- TRANSIENT-RACE: 0 — push209 PASS remote-eq-HEAD equal at turn, push210 ABSENT-SKIP, no remote-eq-HEAD lag failure line this sweep (HEAD stable `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` prerun→turns; moved `fba9b95da71113e90fa38c6813ecdde2b51949cd`→`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` before first probe, and `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`→`253b0e49796818e2684e4449d04b18ab2a030281` between turns and endprobe).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 1 — `scripts/test-push210.py` absent at turn and at end probe.
- `scripts/test-health145.py` — PASS rc0: script PRESENT 3558 B; `HEALTH145-AUDIT.md` PRESENT 16955 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-health144.py` — PASS rc0: script PRESENT 3328 B; `HEALTH144-AUDIT.md` PRESENT 16006 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-push209.py` — PASS rc0: script PRESENT 10670 B (landed before prerun); `PUSH209-AUDIT.md` PRESENT 4480 B at end probe; push line verbatim above `OVERALL PASS (0 fail)`.
- `scripts/test-push210.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PUSH210-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix74.py` — PASS rc0: script PRESENT 3504 B; `SHAFIX74-AUDIT.md` PRESENT 7284 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-devsess24.py` — PASS rc0: script PRESENT 3915 B (landed before prerun); `DEVSESS24-AUDIT.md` PRESENT 18622 B; `RESULT PASS: 0 failure(s), 65 checks`.
- `scripts/test-hangsynth109.py` — FAIL-STATE rc1: script PRESENT 10320 B at turn (10166 B at end probe, landed between prerun and turn); `HANGSYNTH109-AUDIT.md` ABSENT at root, `acpi/HANGSYNTH109-AUDIT.md` PRESENT 53276 B at end probe; `FAIL - MISSING token: STOCKSESS25-AUDIT.md`.
- `scripts/test-release119.py` — PASS rc0: script PRESENT 15558 B (landed before prerun); `RELEASE119-AUDIT.md` PRESENT 27975 B; `RESULT PASS`.
- `scripts/test-assets141.py` — FAIL-STATE rc1: script PRESENT 33480 B at turn (landed between prerun and turn); `ASSETS141-AUDIT.md` PRESENT 49383 B at end probe; `RESULT FAIL 1077/1079`.
- `scripts/test-tmpimage143.py` — PASS rc0: script PRESENT 5142 B; `TMPIMAGE143-AUDIT.md` PRESENT 19692 B; `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status118.py` — PASS rc0: script PRESENT 15955 B (landed before prerun); `STATUS118-AUDIT.md` PRESENT 43798 B at prerun, 43891 B at end probe; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.
- `scripts/test-pitgate21.py` — PRESENT 7574 B at prerun/turn/end probe (landed later, per SHAFIX74 below); `PITGATE21-AUDIT.md` PRESENT 8601 B.

SHAFIX74 disposition (quoted verbatim from `SHAFIX74-AUDIT.md`):
`scripts/test-hangsynth108.py`: TRANSIENT-RACE / in-flight sibling or audit-tail, no edit (SHAFIX53-73 pattern).
Brief shorthand verbatim: rc0×2 TRANSIENT-RACE audit-tail, pitgate21 landed later snapshot-or-absent, no edits.
HEALTH145 rc1 line in that disposition: `FAIL - MISSING token: test-pitgate21.py`.
Pitgate21 snapshot-or-absent lines quoted in SHAFIX74: `PITGATE21 disposition (ABSENT at snapshot) likewise adds no harness to either set` and `(`scripts/test-pitgate21.py` ABSENT at snapshot, `test-pitgate21.py` is not in the obsolete-4 set; snapshot-or-absent).`

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS118 — in flight per brief, listed here PASS rc0:
  `scripts/test-status118.py` PRESENT 15955 B; `STATUS118-AUDIT.md` PRESENT 43798 B at prerun, 43891 B at end probe.
- RELEASE119 — in flight per brief, listed here PASS rc0:
  `scripts/test-release119.py` PRESENT 15558 B; `RELEASE119-AUDIT.md` PRESENT 27975 B.
- HANGSYNTH109 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-hangsynth109.py` PRESENT 10320 B at turn, 10166 B at end probe; `HANGSYNTH109-AUDIT.md` ABSENT at root, `acpi/HANGSYNTH109-AUDIT.md` PRESENT 53276 B.
- ASSETS141 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-assets141.py` PRESENT 33480 B; `ASSETS141-AUDIT.md` PRESENT 49383 B at end probe (`ASSETS140-AUDIT.md` PRESENT 48248 B, prior).
- TMPIMAGE143 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage143.py` PRESENT 5142 B; `TMPIMAGE143-AUDIT.md` PRESENT 19692 B.
- DEVSESS24 — in flight per brief, listed here PASS rc0:
  `scripts/test-devsess24.py` PRESENT 3915 B; `DEVSESS24-AUDIT.md` PRESENT 18622 B.
- PUSH209 — in flight per brief, listed here PASS rc0:
  `scripts/test-push209.py` PRESENT 10670 B; `PUSH209-AUDIT.md` PRESENT 4480 B.

In-flight set per brief: STATUS118/RELEASE119/HANGSYNTH109/ASSETS141/TMPIMAGE143/DEVSESS24/PUSH209 — state above each (HEAD `fba9b95da71113e90fa38c6813ecdde2b51949cd` per ASSETS140 → observed HEALTH146 first probe/prerun→turns `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` → endprobe/end `253b0e49796818e2684e4449d04b18ab2a030281` after inter-lane commits).

## Summary counts

- PASS: 9
- FAIL-STATE: 2
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed PASS, 2 present executed FAIL-STATE, 0 TRANSIENT-RACE, 1 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
11 executed runs, 2 FAIL-STATE among them.
PASS 9 + FAIL-STATE 2 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 1 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (2): scripts/test-hangsynth109.py, scripts/test-assets141.py

FAIL-STATE harnesses (2): scripts/test-hangsynth109.py, scripts/test-assets141.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (1): scripts/test-push210.py

## Delta vs HEALTH145 (PASS8/FAIL-STATE1-hangsynth108-MISSING-test-pitgate21/ABSENT3)

HEALTH145 counts: PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13. HEALTH146 counts:
PASS: 9, FAIL-STATE: 2, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 1, TOTAL: 13. PASS count 8 → 9, FAIL-STATE 1 → 2,
ABSENT 3 → 1, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS8/FAIL-STATE1-hangsynth108-MISSING-test-pitgate21/ABSENT3 HEALTH145 → PASS9/FAIL-STATE2-hangsynth109-assets141/ABSENT1 HEALTH146.

Overlap PASS→PASS both sweeps (listed): `test-health144.py`, `test-safety1.py` PASS both sweeps; `test-health145.py` is new here (predecessor harness, PASS here).
Overlap ABSENT→PASS here: `test-push209.py` (ABSENT HEALTH145 → PASS here).
Overlap FAIL-STATE→not listed: `test-hangsynth108.py` FAIL-STATE HEALTH145 rc1 `MISSING token: test-pitgate21.py`, not listed here (SHAFIX74 disposition above: `scripts/test-hangsynth108.py`: TRANSIENT-RACE / in-flight sibling or audit-tail, no edit (SHAFIX53-73 pattern); rc0×2 TRANSIENT-RACE audit-tail, pitgate21 landed later snapshot-or-absent, no edits).
Overlap PASS→FAIL-STATE here: (none) (hangsynth109 successor to hangsynth108 FAIL-STATE-there; assets141 successor to assets139 PASS-there, new FAIL-STATE here).
Newly listed PASS here: `test-health145.py` (predecessor harness), `test-shafix74.py`, `test-devsess24.py`, `test-release119.py`, `test-tmpimage143.py`, `test-status118.py`.
Newly listed FAIL-STATE here: `test-hangsynth109.py` rc1 (successor to HANGSYNTH108 FAIL-STATE-there, not listed here), `test-assets141.py` rc1 (successor to ASSETS139 PASS-there / ASSETS140 prior, not listed here).
Newly listed ABSENT-SKIP here: `test-push210.py`.
Not in this run list (in HEALTH145, no claim here): `test-health143.py`,
`test-push208.py`, `test-shafix73.py`, `test-stockready25.py`, `test-hangsynth108.py`,
`test-release118.py`, `test-assets139.py`, `test-tmpimage142.py`, `test-status117.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH145: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 1 ABSENT at turn).

In-flight state changes since HEALTH145: HEAD `fba9b95da71113e90fa38c6813ecdde2b51949cd` HEALTH145 final → `a978ebad7b1bcfffa6ca84c35cf84f5949951e99` HEALTH146 first probe→turns stable → `253b0e49796818e2684e4449d04b18ab2a030281` HEALTH146 endprobe/end;
STATUS118 new listed here PASS rc0 (successor to STATUS117 ABSENT-there);
RELEASE119 new listed here PASS rc0 (successor to RELEASE118 PASS-there);
HANGSYNTH109 new listed here FAIL-STATE rc1 (successor to HANGSYNTH108 FAIL-STATE-there);
ASSETS141 new listed here FAIL-STATE rc1 (successor to ASSETS139 PASS-there;
TMPIMAGE143 new listed here PASS rc0 (successor to TMPIMAGE142 ABSENT-there);
DEVSESS24 new listed here PASS rc0 (successor to STOCKREADY25 PASS-there in run-list slot);
PUSH209 listed here PASS rc0 (ABSENT-there; PUSH210 new listed ABSENT here);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health146.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 2`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`a978ebad7b1bcfffa6ca84c35cf84f5949951e99`,
  `253b0e49796818e2684e4449d04b18ab2a030281`,
  `fba9b95da71113e90fa38c6813ecdde2b51949cd`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (2): scripts/test-hangsynth109.py, scripts/test-assets141.py`,
  `FAIL-STATE harnesses (2): scripts/test-hangsynth109.py, scripts/test-assets141.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (1): scripts/test-push210.py`,
  `PASS8/FAIL-STATE1-hangsynth108-MISSING-test-pitgate21/ABSENT3`, `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `MISSING token: STOCKSESS25-AUDIT.md`,
  `MISSING token: DEVSESS23-CARRIED-V107-FOLDED-SPEC-CURRENT-455AC0A-STALE0-FLASH-STOP-UNCHANGED`,
  `Execution stays gated (spec-ready ≠ executed)`,
  `FAIL 139 start margin in audit :: missing '538951680'`,
  `FAIL 139 end margin in audit :: missing '542367744'`,
  `RESULT FAIL 1077/1079`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 65 checks`,
  `scripts/test-hangsynth108.py`: TRANSIENT-RACE / in-flight sibling or audit-tail, no edit (SHAFIX53-73 pattern),
  `rc0×2 TRANSIENT-RACE audit-tail, pitgate21 landed later snapshot-or-absent, no edits`,
  `ABSENT-SKIP scripts/test-push210.py absent at turn`,
  `seed: flipped count PASS: 9->7 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status118.py`,
  `STATUS118-AUDIT.md`, `scripts/test-release119.py`, `RELEASE119-AUDIT.md`,
  `scripts/test-hangsynth109.py`, `HANGSYNTH109-AUDIT.md`, `acpi/HANGSYNTH109-AUDIT.md`,
  `scripts/test-assets141.py`, `ASSETS141-AUDIT.md`, `ASSETS140-AUDIT.md`,
  `scripts/test-tmpimage143.py`, `TMPIMAGE143-AUDIT.md`,
  `scripts/test-devsess24.py`, `DEVSESS24-AUDIT.md`,
  `scripts/test-push209.py`, `PUSH209-AUDIT.md`,
  `scripts/test-push210.py`, `PUSH210-AUDIT.md`,
  `scripts/test-health145.py`, `HEALTH145-AUDIT.md`,
  `scripts/test-health144.py`, `HEALTH144-AUDIT.md`,
  `scripts/test-health143.py`, `HEALTH143-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix74.py`, `SHAFIX74-AUDIT.md`,
  `scripts/test-hangsynth108.py`, `HANGSYNTH108-AUDIT.md`,
  `scripts/test-pitgate21.py`, `PITGATE21-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health146/` with count token
  flipped (`PASS: 9` → `PASS: 7`) must FAIL rc1
  (`logs/phase-health146-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health146-test-health146.py.log`).

## Cleanup

Scratch `tmp/phase-health146/` removed at lane end, verified absent
(`logs/phase-health146-cleanup.log`).
Deliverables only: `HEALTH146-AUDIT.md`, `scripts/test-health146.py`,
`logs/phase-health146-*.log`.
