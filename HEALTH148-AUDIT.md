# HEALTH148-AUDIT — harness health snapshot #148 (health147, health146, push212, push213, shafix75, stocksess25, hangsynth111, release122, assets145, tmpimage148, status121, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL-STATE listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH148 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health148/`, removed at end).
Evidence: `logs/phase-health148-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push212 ABSENT-SKIP at turn;
push213 ABSENT-SKIP at turn. TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH148 in-flight state: brief states in-flight
STATUS121/RELEASE122/HANGSYNTH111/ASSETS145/TMPIMAGE148/STOCKSESS25/PUSH212
at HEAD `9b82943028066302ccad63b343d586807c9932da` (per HEALTH147).
HEAD first probe, prerun, all turns, endprobe and end this lane:
`437b933caa2ab39f2e68739c390f9240540a5a6b`; no inter-lane HEAD move observed
during this sweep, no commit by this lane. Move
`9b82943028066302ccad63b343d586807c9932da` → `437b933caa2ab39f2e68739c390f9240540a5a6b`
landed before HEALTH148 first probe.
Post-turn race (no retry, turn verdicts unchanged): `scripts/test-push212.py`
PRESENT 10883 B and `scripts/test-stocksess25.py` PRESENT 9440 B at end probe
after ABSENT-SKIP at turn; `STOCKSESS25-AUDIT.md` PRESENT 11644 B at end probe.

## HEAD (start/end)

- HEAD first probe (start): `437b933caa2ab39f2e68739c390f9240540a5a6b`
  (`logs/phase-health148-headstart.log`, `logs/phase-health148-prerun.log`).
- HEAD prerun: `437b933caa2ab39f2e68739c390f9240540a5a6b`.
- HEAD turns: all 12 listed + substitute at
  `437b933caa2ab39f2e68739c390f9240540a5a6b` (HEAD-at-turn in each log).
- HEAD endprobe/end: `437b933caa2ab39f2e68739c390f9240540a5a6b`
  (`logs/phase-health148-endprobe.log`, `logs/phase-health148-end.log`);
  no inter-lane move prerun→end this lane.
- Prior HEAD: HEALTH147 endprobe/end
  `9b82943028066302ccad63b343d586807c9932da`; move
  `9b82943028066302ccad63b343d586807c9932da` → `437b933caa2ab39f2e68739c390f9240540a5a6b`
  landed before HEALTH148 first probe.
- ABSENT-SKIP: 5 at turn — `scripts/test-push212.py`,
  `scripts/test-push213.py`, `scripts/test-stocksess25.py`,
  `scripts/test-hangsynth111.py`, `scripts/test-assets145.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health148-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health147.py | 0 | (none) | logs/phase-health148-test-health147.py.log |
| scripts/test-health146.py | 0 | (none) | logs/phase-health148-test-health146.py.log |
| scripts/test-push212.py | ABSENT-SKIP | (none) | logs/phase-health148-test-push212.py.log |
| scripts/test-push213.py | ABSENT-SKIP | (none) | logs/phase-health148-test-push213.py.log |
| scripts/test-shafix75.py | 0 | (none) | logs/phase-health148-test-shafix75.py.log |
| scripts/test-stocksess25.py | ABSENT-SKIP | (none) | logs/phase-health148-test-stocksess25.py.log |
| scripts/test-hangsynth111.py | ABSENT-SKIP | (none) | logs/phase-health148-test-hangsynth111.py.log |
| scripts/test-release122.py | 0 | (none) | logs/phase-health148-test-release122.py.log |
| scripts/test-assets145.py | ABSENT-SKIP | (none) | logs/phase-health148-test-assets145.py.log |
| scripts/test-tmpimage148.py | 0 | (none) | logs/phase-health148-test-tmpimage148.py.log |
| scripts/test-status121.py | 0 | (none) | logs/phase-health148-test-status121.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health148-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health148-test-shafix71-substitute.log |

