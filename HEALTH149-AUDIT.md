# HEALTH149-AUDIT — harness health snapshot #149 (health148, health147, push213, push214, shafix75, stockready27, hangsynth111, release123, assets145, tmpimage149, status122, safety1; 12 listed, 9 executed PASS listed, 1 executed FAIL-STATE listed, 2 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH149 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health149/`, removed at end).
Evidence: `logs/phase-health149-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push213 ABSENT-SKIP at turn
(PRESENT only at end probe, no rerun); push214 ABSENT-SKIP at turn.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH149 in-flight state: brief states in-flight
STATUS122/RELEASE123/HANGSYNTH111/ASSETS145/TMPIMAGE149/STOCKREADY27/PUSH213
at HEAD `437b933caa2ab39f2e68739c390f9240540a5a6b` (stable per HEALTH148).
HEAD first probe, prerun and all turns this lane:
`437b933caa2ab39f2e68739c390f9240540a5a6b`; move
`437b933caa2ab39f2e68739c390f9240540a5a6b` → `009c477a449a1fbaadc9e71482cc885f16ab98ff`
landed after turns, before end probe/end, no commit by this lane, no rerun.
Post-turn race: `scripts/test-push213.py` PRESENT 10988 B at end probe
after ABSENT-SKIP at turn; `PUSH213-AUDIT.md` PRESENT 4878 B at end probe.

## HEAD (start/end)

- HEAD first probe (start): `437b933caa2ab39f2e68739c390f9240540a5a6b`
  (`logs/phase-health149-headstart.log`, `logs/phase-health149-prerun.log`).
- HEAD prerun: `437b933caa2ab39f2e68739c390f9240540a5a6b`.
- HEAD turns: all 12 listed + substitute at
  `437b933caa2ab39f2e68739c390f9240540a5a6b` (HEAD-at-turn in each log).
- HEAD endprobe/end: `009c477a449a1fbaadc9e71482cc885f16ab98ff`
  (`logs/phase-health149-endprobe.log`, `logs/phase-health149-end.log`);
  move `437b933caa2ab39f2e68739c390f9240540a5a6b` → `009c477a449a1fbaadc9e71482cc885f16ab98ff`
  landed after turns, before end probe (turns at `437b933caa2ab39f2e68739c390f9240540a5a6b`,
  no rerun); no move first-probe→turns this lane.
- Prior HEAD: HEALTH148 first probe/prerun/turns/endprobe/end
  `437b933caa2ab39f2e68739c390f9240540a5a6b`; stable into HEALTH149, no move.
  HEALTH148 predecessor HEAD `9b82943028066302ccad63b343d586807c9932da`;
  earlier `253b0e49796818e2684e4449d04b18ab2a030281`.
- ABSENT-SKIP: 2 at turn — `scripts/test-push213.py`,
  `scripts/test-push214.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health149-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 2 ABSENT-SKIP at turn, 1 substitute extra; 11 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health148.py | 0 | (none) | logs/phase-health149-test-health148.py.log |
| scripts/test-health147.py | 0 | (none) | logs/phase-health149-test-health147.py.log |
| scripts/test-push213.py | ABSENT-SKIP | (none) | logs/phase-health149-test-push213.py.log |
| scripts/test-push214.py | ABSENT-SKIP | (none) | logs/phase-health149-test-push214.py.log |
| scripts/test-shafix75.py | 0 | (none) | logs/phase-health149-test-shafix75.py.log |
| scripts/test-stockready27.py | 0 | (none) | logs/phase-health149-test-stockready27.py.log |
| scripts/test-hangsynth111.py | 1 | FAIL: `MISSING token: PITGATE20-AUDIT.md`; `MISSING token: test-pitgate20.py`; `MISSING token: 8543 B`; `MISSING token: 7511 B`; `MISSING token: STOCKSESS23-AUDIT.md`; `MISSING token: test-stocksess23.py`; `MISSING token: 14605 B`; `MISSING token: 12870 B`; `MISSING token: RELEASE119-AUDIT.md` | logs/phase-health149-test-hangsynth111.py.log |
| scripts/test-release123.py | 0 | (none) | logs/phase-health149-test-release123.py.log |
| scripts/test-assets145.py | 0 | (none) | logs/phase-health149-test-assets145.py.log |
| scripts/test-tmpimage149.py | 0 | (none) | logs/phase-health149-test-tmpimage149.py.log |
| scripts/test-status122.py | 0 | (none) | logs/phase-health149-test-status122.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health149-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health149-test-shafix71-substitute.log |

