# HEALTH183-AUDIT — harness health snapshot #183 (health182, health181, push245, push246, shafix83, photorec31, hangsynth139, release165, assets188, tmpimage195, status151, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH183 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health183/`, removed at end).
Evidence: `logs/phase-health183-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push245 ABSENT-SKIP at turn,
push246 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH183 in-flight state: brief states in-flight
STATUS151/RELEASE165/HANGSYNTH139/ASSETS188/TMPIMAGE195/PHOTOREC31/PUSH243
(HEALTH182 HEAD d7cae828732e1e0595b637fa171eeadd80a7375a stable; actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD headstart, prerun, all listed turns, endprobe and end this lane:
`43511cb63f493157bea60e95539d6c957073e8ad` (stable, no move during logged sweep).

## HEAD (start/end)

- HEAD start (headstart): `43511cb63f493157bea60e95539d6c957073e8ad`
  (`logs/phase-health183-headstart.log`, `logs/phase-health183-prerun.log`).
  Actual sweep start `43511cb63f493157bea60e95539d6c957073e8ad` governs.
- HEAD prerun: `43511cb63f493157bea60e95539d6c957073e8ad`.
- HEAD turns: all 12 listed + substitute at
  `43511cb63f493157bea60e95539d6c957073e8ad` (HEAD-at-turn in each log).
- HEAD endprobe: `43511cb63f493157bea60e95539d6c957073e8ad`
  (`logs/phase-health183-endprobe.log`).
- HEAD end: re-probed before seed/cleanup, see `logs/phase-health183-cleanup.log`;
  headstart/turns/endprobe all `43511cb63f493157bea60e95539d6c957073e8ad`.
- HEALTH182 HEAD headstart/turns/endprobe/end sweep `d7cae828732e1e0595b637fa171eeadd80a7375a` stable;
  brief HEALTH182 HEAD `d7cae828732e1e0595b637fa171eeadd80a7375a` stable quoted, actual start governs
  (`43511cb63f493157bea60e95539d6c957073e8ad`, logged headstart for this sweep, stable headstart→prerun→turns→endprobe).
- HEALTH181 HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` stable quoted for delta history.
- ABSENT-SKIP: 6 at turn — `scripts/test-push245.py`,
  `scripts/test-push246.py`, `scripts/test-hangsynth139.py`,
  `scripts/test-release165.py`, `scripts/test-tmpimage195.py`,
  `scripts/test-status151.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health183-test-shafix71-substitute.log`).
  `scripts/test-push245.py` ABSENT at prerun/turn/endprobe; `PUSH245-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push246.py` ABSENT at prerun/turn/endprobe; `PUSH246-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth139.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH139-AUDIT.md` ABSENT at prerun/endprobe (root path);
  `scripts/test-release165.py` ABSENT at prerun/turn/endprobe; `RELEASE165-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-tmpimage195.py` ABSENT at prerun/turn, PRESENT 5096 B at endprobe (landed in-flight after its turn, not rerun, no retry); `TMPIMAGE195-AUDIT.md` ABSENT at prerun, PRESENT 21608 B at endprobe;
  `scripts/test-status151.py` ABSENT at prerun/turn/endprobe; `STATUS151-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-photorec31.py` PRESENT 7172 B at prerun/turn/endprobe; `PHOTOREC31-AUDIT.md` PRESENT 11940 B at prerun/endprobe;
  `scripts/test-push243.py` PRESENT 10750 B at prerun/endprobe (state only, in-flight per brief, not in run list); `PUSH243-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets188.py` PRESENT 9425 B at prerun/turn/endprobe; `ASSETS188-AUDIT.md` PRESENT 26088 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 7 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health182.py | 0 | (none) | logs/phase-health183-test-health182.py.log |
 | scripts/test-health181.py | 0 | (none) | logs/phase-health183-test-health181.py.log |
 | scripts/test-push245.py | ABSENT-SKIP | (none) | logs/phase-health183-test-push245.py.log |
 | scripts/test-push246.py | ABSENT-SKIP | (none) | logs/phase-health183-test-push246.py.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health183-test-shafix83.py.log |
 | scripts/test-photorec31.py | 0 | (none) | logs/phase-health183-test-photorec31.py.log |
 | scripts/test-hangsynth139.py | ABSENT-SKIP | (none) | logs/phase-health183-test-hangsynth139.py.log |
 | scripts/test-release165.py | ABSENT-SKIP | (none) | logs/phase-health183-test-release165.py.log |
 | scripts/test-assets188.py | 0 | (none) | logs/phase-health183-test-assets188.py.log |
 | scripts/test-tmpimage195.py | ABSENT-SKIP | (none) | logs/phase-health183-test-tmpimage195.py.log |
 | scripts/test-status151.py | ABSENT-SKIP | (none) | logs/phase-health183-test-status151.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health183-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health183-test-shafix71-substitute.log |

