# HEALTH181-AUDIT — harness health snapshot #181 (health180, health179, push243, push244, shafix83, pitgate30, hangsynth137, release162, assets187, tmpimage193, status149, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH181 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health181/`, removed at end).
Evidence: `logs/phase-health181-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push243 ABSENT-SKIP at turn,
push244 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH181 in-flight state: brief states in-flight
STATUS149/RELEASE162/HANGSYNTH137/ASSETS187/TMPIMAGE193/PITGATE30/PUSH242
(HEALTH180 HEAD 1697f04e stable; actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD headstart, prerun, all listed turns, endprobe and end this lane:
`d7cae828732e1e0595b637fa171eeadd80a7375a` (stable, no move during logged sweep).

## HEAD (start/end)

- HEAD start (headstart): `d7cae828732e1e0595b637fa171eeadd80a7375a`
  (`logs/phase-health181-headstart.log`, `logs/phase-health181-prerun.log`).
  Actual sweep start `d7cae828732e1e0595b637fa171eeadd80a7375a` governs.
- HEAD prerun: `d7cae828732e1e0595b637fa171eeadd80a7375a`.
- HEAD turns: all 12 listed + substitute at
  `d7cae828732e1e0595b637fa171eeadd80a7375a` (HEAD-at-turn in each log).
- HEAD endprobe: `d7cae828732e1e0595b637fa171eeadd80a7375a`
  (`logs/phase-health181-endprobe.log`).
- HEAD end: re-probed before seed/cleanup, see `logs/phase-health181-cleanup.log`;
  headstart/turns/endprobe all `d7cae828732e1e0595b637fa171eeadd80a7375a`.
- HEALTH180 HEAD headstart/turns/endprobe/end sweep `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` stable;
  brief HEALTH180 HEAD `1697f04e` stable quoted, actual start governs
  (`d7cae828732e1e0595b637fa171eeadd80a7375a`, logged headstart for this sweep, stable headstart→prerun→turns→endprobe).
- ABSENT-SKIP: 5 at turn — `scripts/test-push243.py`,
  `scripts/test-push244.py`, `scripts/test-release162.py`,
  `scripts/test-assets187.py`, `scripts/test-tmpimage193.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health181-test-shafix71-substitute.log`).
  `scripts/test-push243.py` ABSENT at prerun/turn/endprobe; `PUSH243-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push244.py` ABSENT at prerun/turn/endprobe; `PUSH244-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release162.py` ABSENT at prerun/turn/endprobe; `RELEASE162-AUDIT.md` PRESENT 29802 B at prerun/endprobe;
  `scripts/test-assets187.py` ABSENT at prerun/turn/endprobe; `ASSETS187-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage193.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE193-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth137.py` PRESENT 12289 B at prerun/turn/endprobe; `HANGSYNTH137-AUDIT.md` ABSENT at prerun/endprobe (root path);
  `scripts/test-status149.py` PRESENT 16509 B at prerun/turn/endprobe; `STATUS149-AUDIT.md` PRESENT 54419 B at prerun/endprobe;
  `scripts/test-pitgate30.py` PRESENT 7672 B at prerun/turn/endprobe; `PITGATE30-AUDIT.md` PRESENT 8782 B at prerun/endprobe;
  `scripts/test-push242.py` ABSENT at prerun/endprobe (state only, in-flight per brief, not in run list); `PUSH242-AUDIT.md` ABSENT at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health180.py | 0 | (none) | logs/phase-health181-test-health180.log |
 | scripts/test-health179.py | 0 | (none) | logs/phase-health181-test-health179.log |
 | scripts/test-push243.py | ABSENT-SKIP | (none) | logs/phase-health181-test-push243.log |
 | scripts/test-push244.py | ABSENT-SKIP | (none) | logs/phase-health181-test-push244.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health181-test-shafix83.log |
 | scripts/test-pitgate30.py | 0 | (none) | logs/phase-health181-test-pitgate30.log |
 | scripts/test-hangsynth137.py | 0 | (none) | logs/phase-health181-test-hangsynth137.log |
 | scripts/test-release162.py | ABSENT-SKIP | (none) | logs/phase-health181-test-release162.log |
 | scripts/test-assets187.py | ABSENT-SKIP | (none) | logs/phase-health181-test-assets187.log |
 | scripts/test-tmpimage193.py | ABSENT-SKIP | (none) | logs/phase-health181-test-tmpimage193.log |
 | scripts/test-status149.py | 0 | (none) | logs/phase-health181-test-status149.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health181-test-safety1.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health181-test-shafix71-substitute.log |

Per-log overall lines: health180 `PASS`;
health179 `PASS`;
push243 `ABSENT-SKIP scripts/test-push243.py absent at turn`;
push244 `ABSENT-SKIP scripts/test-push244.py absent at turn`;
shafix83 `PASS`;
pitgate30 `RESULT PASS: 0 failure(s), 51 checks`;
hangsynth137 `PASS hangsynth137: chain PASS-L5, PITGATE29-carried no-new-fold (PITGATE30 ABSENT, DELTA-ROWS 0) closure/gate words flash STOP unchanged, residuals/tree/obsolete confirmed`;
release162 `ABSENT-SKIP scripts/test-release162.py absent at turn`;
assets187 `ABSENT-SKIP scripts/test-assets187.py absent at turn`;
tmpimage193 `ABSENT-SKIP scripts/test-tmpimage193.py absent at turn`;
status149 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push243/push244 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push243/push244 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push243.py`, `scripts/test-push244.py`, `scripts/test-release162.py`, `scripts/test-assets187.py`, `scripts/test-tmpimage193.py` absent at turn.
- `scripts/test-health180.py` — PASS rc0: script PRESENT 4225 B; `HEALTH180-AUDIT.md` PRESENT 20388 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-health179.py` — PASS rc0: script PRESENT 4142 B; `HEALTH179-AUDIT.md` PRESENT 20183 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-push243.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH243-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push244.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH244-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-pitgate30.py` — PASS rc0: script PRESENT 7672 B at prerun/turn/endprobe; `PITGATE30-AUDIT.md` PRESENT 8782 B at prerun/endprobe; `RESULT PASS: 0 failure(s), 51 checks`.
- `scripts/test-hangsynth137.py` — PASS rc0: script PRESENT 12289 B at prerun/turn/endprobe; `HANGSYNTH137-AUDIT.md` ABSENT at prerun/endprobe (root path); `PASS hangsynth137: chain PASS-L5, PITGATE29-carried no-new-fold (PITGATE30 ABSENT, DELTA-ROWS 0) closure/gate words flash STOP unchanged, residuals/tree/obsolete confirmed`.
- `scripts/test-release162.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE162-AUDIT.md` PRESENT 29802 B at prerun/endprobe.
- `scripts/test-assets187.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS187-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage193.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `TMPIMAGE193-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-status149.py` — PASS rc0: script PRESENT 16509 B at prerun/turn/endprobe; `STATUS149-AUDIT.md` PRESENT 54419 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS149 — in flight per brief, listed here PASS rc0:
  `scripts/test-status149.py` PRESENT 16509 B at prerun/turn/endprobe; `STATUS149-AUDIT.md` PRESENT 54419 B at prerun/endprobe.
- RELEASE162 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release162.py` ABSENT at prerun/turn/endprobe; `RELEASE162-AUDIT.md` PRESENT 29802 B at prerun/endprobe.
- HANGSYNTH137 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth137.py` PRESENT 12289 B at prerun/turn/endprobe; `HANGSYNTH137-AUDIT.md` ABSENT at prerun/endprobe (root path).
- ASSETS187 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets187.py` ABSENT at prerun/turn/endprobe; `ASSETS187-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE193 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage193.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE193-AUDIT.md` ABSENT at prerun/endprobe.
- PITGATE30 — in flight per brief, listed here PASS rc0:
  `scripts/test-pitgate30.py` PRESENT 7672 B at prerun/turn/endprobe; `PITGATE30-AUDIT.md` PRESENT 8782 B at prerun/endprobe.
