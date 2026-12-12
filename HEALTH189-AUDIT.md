# HEALTH189-AUDIT — harness health snapshot #189 (health188, health187, push250, push251, shafix83, stockready37, hangsynth142, release171, assets194, tmpimage201, status156, safety1; 12 listed, 9 executed PASS listed, 0 executed FAIL listed, 3 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH189 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health189/`, removed at end).
Evidence: `logs/phase-health189-*.log`, never staged by this lane.
Counts below are from the single sweep, one logged run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) pre-existing 3673 B, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push250 ABSENT-SKIP at turn,
push251 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep (only class-token lines in
health188/health187 logs quoting the class).
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH189 in-flight state: brief states in-flight
STATUS156/RELEASE171/HANGSYNTH142/ASSETS194/TMPIMAGE201/STOCKREADY37/PUSH248
(HEALTH188 HEAD eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef stable; actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single logged run, no retry, no edits here).
HEAD headstart/prerun/turns/endprobe `36925baae5644921d928475fb7de253ab37776fd` (stable through sweep; actual start governs).

## HEAD (start/end)

- HEAD start (headstart): `36925baae5644921d928475fb7de253ab37776fd`
  (`logs/phase-health189-headstart.log`, `logs/phase-health189-prerun.log`).
- HEAD prerun: `36925baae5644921d928475fb7de253ab37776fd`.
- HEAD turns: all 12 listed + substitute at
  `36925baae5644921d928475fb7de253ab37776fd` (HEAD-at-turn in each log; stable through sweep).
- HEAD endprobe: `36925baae5644921d928475fb7de253ab37776fd`
  (`logs/phase-health189-endprobe.log`, stable through sweep).
- HEAD end: `36925baae5644921d928475fb7de253ab37776fd` (see `logs/phase-health189-seed.log`, `logs/phase-health189-cleanup.log`, `logs/phase-health189-test-health189.py.log`);
  headstart/prerun/turns/endprobe/end `36925baae5644921d928475fb7de253ab37776fd`.
- HEALTH188 HEAD eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef stable (quoted; actual start governs
  `36925baae5644921d928475fb7de253ab37776fd` headstart/prerun/turns/endprobe).
- HEALTH187 HEAD start 80fde4b4462bc844b062c417a60634980ff70c55 / end eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef quoted for delta history.
- HEALTH186 HEAD start ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 / end 80fde4b4462bc844b062c417a60634980ff70c55 quoted for delta history.
- `43511cb63f493157bea60e95539d6c957073e8ad` quoted for delta history.
- ABSENT-SKIP: 3 at turn — `scripts/test-push250.py`,
  `scripts/test-push251.py`, `scripts/test-status156.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health189-test-shafix71-substitute.log`).
  `scripts/test-push250.py` ABSENT at prerun/turn/endprobe; `PUSH250-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push251.py` ABSENT at prerun/turn/endprobe; `PUSH251-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-stockready37.py` PRESENT 9759 B at prerun/turn/endprobe; `STOCKREADY37-AUDIT.md` PRESENT 11402 B at prerun/endprobe;
  `scripts/test-hangsynth142.py` PRESENT 12555 B at prerun/turn/endprobe; `HANGSYNTH142-AUDIT.md` ABSENT at prerun/endprobe (root path);
  `scripts/test-release171.py` PRESENT 16014 B at prerun/turn/endprobe; `RELEASE171-AUDIT.md` PRESENT 30682 B at prerun/endprobe;
  `scripts/test-status156.py` ABSENT at prerun/turn/endprobe; `STATUS156-AUDIT.md` ABSENT at prerun, PRESENT 60234 B at endprobe;
  `scripts/test-assets194.py` PRESENT 6936 B at prerun/turn/endprobe; `ASSETS194-AUDIT.md` PRESENT 21055 B at prerun/endprobe;
  `scripts/test-tmpimage201.py` PRESENT 5587 B at prerun/turn/endprobe; `TMPIMAGE201-AUDIT.md` PRESENT 23100 B at prerun/endprobe;
  `scripts/test-push248.py` PRESENT 10575 B at prerun/endprobe; `PUSH248-AUDIT.md` PRESENT 4507 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn, 1 substitute extra; 10 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health188.py | 0 | (none) | logs/phase-health189-test-health188.py.log |
 | scripts/test-health187.py | 0 | (none) | logs/phase-health189-test-health187.py.log |
 | scripts/test-push250.py | ABSENT-SKIP | (none) | logs/phase-health189-test-push250.py.log |
 | scripts/test-push251.py | ABSENT-SKIP | (none) | logs/phase-health189-test-push251.py.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health189-test-shafix83.py.log |
 | scripts/test-stockready37.py | 0 | (none) | logs/phase-health189-test-stockready37.py.log |
 | scripts/test-hangsynth142.py | 0 | (none) | logs/phase-health189-test-hangsynth142.py.log |
 | scripts/test-release171.py | 0 | (none) | logs/phase-health189-test-release171.py.log |
 | scripts/test-assets194.py | 0 | (none) | logs/phase-health189-test-assets194.py.log |
 | scripts/test-tmpimage201.py | 0 | (none) | logs/phase-health189-test-tmpimage201.py.log |
 | scripts/test-status156.py | ABSENT-SKIP | (none) | logs/phase-health189-test-status156.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health189-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health189-test-shafix71-substitute.log |

