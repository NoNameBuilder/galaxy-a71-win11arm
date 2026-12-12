# HEALTH191-AUDIT — harness health snapshot #191 (health190, health189, push252, push253, shafix83, devsess35, hangsynth144, release173, assets197, tmpimage203, status158, safety1; 12 listed, 9 executed PASS listed, 0 executed FAIL listed, 3 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH191 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health191/`, removed at end).
Evidence: `logs/phase-health191-*.log`, never staged by this lane.
Counts below are from the single sweep, one logged run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) pre-existing 3673 B, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push252 ABSENT-SKIP at turn,
push253 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep (only class-token lines in
health190/health189 logs quoting the class).
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH191 in-flight state: brief states in-flight
STATUS158/RELEASE173/HANGSYNTH144/ASSETS197/TMPIMAGE203/DEVSESS35/PUSH250
(HEALTH190 HEAD 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b stable quoted; actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single logged run, no retry, no edits here).
HEAD headstart/prerun/turns/endprobe `9e44f179874847c369589714d11e4745a37d5726` (stable through sweep; actual start governs).

## HEAD (start/end)

- HEAD start (headstart): `9e44f179874847c369589714d11e4745a37d5726`
  (`logs/phase-health191-headstart.log`, `logs/phase-health191-prerun.log`).
- HEAD pre-sweep probe (before headstart log): `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`;
  HEAD moved to `9e44f179874847c369589714d11e4745a37d5726` before headstart,
  stable headstart/prerun/turns/endprobe thereafter.
- HEAD prerun: `9e44f179874847c369589714d11e4745a37d5726`.
- HEAD turns: all 12 listed + substitute at
  `9e44f179874847c369589714d11e4745a37d5726` (HEAD-at-turn in each log; stable through sweep).
- HEAD endprobe: `9e44f179874847c369589714d11e4745a37d5726`
  (`logs/phase-health191-endprobe.log`, stable through sweep).
- HEAD end: `9e44f179874847c369589714d11e4745a37d5726` (see `logs/phase-health191-seed.log`, `logs/phase-health191-cleanup.log`, `logs/phase-health191-test-health191.py.log`);
  headstart/prerun/turns/endprobe/end `9e44f179874847c369589714d11e4745a37d5726`.
- HEALTH190 HEAD 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b stable quoted (HEAD start/end that sweep; actual start here headstart `9e44f179874847c369589714d11e4745a37d5726`).
- HEALTH189 HEAD start 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b / end 36925baae5644921d928475fb7de253ab37776fd quoted for delta history (HEALTH190 headstart was 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b).
- HEALTH188 HEAD start eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef / end 36925baae5644921d928475fb7de253ab37776fd quoted for delta history.
- HEALTH187 HEAD start 80fde4b4462bc844b062c417a60634980ff70c55 / end eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef quoted for delta history.
- `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` quoted for delta history.
- `43511cb63f493157bea60e95539d6c957073e8ad` quoted for delta history.
- ABSENT-SKIP: 3 at turn — `scripts/test-push252.py`,
  `scripts/test-push253.py`, `scripts/test-status158.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health191-test-shafix71-substitute.log`).
  `scripts/test-push252.py` ABSENT at prerun/turn/endprobe; `PUSH252-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push253.py` ABSENT at prerun/turn/endprobe; `PUSH253-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release173.py` PRESENT 16166 B at prerun/turn/endprobe; `RELEASE173-AUDIT.md` PRESENT 30378 B at prerun/endprobe;
  `scripts/test-hangsynth144.py` PRESENT 14565 B at prerun/turn, PRESENT 18323 B at endprobe (in-flight change after its turn); `HANGSYNTH144-AUDIT.md` ABSENT at prerun/endprobe (root path);
  `scripts/test-assets197.py` PRESENT 8353 B at prerun/turn/endprobe; `ASSETS197-AUDIT.md` PRESENT 23143 B at prerun/endprobe;
  `scripts/test-tmpimage203.py` PRESENT 5644 B at prerun/turn/endprobe; `TMPIMAGE203-AUDIT.md` PRESENT 22789 B at prerun/endprobe;
  `scripts/test-status158.py` ABSENT at prerun/turn/endprobe; `STATUS158-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-devsess35.py` PRESENT 6769 B at prerun/turn/endprobe; `DEVSESS35-AUDIT.md` PRESENT 19463 B at prerun/endprobe;
  `scripts/test-push250.py` ABSENT at prerun, PRESENT 10824 B at endprobe (in-flight appearance, state only); `PUSH250-AUDIT.md` ABSENT at prerun/endprobe.