Per-log overall lines: health182 `PASS`;
health181 `PASS`;
push245 `ABSENT-SKIP scripts/test-push245.py absent at turn`;
push246 `ABSENT-SKIP scripts/test-push246.py absent at turn`;
shafix83 `PASS`;
photorec31 `OVERALL PASS` (`RESULT passes=80 fails=0 scratch_absent=True`);
hangsynth139 `ABSENT-SKIP scripts/test-hangsynth139.py absent at turn`;
release165 `ABSENT-SKIP scripts/test-release165.py absent at turn`;
assets188 `RESULT PASS` (`HEAD_SHORT_LIVE 43511cb`);
tmpimage195 `ABSENT-SKIP scripts/test-tmpimage195.py absent at turn` (script PRESENT at endprobe after turn, not rerun);
status151 `ABSENT-SKIP scripts/test-status151.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push245/push246 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push245/push246 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 6 — `scripts/test-push245.py`, `scripts/test-push246.py`, `scripts/test-hangsynth139.py`, `scripts/test-release165.py`, `scripts/test-tmpimage195.py`, `scripts/test-status151.py` absent at turn.
- `scripts/test-health182.py` — PASS rc0: script PRESENT 4259 B; `HEALTH182-AUDIT.md` PRESENT 20012 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-health181.py` — PASS rc0: script PRESENT 4320 B; `HEALTH181-AUDIT.md` PRESENT 19854 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-push245.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH245-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push246.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH246-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-photorec31.py` — PASS rc0: script PRESENT 7172 B at prerun/turn/endprobe; `PHOTOREC31-AUDIT.md` PRESENT 11940 B at prerun/endprobe; `OVERALL PASS`; `RESULT passes=80 fails=0 scratch_absent=True`.
- `scripts/test-hangsynth139.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH139-AUDIT.md` ABSENT at prerun/endprobe (root path).
- `scripts/test-release165.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `RELEASE165-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-assets188.py` — PASS rc0: script PRESENT 9425 B at prerun/turn/endprobe; `ASSETS188-AUDIT.md` PRESENT 26088 B at prerun/endprobe; `RESULT PASS`; `HEAD_SHORT_LIVE 43511cb`.
- `scripts/test-tmpimage195.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 5096 B at endprobe (in-flight landing after turn, counted ABSENT at turn, not rerun); `TMPIMAGE195-AUDIT.md` ABSENT at prerun, PRESENT 21608 B at endprobe.
- `scripts/test-status151.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS151-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS151 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status151.py` ABSENT at prerun/turn/endprobe; `STATUS151-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE165 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release165.py` ABSENT at prerun/turn/endprobe; `RELEASE165-AUDIT.md` ABSENT at prerun/endprobe.
- HANGSYNTH139 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth139.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH139-AUDIT.md` ABSENT at prerun/endprobe (root path).
- ASSETS188 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets188.py` PRESENT 9425 B at prerun/turn/endprobe; `ASSETS188-AUDIT.md` PRESENT 26088 B at prerun/endprobe.
- TMPIMAGE195 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-tmpimage195.py` ABSENT at prerun/turn, PRESENT 5096 B at endprobe; `TMPIMAGE195-AUDIT.md` ABSENT at prerun, PRESENT 21608 B at endprobe.
- PHOTOREC31 — in flight per brief, listed here PASS rc0:
  `scripts/test-photorec31.py` PRESENT 7172 B at prerun/turn/endprobe; `PHOTOREC31-AUDIT.md` PRESENT 11940 B at prerun/endprobe.
