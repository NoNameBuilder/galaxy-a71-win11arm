# HEALTH185-AUDIT — harness health snapshot #185 (health184, health183, push247, push248, shafix83, stocksess34, hangsynth140, release166, assets190, tmpimage196, status152, safety1; 12 listed, 8 executed PASS listed, 0 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH185 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health185/`, removed at end).
Evidence: `logs/phase-health185-*.log`, never staged by this lane.
Counts below are from the single sweep, one logged run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) pre-existing 3673 B, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push247 ABSENT-SKIP at turn,
push248 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep (only class-token lines in
health184/health183 logs quoting the class).
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH185 in-flight state: brief states in-flight
STATUS152/RELEASE166/HANGSYNTH140/ASSETS190/TMPIMAGE196/STOCKSESS34/PUSH245
(HEALTH184 HEAD start 43511cb63f493157bea60e95539d6c957073e8ad / end 49b2ba07352a89f295970abaac9808fe93c69c1d moved; actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single logged run, no retry, no edits here).
HEAD headstart/prerun/turns `49b2ba07352a89f295970abaac9808fe93c69c1d`, endprobe
`ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (HEAD moved sweep→endprobe, ASSETS190-AUDIT.md landed in-flight after its turn; actual start governs).

## HEAD (start/end)

- HEAD start (headstart): `49b2ba07352a89f295970abaac9808fe93c69c1d`
  (`logs/phase-health185-headstart.log`, `logs/phase-health185-prerun.log`).
- HEAD prerun: `49b2ba07352a89f295970abaac9808fe93c69c1d`.
- HEAD turns: all 12 listed + substitute at
  `49b2ba07352a89f295970abaac9808fe93c69c1d` (HEAD-at-turn in each log; stable through sweep).
- HEAD endprobe: `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`
  (`logs/phase-health185-endprobe.log`, HEAD moved after sweep, before/at endprobe).
- HEAD end: re-probed before seed/cleanup, see `logs/phase-health185-cleanup.log`;
  headstart/prerun/turns `49b2ba07352a89f295970abaac9808fe93c69c1d`, endprobe `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`.
- HEALTH184 HEAD start 43511cb63f493157bea60e95539d6c957073e8ad / end 49b2ba07352a89f295970abaac9808fe93c69c1d moved; actual start governs
  (`49b2ba07352a89f295970abaac9808fe93c69c1d` headstart/prerun/turns, `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` endprobe).
- HEALTH183 HEAD `43511cb63f493157bea60e95539d6c957073e8ad` quoted for delta history.
- HEALTH182 HEAD `d7cae828732e1e0595b637fa171eeadd80a7375a` stable quoted for delta history.
- HEALTH181 HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` stable quoted for delta history.
- ABSENT-SKIP: 4 at turn — `scripts/test-push247.py`,
  `scripts/test-push248.py`, `scripts/test-hangsynth140.py`,
  `scripts/test-assets190.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health185-test-shafix71-substitute.log`).
  `scripts/test-push247.py` ABSENT at prerun/turn/endprobe; `PUSH247-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push248.py` ABSENT at prerun/turn/endprobe; `PUSH248-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth140.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH140-AUDIT.md` ABSENT at prerun/endprobe (root path);
  `scripts/test-assets190.py` ABSENT at prerun/turn/endprobe; `ASSETS190-AUDIT.md` ABSENT at prerun, PRESENT 19786 B at endprobe (landed in-flight after turn, state only);
  `scripts/test-stocksess34.py` PRESENT 12171 B at prerun/turn/endprobe; `STOCKSESS34-AUDIT.md` PRESENT 14860 B at prerun/endprobe;
  `scripts/test-release166.py` PRESENT 15977 B at prerun/turn/endprobe; `RELEASE166-AUDIT.md` PRESENT 30572 B at prerun/endprobe;
  `scripts/test-tmpimage196.py` PRESENT 5192 B at prerun/turn/endprobe; `TMPIMAGE196-AUDIT.md` PRESENT 22150 B at prerun/endprobe;
  `scripts/test-status152.py` PRESENT 16599 B at prerun/turn/endprobe; `STATUS152-AUDIT.md` PRESENT 55664 B at prerun/endprobe;
  `scripts/test-push245.py` ABSENT at prerun/endprobe; `PUSH245-AUDIT.md` ABSENT at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 9 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health184.py | 0 | (none) | logs/phase-health185-test-health184.py.log |
 | scripts/test-health183.py | 0 | (none) | logs/phase-health185-test-health183.py.log |
 | scripts/test-push247.py | ABSENT-SKIP | (none) | logs/phase-health185-test-push247.py.log |
 | scripts/test-push248.py | ABSENT-SKIP | (none) | logs/phase-health185-test-push248.py.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health185-test-shafix83.py.log |
 | scripts/test-stocksess34.py | 0 | (none) | logs/phase-health185-test-stocksess34.py.log |
 | scripts/test-hangsynth140.py | ABSENT-SKIP | (none) | logs/phase-health185-test-hangsynth140.py.log |
 | scripts/test-release166.py | 0 | (none) | logs/phase-health185-test-release166.py.log |
 | scripts/test-assets190.py | ABSENT-SKIP | (none) | logs/phase-health185-test-assets190.py.log |
 | scripts/test-tmpimage196.py | 0 | (none) | logs/phase-health185-test-tmpimage196.py.log |
 | scripts/test-status152.py | 0 | (none) | logs/phase-health185-test-status152.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health185-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health185-test-shafix71-substitute.log |