## Results (13 table rows: 12 listed, 3 ABSENT-SKIP at turn, 1 substitute extra; 10 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health190.py | 0 | (none) | logs/phase-health191-test-health190.py.log |
 | scripts/test-health189.py | 0 | (none) | logs/phase-health191-test-health189.py.log |
 | scripts/test-push252.py | ABSENT-SKIP | (none) | logs/phase-health191-test-push252.py.log |
 | scripts/test-push253.py | ABSENT-SKIP | (none) | logs/phase-health191-test-push253.py.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health191-test-shafix83.py.log |
 | scripts/test-devsess35.py | 0 | (none) | logs/phase-health191-test-devsess35.py.log |
 | scripts/test-hangsynth144.py | 0 | (none) | logs/phase-health191-test-hangsynth144.py.log |
 | scripts/test-release173.py | 0 | (none) | logs/phase-health191-test-release173.py.log |
 | scripts/test-assets197.py | 0 | (none) | logs/phase-health191-test-assets197.py.log |
 | scripts/test-tmpimage203.py | 0 | (none) | logs/phase-health191-test-tmpimage203.py.log |
 | scripts/test-status158.py | ABSENT-SKIP | (none) | logs/phase-health191-test-status158.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health191-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health191-test-shafix71-substitute.log |

Per-log overall lines: health190 `PASS`;
health189 `PASS`;
push252 `ABSENT-SKIP scripts/test-push252.py absent at turn`;
push253 `ABSENT-SKIP scripts/test-push253.py absent at turn`;
shafix83 `PASS`;
devsess35 `RESULT PASS: 0 failure(s), 94 checks`;
hangsynth144 `PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed` (overall line verbatim; name in line is hangsynth143);
release173 `RESULT PASS`;
assets197 `RESULT PASS`;
tmpimage203 `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`;
status158 `ABSENT-SKIP scripts/test-status158.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push252/push253 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one logged run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push252/push253 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 3 — `scripts/test-push252.py`, `scripts/test-push253.py`, `scripts/test-status158.py` absent at turn.
- `scripts/test-health190.py` — PASS rc0: script PRESENT 5055 B; `HEALTH190-AUDIT.md` PRESENT 22757 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 9->3 rejected`.
- `scripts/test-health189.py` — PASS rc0: script PRESENT 5139 B; `HEALTH189-AUDIT.md` PRESENT 22738 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 9->3 rejected`.
- `scripts/test-push252.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH252-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-push253.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH253-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-devsess35.py` — PASS rc0: script PRESENT 6769 B at prerun/turn/endprobe; `DEVSESS35-AUDIT.md` PRESENT 19463 B at prerun/endprobe; `RESULT PASS: 0 failure(s), 94 checks`; tokens SPEC-CURRENT, PHOTO-CURRENT in its log.
- `scripts/test-hangsynth144.py` — PASS rc0: script PRESENT 14565 B at prerun/turn, PRESENT 18323 B at endprobe; `HANGSYNTH144-AUDIT.md` ABSENT at prerun/endprobe (root path); `PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`.
- `scripts/test-release173.py` — PASS rc0: script PRESENT 16166 B at prerun/turn/endprobe; `RELEASE173-AUDIT.md` PRESENT 30378 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-assets197.py` — PASS rc0: script PRESENT 8353 B at prerun/turn/endprobe; `ASSETS197-AUDIT.md` PRESENT 23143 B at prerun/endprobe; `RESULT PASS`.
- `scripts/test-tmpimage203.py` — PASS rc0: script PRESENT 5644 B at prerun/turn/endprobe; `TMPIMAGE203-AUDIT.md` PRESENT 22789 B at prerun/endprobe; `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status158.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS158-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun (5225 B, 10706 B, 4930 B); forbidden-name pre-existing 3673 B, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS158 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status158.py` ABSENT at prerun/turn/endprobe; `STATUS158-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE173 — in flight per brief, listed here PASS rc0:
  `scripts/test-release173.py` PRESENT 16166 B at prerun/turn/endprobe; `RELEASE173-AUDIT.md` PRESENT 30378 B at prerun/endprobe.
- HANGSYNTH144 — in flight per brief, listed here PASS rc0:
  `scripts/test-hangsynth144.py` PRESENT 14565 B at prerun/turn, PRESENT 18323 B at endprobe; `HANGSYNTH144-AUDIT.md` ABSENT at prerun/endprobe (root path).
- ASSETS197 — in flight per brief, listed here PASS rc0:
  `scripts/test-assets197.py` PRESENT 8353 B at prerun/turn/endprobe; `ASSETS197-AUDIT.md` PRESENT 23143 B at prerun/endprobe.
- TMPIMAGE203 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage203.py` PRESENT 5644 B at prerun/turn/endprobe; `TMPIMAGE203-AUDIT.md` PRESENT 22789 B at prerun/endprobe.
- DEVSESS35 — in flight per brief, listed here PASS rc0:
  `scripts/test-devsess35.py` PRESENT 6769 B at prerun/turn/endprobe; `DEVSESS35-AUDIT.md` PRESENT 19463 B at prerun/endprobe.
