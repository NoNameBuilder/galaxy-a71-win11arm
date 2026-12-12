# HEALTH187-AUDIT — harness health snapshot #187 (health186, health185, push249, push250, shafix83, photorec32, hangsynth141, release169, assets192, tmpimage199, status154, safety1; 12 listed, 10 executed PASS listed, 0 executed FAIL listed, 2 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH187 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health187/`, removed at end).
Evidence: `logs/phase-health187-*.log`, never staged by this lane.
Counts below are from the single sweep, one logged run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) pre-existing 3673 B, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push249 ABSENT-SKIP at turn,
push250 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep (only class-token lines in
health186/health185 logs quoting the class).
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH187 in-flight state: brief states in-flight
STATUS154/RELEASE169/HANGSYNTH141/ASSETS192/TMPIMAGE199/PHOTOREC32/PUSH246
(HEALTH186 HEAD start ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 / end 80fde4b4462bc844b062c417a60634980ff70c55 moved; actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single logged run, no retry, no edits here).
HEAD headstart/prerun/turns/endprobe `80fde4b4462bc844b062c417a60634980ff70c55` (stable through sweep; moved to `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` after endprobe, before seed; actual start governs).

## HEAD (start/end)

- HEAD start (headstart): `80fde4b4462bc844b062c417a60634980ff70c55`
  (`logs/phase-health187-headstart.log`, `logs/phase-health187-prerun.log`).
- HEAD prerun: `80fde4b4462bc844b062c417a60634980ff70c55`.
- HEAD turns: all 12 listed + substitute at
  `80fde4b4462bc844b062c417a60634980ff70c55` (HEAD-at-turn in each log; stable through sweep).
- HEAD endprobe: `80fde4b4462bc844b062c417a60634980ff70c55`
  (`logs/phase-health187-endprobe.log`, stable through sweep).
