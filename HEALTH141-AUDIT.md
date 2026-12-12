# HEALTH141-AUDIT — harness health snapshot #141 (health140, health139, push204, push205, stockready23, stocksess23, hangsynth105, release113, assets134, tmpimage137, status112, safety1; 12 listed, 7 executed PASS listed, 1 executed FAIL-STATE listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH141 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health141/`, removed at end).
Evidence: `logs/phase-health141-*.log`, never staged by this lane.
Wrong-cwd pre-probe executed no harness (paths absent there), discarded
and stray files removed; counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. Occurred 0 times this sweep:
push204 PASS remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=ae81de85c30e2a5265484745f43c100df4dfb82a HEAD=ae81de85c30e2a5265484745f43c100df4dfb82a COMMIT=ae81de85c30e2a5265484745f43c100df4dfb82a`
`OVERALL PASS (0 fail)`.
Classified TRANSIENT-RACE: 0 this sweep.

NOTE HEALTH141 in-flight state: brief states in-flight
STATUS112/RELEASE113/HANGSYNTH105/ASSETS134/TMPIMAGE137/STOCKREADY23/PUSH205
at HEAD `ae81de85c30e2a5265484745f43c100df4dfb82a` stable per HEALTH140.
HEAD at this lane start/prerun/turns/end:
`ae81de85c30e2a5265484745f43c100df4dfb82a` (stable throughout, no commit
by this lane). Predecessor HEAD `4481fe66e71a1f7cd4d0548ef80120da930c76ce`
was HEALTH139 end per HEALTH140.

## HEAD (start/end)

- HEAD start: `ae81de85c30e2a5265484745f43c100df4dfb82a`
  (`logs/phase-health141-headstart.log`).
- HEAD prerun: `ae81de85c30e2a5265484745f43c100df4dfb82a`
  (`logs/phase-health141-prerun.log`).
- HEAD turns: all 12 listed + substitute at
  `ae81de85c30e2a5265484745f43c100df4dfb82a` (HEAD-at-turn in each log).
- HEAD end: `ae81de85c30e2a5265484745f43c100df4dfb82a`
  (`logs/phase-health141-end.log`).
- ABSENT-SKIP: 4 at turn — `scripts/test-push205.py`,
  `scripts/test-hangsynth105.py`, `scripts/test-assets134.py`,
  `scripts/test-tmpimage137.py` (all still ABSENT at end probe).
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health141-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 9 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health140.py | 0 | (none) | logs/phase-health141-test-health140.log |
| scripts/test-health139.py | 0 | (none) | logs/phase-health141-test-health139.log |
| scripts/test-push204.py | 0 | (none) | logs/phase-health141-test-push204.log |
| scripts/test-push205.py | ABSENT-SKIP | (none) | logs/phase-health141-test-push205.log |
| scripts/test-stockready23.py | 0 | (none) | logs/phase-health141-test-stockready23.log |
| scripts/test-stocksess23.py | 0 | (none) | logs/phase-health141-test-stocksess23.log |
| scripts/test-hangsynth105.py | ABSENT-SKIP | (none) | logs/phase-health141-test-hangsynth105.log |
| scripts/test-release113.py | 1 | FAIL  token 'STALE: 0' present; FAIL  token '3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb' present; FAIL  token 'tmp/phase-release112/' present; FAIL  token 'test-release112' present; FAIL  token 'RELEASE111' present; RESULT FAIL: 5 checks failed | logs/phase-health141-test-release113.log |
| scripts/test-assets134.py | ABSENT-SKIP | (none) | logs/phase-health141-test-assets134.log |
| scripts/test-tmpimage137.py | ABSENT-SKIP | (none) | logs/phase-health141-test-tmpimage137.log |
| scripts/test-status112.py | 0 | (none) | logs/phase-health141-test-status112.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health141-test-safety1.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health141-test-shafix71-substitute.log |

Per-log overall lines: health140 `PASS`;
health139 `PASS`;
push204 `OVERALL PASS (0 fail)`;
push205 `ABSENT-SKIP scripts/test-push205.py absent at turn`;
stockready23 `PASS`;
stocksess23 `PASS`;
hangsynth105 `ABSENT-SKIP scripts/test-hangsynth105.py absent at turn`;
release113 `RESULT FAIL: 5 checks failed`;
assets134 `ABSENT-SKIP scripts/test-assets134.py absent at turn`;
tmpimage137 `ABSENT-SKIP scripts/test-tmpimage137.py absent at turn`;
status112 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback, no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD line this sweep: push204 PASS line verbatim above.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-release113.py` rc1, 5 fails verbatim above.
- TRANSIENT-RACE: 0 — push204 remote-eq-HEAD PASS verbatim above (HEAD stable `ae81de85c30e2a5265484745f43c100df4dfb82a` start→prerun→turns→end).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 4 — `scripts/test-push205.py`, `scripts/test-hangsynth105.py`, `scripts/test-assets134.py`, `scripts/test-tmpimage137.py` absent at turn and at end probe.
- `scripts/test-health140.py` — PASS rc0: script PRESENT 6552 B; `HEALTH140-AUDIT.md` PRESENT 26587 B; `PASS`; seed line `ok   seed: flipped count PASS: 10->8 rejected`.
- `scripts/test-health139.py` — PASS rc0: script PRESENT 5862 B; `HEALTH139-AUDIT.md` PRESENT 23660 B; `PASS`; seed line `ok   seed: flipped count PASS: 12->10 rejected`.
- `scripts/test-push204.py` — PASS rc0: script PRESENT 10737 B; `PUSH204-AUDIT.md` PRESENT 4581 B; `OVERALL PASS (0 fail)`; remote line verbatim above.
- `scripts/test-push205.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PUSH205-AUDIT.md` ABSENT at end probe.
- `scripts/test-stockready23.py` — PASS rc0: script PRESENT 9996 B; `STOCKREADY23-AUDIT.md` PRESENT 11356 B; `PASS`.
- `scripts/test-stocksess23.py` — PASS rc0: script PRESENT 12870 B; `STOCKSESS23-AUDIT.md` PRESENT 14605 B; `PASS`.
- `scripts/test-hangsynth105.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `HANGSYNTH105-AUDIT.md` ABSENT, `acpi/HANGSYNTH105-AUDIT.md` ABSENT at end probe.
- `scripts/test-release113.py` — FAIL-STATE rc1: script PRESENT 15710 B at turn/end; `RELEASE113-AUDIT.md` PRESENT 27991 B at end probe; fails verbatim above.
- `scripts/test-assets134.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `ASSETS134-AUDIT.md` ABSENT at end probe.
- `scripts/test-tmpimage137.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `TMPIMAGE137-AUDIT.md` ABSENT at end probe.
- `scripts/test-status112.py` — PASS rc0: script PRESENT 15826 B; `STATUS112-AUDIT.md` PRESENT 44443 B; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS112 — in flight per brief, listed here PASS rc0:
  `scripts/test-status112.py` PRESENT 15826 B; `STATUS112-AUDIT.md` PRESENT 44443 B.
- RELEASE113 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-release113.py` PRESENT 15710 B; `RELEASE113-AUDIT.md` PRESENT 27991 B.
- HANGSYNTH105 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth105.py` ABSENT at prerun/turn/end (not run).
- ASSETS134 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets134.py` ABSENT at prerun/turn/end (not run).
- TMPIMAGE137 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage137.py` ABSENT at prerun/turn/end (not run).
- STOCKREADY23 — in flight per brief, listed here PASS rc0:
  `scripts/test-stockready23.py` PRESENT 9996 B; `STOCKREADY23-AUDIT.md` PRESENT 11356 B.
- PUSH205 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push205.py` ABSENT at prerun/turn/end (not run).