Per-log overall lines: health188 `PASS`;
health187 `PASS`;
push250 `ABSENT-SKIP scripts/test-push250.py absent at turn`;
push251 `ABSENT-SKIP scripts/test-push251.py absent at turn`;
shafix83 `PASS`;
stockready37 `PASS`;
hangsynth142 `PASS hangsynth142: chain PASS-L5, DEVSESS34 folded (DELTA-ROWS 1) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed`;
release171 `RESULT PASS`;
assets194 `RESULT PASS`;
tmpimage201 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status156 `ABSENT-SKIP scripts/test-status156.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push250/push251 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one logged run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push250/push251 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 3 — `scripts/test-push250.py`, `scripts/test-push251.py`, `scripts/test-status156.py` absent at turn.
- `scripts/test-health188.py` — PASS rc0: script PRESENT 5301 B; `HEALTH188-AUDIT.md` PRESENT 22955 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 8->3 rejected`.
- `scripts/test-health187.py` — PASS rc0: script PRESENT 5026 B; `HEALTH187-AUDIT.md` PRESENT 22665 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 10->3 rejected`.
- `scripts/test-push250.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH250-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push251.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH251-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-stockready37.py` — PASS rc0: script PRESENT 9759 B at prerun/turn/endprobe; `STOCKREADY37-AUDIT.md` PRESENT 11402 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
- `scripts/test-hangsynth142.py` — PASS rc0: script PRESENT 12555 B at prerun/turn/endprobe; `HANGSYNTH142-AUDIT.md` ABSENT at prerun/endprobe (root path); `PASS hangsynth142: chain PASS-L5, DEVSESS34 folded (DELTA-ROWS 1) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed`.
- `scripts/test-release171.py` — PASS rc0: script PRESENT 16014 B at prerun/turn/endprobe; `RELEASE171-AUDIT.md` PRESENT 30682 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-assets194.py` — PASS rc0: script PRESENT 6936 B at prerun/turn/endprobe; `ASSETS194-AUDIT.md` PRESENT 21055 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-tmpimage201.py` — PASS rc0: script PRESENT 5587 B at prerun/turn/endprobe; `TMPIMAGE201-AUDIT.md` PRESENT 23100 B at prerun/endprobe; `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status156.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS156-AUDIT.md` ABSENT at prerun, PRESENT 60234 B at endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS156 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status156.py` ABSENT at prerun/turn/endprobe; `STATUS156-AUDIT.md` ABSENT at prerun, PRESENT 60234 B at endprobe.
- RELEASE171 — in flight per brief, listed here PASS rc0:
  `scripts/test-release171.py` PRESENT 16014 B at prerun/turn/endprobe; `RELEASE171-AUDIT.md` PRESENT 30682 B at prerun/endprobe.
