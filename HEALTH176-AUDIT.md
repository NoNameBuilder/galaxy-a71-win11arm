# HEALTH176-AUDIT — harness health snapshot #176 (health175, health174, push240, push241, shafix83, photorec30, hangsynth134, release159, assets183, tmpimage189, status147, safety1; 12 listed, 5 executed PASS listed, 0 executed FAIL listed, 7 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH176 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health176/`, removed at end).
Evidence: `logs/phase-health176-*.log`, never staged by this lane.
Counts below are from the single sweep, one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) PRESENT 3673 B pre-existing, not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push240 ABSENT-SKIP at turn,
push241 ABSENT-SKIP at turn, no push harness executed, no
remote-eq-HEAD lag failure line this sweep.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH176 in-flight state: brief states in-flight
STATUS147/RELEASE159/HANGSYNTH134/ASSETS183/TMPIMAGE189/PHOTOREC30/PUSH239
(HEALTH175 HEAD 7d53cd4c stable; actual start governs, see HEAD section).
SHAFIX83 race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits
SHAFIX83 disposition verbatim: `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`
SHAFIX83 this sweep PASS rc0 (single run, no retry, no edits here).
HEAD headstart, prerun, all listed turns, endprobe and end this lane:
`922e45fc4ac9995de5bff6fe60388457b6404590` (stable, no move during sweep).

## HEAD (start/end)

- HEAD initial probe (pre-sweep): `922e45fc4ac9995de5bff6fe60388457b6404590`
  (brief stated `HEALTH175 HEAD 7d53cd4c stable; actual start governs`).
- HEAD start (headstart): `922e45fc4ac9995de5bff6fe60388457b6404590`
  (`logs/phase-health176-headstart.log`, `logs/phase-health176-prerun.log`).
  Actual sweep start `922e45fc4ac9995de5bff6fe60388457b6404590` governs.
- HEAD prerun: `922e45fc4ac9995de5bff6fe60388457b6404590`.
- HEAD turns: all 12 listed + substitute at
  `922e45fc4ac9995de5bff6fe60388457b6404590` (HEAD-at-turn in each log).
- HEAD endprobe: `922e45fc4ac9995de5bff6fe60388457b6404590`
  (`logs/phase-health176-endprobe.log`).
- HEAD end: `922e45fc4ac9995de5bff6fe60388457b6404590`
  (`logs/phase-health176-end.log` re-probed before seed); headstart/turns/endprobe/end all 922e45fc4ac9995de5bff6fe60388457b6404590.
- HEALTH175 noted HEAD start/turns/endprobe/end `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` (stable);
  HEALTH176 actual start governs (`922e45fc4ac9995de5bff6fe60388457b6404590`, successor to HEALTH175 end).
- Prior HEAD: HEALTH175 start/turns/endprobe/end `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f`;
  HEALTH174 start/turns/endprobe/end `a3078cf82f89862211c657b8a780f5773d711774`;
  HEALTH173 start/turns/endprobe `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`, end `a3078cf82f89862211c657b8a780f5773d711774`;
  HEALTH172 start/turns/endprobe `106f87e2628c54c5cf884cc8444c5c431adb8d8d`, end `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`;
  HEALTH171 start/turns/endprobe `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`, end `106f87e2628c54c5cf884cc8444c5c431adb8d8d`;
  HEALTH170 start/turns/endprobe/end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH169 start/turns/endprobe `a2aa749d164da4df6faaab91f65fe6ef3becaf55`, end `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`;
  HEALTH168 start/turns/endprobe `0c07af97866a1133a8acaa23a5c8ae37c56579ac`, end `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`;
  HEALTH167 start/turns/endprobe `fb043f043a1b461c2142c02deaaffe4ab57be320`, end `0c07af97866a1133a8acaa23a5c8ae37c56579ac`;
  HEALTH166 start/turns/endprobe/end `67187280a58b5349dda8b4e67b6e7c73b024ab10`;
  HEALTH165 start/turns/endprobe/end `9a483dfe1cec786fc26dc355e25907ff7e03d99b`;
  HEALTH164 start/turns/endprobe/end `178e77456dd6293acb52d7cb56d6aca2bd24464a`.