- HEAD end: `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (moved after endprobe, before seed; see `logs/phase-health187-seed.log`, `logs/phase-health187-cleanup.log`, `logs/phase-health187-test-health187.py.log`);
  headstart/prerun/turns/endprobe `80fde4b4462bc844b062c417a60634980ff70c55`, seed/cleanup/post-cleanup `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`.
- HEALTH186 HEAD start ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 / end 80fde4b4462bc844b062c417a60634980ff70c55 moved; actual start governs
  (`80fde4b4462bc844b062c417a60634980ff70c55` headstart/prerun/turns/endprobe).
- HEALTH185 HEAD start 49b2ba07352a89f295970abaac9808fe93c69c1d / end ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 quoted for delta history.
- HEALTH186 HEAD `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` quoted for delta history.
- ABSENT-SKIP: 2 at turn — `scripts/test-push249.py`,
  `scripts/test-push250.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health187-test-shafix71-substitute.log`).
  `scripts/test-push249.py` ABSENT at prerun/turn/endprobe; `PUSH249-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push250.py` ABSENT at prerun/turn/endprobe; `PUSH250-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-photorec32.py` PRESENT 7383 B at prerun/turn/endprobe; `PHOTOREC32-AUDIT.md` PRESENT 12253 B at prerun/endprobe;
  `scripts/test-hangsynth141.py` PRESENT 13192 B at prerun/turn/endprobe; `HANGSYNTH141-AUDIT.md` ABSENT at prerun/endprobe (root path);
  `scripts/test-release169.py` PRESENT 15834 B at prerun/turn/endprobe; `RELEASE169-AUDIT.md` PRESENT 29989 B at prerun/endprobe;
  `scripts/test-status154.py` PRESENT 16463 B at prerun/turn/endprobe; `STATUS154-AUDIT.md` PRESENT 54695 B at prerun/endprobe;
  `scripts/test-assets192.py` PRESENT 7632 B at prerun/turn/endprobe; `ASSETS192-AUDIT.md` PRESENT 21850 B at prerun/endprobe;
  `scripts/test-tmpimage199.py` PRESENT 5521 B at prerun/turn/endprobe; `TMPIMAGE199-AUDIT.md` PRESENT 22768 B at prerun/endprobe;
  `scripts/test-push246.py` PRESENT 10557 B at prerun/endprobe; `PUSH246-AUDIT.md` PRESENT 4323 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 2 ABSENT-SKIP at turn, 1 substitute extra; 11 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health186.py | 0 | (none) | logs/phase-health187-test-health186.py.log |
 | scripts/test-health185.py | 0 | (none) | logs/phase-health187-test-health185.py.log |
 | scripts/test-push249.py | ABSENT-SKIP | (none) | logs/phase-health187-test-push249.py.log |
 | scripts/test-push250.py | ABSENT-SKIP | (none) | logs/phase-health187-test-push250.py.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health187-test-shafix83.py.log |
 | scripts/test-photorec32.py | 0 | (none) | logs/phase-health187-test-photorec32.py.log |
 | scripts/test-hangsynth141.py | 0 | (none) | logs/phase-health187-test-hangsynth141.py.log |
 | scripts/test-release169.py | 0 | (none) | logs/phase-health187-test-release169.py.log |
 | scripts/test-assets192.py | 0 | (none) | logs/phase-health187-test-assets192.py.log |
 | scripts/test-tmpimage199.py | 0 | (none) | logs/phase-health187-test-tmpimage199.py.log |
 | scripts/test-status154.py | 0 | (none) | logs/phase-health187-test-status154.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health187-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health187-test-shafix71-substitute.log |

Per-log overall lines: health186 `PASS`;
health185 `PASS`;
push249 `ABSENT-SKIP scripts/test-push249.py absent at turn`;
push250 `ABSENT-SKIP scripts/test-push250.py absent at turn`;
shafix83 `PASS`;
photorec32 `OVERALL PASS`;
hangsynth141 `PASS hangsynth141: chain PASS-L5, STOCKSESS34+PITGATE31 folded (DELTA-ROWS 2) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed`;
release169 `RESULT PASS`;
assets192 `RESULT PASS`;
tmpimage199 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status154 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push249/push250 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one logged run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push249/push250 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 2 — `scripts/test-push249.py`, `scripts/test-push250.py` absent at turn.
- `scripts/test-health186.py` — PASS rc0: script PRESENT 4770 B; `HEALTH186-AUDIT.md` PRESENT 22523 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->3 rejected`.
- `scripts/test-health185.py` — PASS rc0: script PRESENT 4889 B; `HEALTH185-AUDIT.md` PRESENT 22495 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 8->3 rejected`.
- `scripts/test-push249.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH249-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push250.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH250-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-photorec32.py` — PASS rc0: script PRESENT 7383 B at prerun/turn/endprobe; `PHOTOREC32-AUDIT.md` PRESENT 12253 B at prerun/endprobe; `OVERALL PASS`; `RESULT passes=86 fails=0 scratch_absent=True`.
- `scripts/test-hangsynth141.py` — PASS rc0: script PRESENT 13192 B at prerun/turn/endprobe; `HANGSYNTH141-AUDIT.md` ABSENT at prerun/endprobe (root path); `PASS hangsynth141: chain PASS-L5, STOCKSESS34+PITGATE31 folded (DELTA-ROWS 2) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed`.
- `scripts/test-release169.py` — PASS rc0: script PRESENT 15834 B at prerun/turn/endprobe; `RELEASE169-AUDIT.md` PRESENT 29989 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-assets192.py` — PASS rc0: script PRESENT 7632 B at prerun/turn/endprobe; `ASSETS192-AUDIT.md` PRESENT 21850 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-tmpimage199.py` — PASS rc0: script PRESENT 5521 B at prerun/turn/endprobe; `TMPIMAGE199-AUDIT.md` PRESENT 22768 B at prerun/endprobe; `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status154.py` — PASS rc0: script PRESENT 16463 B at prerun/turn/endprobe; `STATUS154-AUDIT.md` PRESENT 54695 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS154 — in flight per brief, listed here PASS rc0:
  `scripts/test-status154.py` PRESENT 16463 B at prerun/turn/endprobe; `STATUS154-AUDIT.md` PRESENT 54695 B at prerun/endprobe.
- RELEASE169 — in flight per brief, listed here PASS rc0:
  `scripts/test-release169.py` PRESENT 15834 B at prerun/turn/endprobe; `RELEASE169-AUDIT.md` PRESENT 29989 B at prerun/endprobe.
- HANGSYNTH141 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth141.py` PRESENT 13192 B at prerun/turn/endprobe; `HANGSYNTH141-AUDIT.md` ABSENT at prerun/endprobe (root path).
- ASSETS192 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets192.py` PRESENT 7632 B at prerun/turn/endprobe; `ASSETS192-AUDIT.md` PRESENT 21850 B at prerun/endprobe.
- TMPIMAGE199 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage199.py` PRESENT 5521 B at prerun/turn/endprobe; `TMPIMAGE199-AUDIT.md` PRESENT 22768 B at prerun/endprobe.
- PHOTOREC32 — in flight per brief, listed here PASS rc0:
  `scripts/test-photorec32.py` PRESENT 7383 B at prerun/turn/endprobe; `PHOTOREC32-AUDIT.md` PRESENT 12253 B at prerun/endprobe.