- PUSH250 — in flight per brief, not in this run list, state only:
  `scripts/test-push250.py` ABSENT at prerun, PRESENT 10824 B at endprobe; `PUSH250-AUDIT.md` ABSENT at prerun/endprobe.

In-flight set per brief: STATUS158/RELEASE173/HANGSYNTH144/ASSETS197/TMPIMAGE203/DEVSESS35/PUSH250 — state above each (HEALTH190 HEAD 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b stable quoted; actual start governs `9e44f179874847c369589714d11e4745a37d5726` headstart/prerun/turns/endprobe, end re-probed in cleanup log).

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
ABSENT harnesses (3): scripts/test-push252.py, scripts/test-push253.py, scripts/test-status158.py

## Delta vs HEALTH190 (PASS9/ABSENT3-push251,push252,status157)

HEALTH190 counts: PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13. HEALTH191 counts:
PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 3, TOTAL: 13. PASS count 9 → 9, FAIL-STATE 0 → 0,
ABSENT 3 → 3, TOTAL 13 → 13 (both incl. 1 substitute extra PASS; composition changed, see below).
Prior shorthand verbatim: PASS9/ABSENT3-push251,push252,status157
Shorthand: PASS9/ABSENT3-push251,push252,status157 HEALTH190 → PASS9/ABSENT3-push252,push253,status158 HEALTH191.
Full prior: PASS9/FAIL-STATE0/ABSENT3-push251,push252,status157
Full now: PASS9/FAIL-STATE0/ABSENT3-push252,push253,status158
Compact: PASS9/ABSENT3-push251,push252,status157
Compact now: PASS9/ABSENT3-push252,push253,status158
Compact absent-only prior: PASS9/ABSENT3-push251,push252,status157
Compact absent-only now: PASS9/ABSENT3-push252,push253,status158