- ABSENT-SKIP: 7 at turn — `scripts/test-push240.py`,
  `scripts/test-push241.py`, `scripts/test-photorec30.py`,
  `scripts/test-hangsynth134.py`, `scripts/test-release159.py`,
  `scripts/test-assets183.py`, `scripts/test-status147.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health176-test-shafix71-substitute.log`).
  `scripts/test-hangsynth134.py` ABSENT at prerun/turn, PRESENT 12535 B at endprobe/end (landed after its turn, no retry); `HANGSYNTH134-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-release159.py` ABSENT at prerun/turn, PRESENT 15586 B at endprobe/end (landed after its turn, no retry); `RELEASE159-AUDIT.md` PRESENT 29285 B at prerun/endprobe/end;
  `scripts/test-push240.py` ABSENT at prerun/turn/endprobe/end; `PUSH240-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-push241.py` ABSENT at prerun/turn/endprobe/end; `PUSH241-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-photorec30.py` ABSENT at prerun/turn/endprobe/end; `PHOTOREC30-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-assets183.py` ABSENT at prerun/turn/endprobe/end; `ASSETS183-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-status147.py` ABSENT at prerun/turn/endprobe/end; `STATUS147-AUDIT.md` ABSENT at prerun/endprobe/end;
  `scripts/test-tmpimage189.py` PRESENT at prerun/turn/endprobe/end (4615 B); `TMPIMAGE189-AUDIT.md` PRESENT 20744 B;
  `scripts/test-push239.py` PRESENT 10579 B at prerun/endprobe/end (state only, not in run list); `PUSH239-AUDIT.md` ABSENT at prerun, PRESENT 4140 B at endprobe/end.

## Results (13 table rows: 12 listed, 7 ABSENT-SKIP at turn, 1 substitute extra; 6 executed runs; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health175.py | 0 | (none) | logs/phase-health176-test-health175.log |
 | scripts/test-health174.py | 0 | (none) | logs/phase-health176-test-health174.log |
 | scripts/test-push240.py | ABSENT-SKIP | (none) | logs/phase-health176-test-push240.log |
 | scripts/test-push241.py | ABSENT-SKIP | (none) | logs/phase-health176-test-push241.log |
 | scripts/test-shafix83.py | 0 | (none) | logs/phase-health176-test-shafix83.log |
 | scripts/test-photorec30.py | ABSENT-SKIP | (none) | logs/phase-health176-test-photorec30.log |
 | scripts/test-hangsynth134.py | ABSENT-SKIP | (none) | logs/phase-health176-test-hangsynth134.log |
 | scripts/test-release159.py | ABSENT-SKIP | (none) | logs/phase-health176-test-release159.log |
 | scripts/test-assets183.py | ABSENT-SKIP | (none) | logs/phase-health176-test-assets183.log |
 | scripts/test-tmpimage189.py | 0 | (none) | logs/phase-health176-test-tmpimage189.log |
 | scripts/test-status147.py | ABSENT-SKIP | (none) | logs/phase-health176-test-status147.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health176-test-safety1.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health176-test-shafix71-substitute.log |

