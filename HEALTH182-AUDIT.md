# HEALTH182-AUDIT — harness health snapshot #182 (health181, health180, push244, push245, shafix83, devsess33, hangsynth138, release163, assets188, tmpimage194, status150, safety1; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 5 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH182 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health182/`, removed at end).
Evidence: `logs/phase-health182-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push244 ABSENT-SKIP at turn,
push245 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH182 in-flight state: brief states in-flight
STATUS150/RELEASE163/HANGSYNTH138/ASSETS188/TMPIMAGE194/DEVSESS33/PUSH242
(HEALTH181 HEAD d7cae828732e1e0595b637fa171eeadd80a7375a stable; actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD headstart, prerun, all listed turns, endprobe and end this lane:
`d7cae828732e1e0595b637fa171eeadd80a7375a` (stable, no move during logged sweep).

## HEAD (start/end)

- HEAD start (headstart): `d7cae828732e1e0595b637fa171eeadd80a7375a`
  (`logs/phase-health182-headstart.log`, `logs/phase-health182-prerun.log`).
  Actual sweep start `d7cae828732e1e0595b637fa171eeadd80a7375a` governs.
- HEAD prerun: `d7cae828732e1e0595b637fa171eeadd80a7375a`.
- HEAD turns: all 12 listed + substitute at
  `d7cae828732e1e0595b637fa171eeadd80a7375a` (HEAD-at-turn in each log).
- HEAD endprobe: `d7cae828732e1e0595b637fa171eeadd80a7375a`
  (`logs/phase-health182-endprobe.log`).
- HEAD end: re-probed before seed/cleanup, see `logs/phase-health182-cleanup.log`;
  headstart/turns/endprobe all `d7cae828732e1e0595b637fa171eeadd80a7375a`.
- HEALTH181 HEAD headstart/turns/endprobe/end sweep `d7cae828732e1e0595b637fa171eeadd80a7375a` stable;
  brief HEALTH181 HEAD `d7cae828732e1e0595b637fa171eeadd80a7375a` stable quoted, actual start governs
  (`d7cae828732e1e0595b637fa171eeadd80a7375a`, logged headstart for this sweep, stable headstart→prerun→turns→endprobe).
- HEALTH180 HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` stable quoted for delta history.
- ABSENT-SKIP: 5 at turn — `scripts/test-push244.py`,
  `scripts/test-push245.py`, `scripts/test-hangsynth138.py`,
  `scripts/test-assets188.py`, `scripts/test-status150.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health182-test-shafix71-substitute.log`).
  `scripts/test-push244.py` ABSENT at prerun/turn/endprobe; `PUSH244-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push245.py` ABSENT at prerun/turn/endprobe; `PUSH245-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth138.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH138-AUDIT.md` ABSENT at prerun/endprobe (root path);
  `scripts/test-assets188.py` ABSENT at prerun/turn/endprobe; `ASSETS188-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status150.py` ABSENT at prerun/turn/endprobe; `STATUS150-AUDIT.md` PRESENT 53413 B at prerun/endprobe;
  `scripts/test-devsess33.py` PRESENT 6757 B at prerun/turn/endprobe; `DEVSESS33-AUDIT.md` PRESENT 19296 B at prerun/endprobe;
  `scripts/test-push242.py` PRESENT 10818 B at prerun/endprobe (state only, in-flight per brief, not in run list); `PUSH242-AUDIT.md` PRESENT 4395 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn, 1 substitute extra; 8 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health181.py | 0 | (none) | logs/phase-health182-test-health181.log |
 | scripts/test-health180.py | 0 | (none) | logs/phase-health182-test-health180.log |
 | scripts/test-push244.py | ABSENT-SKIP | (none) | logs/phase-health182-test-push244.log |
 | scripts/test-push245.py | ABSENT-SKIP | (none) | logs/phase-health182-test-push245.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health182-test-shafix83.log |
 | scripts/test-devsess33.py | 0 | (none) | logs/phase-health182-test-devsess33.log |
 | scripts/test-hangsynth138.py | ABSENT-SKIP | (none) | logs/phase-health182-test-hangsynth138.log |
 | scripts/test-release163.py | 0 | (none) | logs/phase-health182-test-release163.log |
 | scripts/test-assets188.py | ABSENT-SKIP | (none) | logs/phase-health182-test-assets188.log |
 | scripts/test-tmpimage194.py | 0 | (none) | logs/phase-health182-test-tmpimage194.log |
 | scripts/test-status150.py | ABSENT-SKIP | (none) | logs/phase-health182-test-status150.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health182-test-safety1.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health182-test-shafix71-substitute.log |

