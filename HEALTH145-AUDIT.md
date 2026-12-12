# HEALTH145-AUDIT — harness health snapshot #145 (health144, health143, push208, push209, shafix73, stockready25, hangsynth108, release118, assets139, tmpimage142, status117, safety1; 12 listed, 8 executed PASS listed, 1 executed FAIL-STATE listed, 3 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH145 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health145/`, removed at end).
Evidence: `logs/phase-health145-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push208 PASS with
remote-eq-HEAD equal at turn (HEAD stable, no lag line as failure);
push209 ABSENT-SKIP at turn. TRANSIENT-RACE count 0 this sweep.
Push208 turn line verbatim: `PASS remote-eq-HEAD remote=fba9b95da71113e90fa38c6813ecdde2b51949cd HEAD=fba9b95da71113e90fa38c6813ecdde2b51949cd COMMIT=fba9b95da71113e90fa38c6813ecdde2b51949cd`.

NOTE HEALTH145 in-flight state: brief states in-flight
STATUS117/RELEASE118/HANGSYNTH108/ASSETS139/TMPIMAGE142/STOCKREADY25/PUSH208
at HEAD `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` (per HEALTH144 end).
HEAD first probe this lane: `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`;
inter-lane commit to `fba9b95da71113e90fa38c6813ecdde2b51949cd` landed
before prerun (several in-flight harnesses landed with it); HEAD stable
`fba9b95da71113e90fa38c6813ecdde2b51949cd` prerun→turns→endprobe, no commit
by this lane.

## HEAD (start/end)

- HEAD first probe (start): `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`
  (pre-prerun session probe; HEALTH144 final HEAD, inter-lane move after).
- HEAD prerun: `fba9b95da71113e90fa38c6813ecdde2b51949cd`
  (`logs/phase-health145-prerun.log`, `logs/phase-health145-headstart.log`).
- HEAD turns: all 12 listed + substitute at
  `fba9b95da71113e90fa38c6813ecdde2b51949cd` (HEAD-at-turn in each log).
- HEAD endprobe/end: `fba9b95da71113e90fa38c6813ecdde2b51949cd`
  (`logs/phase-health145-endprobe.log`, `logs/phase-health145-end.log`).
- ABSENT-SKIP: 3 at turn — `scripts/test-push209.py`,
  `scripts/test-tmpimage142.py`, `scripts/test-status117.py`
  (all still ABSENT at end probe).
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health145-test-shafix71-substitute.log`).
- Landing note: HEAD move `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` →
  `fba9b95da71113e90fa38c6813ecdde2b51949cd` before prerun landed
  `scripts/test-push208.py`, `scripts/test-stockready25.py`,
  `scripts/test-hangsynth108.py`, `scripts/test-assets139.py` (all ABSENT
  at first probe, PRESENT at prerun/turn/end).

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn, 1 substitute extra; 10 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health144.py | 0 | (none) | logs/phase-health145-test-health144.py.log |
| scripts/test-health143.py | 0 | (none) | logs/phase-health145-test-health143.py.log |
| scripts/test-push208.py | 0 | (none) | logs/phase-health145-test-push208.py.log |
| scripts/test-push209.py | ABSENT-SKIP | (none) | logs/phase-health145-test-push209.py.log |
| scripts/test-shafix73.py | 0 | (none) | logs/phase-health145-test-shafix73.py.log |
| scripts/test-stockready25.py | 0 | (none) | logs/phase-health145-test-stockready25.py.log |
| scripts/test-hangsynth108.py | 1 | FAIL - MISSING token: test-pitgate21.py | logs/phase-health145-test-hangsynth108.py.log |
| scripts/test-release118.py | 0 | (none) | logs/phase-health145-test-release118.py.log |
| scripts/test-assets139.py | 0 | (none) | logs/phase-health145-test-assets139.py.log |
| scripts/test-tmpimage142.py | ABSENT-SKIP | (none) | logs/phase-health145-test-tmpimage142.py.log |
| scripts/test-status117.py | ABSENT-SKIP | (none) | logs/phase-health145-test-status117.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health145-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health145-test-shafix71-substitute.log |