Per-log overall lines: health175 `PASS`;
health174 `PASS`;
push240 `ABSENT-SKIP scripts/test-push240.py absent at turn`;
push241 `ABSENT-SKIP scripts/test-push241.py absent at turn`;
shafix83 `PASS`;
photorec30 `ABSENT-SKIP scripts/test-photorec30.py absent at turn`;
hangsynth134 `ABSENT-SKIP scripts/test-hangsynth134.py absent at turn`;
release159 `ABSENT-SKIP scripts/test-release159.py absent at turn`;
assets183 `ABSENT-SKIP scripts/test-assets183.py absent at turn`;
tmpimage189 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status147 `ABSENT-SKIP scripts/test-status147.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0
Push remote-eq-HEAD line this sweep: (none — push240/push241 ABSENT-SKIP at turn, no push execution; class definition verbatim above).

FAIL classification:

- FAIL-STATE: 0 — none rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push240/push241 ABSENT-SKIP).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 7 — `scripts/test-push240.py`, `scripts/test-push241.py`, `scripts/test-photorec30.py`, `scripts/test-hangsynth134.py`, `scripts/test-release159.py`, `scripts/test-assets183.py`, `scripts/test-status147.py` absent at turn.
- `scripts/test-health175.py` — PASS rc0: script PRESENT 4638 B; `HEALTH175-AUDIT.md` PRESENT 22020 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-health174.py` — PASS rc0: script PRESENT 4748 B; `HEALTH174-AUDIT.md` PRESENT 21398 B at prerun/endprobe; `PASS`; seed line `ok   seed: flipped count PASS: 7->5 rejected`.
- `scripts/test-push240.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `PUSH240-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-push241.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `PUSH241-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-shafix83.py` — PASS rc0: script PRESENT 3339 B; `SHAFIX83-AUDIT.md` PRESENT 10870 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`; disposition verbatim `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`; race verdict quoted in HEALTH171: rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits.
- `scripts/test-photorec30.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `PHOTOREC30-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-hangsynth134.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 12535 B at endprobe/end (landed after its turn, no retry per brief); `HANGSYNTH134-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-release159.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 15586 B at endprobe/end (landed after its turn, no retry per brief); `RELEASE159-AUDIT.md` PRESENT 29285 B at prerun/endprobe/end.
- `scripts/test-assets183.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `ASSETS183-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-tmpimage189.py` — PASS rc0: script PRESENT 4615 B; `TMPIMAGE189-AUDIT.md` PRESENT 20744 B; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status147.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe/end; `STATUS147-AUDIT.md` ABSENT at prerun/endprobe/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name PRESENT 3673 B pre-existing, not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS147 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status147.py` ABSENT at prerun/turn/endprobe/end; `STATUS147-AUDIT.md` ABSENT at prerun/endprobe/end.
- RELEASE159 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-release159.py` ABSENT at prerun/turn, PRESENT 15586 B at endprobe/end; `RELEASE159-AUDIT.md` PRESENT 29285 B.
- HANGSYNTH134 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-hangsynth134.py` ABSENT at prerun/turn, PRESENT 12535 B at endprobe/end; `HANGSYNTH134-AUDIT.md` ABSENT at prerun/endprobe/end.
- ASSETS183 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets183.py` ABSENT at prerun/turn/endprobe/end; `ASSETS183-AUDIT.md` ABSENT at prerun/endprobe/end.
- TMPIMAGE189 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage189.py` PRESENT 4615 B; `TMPIMAGE189-AUDIT.md` PRESENT 20744 B.
- PHOTOREC30 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-photorec30.py` ABSENT at prerun/turn/endprobe/end; `PHOTOREC30-AUDIT.md` ABSENT at prerun/endprobe/end.
- PUSH239 — in flight per brief, not in this run list, state only:
  `scripts/test-push239.py` PRESENT 10579 B at prerun/endprobe/end; `PUSH239-AUDIT.md` ABSENT at prerun, PRESENT 4140 B at endprobe/end.

In-flight set per brief: STATUS147/RELEASE159/HANGSYNTH134/ASSETS183/TMPIMAGE189/PHOTOREC30/PUSH239 — state above each (HEALTH175 HEAD 7d53cd4c stable; actual start governs `922e45fc4ac9995de5bff6fe60388457b6404590`, stable headstart→prerun→turns→endprobe→end).

## Summary counts

- PASS: 5
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 7
- TOTAL: 13

TOTAL 13 = 12 listed (5 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 7 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
6 executed runs, 0 FAIL-STATE among them.
PASS 5 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 7 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (7): scripts/test-push240.py, scripts/test-push241.py, scripts/test-photorec30.py, scripts/test-hangsynth134.py, scripts/test-release159.py, scripts/test-assets183.py, scripts/test-status147.py

## Delta vs HEALTH175 (PASS7/ABSENT5-push239,push240,assets181,tmpimage188,status146)

HEALTH175 counts: PASS: 7, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13. HEALTH176 counts:
PASS: 5, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 7, TOTAL: 13. PASS count 7 → 5, FAIL-STATE 0 → 0,
ABSENT 5 → 7, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Prior shorthand verbatim: PASS7/ABSENT5-push239,push240,assets181,tmpimage188,status146
Shorthand: PASS7/ABSENT5-push239,push240,assets181,tmpimage188,status146 HEALTH175 → PASS5/ABSENT7-push240,push241,photorec30,hangsynth134,release159,assets183,status147 HEALTH176.
Full prior: PASS7/FAIL-STATE0/ABSENT5-push239,push240,assets181,tmpimage188,status146
Full now: PASS5/FAIL-STATE0/ABSENT7-push240,push241,photorec30,hangsynth134,release159,assets183,status147
Compact: PASS7/ABSENT5-push239,push240,assets181,tmpimage188,status146
Compact now: PASS5/ABSENT7-push240,push241,photorec30,hangsynth134,release159,assets183,status147
Compact absent-only prior: PASS7/ABSENT5-push239,push240,assets181,tmpimage188,status146
Compact absent-only now: PASS5/ABSENT7-push240,push241,photorec30,hangsynth134,release159,assets183,status147

Overlap PASS→PASS both sweeps (listed/successor slots): `test-health174.py`, `test-shafix83.py`, `test-safety1.py` PASS both sweeps; `test-health175.py` is new here (predecessor harness, PASS here, successor to `test-health174.py` slot's predecessor); `test-tmpimage189.py` PASS here (successor slot, TMPIMAGE188 ABSENT-SKIP HEALTH175).
Successor-slot changes: `test-photorec30.py` newly listed ABSENT-SKIP here; `test-hangsynth134.py` ABSENT-SKIP at turn here (successor, HANGSYNTH133 PASS HEALTH175, script landed endprobe); `test-release159.py` ABSENT-SKIP at turn here (successor, RELEASE157 PASS HEALTH175, script landed endprobe); `test-assets183.py` ABSENT-SKIP here (successor, ASSETS181 ABSENT-SKIP HEALTH175); `test-status147.py` ABSENT-SKIP here (successor, STATUS146 ABSENT-SKIP HEALTH175); `test-push240.py` ABSENT-SKIP both sweeps; `test-push241.py` newly listed ABSENT-SKIP here (successor slot to PUSH240); `test-health173.py` PASS HEALTH175 not in this run list (state only); `test-pitgate29.py` PASS HEALTH175 not in this run list here (state only); `test-push239.py` ABSENT-SKIP HEALTH175 not in this run list here (script PRESENT at end here, state only).
Newly listed PASS here: `test-health175.py` (predecessor harness), `test-tmpimage189.py` (successor slot).
Newly listed FAIL-STATE here: (none)
Newly listed ABSENT here: `test-push241.py`, `test-photorec30.py`, `test-hangsynth134.py` (successor, script landed endprobe), `test-release159.py` (successor, script landed endprobe); `test-assets183.py`, `test-status147.py` successor ABSENT here.
Not in this run list (in HEALTH175, no claim here): `test-health173.py`,
`test-push239.py`, `test-pitgate29.py`, `test-hangsynth133.py`,
`test-release157.py`, `test-assets181.py`, `test-tmpimage188.py`, `test-status146.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH175: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 7 ABSENT at turn).