- PUSH246 — in flight per brief, not in this run list, state only:
  `scripts/test-push246.py` PRESENT 10557 B at prerun/endprobe; `PUSH246-AUDIT.md` PRESENT 4323 B at prerun/endprobe.

In-flight set per brief: STATUS154/RELEASE169/HANGSYNTH141/ASSETS192/TMPIMAGE199/PHOTOREC32/PUSH246 — state above each (HEALTH186 HEAD start ceb62d36a35f3e13f57d17ab534cae2bcde97ac4 / end 80fde4b4462bc844b062c417a60634980ff70c55 moved; actual start governs `80fde4b4462bc844b062c417a60634980ff70c55` headstart/prerun/turns/endprobe, end re-probed in cleanup log).

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 12 listed (10 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 2 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
11 executed runs, 0 FAIL-STATE among them.
PASS 10 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (2): scripts/test-push249.py, scripts/test-push250.py

## Delta vs HEALTH186 (PASS7/ABSENT5-push248,push249,devsess34,assets191,tmpimage198)

HEALTH186 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH187 counts:
PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 2, TOTAL: 13. PASS count 7 → 10, FAIL-STATE 0 → 0,
ABSENT 5 → 2, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim: PASS7/ABSENT5-push248,push249,devsess34,assets191,tmpimage198
Shorthand: PASS7/ABSENT5-push248,push249,devsess34,assets191,tmpimage198 HEALTH186 → PASS10/ABSENT2-push249,push250 HEALTH187.
Full prior: PASS7/FAIL-STATE0/ABSENT5-push248,push249,devsess34,assets191,tmpimage198
Full now: PASS10/FAIL-STATE0/ABSENT2-push249,push250
Compact: PASS7/ABSENT5-push248,push249,devsess34,assets191,tmpimage198
Compact now: PASS10/ABSENT2-push249,push250
Compact absent-only prior: PASS7/ABSENT5-push248,push249,devsess34,assets191,tmpimage198
Compact absent-only now: PASS10/ABSENT2-push249,push250

Overlap PASS→PASS both sweeps (listed slots): `test-health185.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-health186.py` is new here (predecessor harness, PASS here, created HEALTH186, not a listed row HEALTH186).
PASS here, ABSENT HEALTH186 (successor slots): `test-assets192.py` PASS rc0 here (ASSETS191 `test-assets191.py` ABSENT-SKIP HEALTH186, script PRESENT 7030 B here, audit PRESENT 20374 B here); `test-tmpimage199.py` PASS rc0 here (TMPIMAGE198 `test-tmpimage198.py` ABSENT-SKIP HEALTH186, script PRESENT 5408 B here, audit PRESENT 22487 B here).
ABSENT here, PASS HEALTH186 (successor slots): (none)
ABSENT both sweeps: `test-push249.py` ABSENT-SKIP both sweeps.
PASS successor slots here: `test-release169.py` PASS rc0 here (RELEASE167 `test-release167.py` PASS HEALTH186); `test-status154.py` PASS rc0 here (STATUS153 `test-status153.py` PASS HEALTH186); `test-hangsynth141.py` PASS rc0 here (HANGSYNTH140 `test-hangsynth140.py` PASS HEALTH186).
Newly listed PASS here: `test-health186.py` (predecessor harness), `test-photorec32.py`, `test-hangsynth141.py` (successor), `test-release169.py` (successor), `test-assets192.py` (successor), `test-tmpimage199.py` (successor), `test-status154.py` (successor).
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push250.py` (successor); `test-push249.py` ABSENT both sweeps.
Not in this run list (in HEALTH186, no claim here): `test-health184.py`,
`test-push248.py`, `test-devsess34.py`, `test-hangsynth140.py`,
`test-release167.py`, `test-assets191.py`, `test-tmpimage198.py`,
`test-status153.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
State only for not-listed delta names at prerun: `scripts/test-health184.py` PRESENT 4500 B; `HEALTH184-AUDIT.md` PRESENT 21358 B; `scripts/test-push248.py` ABSENT; `PUSH248-AUDIT.md` ABSENT; `scripts/test-devsess34.py` PRESENT 6959 B; `DEVSESS34-AUDIT.md` PRESENT 19588 B; `scripts/test-hangsynth140.py` PRESENT 13917 B; `HANGSYNTH140-AUDIT.md` ABSENT; `scripts/test-release167.py` PRESENT 15962 B; `RELEASE167-AUDIT.md` PRESENT 30526 B; `scripts/test-assets191.py` PRESENT 7030 B; `ASSETS191-AUDIT.md` PRESENT 20374 B; `scripts/test-tmpimage198.py` PRESENT 5408 B; `TMPIMAGE198-AUDIT.md` PRESENT 22487 B; `scripts/test-status153.py` PRESENT 15630 B; `STATUS153-AUDIT.md` PRESENT 51324 B.
Substitute in HEALTH186: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 2 ABSENT at turn).