In-flight set per brief: STATUS112/RELEASE113/HANGSYNTH105/ASSETS134/TMPIMAGE137/STOCKREADY23/PUSH205 — state above each (HEAD `ae81de85c30e2a5265484745f43c100df4dfb82a` stable per HEALTH140 → HEALTH141 start/prerun/turns/end same).

## Summary counts

- PASS: 7
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (7 present executed PASS, 1 present executed FAIL-STATE, 0 TRANSIENT-RACE, 4 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
9 executed runs, 1 FAIL-STATE among them.
PASS 7 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-release113.py

FAIL-STATE harnesses (1): scripts/test-release113.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push205.py, scripts/test-hangsynth105.py, scripts/test-assets134.py, scripts/test-tmpimage137.py

## Delta vs HEALTH140 (PASS10/ABSENT2)

HEALTH140 counts: PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13. HEALTH141 counts:
PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 10 → 7, FAIL-STATE 0 → 1,
ABSENT 2 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS10/ABSENT2 HEALTH140 → PASS7/FAIL1/ABSENT4 HEALTH141.

Overlap PASS→PASS both sweeps (listed): `test-health139.py`,
`test-push204.py`, `test-stocksess23.py`, `test-safety1.py`.
Overlap PASS→FAIL-STATE here: (none) — release113 is new listed here.
Newly listed PASS here: `test-health140.py` (predecessor harness),
`test-stockready23.py`, `test-status112.py` (ABSENT-SKIP there, PASS here).
Newly listed FAIL-STATE here: `test-release113.py`.
Newly listed ABSENT-SKIP here: `test-push205.py`, `test-hangsynth105.py`,
`test-assets134.py`, `test-tmpimage137.py`.
Not in this run list (in HEALTH140, no claim here): `test-health138.py`,
`test-push203.py`, `test-stockready22.py`, `test-hangsynth104.py`,
`test-release112.py`, `test-assets133.py`, `test-tmpimage136.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH140: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 4 ABSENT at turn).

In-flight state changes since HEALTH140: HEAD `ae81de85c30e2a5265484745f43c100df4dfb82a` HEALTH140 start→end stable → same HEALTH141 start→end stable;
STATUS112 ABSENT-SKIP there (PRESENT at its end probe) → PRESENT 15826 B PASS rc0 here;
RELEASE113 new listed here PRESENT 15710 B FAIL-STATE rc1 (successor to RELEASE112 PASS-there);
HANGSYNTH105 new listed here ABSENT-SKIP (successor to HANGSYNTH104 ABSENT at HEALTH140 end probe root, acpi PRESENT there);
ASSETS134 new listed here ABSENT-SKIP (successor to ASSETS133 ABSENT-there);
TMPIMAGE137 new listed here ABSENT-SKIP (successor to TMPIMAGE136 PASS-there);
STOCKREADY23 new listed here PRESENT 9996 B PASS rc0 (successor to STOCKREADY22 PASS-there);
PUSH205 new listed here ABSENT-SKIP (successor to PUSH204 PASS-there, PASS rc0 here);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health141.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`ae81de85c30e2a5265484745f43c100df4dfb82a`,
  `4481fe66e71a1f7cd4d0548ef80120da930c76ce`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-release113.py`,
  `FAIL-STATE harnesses (1): scripts/test-release113.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push205.py, scripts/test-hangsynth105.py, scripts/test-assets134.py, scripts/test-tmpimage137.py`,
  `PASS10/ABSENT2`, `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=ae81de85c30e2a5265484745f43c100df4dfb82a HEAD=ae81de85c30e2a5265484745f43c100df4dfb82a COMMIT=ae81de85c30e2a5265484745f43c100df4dfb82a`,
  `OVERALL PASS (0 fail)`, `RESULT FAIL: 5 checks failed`,
  `FAIL  token 'STALE: 0' present`,
  `FAIL  token '3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb' present`,
  `FAIL  token 'tmp/phase-release112/' present`,
  `FAIL  token 'test-release112' present`,
  `FAIL  token 'RELEASE111' present`,
  `RESULT PASS`, `RESULT PASS: 0 failure(s), 43 checks`,
  `ABSENT-SKIP scripts/test-push205.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth105.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets134.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage137.py absent at turn`,
  `seed: flipped count PASS: 7->5 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status112.py`,
  `STATUS112-AUDIT.md`, `scripts/test-release113.py`, `RELEASE113-AUDIT.md`,
  `scripts/test-hangsynth105.py`, `HANGSYNTH105-AUDIT.md`, `acpi/HANGSYNTH105-AUDIT.md`,
  `scripts/test-assets134.py`, `ASSETS134-AUDIT.md`,
  `scripts/test-tmpimage137.py`, `TMPIMAGE137-AUDIT.md`,
  `scripts/test-stockready23.py`, `STOCKREADY23-AUDIT.md`,
  `scripts/test-push205.py`, `PUSH205-AUDIT.md`,
  `scripts/test-push204.py`, `PUSH204-AUDIT.md`,
  `scripts/test-health140.py`, `HEALTH140-AUDIT.md`,
  `scripts/test-health139.py`, `HEALTH139-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health141/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health141-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health141-test-health141.log`).

## Cleanup

Scratch `tmp/phase-health141/` removed at lane end, verified absent
(`logs/phase-health141-cleanup.log`).
Deliverables only: `HEALTH141-AUDIT.md`, `scripts/test-health141.py`,
`logs/phase-health141-*.log`.