Per-log overall lines: health181 `PASS`;
health180 `PASS`;
push244 `ABSENT-SKIP scripts/test-push244.py absent at turn`;
push245 `ABSENT-SKIP scripts/test-push245.py absent at turn`;
shafix83 `PASS`;
devsess33 `RESULT PASS: 0 failure(s), 93 checks`;
hangsynth138 `ABSENT-SKIP scripts/test-hangsynth138.py absent at turn`;
release163 `RESULT PASS`;
assets188 `ABSENT-SKIP scripts/test-assets188.py absent at turn`;
tmpimage194 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status150 `ABSENT-SKIP scripts/test-status150.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push244/push245 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push244/push245 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 5 — `scripts/test-push244.py`, `scripts/test-push245.py`, `scripts/test-hangsynth138.py`, `scripts/test-assets188.py`, `scripts/test-status150.py` absent at turn.
- `scripts/test-health181.py` — PASS rc0: script PRESENT 4320 B; `HEALTH181-AUDIT.md` PRESENT 19854 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-health180.py` — PASS rc0: script PRESENT 4225 B; `HEALTH180-AUDIT.md` PRESENT 20388 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-push244.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH244-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push245.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH245-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-devsess33.py` — PASS rc0: script PRESENT 6757 B at prerun/turn/endprobe; `DEVSESS33-AUDIT.md` PRESENT 19296 B at prerun/endprobe; `RESULT PASS: 0 failure(s), 93 checks`.
- `scripts/test-hangsynth138.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH138-AUDIT.md` ABSENT at prerun/endprobe (root path).
- `scripts/test-release163.py` — PASS rc0: script PRESENT 15315 B at prerun/turn/endprobe; `RELEASE163-AUDIT.md` PRESENT 27744 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-assets188.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS188-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-tmpimage194.py` — PASS rc0: script PRESENT 5076 B at prerun/turn/endprobe; `TMPIMAGE194-AUDIT.md` PRESENT 21541 B at prerun/endprobe; `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status150.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS150-AUDIT.md` PRESENT 53413 B at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS150 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status150.py` ABSENT at prerun/turn/endprobe; `STATUS150-AUDIT.md` PRESENT 53413 B at prerun/endprobe.
- RELEASE163 — in flight per brief, listed here PASS rc0:
  `scripts/test-release163.py` PRESENT 15315 B at prerun/turn/endprobe; `RELEASE163-AUDIT.md` PRESENT 27744 B at prerun/endprobe.
- HANGSYNTH138 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth138.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH138-AUDIT.md` ABSENT at prerun/endprobe (root path).
- ASSETS188 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets188.py` ABSENT at prerun/turn/endprobe; `ASSETS188-AUDIT.md` ABSENT at prerun/endprobe.
- TMPIMAGE194 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage194.py` PRESENT 5076 B at prerun/turn/endprobe; `TMPIMAGE194-AUDIT.md` PRESENT 21541 B at prerun/endprobe.
- DEVSESS33 — in flight per brief, listed here PASS rc0:
  `scripts/test-devsess33.py` PRESENT 6757 B at prerun/turn/endprobe; `DEVSESS33-AUDIT.md` PRESENT 19296 B at prerun/endprobe.
- PUSH242 — in flight per brief, not in this run list, state only:
  `scripts/test-push242.py` PRESENT 10818 B at prerun/endprobe; `PUSH242-AUDIT.md` PRESENT 4395 B at prerun/endprobe.

In-flight set per brief: STATUS150/RELEASE163/HANGSYNTH138/ASSETS188/TMPIMAGE194/DEVSESS33/PUSH242 — state above each (HEALTH181 HEAD d7cae828732e1e0595b637fa171eeadd80a7375a stable quoted in brief; actual start governs `d7cae828732e1e0595b637fa171eeadd80a7375a`, stable headstart→prerun→turns→endprobe, end re-probed in cleanup log).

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
ABSENT harnesses (5): scripts/test-push244.py, scripts/test-push245.py, scripts/test-hangsynth138.py, scripts/test-assets188.py, scripts/test-status150.py

## Delta vs HEALTH181 (PASS7/ABSENT5-push243,push244,release162,assets187,tmpimage193)

HEALTH181 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH182 counts:
PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 5, TOTAL: 13. PASS count 7 → 7, FAIL-STATE 0 → 0,
ABSENT 5 → 5, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim: PASS7/ABSENT5-push243,push244,release162,assets187,tmpimage193
Shorthand: PASS7/ABSENT5-push243,push244,release162,assets187,tmpimage193 HEALTH181 → PASS7/ABSENT5-push244,push245,hangsynth138,assets188,status150 HEALTH182.
Full prior: PASS7/FAIL-STATE0/ABSENT5-push243,push244,release162,assets187,tmpimage193
Full now: PASS7/FAIL-STATE0/ABSENT5-push244,push245,hangsynth138,assets188,status150
Compact: PASS7/ABSENT5-push243,push244,release162,assets187,tmpimage193
Compact now: PASS7/ABSENT5-push244,push245,hangsynth138,assets188,status150
Compact absent-only prior: PASS7/ABSENT5-push243,push244,release162,assets187,tmpimage193
Compact absent-only now: PASS7/ABSENT5-push244,push245,hangsynth138,assets188,status150