- PUSH242 — in flight per brief, not in this run list, state only:
  `scripts/test-push242.py` ABSENT at prerun/endprobe; `PUSH242-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS149/RELEASE162/HANGSYNTH137/ASSETS187/TMPIMAGE193/PITGATE30/PUSH242 — state above each (HEALTH180 HEAD 1697f04e stable quoted in brief; actual start governs `d7cae828732e1e0595b637fa171eeadd80a7375a`, stable headstart→prerun→turns→endprobe, end re-probed in cleanup log).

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
ABSENT harnesses (5): scripts/test-push243.py, scripts/test-push244.py, scripts/test-release162.py, scripts/test-assets187.py, scripts/test-tmpimage193.py

## Delta vs HEALTH180 (PASS7/ABSENT5-push242,push243,hangsynth137,assets186,status149)

HEALTH180 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH181 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 7 → 7, FAIL-STATE 0 → 0,
ABSENT 5 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim: PASS7/ABSENT5-push242,push243,hangsynth137,assets186,status149
Shorthand: PASS7/ABSENT5-push242,push243,hangsynth137,assets186,status149 HEALTH180 → PASS7/ABSENT5-push243,push244,release162,assets187,tmpimage193 HEALTH181.
Full prior: PASS7/FAIL-STATE0/ABSENT5-push242,push243,hangsynth137,assets186,status149
Full now: PASS7/FAIL-STATE0/ABSENT5-push243,push244,release162,assets187,tmpimage193
Compact: PASS7/ABSENT5-push242,push243,hangsynth137,assets186,status149
Compact now: PASS7/ABSENT5-push243,push244,release162,assets187,tmpimage193
Compact absent-only prior: PASS7/ABSENT5-push242,push243,hangsynth137,assets186,status149
Compact absent-only now: PASS7/ABSENT5-push243,push244,release162,assets187,tmpimage193

Overlap PASS→PASS both sweeps (listed slots): `test-health179.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-health180.py` is new here (predecessor harness, PASS here, created HEALTH180, not a listed row HEALTH180).
PASS here, ABSENT HEALTH180: `test-hangsynth137.py`, `test-status149.py` PASS rc0 here (ABSENT-SKIP HEALTH180, scripts PRESENT here).
ABSENT here, PASS HEALTH180 (successor slots): `test-release162.py` ABSENT here (RELEASE161 `test-release161.py` PASS HEALTH180); `test-tmpimage193.py` ABSENT here (TMPIMAGE192 `test-tmpimage192.py` PASS HEALTH180).
ABSENT both sweeps: `test-push243.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health180.py` (predecessor harness), `test-pitgate30.py`.
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push244.py`, `test-release162.py` (successor), `test-assets187.py` (successor), `test-tmpimage193.py` (successor); `test-push243.py` ABSENT both sweeps.
Not in this run list (in HEALTH180, no claim here): `test-health178.py`,
`test-push242.py`, `test-stocksess33.py`, `test-release161.py`, `test-assets186.py`, `test-tmpimage192.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH180: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH180: HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` HEALTH180 sweep stable → headstart `d7cae828732e1e0595b637fa171eeadd80a7375a` HEALTH181 logged sweep start (stable headstart→prerun→turns→endprobe; actual start governs);
STATUS149 ABSENT-SKIP HEALTH180, PASS rc0 here (script PRESENT);
RELEASE162 successor to RELEASE161 PASS HEALTH180, ABSENT-SKIP here (audit PRESENT 29802 B, script ABSENT);
HANGSYNTH137 ABSENT-SKIP HEALTH180, PASS rc0 here (script PRESENT, root audit ABSENT);
ASSETS187 successor to ASSETS186 ABSENT-SKIP at turn HEALTH180, ABSENT-SKIP here;
TMPIMAGE193 successor to TMPIMAGE192 PASS HEALTH180, ABSENT-SKIP here;
PITGATE30 newly listed PASS rc0 here;
SHAFIX83 PASS rc0 both sweeps (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH243 ABSENT-SKIP both sweeps; PUSH244 newly listed ABSENT-SKIP here; PUSH242 not in run list here (script ABSENT, audit ABSENT, state only);
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH180 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health181.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`d7cae828732e1e0595b637fa171eeadd80a7375a`,
  `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push243.py, scripts/test-push244.py, scripts/test-release162.py, scripts/test-assets187.py, scripts/test-tmpimage193.py`,
  `PASS7/ABSENT5-push242,push243,hangsynth137,assets186,status149`, `PASS7/ABSENT5-push243,push244,release162,assets187,tmpimage193`, `PASS7/FAIL-STATE0/ABSENT5-push242,push243,hangsynth137,assets186,status149`,
  `PASS7/FAIL-STATE0/ABSENT5-push243,push244,release162,assets187,tmpimage193`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 51 checks`,
  `RESULT PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push243.py absent at turn`,
  `ABSENT-SKIP scripts/test-push244.py absent at turn`,
  `ABSENT-SKIP scripts/test-release162.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets187.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage193.py absent at turn`,
  `PASS hangsynth137: chain PASS-L5, PITGATE29-carried no-new-fold (PITGATE30 ABSENT, DELTA-ROWS 0) closure/gate words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status149.py`,
  `STATUS149-AUDIT.md`, `scripts/test-release162.py`, `RELEASE162-AUDIT.md`,
  `scripts/test-hangsynth137.py`, `HANGSYNTH137-AUDIT.md`,
  `scripts/test-assets187.py`, `ASSETS187-AUDIT.md`,
  `scripts/test-tmpimage193.py`, `TMPIMAGE193-AUDIT.md`,
  `scripts/test-pitgate30.py`, `PITGATE30-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push242.py`, `PUSH242-AUDIT.md`,
  `scripts/test-push243.py`, `PUSH243-AUDIT.md`,
  `scripts/test-push244.py`, `PUSH244-AUDIT.md`,
  `scripts/test-health180.py`, `HEALTH180-AUDIT.md`,
  `scripts/test-health179.py`, `HEALTH179-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health178.py`, `scripts/test-hangsynth136.py`,
  `scripts/test-assets186.py`, `scripts/test-status148.py`,
  `scripts/test-release161.py`, `scripts/test-tmpimage192.py`,
  `scripts/test-stocksess33.py`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health181/` with count token
  flipped (`PASS: 7` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health181-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health181-test-health181.py.log`).

## Cleanup

Scratch `tmp/phase-health181/` removed at lane end, verified absent
(`logs/phase-health181-cleanup.log`).
Deliverables only: `HEALTH181-AUDIT.md`, `scripts/test-health181.py`,
`logs/phase-health181-*.log`.