Per-log overall lines: health147 `PASS`;
health146 `PASS`;
push212 `ABSENT-SKIP scripts/test-push212.py absent at turn`;
push213 `ABSENT-SKIP scripts/test-push213.py absent at turn`;
shafix75 `PASS`;
stocksess25 `ABSENT-SKIP scripts/test-stocksess25.py absent at turn`;
hangsynth111 `ABSENT-SKIP scripts/test-hangsynth111.py absent at turn`;
release122 `RESULT PASS`;
assets145 `ABSENT-SKIP scripts/test-assets145.py absent at turn`;
tmpimage148 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status121 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lag line this sweep: none as failure (push212 ABSENT-SKIP at turn, present only at end probe, no rerun; push213 ABSENT-SKIP at turn and end probe); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 0 — no executed harness rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — push212/push213 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line this sweep (HEAD stable `437b933caa2ab39f2e68739c390f9240540a5a6b` prerun→turns→endprobe). Post-turn appearance of push212/stocksess25 scripts is in-flight file race, not remote-eq-HEAD lag, not rerun.
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push212.py`, `scripts/test-push213.py`, `scripts/test-stocksess25.py`, `scripts/test-hangsynth111.py`, `scripts/test-assets145.py` absent at turn (push212/stocksess25 PRESENT at end probe, see below).
- `scripts/test-health147.py` — PASS rc0: script PRESENT 4676 B; `HEALTH147-AUDIT.md` PRESENT 18102 B; `PASS`; seed line `ok   seed: flipped count PASS: 6->4 rejected`.
- `scripts/test-health146.py` — PASS rc0: script PRESENT 4048 B; `HEALTH146-AUDIT.md` PRESENT 19573 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->7 rejected`.
- `scripts/test-push212.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 10883 B at end probe (no rerun per no-retry rule); `PUSH212-AUDIT.md` ABSENT at end probe.
- `scripts/test-push213.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PUSH213-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix75.py` — PASS rc0: script PRESENT 5101 B; `SHAFIX75-AUDIT.md` PRESENT 12215 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-stocksess25.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 9440 B at end probe (no rerun); `STOCKSESS25-AUDIT.md` ABSENT at prerun, PRESENT 11644 B at end probe.
- `scripts/test-hangsynth111.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `HANGSYNTH111-AUDIT.md` ABSENT at root, `acpi/HANGSYNTH111-AUDIT.md` ABSENT at end probe.
- `scripts/test-release122.py` — PASS rc0: script PRESENT 15594 B; `RELEASE122-AUDIT.md` PRESENT 27929 B; `RESULT PASS`.
- `scripts/test-assets145.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `ASSETS145-AUDIT.md` ABSENT at end probe.
- `scripts/test-tmpimage148.py` — PASS rc0: script PRESENT 5260 B; `TMPIMAGE148-AUDIT.md` PRESENT 21103 B; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status121.py` — PASS rc0: script PRESENT 18233 B; `STATUS121-AUDIT.md` PRESENT 50866 B; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

SHAFIX75 disposition (carried from HEALTH147, quoted verbatim from `SHAFIX75-AUDIT.md`):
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
- STATUS121 — in flight per brief, listed here PASS rc0:
  `scripts/test-status121.py` PRESENT 18233 B; `STATUS121-AUDIT.md` PRESENT 50866 B.
- RELEASE122 — in flight per brief, listed here PASS rc0:
  `scripts/test-release122.py` PRESENT 15594 B; `RELEASE122-AUDIT.md` PRESENT 27929 B.
- HANGSYNTH111 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth111.py` ABSENT; `HANGSYNTH111-AUDIT.md` ABSENT at root, `acpi/HANGSYNTH111-AUDIT.md` ABSENT.
- ASSETS145 — in flight per brief (ASSETS144 successor slot), listed here ABSENT-SKIP:
  `scripts/test-assets145.py` ABSENT; `ASSETS145-AUDIT.md` ABSENT; predecessor `scripts/test-assets144.py` / `ASSETS144-AUDIT.md` named for delta.
- TMPIMAGE148 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage148.py` PRESENT 5260 B; `TMPIMAGE148-AUDIT.md` PRESENT 21103 B.
- STOCKSESS25 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-stocksess25.py` ABSENT at turn, PRESENT 9440 B at end probe (no rerun); `STOCKSESS25-AUDIT.md` PRESENT 11644 B at end probe.
- PUSH212 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push212.py` ABSENT at turn, PRESENT 10883 B at end probe (no rerun); `PUSH212-AUDIT.md` ABSENT.

In-flight set per brief: STATUS121/RELEASE122/HANGSYNTH111/ASSETS145/TMPIMAGE148/STOCKSESS25/PUSH212 — state above each (HEAD `9b82943028066302ccad63b343d586807c9932da` per HEALTH147 → observed HEALTH148 first probe/prerun→turns→endprobe/end `437b933caa2ab39f2e68739c390f9240540a5a6b`, no observed move during sweep).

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
ABSENT harnesses (5): scripts/test-push212.py, scripts/test-push213.py, scripts/test-stocksess25.py, scripts/test-hangsynth111.py, scripts/test-assets145.py

## Delta vs HEALTH147 (PASS6/ABSENT6-push212,hangsynth111,release122,assets144,tmpimage148,status121)

HEALTH147 counts: PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 6, TOTAL: 13. HEALTH148 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 6 → 7, FAIL-STATE 0 → 0,
ABSENT 6 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS6/ABSENT6-push212,hangsynth111,release122,assets144,tmpimage148,status121 HEALTH147 → PASS7/FAIL-STATE0/ABSENT5 HEALTH148.