Overlap PASS→PASS both sweeps (listed slots): `test-health189.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-health190.py` is new here (predecessor harness, PASS here, created HEALTH190, not a listed row HEALTH190).
PASS successor slots here: `test-release173.py` PASS rc0 here (RELEASE172 `test-release172.py` PASS HEALTH190); `test-assets197.py` PASS rc0 here (ASSETS196 `test-assets196.py` PASS HEALTH190); `test-tmpimage203.py` PASS rc0 here (TMPIMAGE202 `test-tmpimage202.py` PASS HEALTH190); `test-hangsynth144.py` PASS rc0 here (HANGSYNTH143 `test-hangsynth143.py` PASS HEALTH190).
ABSENT→PASS here: (none listed slot; hangsynth144 script PRESENT here after being listed successor).
ABSENT here, successor slot ABSENT HEALTH190: `test-status158.py` ABSENT-SKIP here (STATUS157 `test-status157.py` ABSENT HEALTH190 too, script PRESENT 15759 B here state-only, STATUS158 audit ABSENT).
ABSENT both sweeps: `test-push252.py` ABSENT-SKIP both sweeps.
Newly listed PASS here: `test-health190.py` (predecessor harness), `test-devsess35.py`, `test-hangsynth144.py` (successor), `test-release173.py` (successor), `test-assets197.py` (successor), `test-tmpimage203.py` (successor).
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push253.py`; `test-status158.py` (successor); `test-push252.py` ABSENT both sweeps.
Not in this run list (in HEALTH190, no claim here): `test-health188.py`,
`test-push251.py`, `test-pitgate32.py`,
`test-hangsynth143.py`, `test-release172.py`, `test-assets196.py`, `test-tmpimage202.py`,
`test-status157.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
State only for not-listed delta names at prerun: `scripts/test-health188.py` PRESENT 5301 B; `HEALTH188-AUDIT.md` PRESENT 22955 B; `scripts/test-push251.py` ABSENT at prerun/endprobe (ABSENT HEALTH190 too); `scripts/test-pitgate32.py` PRESENT 7735 B; `PITGATE32-AUDIT.md` PRESENT 8760 B; `scripts/test-hangsynth143.py` PRESENT 14565 B; `HANGSYNTH143-AUDIT.md` ABSENT at prerun/endprobe; `scripts/test-release172.py` PRESENT 16161 B; `RELEASE172-AUDIT.md` PRESENT 30876 B; `scripts/test-assets196.py` PRESENT 7782 B; `ASSETS196-AUDIT.md` PRESENT 21916 B; `scripts/test-tmpimage202.py` PRESENT 5620 B; `TMPIMAGE202-AUDIT.md` PRESENT 23147 B; `scripts/test-status157.py` PRESENT 15759 B; `STATUS157-AUDIT.md` PRESENT 50966 B; `scripts/test-devsess34.py` PRESENT 6959 B; `DEVSESS34-AUDIT.md` PRESENT 19588 B.
Substitute in HEALTH190: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 3 ABSENT at turn).