Per-log overall lines: health148 `PASS`;
health147 `PASS`;
push213 `ABSENT-SKIP scripts/test-push213.py absent at turn`;
push214 `ABSENT-SKIP scripts/test-push214.py absent at turn`;
shafix75 `PASS`;
stockready27 `PASS`;
hangsynth111 `FAIL`;
release123 `RESULT PASS`;
assets145 `RESULT PASS 758/758`;
tmpimage149 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status122 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lag line this sweep: none as failure (push213 ABSENT-SKIP at turn, PRESENT only at end probe, no rerun; push214 ABSENT-SKIP at turn and end probe); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-hangsynth111.py` rc1 this sweep, one run, no retry.
- TRANSIENT-RACE: 0 — push213/push214 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep (HEAD stable `437b933caa2ab39f2e68739c390f9240540a5a6b` prerun→turns; move after turns noted above).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 2 — `scripts/test-push213.py`, `scripts/test-push214.py` absent at turn (push213 PRESENT at end probe, see below).
- `scripts/test-health148.py` — PASS rc0: script PRESENT 4471 B; `HEALTH148-AUDIT.md` PRESENT 17660 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health147.py` — PASS rc0: script PRESENT 4676 B; `HEALTH147-AUDIT.md` PRESENT 18102 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->4 rejected`.
- `scripts/test-push213.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 10988 B at end probe (no rerun per no-retry rule); `PUSH213-AUDIT.md` PRESENT 4878 B at end probe.
- `scripts/test-push214.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PUSH214-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix75.py` — PASS rc0: script PRESENT 5101 B; `SHAFIX75-AUDIT.md` PRESENT 12215 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-stockready27.py` — PASS rc0: script PRESENT 9111 B; `STOCKREADY27-AUDIT.md` PRESENT 9020 B; `PASS`; seed line `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
- `scripts/test-hangsynth111.py` — FAIL-STATE rc1: script PRESENT 11289 B at turn (11564 B at end probe, no rerun); `HANGSYNTH111-AUDIT.md` ABSENT at root, `acpi/HANGSYNTH111-AUDIT.md` PRESENT 62400 B at end probe; `FAIL`; fails verbatim: `MISSING token: PITGATE20-AUDIT.md`, `MISSING token: test-pitgate20.py`, `MISSING token: 8543 B`, `MISSING token: 7511 B`, `MISSING token: STOCKSESS23-AUDIT.md`, `MISSING token: test-stocksess23.py`, `MISSING token: 14605 B`, `MISSING token: 12870 B`, `MISSING token: RELEASE119-AUDIT.md`.
- `scripts/test-release123.py` — PASS rc0: script PRESENT 15995 B; `RELEASE123-AUDIT.md` PRESENT 28629 B; `RESULT PASS`.
- `scripts/test-assets145.py` — PASS rc0: script PRESENT 32418 B; `ASSETS145-AUDIT.md` PRESENT 40496 B; `RESULT PASS 758/758`.
- `scripts/test-tmpimage149.py` — PASS rc0: script PRESENT 5265 B; `TMPIMAGE149-AUDIT.md` PRESENT 21044 B; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status122.py` — PASS rc0: script PRESENT 17447 B; `STATUS122-AUDIT.md` PRESENT 50790 B; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

SHAFIX75 disposition (carried from HEALTH148, quoted verbatim from `SHAFIX75-AUDIT.md`):
`scripts/test-hangsynth109.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern).
`scripts/test-assets141.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern).
Brief shorthand verbatim: both rc0x2 TRANSIENT-RACE script/audit-tail, no edits.
ASCII shorthand verbatim: rc0x2 TRANSIENT-RACE script-or-audit-tail, no edits.
Unicode shorthand verbatim: rc0×2 TRANSIENT-RACE script-or-audit-tail, no edits.
Stable-rerun line in that disposition: `Stable reruns rc0 twice now (STEP0) plus twice post-poll for each subject on settled files at HEAD`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS122 — in flight per brief, listed here PASS rc0:
  `scripts/test-status122.py` PRESENT 17447 B; `STATUS122-AUDIT.md` PRESENT 50790 B.
- RELEASE123 — in flight per brief, listed here PASS rc0:
  `scripts/test-release123.py` PRESENT 15995 B; `RELEASE123-AUDIT.md` PRESENT 28629 B.
- HANGSYNTH111 — in flight per brief, listed here FAIL-STATE rc1:
  `scripts/test-hangsynth111.py` PRESENT 11289 B; `HANGSYNTH111-AUDIT.md` ABSENT at root, `acpi/HANGSYNTH111-AUDIT.md` PRESENT 62400 B.
- ASSETS145 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets145.py` PRESENT 32418 B; `ASSETS145-AUDIT.md` PRESENT 40496 B; predecessor `scripts/test-assets144.py` / `ASSETS144-AUDIT.md` named for delta.
- TMPIMAGE149 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage149.py` PRESENT 5265 B; `TMPIMAGE149-AUDIT.md` PRESENT 21044 B.
- STOCKREADY27 — in flight per brief, listed here PASS rc0:
  `scripts/test-stockready27.py` PRESENT 9111 B; `STOCKREADY27-AUDIT.md` PRESENT 9020 B.
- PUSH213 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push213.py` ABSENT at turn, PRESENT 10988 B at end probe (no rerun); `PUSH213-AUDIT.md` PRESENT 4878 B at end probe.