In-flight state changes since HEALTH175: HEAD `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` HEALTH175 start/turns/endprobe/end (stable) → initial probe `922e45fc4ac9995de5bff6fe60388457b6404590`, headstart `922e45fc4ac9995de5bff6fe60388457b6404590` HEALTH176 start (stable headstart→prerun→turns→endprobe→end);
STATUS147 successor to STATUS146 ABSENT-SKIP HEALTH175, ABSENT-SKIP here;
RELEASE159 successor to RELEASE157 PASS HEALTH175, ABSENT-SKIP at turn here (script landed endprobe, audit PRESENT);
HANGSYNTH134 successor to HANGSYNTH133 PASS HEALTH175, ABSENT-SKIP at turn here (script landed endprobe, audit ABSENT);
ASSETS183 successor to ASSETS181 ABSENT-SKIP HEALTH175, ABSENT-SKIP here;
TMPIMAGE189 successor to TMPIMAGE188 ABSENT-SKIP HEALTH175, PASS rc0 here;
PHOTOREC30 newly listed ABSENT-SKIP here;
SHAFIX83 PASS rc0 here (race verdict quoted rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits);
PUSH240 ABSENT-SKIP here (also ABSENT HEALTH175 list); PUSH241 newly listed ABSENT-SKIP here; PUSH239 not in run list here (script PRESENT, audit landed endprobe, state only); PITGATE29 not in run list here;
excluded obsolete exact4 unchanged, not run.