In-flight state changes since HEALTH186: HEAD `80fde4b4462bc844b062c417a60634980ff70c55` HEALTH186 end → headstart `80fde4b4462bc844b062c417a60634980ff70c55` HEALTH187 headstart/prerun/turns/endprobe (stable through sweep, moved to `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` after endprobe before seed; actual start governs);
STATUS154 successor to STATUS153 PASS HEALTH186 listed slot, PASS rc0 here (audit PRESENT, script PRESENT);
RELEASE169 successor to RELEASE167 PASS HEALTH186, PASS rc0 here;
HANGSYNTH141 successor to HANGSYNTH140 PASS HEALTH186, PASS rc0 here (script PRESENT 13192 B, audit ABSENT root);
ASSETS192 successor to ASSETS191 ABSENT-SKIP HEALTH186, PASS rc0 here (script PRESENT 7632 B, audit PRESENT 21850 B);
TMPIMAGE199 successor to TMPIMAGE198 ABSENT-SKIP HEALTH186, PASS rc0 here (script PRESENT 5521 B, audit PRESENT 22768 B);
PHOTOREC32 newly listed PASS rc0 here (script PRESENT 7383 B, audit PRESENT 12253 B);
SHAFIX83 PASS rc0 both sweeps (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH249 ABSENT-SKIP both sweeps; PUSH250 newly listed ABSENT-SKIP here; PUSH246 not in run list here (script PRESENT 10557 B, audit PRESENT 4323 B, state only, in-flight per brief);
excluded obsolete exact4 unchanged, not run.
Quoted prior overalls (history only, not this sweep): hangsynth140 HEALTH186 `PASS hangsynth140: chain PASS-L5, PHONEREADY33+STOCKREADY36 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed`; hangsynth139 HEALTH184 `PASS hangsynth139: chain PASS-L5`.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH186 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health187.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`80fde4b4462bc844b062c417a60634980ff70c55`,
  `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`,
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`,
  `49b2ba07352a89f295970abaac9808fe93c69c1d`,
  `43511cb63f493157bea60e95539d6c957073e8ad`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (2): scripts/test-push249.py, scripts/test-push250.py`,
  `PASS7/ABSENT5-push248,push249,devsess34,assets191,tmpimage198`, `PASS10/ABSENT2-push249,push250`, `PASS7/FAIL-STATE0/ABSENT5-push248,push249,devsess34,assets191,tmpimage198`,
  `PASS10/FAIL-STATE0/ABSENT2-push249,push250`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT passes=86 fails=0 scratch_absent=True`,
  `PASS hangsynth141: chain PASS-L5, STOCKSESS34+PITGATE31 folded (DELTA-ROWS 2) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed`,
  `PASS hangsynth140: chain PASS-L5, PHONEREADY33+STOCKREADY36 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed`,
  `PASS hangsynth139: chain PASS-L5`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `SPEC-CURRENT`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push249.py absent at turn`,
  `ABSENT-SKIP scripts/test-push250.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 10->3 rejected`, `ok   seed: flipped count PASS: 10->3 rejected`, `ok   seed: flipped count PASS: 7->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  `STATUS154/RELEASE169/HANGSYNTH141/ASSETS192/TMPIMAGE199/PHOTOREC32/PUSH246`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status154.py`,
  `STATUS154-AUDIT.md`, `scripts/test-release169.py`, `RELEASE169-AUDIT.md`,
  `scripts/test-hangsynth141.py`, `HANGSYNTH141-AUDIT.md`,
  `scripts/test-assets192.py`, `ASSETS192-AUDIT.md`,
  `scripts/test-tmpimage199.py`, `TMPIMAGE199-AUDIT.md`,
  `scripts/test-photorec32.py`, `PHOTOREC32-AUDIT.md`,
  `scripts/test-devsess34.py`, `DEVSESS34-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push246.py`, `PUSH246-AUDIT.md`,
  `scripts/test-push247.py`, `PUSH247-AUDIT.md`,
  `scripts/test-push248.py`, `PUSH248-AUDIT.md`,
  `scripts/test-push249.py`, `PUSH249-AUDIT.md`,
  `scripts/test-push250.py`, `PUSH250-AUDIT.md`,
  `scripts/test-health186.py`, `HEALTH186-AUDIT.md`,
  `scripts/test-health185.py`, `HEALTH185-AUDIT.md`,
  `scripts/test-health184.py`, `HEALTH184-AUDIT.md`,
  `scripts/test-hangsynth140.py`, `HANGSYNTH140-AUDIT.md`,
  `scripts/test-release167.py`, `RELEASE167-AUDIT.md`,
  `scripts/test-assets191.py`, `ASSETS191-AUDIT.md`,
  `scripts/test-tmpimage198.py`, `TMPIMAGE198-AUDIT.md`,
  `scripts/test-status153.py`, `STATUS153-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health187/` with count token
  flipped (`PASS: 10` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health187-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health187-test-health187.py.log`).

## Cleanup

Scratch `tmp/phase-health187/` removed at lane end, verified absent
(`logs/phase-health187-cleanup.log`).
Deliverables only: `HEALTH187-AUDIT.md`, `scripts/test-health187.py`,
`logs/phase-health187-*.log`.