Per-log overall lines: health184 `PASS`;
health183 `PASS`;
push247 `ABSENT-SKIP scripts/test-push247.py absent at turn`;
push248 `ABSENT-SKIP scripts/test-push248.py absent at turn`;
shafix83 `PASS`;
stocksess34 `PASS` (`SPEC-CURRENT`, seed lines `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`);
hangsynth140 `ABSENT-SKIP scripts/test-hangsynth140.py absent at turn`;
release166 `RESULT PASS`;
assets190 `ABSENT-SKIP scripts/test-assets190.py absent at turn`;
tmpimage196 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`;
status152 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push247/push248 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one logged run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push247/push248 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 4 — `scripts/test-push247.py`, `scripts/test-push248.py`, `scripts/test-hangsynth140.py`, `scripts/test-assets190.py` absent at turn.
- `scripts/test-health184.py` — PASS rc0: script PRESENT 4500 B; `HEALTH184-AUDIT.md` PRESENT 21358 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 8->3 rejected`.
- `scripts/test-health183.py` — PASS rc0: script PRESENT 4551 B; `HEALTH183-AUDIT.md` PRESENT 21539 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 6->3 rejected`.
- `scripts/test-push247.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH247-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push248.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH248-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-stocksess34.py` — PASS rc0: script PRESENT 12171 B at prerun/turn/endprobe; `STOCKSESS34-AUDIT.md` PRESENT 14860 B at prerun/endprobe; `PASS`; `SPEC-CURRENT`; seed lines `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`.
- `scripts/test-hangsynth140.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `HANGSYNTH140-AUDIT.md` ABSENT at prerun/endprobe (root path).
- `scripts/test-release166.py` — PASS rc0: script PRESENT 15977 B at prerun/turn/endprobe; `RELEASE166-AUDIT.md` PRESENT 30572 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-assets190.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `ASSETS190-AUDIT.md` ABSENT at prerun, PRESENT 19786 B at endprobe (landed in-flight after turn).
- `scripts/test-tmpimage196.py` — PASS rc0: script PRESENT 5192 B at prerun/turn/endprobe; `TMPIMAGE196-AUDIT.md` PRESENT 22150 B at prerun/endprobe; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status152.py` — PASS rc0: script PRESENT 16599 B at prerun/turn/endprobe; `STATUS152-AUDIT.md` PRESENT 55664 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS152 — in flight per brief, listed here PASS rc0:
  `scripts/test-status152.py` PRESENT 16599 B at prerun/turn/endprobe; `STATUS152-AUDIT.md` PRESENT 55664 B at prerun/endprobe.
- RELEASE166 — in flight per brief, listed here PASS rc0:
  `scripts/test-release166.py` PRESENT 15977 B at prerun/turn/endprobe; `RELEASE166-AUDIT.md` PRESENT 30572 B at prerun/endprobe.
- HANGSYNTH140 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth140.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH140-AUDIT.md` ABSENT at prerun/endprobe (root path).
- ASSETS190 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets190.py` ABSENT at prerun/turn/endprobe; `ASSETS190-AUDIT.md` ABSENT at prerun, PRESENT 19786 B at endprobe (landed in-flight after turn).
- TMPIMAGE196 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage196.py` PRESENT 5192 B at prerun/turn/endprobe; `TMPIMAGE196-AUDIT.md` PRESENT 22150 B at prerun/endprobe.
- STOCKSESS34 — in flight per brief, listed here PASS rc0:
  `scripts/test-stocksess34.py` PRESENT 12171 B at prerun/turn/endprobe; `STOCKSESS34-AUDIT.md` PRESENT 14860 B at prerun/endprobe.