FAIL-STATE detail prior sweep (for delta, not this sweep): (none HEALTH175 FAIL-STATE 0); this sweep 0 FAIL-STATE.

## Harness

- `scripts/test-health176.py` (stdlib): asserts count tokens
  (`PASS: 5`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 7`, `TOTAL: 13`), HEAD SHAs
  (`922e45fc4ac9995de5bff6fe60388457b6404590`,
  `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f`,
  `a3078cf82f89862211c657b8a780f5773d711774`,
  `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52`,
  `106f87e2628c54c5cf884cc8444c5c431adb8d8d`,
  `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f`,
  `a2aa749d164da4df6faaab91f65fe6ef3becaf55`,
  `0c07af97866a1133a8acaa23a5c8ae37c56579ac`,
  `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`,
  `fb043f043a1b461c2142c02deaaffe4ab57be320`,
  `67187280a58b5349dda8b4e67b6e7c73b024ab10`,
  `9a483dfe1cec786fc26dc355e25907ff7e03d99b`,
  `178e77456dd6293acb52d7cb56d6aca2bd24464a`),
  `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (7): scripts/test-push240.py, scripts/test-push241.py, scripts/test-photorec30.py, scripts/test-hangsynth134.py, scripts/test-release159.py, scripts/test-assets183.py, scripts/test-status147.py`,
  `PASS7/ABSENT5-push239,push240,assets181,tmpimage188,status146`, `PASS5/ABSENT7-push240,push241,photorec30,hangsynth134,release159,assets183,status147`, `PASS7/FAIL-STATE0/ABSENT5-push239,push240,assets181,tmpimage188,status146`,
  `PASS5/FAIL-STATE0/ABSENT7-push240,push241,photorec30,hangsynth134,release159,assets183,status147`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS`,
  `Traceback count: 0`,
  `ABSENT-SKIP scripts/test-push240.py absent at turn`,
  `ABSENT-SKIP scripts/test-push241.py absent at turn`,
  `ABSENT-SKIP scripts/test-photorec30.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth134.py absent at turn`,
  `ABSENT-SKIP scripts/test-release159.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets183.py absent at turn`,
  `ABSENT-SKIP scripts/test-status147.py absent at turn`,
  `rc0x2 TRANSIENT-RACE in-flight pre-settle script, no edits`,
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `seed: flipped count PASS: 5->3 rejected`, `ok   seed: flipped count PASS: 5->3 rejected`, `ok   seed: flipped count PASS: 7->5 rejected`, `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status147.py`,
  `STATUS147-AUDIT.md`, `scripts/test-release159.py`, `RELEASE159-AUDIT.md`,
  `scripts/test-hangsynth134.py`, `HANGSYNTH134-AUDIT.md`,
  `scripts/test-assets183.py`, `ASSETS183-AUDIT.md`,
  `scripts/test-tmpimage189.py`, `TMPIMAGE189-AUDIT.md`,
  `scripts/test-photorec30.py`, `PHOTOREC30-AUDIT.md`,
  `scripts/test-shafix83.py`, `SHAFIX83-AUDIT.md`,
  `scripts/test-push239.py`, `PUSH239-AUDIT.md`,
  `scripts/test-push240.py`, `PUSH240-AUDIT.md`,
  `scripts/test-push241.py`, `PUSH241-AUDIT.md`,
  `scripts/test-health175.py`, `HEALTH175-AUDIT.md`,
  `scripts/test-health174.py`, `HEALTH174-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-health173.py`,
  `scripts/test-pitgate29.py`,
  `scripts/test-hangsynth133.py`,
  `scripts/test-release157.py`,
  `scripts/test-assets181.py`, `scripts/test-tmpimage188.py`,
  `scripts/test-status146.py`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health176/` with count token
  flipped (`PASS: 5` → `PASS: 3`) must FAIL rc1
  (`logs/phase-health176-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health176-test-health176.py.log`).

## Cleanup

Scratch `tmp/phase-health176/` removed at lane end, verified absent
(`logs/phase-health176-cleanup.log`).
Deliverables only: `HEALTH176-AUDIT.md`, `scripts/test-health176.py`,
`logs/phase-health176-*.log`.