Overlap PASS→PASS both sweeps (listed slots): `test-health180.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-health181.py` is new here (predecessor harness, PASS here, created HEALTH181, not a listed row HEALTH181).
PASS here, ABSENT HEALTH181 (successor slots): `test-release163.py` PASS rc0 here (RELEASE162 ABSENT-SKIP HEALTH181, successor script PRESENT here); `test-tmpimage194.py` PASS rc0 here (TMPIMAGE193 ABSENT-SKIP HEALTH181, successor script PRESENT here).
ABSENT here, PASS HEALTH181 (successor slots): `test-hangsynth138.py` ABSENT here (HANGSYNTH137 `test-hangsynth137.py` PASS HEALTH181); `test-status150.py` ABSENT here (STATUS149 `test-status149.py` PASS HEALTH181, script ABSENT here, audit PRESENT 53413 B).
ABSENT both sweeps: `test-push244.py` ABSENT-SKIP both sweeps; `test-assets188.py` ABSENT here (ASSETS187 ABSENT-SKIP HEALTH181, successor slot ABSENT both).
Newly listed PASS here: `test-health181.py` (predecessor harness), `test-devsess33.py`.
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push245.py`, `test-hangsynth138.py` (successor), `test-assets188.py` (successor), `test-status150.py` (successor); `test-push244.py` ABSENT both sweeps.
Not in this run list (in HEALTH181, no claim here): `test-health179.py`,
`test-push243.py`, `test-pitgate30.py`, `test-hangsynth137.py`, `test-release162.py`, `test-assets187.py`, `test-tmpimage193.py`, `test-status149.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH181: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 5 ABSENT at turn).

In-flight state changes since HEALTH181: HEAD `d7cae828732e1e0595b637fa171eeadd80a7375a` HEALTH181 sweep stable → headstart `d7cae828732e1e0595b637fa171eeadd80a7375a` HEALTH182 logged sweep start (stable headstart→prerun→turns→endprobe; actual start governs);
STATUS150 successor to STATUS149 PASS HEALTH181, ABSENT-SKIP here (audit PRESENT 53413 B, script ABSENT);
RELEASE163 successor to RELEASE162 ABSENT-SKIP HEALTH181, PASS rc0 here;
HANGSYNTH138 successor to HANGSYNTH137 PASS HEALTH181, ABSENT-SKIP here (script ABSENT, root audit ABSENT);
ASSETS188 successor to ASSETS187 ABSENT-SKIP at turn HEALTH181, ABSENT-SKIP here;
TMPIMAGE194 successor to TMPIMAGE193 ABSENT-SKIP HEALTH181, PASS rc0 here;
DEVSESS33 newly listed PASS rc0 here;
SHAFIX83 PASS rc0 both sweeps (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH244 ABSENT-SKIP both sweeps; PUSH245 newly listed ABSENT-SKIP here; PUSH242 not in run list here (script PRESENT 10818 B, audit PRESENT 4395 B, state only);
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH181 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health182.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`d7cae828732e1e0595b637fa171eeadd80a7375a`,
  `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (5): scripts/test-push244.py, scripts/test-push245.py, scripts/test-hangsynth138.py, scripts/test-assets188.py, scripts/test-status150.py`,
  `PASS7/ABSENT5-push243,push244,release162,assets187,tmpimage193`, `PASS7/ABSENT5-push244,push245,hangsynth138,assets188,status150`, `PASS7/FAIL-STATE0/ABSENT5-push243,push244,release162,assets187,tmpimage193`,
  `PASS7/FAIL-STATE0/ABSENT5-push244,push245,hangsynth138,assets188,status150`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 93 checks`,
  `RESULT PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push244.py absent at turn`,
  `ABSENT-SKIP scripts/test-push245.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth138.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets188.py absent at turn`,
  `ABSENT-SKIP scripts/test-status150.py absent at turn`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status150.py`,
  `STATUS150-AUDIT.md`, `scripts/test-release163.py`, `RELEASE163-AUDIT.md`,
  `scripts/test-hangsynth138.py`, `HANGSYNTH138-AUDIT.md`,
  `scripts/test-assets188.py`, `ASSETS188-AUDIT.md`,
  `scripts/test-tmpimage194.py`, `TMPIMAGE194-AUDIT.md`,
  `scripts/test-devsess33.py`, `DEVSESS33-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push242.py`, `PUSH242-AUDIT.md`,
  `scripts/test-push244.py`, `PUSH244-AUDIT.md`,
  `scripts/test-push245.py`, `PUSH245-AUDIT.md`,
  `scripts/test-health181.py`, `HEALTH181-AUDIT.md`,
  `scripts/test-health180.py`, `HEALTH180-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health179.py`, `scripts/test-hangsynth137.py`,
  `scripts/test-assets187.py`, `scripts/test-status149.py`,
  `scripts/test-release162.py`, `scripts/test-tmpimage193.py`,
  `scripts/test-pitgate30.py`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health182/` with count token
  flipped (`PASS: 7` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health182-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health182-test-health182.py.log`).

## Cleanup

Scratch `tmp/phase-health182/` removed at lane end, verified absent
(`logs/phase-health182-cleanup.log`).
Deliverables only: `HEALTH182-AUDIT.md`, `scripts/test-health182.py`,
`logs/phase-health182-*.log`.