Overlap PASS→PASS both sweeps (listed): `test-health146.py`, `test-shafix75.py`, `test-safety1.py` PASS both sweeps; `test-health147.py` is new here (predecessor harness, PASS here).
Overlap ABSENT→PASS here: `test-release122.py` ABSENT HEALTH147 → PASS here; `test-tmpimage148.py` ABSENT HEALTH147 → PASS here; `test-status121.py` ABSENT HEALTH147 → PASS here.
Overlap ABSENT→ABSENT here: `test-push212.py` ABSENT both (PRESENT only at HEALTH148 end probe, no rerun); `test-hangsynth111.py` ABSENT both.
Successor-slot ABSENT→ABSENT: `test-assets144.py` ABSENT HEALTH147 → `test-assets145.py` ABSENT here (successor slot).
Newly listed ABSENT-SKIP here: `test-push213.py`, `test-stocksess25.py`, `test-assets145.py`.
Newly listed PASS here: `test-health147.py` (predecessor harness), `test-release122.py`, `test-tmpimage148.py`, `test-status121.py`.
Newly listed FAIL-STATE here: (none).
Not in this run list (in HEALTH147, no claim here): `test-health145.py`,
`test-push211.py`, `test-stockready26.py`, `test-assets144.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH147: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH147: HEAD `9b82943028066302ccad63b343d586807c9932da` HEALTH147 endprobe/end → `437b933caa2ab39f2e68739c390f9240540a5a6b` HEALTH148 first probe→end stable;
STATUS121 ABSENT-SKIP HEALTH147 → PASS rc0 here (script PRESENT here);
RELEASE122 ABSENT-SKIP HEALTH147 → PASS rc0 here;
TMPIMAGE148 ABSENT-SKIP HEALTH147 → PASS rc0 here;
HANGSYNTH111 ABSENT-SKIP both sweeps, still in flight;
ASSETS145 successor to ASSETS144 ABSENT-SKIP HEALTH147, ABSENT-SKIP here;
STOCKSESS25 new listed here ABSENT-SKIP at turn (STOCKREADY26 PASS-there in predecessor slot; stocksess25 script PRESENT only at HEALTH148 end probe);
PUSH212 ABSENT-SKIP both sweeps at turn (script PRESENT only at HEALTH148 end probe); PUSH213 new listed here ABSENT-SKIP (successor slot);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health148.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`437b933caa2ab39f2e68739c390f9240540a5a6b`,
  `9b82943028066302ccad63b343d586807c9932da`,
  `253b0e49796818e2684e4449d04b18ab2a030281`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push212.py, scripts/test-push213.py, scripts/test-stocksess25.py, scripts/test-hangsynth111.py, scripts/test-assets145.py`,
  `PASS6/ABSENT6-push212,hangsynth111,release122,assets144,tmpimage148,status121`, `PASS7/FAIL-STATE0/ABSENT5`, `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `MISSING token: STOCKSESS25-AUDIT.md`,
  `RESULT FAIL 1077/1079`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `scripts/test-hangsynth109.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern),
  `scripts/test-assets141.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern),
  `both rc0x2 TRANSIENT-RACE script/audit-tail, no edits`,
  `ABSENT-SKIP scripts/test-push212.py absent at turn`,
  `ABSENT-SKIP scripts/test-push213.py absent at turn`,
  `ABSENT-SKIP scripts/test-stocksess25.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth111.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets145.py absent at turn`,
  `seed: flipped count PASS: 7->5 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status121.py`,
  `STATUS121-AUDIT.md`, `scripts/test-release122.py`, `RELEASE122-AUDIT.md`,
  `scripts/test-hangsynth111.py`, `HANGSYNTH111-AUDIT.md`, `acpi/HANGSYNTH111-AUDIT.md`,
  `scripts/test-assets145.py`, `ASSETS145-AUDIT.md`,
  `scripts/test-assets144.py`, `ASSETS144-AUDIT.md`,
  `scripts/test-tmpimage148.py`, `TMPIMAGE148-AUDIT.md`,
  `scripts/test-stocksess25.py`, `STOCKSESS25-AUDIT.md`,
  `scripts/test-push212.py`, `PUSH212-AUDIT.md`,
  `scripts/test-push213.py`, `PUSH213-AUDIT.md`,
  `scripts/test-health147.py`, `HEALTH147-AUDIT.md`,
  `scripts/test-health146.py`, `HEALTH146-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix75.py`, `SHAFIX75-AUDIT.md`,
  `scripts/test-hangsynth109.py`, `HANGSYNTH109-AUDIT.md`,
  `scripts/test-assets141.py`, `ASSETS141-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health148/` with count token
  flipped (`PASS: 7` → `PASS: 5`) must FAIL rc1
  (`logs/phase-health148-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health148-test-health148.py.log`).

## Cleanup

Scratch `tmp/phase-health148/` removed at lane end, verified absent
(`logs/phase-health148-cleanup.log`).
Deliverables only: `HEALTH148-AUDIT.md`, `scripts/test-health148.py`,
`logs/phase-health148-*.log`.