In-flight set per brief: STATUS122/RELEASE123/HANGSYNTH111/ASSETS145/TMPIMAGE149/STOCKREADY27/PUSH213 — state above each (HEAD `437b933caa2ab39f2e68739c390f9240540a5a6b` stable per HEALTH148 → observed HEALTH149 first probe/prerun→turns `437b933caa2ab39f2e68739c390f9240540a5a6b`, move after turns → endprobe/end `009c477a449a1fbaadc9e71482cc885f16ab98ff`).

## Summary counts

- PASS: 9
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed PASS, 1 present executed FAIL-STATE, 0 TRANSIENT-RACE, 2 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
11 executed runs, 1 FAIL-STATE among them.
PASS 9 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (1): scripts/test-hangsynth111.py

FAIL-STATE harnesses (1): scripts/test-hangsynth111.py
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (2): scripts/test-push213.py, scripts/test-push214.py

## Delta vs HEALTH148 (PASS7/ABSENT5-push212,push213,stocksess25,hangsynth111,assets145)

HEALTH148 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH149 counts:
PASS: 9, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 2, TOTAL: 13. PASS count 7 → 9, FAIL-STATE 0 → 1,
ABSENT 5 → 2, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS7/ABSENT5-push212,push213,stocksess25,hangsynth111,assets145 HEALTH148 → PASS9/FAIL-STATE1/ABSENT2 HEALTH149.
Compact: PASS9/FAIL-STATE1/ABSENT2