- PUSH245 — in flight per brief, not in this run list, state only:
  `scripts/test-push245.py` ABSENT at prerun/endprobe; `PUSH245-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS152/RELEASE166/HANGSYNTH140/ASSETS190/TMPIMAGE196/STOCKSESS34/PUSH245 — state above each (HEALTH184 HEAD start 43511cb63f493157bea60e95539d6c957073e8ad / end 49b2ba07352a89f295970abaac9808fe93c69c1d moved; actual start governs `49b2ba07352a89f295970abaac9808fe93c69c1d` headstart/prerun/turns, `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` endprobe, end re-probed in cleanup log).

## Summary counts

- PASS: 8
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 4 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
9 executed runs, 0 FAIL-STATE among them.
PASS 8 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (4): scripts/test-push247.py, scripts/test-push248.py, scripts/test-hangsynth140.py, scripts/test-assets190.py

## Delta vs HEALTH184 (PASS8/ABSENT4-push246,push247,assets189,tmpimage196)

HEALTH184 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH185 counts:
PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 4, TOTAL: 13. PASS count 8 → 8, FAIL-STATE 0 → 0,
ABSENT 4 → 4, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim: PASS8/ABSENT4-push246,push247,assets189,tmpimage196
Shorthand: PASS8/ABSENT4-push246,push247,assets189,tmpimage196 HEALTH184 → PASS8/ABSENT4-push247,push248,hangsynth140,assets190 HEALTH185.
Full prior: PASS8/FAIL-STATE0/ABSENT4-push246,push247,assets189,tmpimage196
Full now: PASS8/FAIL-STATE0/ABSENT4-push247,push248,hangsynth140,assets190
Compact: PASS8/ABSENT4-push246,push247,assets189,tmpimage196
Compact now: PASS8/ABSENT4-push247,push248,hangsynth140,assets190
Compact absent-only prior: PASS8/ABSENT4-push246,push247,assets189,tmpimage196
Compact absent-only now: PASS8/ABSENT4-push247,push248,hangsynth140,assets190

Overlap PASS→PASS both sweeps (listed slots): `test-health183.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-health184.py` is new here (predecessor harness, PASS here, created HEALTH184, not a listed row HEALTH184).
PASS here, ABSENT HEALTH184 (successor/same slots): `test-tmpimage196.py` PASS rc0 here (ABSENT-SKIP HEALTH184, script PRESENT here).
ABSENT here, PASS HEALTH184 (successor slots): `test-hangsynth140.py` ABSENT here (HANGSYNTH139 `test-hangsynth139.py` PASS HEALTH184); `test-assets190.py` ABSENT here (ASSETS189 `test-assets189.py` ABSENT-SKIP HEALTH184, script PRESENT 6675 B here, audit PRESENT 19433 B here).
ABSENT both sweeps: `test-push247.py` ABSENT-SKIP both sweeps.
PASS successor slots here: `test-release166.py` PASS rc0 here (RELEASE165 `test-release165.py` PASS HEALTH184); `test-status152.py` PASS rc0 here (STATUS151 `test-status151.py` PASS HEALTH184).
Newly listed PASS here: `test-health184.py` (predecessor harness), `test-stocksess34.py`, `test-release166.py` (successor), `test-status152.py` (successor).
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push248.py`, `test-hangsynth140.py` (successor), `test-assets190.py` (successor); `test-push247.py` ABSENT both sweeps.
Not in this run list (in HEALTH184, no claim here): `test-health182.py`,
`test-push246.py`, `test-phoneready33.py`, `test-hangsynth139.py`,
`test-release165.py`, `test-assets189.py`, `test-status151.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
State only for not-listed delta names at prerun/endprobe: `scripts/test-health182.py` PRESENT 4259 B; `HEALTH182-AUDIT.md` PRESENT 20012 B; `scripts/test-push246.py` ABSENT; `PUSH246-AUDIT.md` ABSENT; `scripts/test-phoneready33.py` PRESENT 9536 B; `PHONEREADY33-AUDIT.md` PRESENT 10698 B; `scripts/test-hangsynth139.py` PRESENT 15370 B; `HANGSYNTH139-AUDIT.md` ABSENT (root path); `scripts/test-release165.py` PRESENT 16162 B; `RELEASE165-AUDIT.md` PRESENT 29475 B; `scripts/test-assets189.py` PRESENT 6675 B; `ASSETS189-AUDIT.md` PRESENT 19433 B; `scripts/test-status151.py` PRESENT 17176 B; `STATUS151-AUDIT.md` PRESENT 56646 B.
Substitute in HEALTH184: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 4 ABSENT at turn).

In-flight state changes since HEALTH184: HEAD `49b2ba07352a89f295970abaac9808fe93c69c1d` HEALTH184 end → headstart `49b2ba07352a89f295970abaac9808fe93c69c1d` HEALTH185 headstart/prerun/turns, endprobe `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (moved sweep→endprobe; actual start governs);
STATUS152 successor to STATUS151 PASS HEALTH184 listed slot, PASS rc0 here (audit PRESENT, script PRESENT);
RELEASE166 successor to RELEASE165 PASS HEALTH184, PASS rc0 here;
HANGSYNTH140 successor to HANGSYNTH139 PASS HEALTH184, ABSENT-SKIP here (script ABSENT, audit ABSENT root);
ASSETS190 successor to ASSETS189 ABSENT-SKIP HEALTH184, ABSENT-SKIP here (script ABSENT at turn, audit PRESENT 19786 B at endprobe landed in-flight);
TMPIMAGE196 ABSENT-SKIP HEALTH184, PASS rc0 here (script PRESENT, audit PRESENT);
STOCKSESS34 newly listed PASS rc0 here (`SPEC-CURRENT`);
SHAFIX83 PASS rc0 both sweeps (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH247 ABSENT-SKIP both sweeps; PUSH248 newly listed ABSENT-SKIP here; PUSH245 not in run list here (script ABSENT, audit ABSENT, state only, in-flight per brief);
excluded obsolete exact4 unchanged, not run.
Quoted prior overalls (history only, not this sweep): phoneready33 HEALTH184 `RESULT passes=139 fails=0 scratch_absent=True`; photorec31 HEALTH183 `RESULT passes=80 fails=0 scratch_absent=True`; hangsynth139 HEALTH184 `PASS hangsynth139: chain PASS-L5`.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH184 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health185.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`49b2ba07352a89f295970abaac9808fe93c69c1d`,
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`,
  `43511cb63f493157bea60e95539d6c957073e8ad`,
  `d7cae828732e1e0595b637fa171eeadd80a7375a`,
  `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (4): scripts/test-push247.py, scripts/test-push248.py, scripts/test-hangsynth140.py, scripts/test-assets190.py`,
  `PASS8/ABSENT4-push246,push247,assets189,tmpimage196`, `PASS8/ABSENT4-push247,push248,hangsynth140,assets190`, `PASS8/FAIL-STATE0/ABSENT4-push246,push247,assets189,tmpimage196`,
  `PASS8/FAIL-STATE0/ABSENT4-push247,push248,hangsynth140,assets190`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT passes=139 fails=0 scratch_absent=True`,
  `RESULT passes=80 fails=0 scratch_absent=True`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `PASS hangsynth139: chain PASS-L5`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`,
  `SPEC-CURRENT`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push247.py absent at turn`,
  `ABSENT-SKIP scripts/test-push248.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth140.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets190.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped count PASS: 6->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `ok   seed: flipped CP-PRESENT: NO token rejected`, `PASS`,
  `STATUS152/RELEASE166/HANGSYNTH140/ASSETS190/TMPIMAGE196/STOCKSESS34/PUSH245`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status152.py`,
  `STATUS152-AUDIT.md`, `scripts/test-release166.py`, `RELEASE166-AUDIT.md`,
  `scripts/test-hangsynth140.py`, `HANGSYNTH140-AUDIT.md`,
  `scripts/test-assets190.py`, `ASSETS190-AUDIT.md`,
  `scripts/test-tmpimage196.py`, `TMPIMAGE196-AUDIT.md`,
  `scripts/test-stocksess34.py`, `STOCKSESS34-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push245.py`, `PUSH245-AUDIT.md`,
  `scripts/test-push246.py`, `PUSH246-AUDIT.md`,
  `scripts/test-push247.py`, `PUSH247-AUDIT.md`,
  `scripts/test-push248.py`, `PUSH248-AUDIT.md`,
  `scripts/test-health184.py`, `HEALTH184-AUDIT.md`,
  `scripts/test-health183.py`, `HEALTH183-AUDIT.md`,
  `scripts/test-health182.py`, `HEALTH182-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-phoneready33.py`, `PHONEREADY33-AUDIT.md`,
  `scripts/test-hangsynth139.py`, `HANGSYNTH139-AUDIT.md`,
  `scripts/test-release165.py`, `RELEASE165-AUDIT.md`,
  `scripts/test-assets189.py`, `ASSETS189-AUDIT.md`,
  `scripts/test-status151.py`, `STATUS151-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health185/` with count token
  flipped (`PASS: 8` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health185-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health185-test-health185.py.log`).

## Cleanup

Scratch `tmp/phase-health185/` removed at lane end, verified absent
(`logs/phase-health185-cleanup.log`).
Deliverables only: `HEALTH185-AUDIT.md`, `scripts/test-health185.py`,
`logs/phase-health185-*.log`.