In-flight state changes since HEALTH190: HEAD `9e44f179874847c369589714d11e4745a37d5726` HEALTH191 headstart/prerun/turns/endprobe (pre-sweep probe 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b HEALTH190 HEAD stable, moved before headstart; actual start governs);
STATUS158 successor to STATUS157 ABSENT HEALTH190 listed slot, ABSENT-SKIP here (script ABSENT, audit ABSENT);
RELEASE173 successor to RELEASE172 PASS HEALTH190, PASS rc0 here;
HANGSYNTH144 successor to HANGSYNTH143 PASS HEALTH190, PASS rc0 here (script PRESENT 14565 B at turn, 18323 B at endprobe, audit ABSENT root);
ASSETS197 successor chain PASS HEALTH190 (ASSETS196), PASS rc0 here (script PRESENT 8353 B, audit PRESENT 23143 B);
TMPIMAGE203 successor to TMPIMAGE202 PASS HEALTH190, PASS rc0 here (script PRESENT 5644 B, audit PRESENT 22789 B);
DEVSESS35 newly listed PASS rc0 here (script PRESENT 6769 B, audit PRESENT 19463 B), PITGATE32 slot replaced (PITGATE32 not listed here, script PRESENT 7735 B state-only);
SHAFIX83 PASS rc0 both sweeps (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH252 ABSENT-SKIP both sweeps; PUSH253 newly listed ABSENT-SKIP here; PUSH251 not in run list here (ABSENT HEALTH190 + here, state-only); PUSH250 not in run list here (ABSENT prerun, PRESENT 10824 B endprobe, audit ABSENT, state only, in-flight per brief);
excluded obsolete exact4 unchanged, not run.
Quoted prior overalls (history only, not this sweep): hangsynth143 HEALTH190 `PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`; hangsynth142 HEALTH189 `PASS hangsynth142: chain PASS-L5, DEVSESS34 folded (DELTA-ROWS 1) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed`.
Quoted prior tmpimage202 HEALTH190 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH190 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health191.py` (stdlib): asserts count tokens
  (`PASS: 9`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`9e44f179874847c369589714d11e4745a37d5726`,
  `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`,
  `36925baae5644921d928475fb7de253ab37776fd`,
  `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`,
  `80fde4b4462bc844b062c417a60634980ff70c55`,
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`,
  `43511cb63f493157bea60e95539d6c957073e8ad`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (3): scripts/test-push252.py, scripts/test-push253.py, scripts/test-status158.py`,
  `PASS9/ABSENT3-push251,push252,status157`, `PASS9/ABSENT3-push252,push253,status158`, `PASS9/FAIL-STATE0/ABSENT3-push251,push252,status157`,
  `PASS9/FAIL-STATE0/ABSENT3-push252,push253,status158`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS: 0 failure(s), 94 checks`,
  `RESULT PASS`,
  `PASS hangsynth143: chain PASS-L5, PHOTOREC32+PHONEREADY34 folded (DELTA-ROWS 2) closure words flash STOP unchanged, PHOTO-CURRENT, residuals/tree/obsolete confirmed`,
  `PASS hangsynth142: chain PASS-L5, DEVSESS34 folded (DELTA-ROWS 1) closure words flash STOP unchanged, SPEC-CURRENT, residuals/tree/obsolete confirmed`,
  `PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `PHOTO-CURRENT`, `SPEC-CURRENT`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push252.py absent at turn`,
  `ABSENT-SKIP scripts/test-push253.py absent at turn`,
  `ABSENT-SKIP scripts/test-status158.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 9->3 rejected`, `ok   seed: flipped count PASS: 8->3 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  `STATUS158/RELEASE173/HANGSYNTH144/ASSETS197/TMPIMAGE203/DEVSESS35/PUSH250`,
  `EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status158.py`,
  `STATUS158-AUDIT.md`, `scripts/test-release173.py`, `RELEASE173-AUDIT.md`,
  `scripts/test-hangsynth144.py`, `HANGSYNTH144-AUDIT.md`,
  `scripts/test-assets197.py`, `ASSETS197-AUDIT.md`,
  `scripts/test-tmpimage203.py`, `TMPIMAGE203-AUDIT.md`,
  `scripts/test-devsess35.py`, `DEVSESS35-AUDIT.md`,
  `scripts/test-push250.py`, `PUSH250-AUDIT.md`,
  `scripts/test-health190.py`, `HEALTH190-AUDIT.md`,
  `scripts/test-health189.py`, `HEALTH189-AUDIT.md`,
  `scripts/test-health188.py`, `HEALTH188-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push251.py`, `PUSH251-AUDIT.md`,
  `scripts/test-push252.py`, `PUSH252-AUDIT.md`,
  `scripts/test-push253.py`, `PUSH253-AUDIT.md`,
  `scripts/test-release172.py`, `RELEASE172-AUDIT.md`,
  `scripts/test-assets196.py`, `ASSETS196-AUDIT.md`,
  `scripts/test-tmpimage202.py`, `TMPIMAGE202-AUDIT.md`,
  `scripts/test-status157.py`, `STATUS157-AUDIT.md`,
  `scripts/test-hangsynth143.py`, `HANGSYNTH143-AUDIT.md`,
  `scripts/test-pitgate32.py`, `PITGATE32-AUDIT.md`,
  `scripts/test-devsess34.py`, `DEVSESS34-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health191/` with count token
  flipped (`PASS: 9` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health191-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health191-test-health191.py.log`).

## Cleanup

Scratch `tmp/phase-health191/` removed at lane end, verified absent
(`logs/phase-health191-cleanup.log`).
Deliverables only: `HEALTH191-AUDIT.md`, `scripts/test-health191.py`,
`logs/phase-health191-*.log`.