- HANGSYNTH142 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth142.py` PRESENT 12555 B at prerun/turn/endprobe; `HANGSYNTH142-AUDIT.md` ABSENT at prerun/endprobe (root path).
- ASSETS194 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets194.py` PRESENT 6936 B at prerun/turn/endprobe; `ASSETS194-AUDIT.md` PRESENT 21055 B at prerun/endprobe.
- TMPIMAGE201 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage201.py` PRESENT 5587 B at prerun/turn/endprobe; `TMPIMAGE201-AUDIT.md` PRESENT 23100 B at prerun/endprobe.
- STOCKREADY37 — in flight per brief, listed here PASS rc0:
  `scripts/test-stockready37.py` PRESENT 9759 B at prerun/turn/endprobe; `STOCKREADY37-AUDIT.md` PRESENT 11402 B at prerun/endprobe.
- PUSH248 — in flight per brief, not in this run list, state only:
  `scripts/test-push248.py` PRESENT 10575 B at prerun/endprobe; `PUSH248-AUDIT.md` PRESENT 4507 B at prerun/endprobe.

In-flight set per brief: STATUS156/RELEASE171/HANGSYNTH142/ASSETS194/TMPIMAGE201/STOCKREADY37/PUSH248 — state above each (HEALTH188 HEAD eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef stable quoted; actual start governs `36925baae5644921d928475fb7de253ab37776fd` headstart/prerun/turns/endprobe, end re-probed in cleanup log).

## Summary counts

- PASS: 9
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 3 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
10 executed runs, 0 FAIL-STATE among them.
PASS 9 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (3): scripts/test-push250.py, scripts/test-push251.py, scripts/test-status156.py

## Delta vs HEALTH188 (PASS8/ABSENT4-push249,push250,hangsynth142,status155)

HEALTH188 counts: PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13. HEALTH189 counts:
PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 3, TOTAL: 13. PASS count 8 → 9, FAIL-STATE 0 → 0,
ABSENT 4 → 3, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim: PASS8/ABSENT4-push249,push250,hangsynth142,status155
Shorthand: PASS8/ABSENT4-push249,push250,hangsynth142,status155 HEALTH188 → PASS9/ABSENT3-push250,push251,status156 HEALTH189.
Full prior: PASS8/FAIL-STATE0/ABSENT4-push249,push250,hangsynth142,status155
Full now: PASS9/FAIL-STATE0/ABSENT3-push250,push251,status156
Compact: PASS8/ABSENT4-push249,push250,hangsynth142,status155
Compact now: PASS9/ABSENT3-push250,push251,status156
Compact absent-only prior: PASS8/ABSENT4-push249,push250,hangsynth142,status155
Compact absent-only now: PASS9/ABSENT3-push250,push251,status156

Overlap PASS→PASS both sweeps (listed slots): `test-shafix83.py`, `test-safety1.py`, `test-health187.py` PASS both sweeps; `test-health188.py` is new here (predecessor harness, PASS here, created HEALTH188, not a listed row HEALTH188).
PASS successor slots here: `test-release171.py` PASS rc0 here (RELEASE170 `test-release170.py` PASS HEALTH188); `test-assets194.py` PASS rc0 here (ASSETS193 `test-assets193.py` PASS HEALTH188); `test-tmpimage201.py` PASS rc0 here (TMPIMAGE200 `test-tmpimage200.py` PASS HEALTH188).
ABSENT→PASS here: `test-hangsynth142.py` PASS rc0 here (ABSENT-SKIP HEALTH188, script now PRESENT 12555 B, audit ABSENT root).
ABSENT here, successor slot PASS HEALTH188: `test-status156.py` ABSENT-SKIP here (STATUS155 `test-status155.py` ABSENT HEALTH188 too, script PRESENT 16232 B here state-only, STATUS156 audit PRESENT 60234 B at endprobe).
ABSENT both sweeps: `test-push250.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health188.py` (predecessor harness), `test-stockready37.py`, `test-hangsynth142.py`, `test-release171.py` (successor), `test-assets194.py` (successor), `test-tmpimage201.py` (successor).
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push251.py`; `test-status156.py` (successor); `test-push250.py` ABSENT both sweeps.
Not in this run list (in HEALTH188, no claim here): `test-health186.py`,
`test-phoneready34.py`, `test-push249.py`,
`test-release170.py`, `test-assets193.py`, `test-tmpimage200.py`,
`test-status155.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
State only for not-listed delta names at prerun: `scripts/test-health186.py` PRESENT 4770 B; `HEALTH186-AUDIT.md` PRESENT 22523 B; `scripts/test-phoneready34.py` PRESENT 9586 B; `PHONEREADY34-AUDIT.md` PRESENT 10640 B; `scripts/test-push249.py` ABSENT; `PUSH249-AUDIT.md` ABSENT; `scripts/test-release170.py` PRESENT 15912 B; `RELEASE170-AUDIT.md` PRESENT 30328 B; `scripts/test-assets193.py` PRESENT 8088 B; `ASSETS193-AUDIT.md` PRESENT 23221 B; `scripts/test-tmpimage200.py` PRESENT 5441 B; `TMPIMAGE200-AUDIT.md` PRESENT 23003 B; `scripts/test-status155.py` PRESENT 16232 B; `STATUS155-AUDIT.md` PRESENT 53863 B; `scripts/test-push247.py` PRESENT 10563 B; `PUSH247-AUDIT.md` PRESENT 4495 B.
Substitute in HEALTH188: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 3 ABSENT at turn).

In-flight state changes since HEALTH188: HEAD `36925baae5644921d928475fb7de253ab37776fd` HEALTH189 headstart/prerun/turns/endprobe (HEALTH188 end eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef stable quoted; actual start governs);
STATUS156 successor to STATUS155 ABSENT HEALTH188 listed slot, ABSENT-SKIP here (script ABSENT, audit PRESENT 60234 B at endprobe);
RELEASE171 successor to RELEASE170 PASS HEALTH188, PASS rc0 here;
HANGSYNTH142 ABSENT HEALTH188, PASS rc0 here (script PRESENT 12555 B, audit ABSENT root);
ASSETS194 successor to ASSETS193 PASS HEALTH188, PASS rc0 here (script PRESENT 6936 B, audit PRESENT 21055 B);
TMPIMAGE201 successor to TMPIMAGE200 PASS HEALTH188, PASS rc0 here (script PRESENT 5587 B, audit PRESENT 23100 B);
STOCKREADY37 newly listed PASS rc0 here (script PRESENT 9759 B, audit PRESENT 11402 B);
SHAFIX83 PASS rc0 both sweeps (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH250 ABSENT-SKIP both sweeps; PUSH251 newly listed ABSENT-SKIP here; PUSH248 not in run list here (script PRESENT 10575 B, audit PRESENT 4507 B, state only, in-flight per brief);
excluded obsolete exact4 unchanged, not run.
Quoted prior overalls (history only, not this sweep): hangsynth141 HEALTH187 `PASS hangsynth141: chain PASS-L5, STOCKSESS34+PITGATE31 folded (DELTA-ROWS 2) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed`; hangsynth140 HEALTH186 `PASS hangsynth140: chain PASS-L5, PHONEREADY33+STOCKREADY36 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed`.
Quoted prior tmpimage200 HEALTH188 `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356`.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH188 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health189.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`36925baae5644921d928475fb7de253ab37776fd`,
  `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`,
  `80fde4b4462bc844b062c417a60634980ff70c55`,
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`,
  `43511cb63f493157bea60e95539d6c957073e8ad`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (3): scripts/test-push250.py, scripts/test-push251.py, scripts/test-status156.py`,
  `PASS8/ABSENT4-push249,push250,hangsynth142,status155`, `PASS9/ABSENT3-push250,push251,status156`, `PASS8/FAIL-STATE0/ABSENT4-push249,push250,hangsynth142,status155`,
  `PASS9/FAIL-STATE0/ABSENT3-push250,push251,status156`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `PASS hangsynth142: chain PASS-L5, DEVSESS34 folded (DELTA-ROWS 1) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed`,
  `PASS hangsynth141: chain PASS-L5, STOCKSESS34+PITGATE31 folded (DELTA-ROWS 2) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356`,
  `SPEC-CURRENT`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push250.py absent at turn`,
  `ABSENT-SKIP scripts/test-push251.py absent at turn`,
  `ABSENT-SKIP scripts/test-status156.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped count PASS: 10->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`, `PASS`,
  `STATUS156/RELEASE171/HANGSYNTH142/ASSETS194/TMPIMAGE201/STOCKREADY37/PUSH248`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status156.py`,
  `STATUS156-AUDIT.md`, `scripts/test-release171.py`, `RELEASE171-AUDIT.md`,
  `scripts/test-hangsynth142.py`, `HANGSYNTH142-AUDIT.md`,
  `scripts/test-assets194.py`, `ASSETS194-AUDIT.md`,
  `scripts/test-tmpimage201.py`, `TMPIMAGE201-AUDIT.md`,
  `scripts/test-stockready37.py`, `STOCKREADY37-AUDIT.md`,
  `scripts/test-push248.py`, `PUSH248-AUDIT.md`,
  `scripts/test-health188.py`, `HEALTH188-AUDIT.md`,
  `scripts/test-health187.py`, `HEALTH187-AUDIT.md`,
  `scripts/test-health186.py`, `HEALTH186-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push250.py`, `PUSH250-AUDIT.md`,
  `scripts/test-push251.py`, `PUSH251-AUDIT.md`,
  `scripts/test-phoneready34.py`, `PHONEREADY34-AUDIT.md`,
  `scripts/test-push249.py`, `PUSH249-AUDIT.md`,
  `scripts/test-push247.py`, `PUSH247-AUDIT.md`,
  `scripts/test-release170.py`, `RELEASE170-AUDIT.md`,
  `scripts/test-assets193.py`, `ASSETS193-AUDIT.md`,
  `scripts/test-tmpimage200.py`, `TMPIMAGE200-AUDIT.md`,
  `scripts/test-status155.py`, `STATUS155-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health189/` with count token
  flipped (`PASS: 9` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health189-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health189-test-health189.py.log`).

## Cleanup

Scratch `tmp/phase-health189/` removed at lane end, verified absent
(`logs/phase-health189-cleanup.log`).
Deliverables only: `HEALTH189-AUDIT.md`, `scripts/test-health189.py`,
`logs/phase-health189-*.log`.