- PUSH243 — in flight per brief, not in this run list, state only:
  `scripts/test-push243.py` PRESENT 10750 B at prerun/endprobe; `PUSH243-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS151/RELEASE165/HANGSYNTH139/ASSETS188/TMPIMAGE195/PHOTOREC31/PUSH243 — state above each (HEALTH182 HEAD d7cae828732e1e0595b637fa171eeadd80a7375a stable quoted in brief; actual start governs `43511cb63f493157bea60e95539d6c957073e8ad`, stable headstart→prerun→turns→endprobe, end re-probed in cleanup log).

## Summary counts

- PASS: 6
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 6
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 6 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
7 executed runs, 0 FAIL-STATE among them.
PASS 6 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 6 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (6): scripts/test-push245.py, scripts/test-push246.py, scripts/test-hangsynth139.py, scripts/test-release165.py, scripts/test-tmpimage195.py, scripts/test-status151.py

## Delta vs HEALTH182 (PASS7/ABSENT5-push244,push245,hangsynth138,assets188,status150)

HEALTH182 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH183 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 7 → 6, FAIL-STATE 0 → 0,
ABSENT 5 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim: PASS7/ABSENT5-push244,push245,hangsynth138,assets188,status150
Shorthand: PASS7/ABSENT5-push244,push245,hangsynth138,assets188,status150 HEALTH182 → PASS6/ABSENT6-push245,push246,hangsynth139,release165,tmpimage195,status151 HEALTH183.
Full prior: PASS7/FAIL-STATE0/ABSENT5-push244,push245,hangsynth138,assets188,status150
Full now: PASS6/FAIL-STATE0/ABSENT6-push245,push246,hangsynth139,release165,tmpimage195,status151
Compact: PASS7/ABSENT5-push244,push245,hangsynth138,assets188,status150
Compact now: PASS6/ABSENT6-push245,push246,hangsynth139,release165,tmpimage195,status151
Compact absent-only prior: PASS7/ABSENT5-push244,push245,hangsynth138,assets188,status150
Compact absent-only now: PASS6/ABSENT6-push245,push246,hangsynth139,release165,tmpimage195,status151

Overlap PASS→PASS both sweeps (listed slots): `test-health181.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-health182.py` is new here (predecessor harness, PASS here, created HEALTH182, not a listed row HEALTH182); `test-assets188.py` ABSENT HEALTH182 → PASS here (script PRESENT).
PASS here, ABSENT HEALTH182 (successor slots): `test-assets188.py` PASS rc0 here (ASSETS188 ABSENT-SKIP HEALTH182, script PRESENT here).
ABSENT here, PASS HEALTH182 (successor slots): `test-release165.py` ABSENT here (RELEASE163 `test-release163.py` PASS HEALTH182); `test-tmpimage195.py` ABSENT-SKIP at turn here (TMPIMAGE194 `test-tmpimage194.py` PASS HEALTH182, successor script PRESENT at endprobe after turn, audit PRESENT endprobe).
ABSENT both sweeps: `test-push245.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health182.py` (predecessor harness), `test-photorec31.py`.
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push246.py`, `test-hangsynth139.py` (successor), `test-release165.py` (successor), `test-tmpimage195.py` (successor), `test-status151.py` (successor); `test-push245.py` ABSENT both sweeps.
Not in this run list (in HEALTH182, no claim here): `test-health180.py`,
`test-push244.py`, `test-devsess33.py`, `test-hangsynth138.py`, `test-release163.py`, `test-tmpimage194.py`, `test-status150.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
State only for not-listed delta names at prerun/endprobe: `scripts/test-health180.py` PRESENT 4225 B; `HEALTH180-AUDIT.md` PRESENT 20388 B; `scripts/test-push244.py` ABSENT; `PUSH244-AUDIT.md` ABSENT; `scripts/test-devsess33.py` PRESENT 6757 B; `DEVSESS33-AUDIT.md` PRESENT 19296 B; `scripts/test-hangsynth138.py` PRESENT 14154 B; `HANGSYNTH138-AUDIT.md` ABSENT; `scripts/test-release163.py` PRESENT 15315 B; `RELEASE163-AUDIT.md` PRESENT 27744 B; `scripts/test-tmpimage194.py` PRESENT 5076 B; `TMPIMAGE194-AUDIT.md` PRESENT 21541 B; `scripts/test-status150.py` PRESENT 16568 B; `STATUS150-AUDIT.md` PRESENT 53495 B.
Substitute in HEALTH182: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 6 ABSENT at turn).

In-flight state changes since HEALTH182: HEAD `d7cae828732e1e0595b637fa171eeadd80a7375a` HEALTH182 sweep stable → headstart `43511cb63f493157bea60e95539d6c957073e8ad` HEALTH183 logged sweep start (stable headstart→prerun→turns→endprobe; actual start governs);
STATUS151 successor to STATUS150 ABSENT-SKIP HEALTH182, ABSENT-SKIP here (audit ABSENT, script ABSENT);
RELEASE165 successor to RELEASE163 PASS HEALTH182, ABSENT-SKIP here;
HANGSYNTH139 successor to HANGSYNTH138 ABSENT-SKIP HEALTH182, ABSENT-SKIP here (script ABSENT, root audit ABSENT; hangsynth138 script PRESENT 14154 B at endprobe, not listed);
ASSETS188 ABSENT-SKIP HEALTH182, PASS rc0 here;
TMPIMAGE195 successor to TMPIMAGE194 PASS HEALTH182, ABSENT-SKIP at turn here, script+audit PRESENT at endprobe after turn;
PHOTOREC31 newly listed PASS rc0 here;
SHAFIX83 PASS rc0 both sweeps (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH245 ABSENT-SKIP both sweeps; PUSH246 newly listed ABSENT-SKIP here; PUSH243 not in run list here (script PRESENT 10750 B, audit ABSENT, state only);
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH182 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health183.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHAs
  (`43511cb63f493157bea60e95539d6c957073e8ad`,
  `d7cae828732e1e0595b637fa171eeadd80a7375a`,
  `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (6): scripts/test-push245.py, scripts/test-push246.py, scripts/test-hangsynth139.py, scripts/test-release165.py, scripts/test-tmpimage195.py, scripts/test-status151.py`,
  `PASS7/ABSENT5-push244,push245,hangsynth138,assets188,status150`, `PASS6/ABSENT6-push245,push246,hangsynth139,release165,tmpimage195,status151`, `PASS7/FAIL-STATE0/ABSENT5-push244,push245,hangsynth138,assets188,status150`,
  `PASS6/FAIL-STATE0/ABSENT6-push245,push246,hangsynth139,release165,tmpimage195,status151`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT passes=80 fails=0 scratch_absent=True`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `HEAD_SHORT_LIVE 43511cb`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push245.py absent at turn`,
  `ABSENT-SKIP scripts/test-push246.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth139.py absent at turn`,
  `ABSENT-SKIP scripts/test-release165.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage195.py absent at turn`,
  `ABSENT-SKIP scripts/test-status151.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status151.py`,
  `STATUS151-AUDIT.md`, `scripts/test-release165.py`, `RELEASE165-AUDIT.md`,
  `scripts/test-hangsynth139.py`, `HANGSYNTH139-AUDIT.md`,
  `scripts/test-assets188.py`, `ASSETS188-AUDIT.md`,
  `scripts/test-tmpimage195.py`, `TMPIMAGE195-AUDIT.md`,
  `scripts/test-photorec31.py`, `PHOTOREC31-AUDIT.md`,
  `scripts/test-devsess33.py`, `DEVSESS33-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push243.py`, `PUSH243-AUDIT.md`,
  `scripts/test-push245.py`, `PUSH245-AUDIT.md`,
  `scripts/test-push246.py`, `PUSH246-AUDIT.md`,
  `scripts/test-health182.py`, `HEALTH182-AUDIT.md`,
  `scripts/test-health181.py`, `HEALTH181-AUDIT.md`,
  `scripts/test-health180.py`, `HEALTH180-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-hangsynth138.py`, `scripts/test-assets188.py` (listed above),
  `scripts/test-status150.py`, `STATUS150-AUDIT.md`,
  `scripts/test-release163.py`, `RELEASE163-AUDIT.md`,
  `scripts/test-tmpimage194.py`, `TMPIMAGE194-AUDIT.md`,
  `HANGSYNTH138-AUDIT.md`,
  `scripts/test-push244.py`, `PUSH244-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health183/` with count token
  flipped (`PASS: 6` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health183-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health183-test-health183.py.log`).

## Cleanup

Scratch `tmp/phase-health183/` removed at lane end, verified absent
(`logs/phase-health183-cleanup.log`).
Deliverables only: `HEALTH183-AUDIT.md`, `scripts/test-health183.py`,
`logs/phase-health183-*.log`.