Per-log overall lines: health144 `PASS`;
health143 `PASS`;
push208 `PASS remote-eq-HEAD remote=fba9b95da71113e90fa38c6813ecdde2b51949cd HEAD=fba9b95da71113e90fa38c6813ecdde2b51949cd COMMIT=fba9b95da71113e90fa38c6813ecdde2b51949cd OVERALL PASS (0 fail)`;
push209 `ABSENT-SKIP scripts/test-push209.py absent at turn`;
shafix73 `PASS`;
stockready25 `PASS`;
hangsynth108 `FAIL - MISSING token: test-pitgate21.py` rc1;
release118 `RESULT PASS`;
assets139 `RESULT PASS 1024/1024`;
tmpimage142 `ABSENT-SKIP scripts/test-tmpimage142.py absent at turn`;
status117 `ABSENT-SKIP scripts/test-status117.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback, no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lag line this sweep: none as failure (push208 PASS
remote-eq-HEAD equal; push209 ABSENT-SKIP); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-hangsynth108.py` rc1 `MISSING token: test-pitgate21.py` verbatim above (`scripts/test-pitgate21.py` ABSENT at turn/end probe; counted FAIL-STATE at turn, no retry).
- TRANSIENT-RACE: 0 — push208 PASS remote-eq-HEAD equal at turn, push209 ABSENT-SKIP, no remote-eq-HEAD lag failure line this sweep (HEAD stable `fba9b95da71113e90fa38c6813ecdde2b51949cd` prerun→turns→end; moved `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`→`fba9b95da71113e90fa38c6813ecdde2b51949cd` before prerun).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 3 — `scripts/test-push209.py`, `scripts/test-tmpimage142.py`, `scripts/test-status117.py` absent at turn and at end probe.
- `scripts/test-health144.py` — PASS rc0: script PRESENT 3328 B; `HEALTH144-AUDIT.md` PRESENT 16006 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-health143.py` — PASS rc0: script PRESENT 3545 B; `HEALTH143-AUDIT.md` PRESENT 14893 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-push208.py` — PASS rc0: script PRESENT 10744 B (landed before prerun); `PUSH208-AUDIT.md` ABSENT at end probe; push line verbatim above `OVERALL PASS (0 fail)`.
- `scripts/test-push209.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PUSH209-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix73.py` — PASS rc0: script PRESENT 2909 B; `SHAFIX73-AUDIT.md` PRESENT 5637 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-stockready25.py` — PASS rc0: script PRESENT 10146 B (landed before prerun); `STOCKREADY25-AUDIT.md` PRESENT 11845 B; `PASS`; seed line `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
- `scripts/test-hangsynth108.py` — FAIL-STATE rc1: script PRESENT 9638 B (landed before prerun); `HANGSYNTH108-AUDIT.md` ABSENT at root, `acpi/HANGSYNTH108-AUDIT.md` PRESENT 48956 B at end probe; `FAIL - MISSING token: test-pitgate21.py`.
- `scripts/test-release118.py` — PASS rc0: script PRESENT 14961 B; `RELEASE118-AUDIT.md` PRESENT 26105 B; `RESULT PASS`.
- `scripts/test-assets139.py` — PASS rc0: script PRESENT 32705 B (landed before prerun); `ASSETS139-AUDIT.md` PRESENT 47450 B; `RESULT PASS 1024/1024`.
- `scripts/test-tmpimage142.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `TMPIMAGE142-AUDIT.md` ABSENT at end probe.
- `scripts/test-status117.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `STATUS117-AUDIT.md` ABSENT at end probe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

SHAFIX73 disposition (quoted verbatim from `SHAFIX73-AUDIT.md`):
`scripts/test-release116.py`: TRANSIENT-RACE / audit-tail or HEAD-move, no edit (SHAFIX53-72 pattern).
Brief shorthand verbatim: rc0×2 TRANSIENT-RACE audit-tail ~6.6s, no edits.
HEALTH144 rc2 line in that disposition: `RESULT BLOCKED (audit missing)`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS117 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status117.py` ABSENT at prerun/turn/end (not run); `STATUS117-AUDIT.md` ABSENT at end probe.
- RELEASE118 — in flight per brief, listed here PASS rc0:
  `scripts/test-release118.py` PRESENT 14961 B; `RELEASE118-AUDIT.md` PRESENT 26105 B.
- HANGSYNTH108 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-hangsynth108.py` PRESENT 9638 B; `HANGSYNTH108-AUDIT.md` ABSENT at root, `acpi/HANGSYNTH108-AUDIT.md` PRESENT 48956 B.
- ASSETS139 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets139.py` PRESENT 32705 B; `ASSETS139-AUDIT.md` PRESENT 47450 B.
- TMPIMAGE142 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage142.py` ABSENT at prerun/turn/end (not run); `TMPIMAGE142-AUDIT.md` ABSENT at end probe.
- STOCKREADY25 — in flight per brief, listed here PASS rc0:
  `scripts/test-stockready25.py` PRESENT 10146 B; `STOCKREADY25-AUDIT.md` PRESENT 11845 B.
- PUSH208 — in flight per brief, listed here PASS rc0:
  `scripts/test-push208.py` PRESENT 10744 B; `PUSH208-AUDIT.md` ABSENT at end probe.

In-flight set per brief: STATUS117/RELEASE118/HANGSYNTH108/ASSETS139/TMPIMAGE142/STOCKREADY25/PUSH208 — state above each (HEAD `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` per HEALTH144 end → observed HEALTH145 first probe `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`, prerun→end `fba9b95da71113e90fa38c6813ecdde2b51949cd` after inter-lane commit).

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

FAIL harnesses (1): scripts/test-hangsynth108.py

FAIL-STATE harnesses (1): scripts/test-hangsynth108.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (3): scripts/test-push209.py, scripts/test-tmpimage142.py, scripts/test-status117.py

## Delta vs HEALTH144 (PASS8/FAIL-STATE1-release116-rc2-audit-missing/ABSENT3)