Overlap PASS→PASS both sweeps (listed): `test-health147.py`, `test-shafix75.py`, `test-safety1.py` PASS both sweeps; `test-health148.py` is new here (predecessor harness, PASS here).
Overlap ABSENT→PASS here: `test-assets145.py` ABSENT HEALTH148 → PASS here.
Overlap ABSENT→FAIL-STATE here: `test-hangsynth111.py` ABSENT HEALTH148 → FAIL-STATE rc1 here (script PRESENT here, fails verbatim above).
Overlap ABSENT→ABSENT here: `test-push213.py` ABSENT both at turn (PRESENT only at HEALTH149 end probe, no rerun).
Successor-slot PASS→PASS here: `test-release122.py` PASS HEALTH148 → `test-release123.py` PASS here; `test-tmpimage148.py` PASS HEALTH148 → `test-tmpimage149.py` PASS here; `test-status121.py` PASS HEALTH148 → `test-status122.py` PASS here.
Newly listed ABSENT-SKIP here: `test-push214.py`.
Newly listed PASS here: `test-health148.py` (predecessor harness), `test-stockready27.py`, `test-release123.py`, `test-assets145.py`, `test-tmpimage149.py`, `test-status122.py`.
Newly listed FAIL-STATE here: `test-hangsynth111.py`.
Not in this run list (in HEALTH148, no claim here): `test-health146.py`,
`test-push212.py`, `test-stocksess25.py`, `test-release122.py`,
`test-tmpimage148.py`, `test-status121.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH148: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 2 ABSENT at turn).

In-flight state changes since HEALTH148: HEAD `437b933caa2ab39f2e68739c390f9240540a5a6b` HEALTH148 endprobe/end → `437b933caa2ab39f2e68739c390f9240540a5a6b` HEALTH149 first probe→end stable;
STATUS122 successor to STATUS121 PASS HEALTH148, PASS rc0 here (script PRESENT here);
RELEASE123 successor to RELEASE122 PASS HEALTH148, PASS rc0 here;
TMPIMAGE149 successor to TMPIMAGE148 PASS HEALTH148, PASS rc0 here;
HANGSYNTH111 ABSENT-SKIP HEALTH148 → FAIL-STATE rc1 here, still in flight;
ASSETS145 ABSENT-SKIP HEALTH148 → PASS rc0 here;
STOCKREADY27 new listed here PASS rc0 (stocksess25 ABSENT-SKIP at turn HEALTH148, present only at HEALTH148 end probe; not listed here);
PUSH213 ABSENT-SKIP both sweeps at turn (script PRESENT only at HEALTH149 end probe); PUSH214 new listed here ABSENT-SKIP (successor slot); HEAD move after turns `437b933caa2ab39f2e68739c390f9240540a5a6b` → `009c477a449a1fbaadc9e71482cc885f16ab98ff` before end probe/end;
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health149.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`437b933caa2ab39f2e68739c390f9240540a5a6b`,
  `009c477a449a1fbaadc9e71482cc885f16ab98ff`,
  `9b82943028066302ccad63b343d586807c9932da`,
  `253b0e49796818e2684e4449d04b18ab2a030281`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-hangsynth111.py`,
  `FAIL-STATE harnesses (1): scripts/test-hangsynth111.py`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (2): scripts/test-push213.py, scripts/test-push214.py`,
  `PASS7/ABSENT5-push212,push213,stocksess25,hangsynth111,assets145`, `PASS9/FAIL-STATE1/ABSENT2`, `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `MISSING token: STOCKSESS25-AUDIT.md`,
  `RESULT FAIL 1077/1079`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS 758/758`,
  `scripts/test-hangsynth109.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern),
  `scripts/test-assets141.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern),
  `both rc0x2 TRANSIENT-RACE script/audit-tail, no edits`,
  `ABSENT-SKIP scripts/test-push213.py absent at turn`,
  `ABSENT-SKIP scripts/test-push214.py absent at turn`,
  `MISSING token: PITGATE20-AUDIT.md`,
  `MISSING token: test-pitgate20.py`,
  `MISSING token: 8543 B`,
  `MISSING token: 7511 B`,
  `MISSING token: STOCKSESS23-AUDIT.md`,
  `MISSING token: test-stocksess23.py`,
  `MISSING token: 14605 B`,
  `MISSING token: 12870 B`,
  `MISSING token: RELEASE119-AUDIT.md`,
  `seed: flipped count PASS: 9->7 rejected`, `ok   seed: flipped count PASS: 9->7 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status122.py`,
  `STATUS122-AUDIT.md`, `scripts/test-release123.py`, `RELEASE123-AUDIT.md`,
  `scripts/test-hangsynth111.py`, `HANGSYNTH111-AUDIT.md`, `acpi/HANGSYNTH111-AUDIT.md`,
  `scripts/test-assets145.py`, `ASSETS145-AUDIT.md`,
  `scripts/test-assets144.py`, `ASSETS144-AUDIT.md`,
  `scripts/test-tmpimage149.py`, `TMPIMAGE149-AUDIT.md`,
  `scripts/test-stockready27.py`, `STOCKREADY27-AUDIT.md`,
  `scripts/test-push213.py`, `PUSH213-AUDIT.md`,
  `scripts/test-push214.py`, `PUSH214-AUDIT.md`,
  `scripts/test-health148.py`, `HEALTH148-AUDIT.md`,
  `scripts/test-health147.py`, `HEALTH147-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix75.py`, `SHAFIX75-AUDIT.md`,
  `scripts/test-hangsynth109.py`, `HANGSYNTH109-AUDIT.md`,
  `scripts/test-assets141.py`, `ASSETS141-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health149/` with count token
  flipped (`PASS: 9` → `PASS: 7`) must FAIL rc1
  (`logs/phase-health149-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health149-test-health149.py.log`).

## Cleanup

Scratch `tmp/phase-health149/` removed at lane end, verified absent
(`logs/phase-health149-cleanup.log`).
Deliverables only: `HEALTH149-AUDIT.md`, `scripts/test-health149.py`,
`logs/phase-health149-*.log`.