HEALTH144 counts: PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13. HEALTH145 counts:
PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 3, TOTAL: 13. PASS count 8 → 8, FAIL-STATE 1 → 1,
ABSENT 3 → 3, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS8/FAIL-STATE1-release116-rc2-audit-missing/ABSENT3 HEALTH144 → PASS8/FAIL-STATE1-hangsynth108-rc1/ABSENT3 HEALTH145.

Overlap PASS→PASS both sweeps (listed): `test-health143.py`, `test-safety1.py` PASS both sweeps; `test-health144.py` is new here (predecessor harness, PASS here).
Overlap ABSENT→PASS here: `test-push208.py` (ABSENT HEALTH144 → PASS here).
Overlap FAIL-STATE→not listed: `test-release116.py` FAIL-STATE HEALTH144 rc2 audit-missing, not listed here (SHAFIX73 disposition above: rc0×2 TRANSIENT-RACE audit-tail ~6.6s, no edits).
Overlap PASS→FAIL-STATE here: (none) (hangsynth108 successor to hangsynth107 ABSENT-there).
Newly listed PASS here: `test-health144.py` (predecessor harness), `test-shafix73.py`, `test-stockready25.py`, `test-release118.py`, `test-assets139.py`.
Newly listed FAIL-STATE here: `test-hangsynth108.py` rc1 (successor to HANGSYNTH107 ABSENT-there, not listed here).
Newly listed ABSENT-SKIP here: `test-push209.py`, `test-tmpimage142.py`, `test-status117.py`.
Not in this run list (in HEALTH144, no claim here): `test-health142.py`,
`test-push207.py`, `test-shafix72.py`, `test-stockready24.py`, `test-hangsynth107.py`,
`test-release116.py`, `test-assets137.py`, `test-tmpimage140.py`, `test-status115.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH144: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 3 ABSENT at turn).

In-flight state changes since HEALTH144: HEAD `8418d2bc6359b623c503d46559228c1565f6ea1f` HEALTH144 start → `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` HEALTH144 final → `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` HEALTH145 first probe → `fba9b95da71113e90fa38c6813ecdde2b51949cd` HEALTH145 prerun→end stable;
STATUS117 new listed here ABSENT-SKIP;
RELEASE118 new listed here PASS rc0 (successor to RELEASE116 FAIL-STATE-there);
HANGSYNTH108 new listed here FAIL-STATE rc1 (successor to HANGSYNTH107 ABSENT-there);
ASSETS139 new listed here PASS rc0 (successor to ASSETS137 PASS-there);
TMPIMAGE142 new listed here ABSENT-SKIP (successor to TMPIMAGE140 PASS-there);
STOCKREADY25 new listed here PASS rc0 (successor to STOCKREADY24 PASS-there);
PUSH208 listed here PASS rc0 (ABSENT-there; PUSH209 new listed ABSENT here);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health145.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`,
  `fba9b95da71113e90fa38c6813ecdde2b51949cd`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-hangsynth108.py`,
  `FAIL-STATE harnesses (1): scripts/test-hangsynth108.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (3): scripts/test-push209.py, scripts/test-tmpimage142.py, scripts/test-status117.py`,
  `PASS8/FAIL-STATE1-release116-rc2-audit-missing/ABSENT3`, `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `MISSING token: test-pitgate21.py`,
  `RESULT BLOCKED (audit missing)`,
  `RESULT PASS 1024/1024`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `scripts/test-release116.py`: TRANSIENT-RACE / audit-tail or HEAD-move, no edit (SHAFIX53-72 pattern),
  `rc0×2 TRANSIENT-RACE audit-tail ~6.6s, no edits`,
  `ABSENT-SKIP scripts/test-push209.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage142.py absent at turn`,
  `ABSENT-SKIP scripts/test-status117.py absent at turn`,
  `seed: flipped count PASS: 8->6 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status117.py`,
  `STATUS117-AUDIT.md`, `scripts/test-release118.py`, `RELEASE118-AUDIT.md`,
  `scripts/test-hangsynth108.py`, `HANGSYNTH108-AUDIT.md`, `acpi/HANGSYNTH108-AUDIT.md`,
  `scripts/test-assets139.py`, `ASSETS139-AUDIT.md`,
  `scripts/test-tmpimage142.py`, `TMPIMAGE142-AUDIT.md`,
  `scripts/test-stockready25.py`, `STOCKREADY25-AUDIT.md`,
  `scripts/test-push208.py`, `PUSH208-AUDIT.md`,
  `scripts/test-push209.py`, `PUSH209-AUDIT.md`,
  `scripts/test-health144.py`, `HEALTH144-AUDIT.md`,
  `scripts/test-health143.py`, `HEALTH143-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix73.py`, `SHAFIX73-AUDIT.md`,
  `scripts/test-release116.py`, `RELEASE116-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health145/` with count token
  flipped (`PASS: 8` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health145-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health145-test-health145.py.log`).

## Cleanup

Scratch `tmp/phase-health145/` removed at lane end, verified absent
(`logs/phase-health145-cleanup.log`).
Deliverables only: `HEALTH145-AUDIT.md`, `scripts/test-health145.py`,
`logs/phase-health145-*.log`.
