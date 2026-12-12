# HEALTH129-AUDIT — harness health snapshot #129 (health128, health127, push191, push192, phoneready19, photorec17, hangsynth92, release98, assets116, tmpimage118, status101, safety1, substitute shafix69; 12 listed, 7 executed PASS listed, 0 executed FAIL listed, 8 executed PASS incl. substitute, 5 ABSENT at turn)

Lane HEALTH129 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health129/`, removed at end).
Evidence: `logs/phase-health129-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH128-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins were intentionally
flipped); health sweeps must classify them OBSOLETE-BY-DESIGN, not
FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. The brief
never-run/create instruction for that file was obeyed (short name only here).
Never-run/create instruction for short outcome4 — obeyed.

NOTE HEALTH128 FAIL-STATE hangsynth90 resolved SHAFIX69 TRANSIENT-RACE no-edit — quote:
`# SHAFIX69-AUDIT — scripts/test-hangsynth90.py HEALTH128 FAIL already resolved, no edit`
`audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-68 pattern).`
HEALTH128 hangsynth90 fails (verbatim, resolved there, not re-run here;
successor hangsynth92 ABSENT-SKIP at turn):
`live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`;
`live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`;
`live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51`.
Classified in SHAFIX69 lane only; not counted in this sweep executed rows.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push191 PASS rc0 with line
`PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=977939417929662d845c80a97eacc12ce922d913`;
push192 ABSENT-SKIP at turn (not run, no remote-eq-HEAD line at turn).
Classified TRANSIENT-RACE: 0 this sweep.

NOTE HEALTH129 in-flight state: brief states in-flight
STATUS101/RELEASE98/HANGSYNTH92/ASSETS116/TMPIMAGE118/PHONEREADY19/PUSH192
at HEAD `977939417929662d845c80a97eacc12ce922d913` stable per HEALTH128,
likely the listed successors; state at prerun/turn/end below. HEAD at this lane
start: `977939417929662d845c80a97eacc12ce922d913` (brief-noted stable per
HEALTH128; stable start→prerun→turns, moved to `4eb0bd0302050585f76168a26bdf5b7940336770` by end — other-lane commit after turns, no commit by this lane).

## HEAD (start/prerun/turns/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `977939417929662d845c80a97eacc12ce922d913`.
- HEAD prerun: `977939417929662d845c80a97eacc12ce922d913`
  (`logs/phase-health129-prerun.log` HEAD-start
  `977939417929662d845c80a97eacc12ce922d913`).
- HEAD turns: health128/health127/push191/push192/phoneready19/photorec17/hangsynth92/release98/assets116/tmpimage118/status101/safety1/shafix69 all at
  `977939417929662d845c80a97eacc12ce922d913` (runner HEAD-at-turn captures
  per log; no HEAD move start→prerun→turns).
- HEAD end: `4eb0bd0302050585f76168a26bdf5b7940336770`
  (`logs/phase-health129-end.log` HEAD-end
  `4eb0bd0302050585f76168a26bdf5b7940336770`). HEAD
  start→prerun→(turns)→end:
  `977939417929662d845c80a97eacc12ce922d913` → `4eb0bd0302050585f76168a26bdf5b7940336770`
  (moved after turns, other-lane commit; turn classifications at `977939417929662d845c80a97eacc12ce922d913` unaffected).
- ABSENT-SKIP: 5 at turn — `scripts/test-push192.py`,
  `scripts/test-hangsynth92.py`, `scripts/test-release98.py`,
  `scripts/test-assets116.py`, `scripts/test-status101.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-shafix69.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slot).
- Presence churn prerun→turn→end: in-flight landings after turn —
  `scripts/test-push192.py`/`PUSH192-AUDIT.md` ABSENT at prerun/turn → PRESENT 10389 B / 4425 B at end;
  `scripts/test-hangsynth92.py` ABSENT at prerun/turn → PRESENT 14194 B at end,
  `acpi/HANGSYNTH92-AUDIT.md` PRESENT 97533 B at prerun → PRESENT 106085 B at end (`HANGSYNTH92-AUDIT.md` ABSENT at prerun/end);
  `scripts/test-release98.py`/`RELEASE98-AUDIT.md` ABSENT at prerun/turn → PRESENT 15588 B / 28264 B at end;
  `scripts/test-assets116.py`/`ASSETS116-AUDIT.md` ABSENT at prerun/turn → PRESENT 17014 B / 28846 B at end;
  `scripts/test-status101.py`/`STATUS101-AUDIT.md` ABSENT at prerun/turn → PRESENT 15972 B / 45560 B at end
  (`logs/phase-health129-prerun.log` vs `logs/phase-health129-end.log`).
  All other listed presence/sizes unchanged prerun→end. ABSENT-SKIP at turn stands (not run when absent).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn + 1 substitute; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health128.py | 0 | (none) | logs/phase-health129-test-health128.log |
| scripts/test-health127.py | 0 | (none) | logs/phase-health129-test-health127.log |
| scripts/test-push191.py | 0 | (none) | logs/phase-health129-test-push191.log |
| scripts/test-push192.py | ABSENT-SKIP | (not run) | logs/phase-health129-test-push192.log |
| scripts/test-phoneready19.py | 0 | (none) | logs/phase-health129-test-phoneready19.log |
| scripts/test-photorec17.py | 0 | (none) | logs/phase-health129-test-photorec17.log |
| scripts/test-hangsynth92.py | ABSENT-SKIP | (not run) | logs/phase-health129-test-hangsynth92.log |
| scripts/test-release98.py | ABSENT-SKIP | (not run) | logs/phase-health129-test-release98.log |
| scripts/test-assets116.py | ABSENT-SKIP | (not run) | logs/phase-health129-test-assets116.log |
| scripts/test-tmpimage118.py | 0 | (none) | logs/phase-health129-test-tmpimage118.log |
| scripts/test-status101.py | ABSENT-SKIP | (not run) | logs/phase-health129-test-status101.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health129-test-safety1.log |
| scripts/test-shafix69.py (substitute for absent listed slot) | 0 | (none) | logs/phase-health129-test-shafix69.log |

Per-log overall lines: health128 `PASS`;
health127 `PASS`;
push191 `PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=977939417929662d845c80a97eacc12ce922d913` / `OVERALL PASS (0 fail)`;
phoneready19 `RESULT passes=131 fails=0 scratch_absent=True` / `OVERALL PASS`;
photorec17 `RESULT passes=81 fails=0 scratch_absent=True` / `OVERALL PASS`;
tmpimage118 `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix69 (substitute) `PASS`. No Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL tokens inside predecessor health128/health127/shafix69 logs).
Traceback count: 0.
Push remote-eq-HEAD lines this sweep: push191 PASS line verbatim above;
push192 ABSENT-SKIP at turn, not run.

FAIL classification:

- FAIL-STATE: 0 — no executed FAIL this sweep.
- TRANSIENT-RACE: 0 — no occurrence; push191 PASS remote-eq-HEAD at turn, per brief push remote-eq-HEAD lag = TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag. Predecessor hangsynth90 SHAFIX69 TRANSIENT-RACE resolution quoted above, SHAFIX69 lane only, not counted here.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 5 — `scripts/test-push192.py`,
  `scripts/test-hangsynth92.py`, `scripts/test-release98.py`,
  `scripts/test-assets116.py`, `scripts/test-status101.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute shafix69 PASS, run once.
- `scripts/test-health128.py` — PASS rc0: script PRESENT 3639 B at prerun/turn/end; `HEALTH128-AUDIT.md` PRESENT 17912 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 5->6 rejected`. Prior HEAD `010b8177d0ba24b3c1a23accaa5e1540a7774f51` and `734e6ab1271e2e0bb0a49171027612666fdbaa8d` cited there.
- `scripts/test-health127.py` — PASS rc0: script PRESENT 3140 B at prerun/turn/end; `HEALTH127-AUDIT.md` PRESENT 16779 B at prerun/end; `PASS`; seed line `ok   seed: flipped count PASS: 5->6 rejected`.
- `scripts/test-push191.py` — PASS rc0: script PRESENT 10364 B at prerun/turn/end (run once); `PUSH191-AUDIT.md` PRESENT 4346 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push192.py` — ABSENT-SKIP: script ABSENT at prerun/turn (not run), PRESENT 10389 B at end; `PUSH192-AUDIT.md` ABSENT at prerun, PRESENT 4425 B at end.
- `scripts/test-phoneready19.py` — PASS rc0: script PRESENT 10951 B at prerun/turn/end (run once); `PHONEREADY19-AUDIT.md` PRESENT 9869 B at prerun/end; `RESULT passes=131 fails=0 scratch_absent=True`; `OVERALL PASS`.
- `scripts/test-photorec17.py` — PASS rc0: script PRESENT 7087 B at prerun/turn/end (run once); `PHOTOREC17-AUDIT.md` PRESENT 12360 B at prerun/end; `RESULT passes=81 fails=0 scratch_absent=True`; `OVERALL PASS`. Predecessor `scripts/test-photorec16.py` PRESENT 6976 B and `PHOTOREC16-AUDIT.md` PRESENT 12183 B at prerun/end (not in this run list).
- `scripts/test-hangsynth92.py` — ABSENT-SKIP: script ABSENT at prerun/turn (not run), PRESENT 14194 B at end; `HANGSYNTH92-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH92-AUDIT.md` PRESENT 97533 B at prerun, PRESENT 106085 B at end. Predecessor hangsynth90 resolved per SHAFIX69 quote above: script `scripts/test-hangsynth90.py` PRESENT 12591 B, `HANGSYNTH90-AUDIT.md` ABSENT, `acpi/HANGSYNTH90-AUDIT.md` PRESENT 86388 B at prerun/end (not in this run list, not re-run here).
- `scripts/test-release98.py` — ABSENT-SKIP: script ABSENT at prerun/turn (not run), PRESENT 15588 B at end; `RELEASE98-AUDIT.md` ABSENT at prerun, PRESENT 28264 B at end. Predecessor `scripts/test-release97.py` PRESENT 15707 B and `RELEASE97-AUDIT.md` PRESENT 28660 B at prerun/end (not in this run list).
- `scripts/test-assets116.py` — ABSENT-SKIP: script ABSENT at prerun/turn (not run), PRESENT 17014 B at end; `ASSETS116-AUDIT.md` ABSENT at prerun, PRESENT 28846 B at end. Predecessor `scripts/test-assets115.py` PRESENT 16343 B and `ASSETS115-AUDIT.md` PRESENT 27334 B at prerun/end (not in this run list).
- `scripts/test-tmpimage118.py` — PASS rc0: script PRESENT 4602 B at prerun/turn/end (run once); `TMPIMAGE118-AUDIT.md` PRESENT 19018 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status101.py` — ABSENT-SKIP: script ABSENT at prerun/turn (not run), PRESENT 15972 B at end; `STATUS101-AUDIT.md` ABSENT at prerun, PRESENT 45560 B at end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix69.py` — PASS rc0 substitute: script PRESENT 2476 B at prerun/turn/end; `SHAFIX69-AUDIT.md` PRESENT 4865 B at prerun/end; run once only; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`. Predecessor `scripts/test-shafix68.py` PRESENT 2395 B and `SHAFIX68-AUDIT.md` PRESENT 7884 B at prerun/end (not in this run list).

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS101 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status101.py` ABSENT at prerun/turn (not run), PRESENT 15972 B at end; `STATUS101-AUDIT.md` ABSENT at prerun, PRESENT 45560 B at end.
- RELEASE98 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release98.py` ABSENT at prerun/turn (not run), PRESENT 15588 B at end; `RELEASE98-AUDIT.md` ABSENT at prerun, PRESENT 28264 B at end.
- HANGSYNTH92 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth92.py` ABSENT at prerun/turn (not run), PRESENT 14194 B at end; `HANGSYNTH92-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH92-AUDIT.md` PRESENT 97533 B at prerun, PRESENT 106085 B at end.
- ASSETS116 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets116.py` ABSENT at prerun/turn (not run), PRESENT 17014 B at end; `ASSETS116-AUDIT.md` ABSENT at prerun, PRESENT 28846 B at end.
- TMPIMAGE118 — in flight per brief, listed here PASS rc0:
  `scripts/test-tmpimage118.py` PRESENT 4602 B at prerun/turn/end (run once, PASS); `TMPIMAGE118-AUDIT.md` PRESENT 19018 B at prerun/end.
- PHONEREADY19 — in flight per brief, listed here PASS rc0:
  `scripts/test-phoneready19.py` PRESENT 10951 B at prerun/turn/end (run once, PASS); `PHONEREADY19-AUDIT.md` PRESENT 9869 B at prerun/end.
- PUSH192 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push192.py` ABSENT at prerun/turn (not run), PRESENT 10389 B at end; `PUSH192-AUDIT.md` ABSENT at prerun, PRESENT 4425 B at end.

In-flight set per brief: STATUS101/RELEASE98/HANGSYNTH92/ASSETS116/TMPIMAGE118/PHONEREADY19/PUSH192 — state above each (HEAD `977939417929662d845c80a97eacc12ce922d913` per HEALTH128 end → HEALTH129 start/prerun/turns `977939417929662d845c80a97eacc12ce922d913`, end `4eb0bd0302050585f76168a26bdf5b7940336770`).

## Summary counts

- PASS: 8
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (7 present executed PASS, 0 present executed FAIL, 5 ABSENT-SKIP at turn, 0 other)
+ 1 substitute row `scripts/test-shafix69.py` PASS run once;
8 executed runs, 0 FAIL among them.
PASS 8 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH128 (PASS5/FAIL1-hangsynth90/ABSENT7)

HEALTH128 was PASS: 5, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 7, TOTAL: 13 at HEAD start/prerun/turns/end
`977939417929662d845c80a97eacc12ce922d913` (7 ABSENT-SKIP at turn push191/push192/devsess19/release97/assets115/tmpimage117/status100; 1 FAIL hangsynth90; substitute shafix68
PASS extra row run once).
HEALTH129 is PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13, HEAD start/prerun/turns
`977939417929662d845c80a97eacc12ce922d913` → end `4eb0bd0302050585f76168a26bdf5b7940336770` (stable per HEALTH128 start→turns, moved after turns by other-lane commit;
5 ABSENT-SKIP at turn push192/hangsynth92/release98/assets116/status101; 0 FAIL; substitute shafix69
PASS extra row run once; all 5 landed present by end, see churn above).
Delta vs HEALTH128 = PASS +3, FAIL-STATE -1, TRANSIENT-RACE 0,
ABSENT -2, TOTAL 0
(HEALTH128 TOTAL 13 incl. 1 substitute extra row shafix68, 12 listed;
HEALTH129 TOTAL 13 incl. 1 substitute extra row shafix69, 12 listed;
listed present 5→7 at turn, listed PASS 4→7, listed FAIL 1→0).

Overlap PASS→PASS both sweeps (listed): `test-health127.py`,
`test-safety1.py`.
Newly listed PASS here: `test-health128.py` (predecessor harness),
`test-phoneready19.py`, `test-photorec17.py` (successor to photorec16 PASS there),
`test-tmpimage118.py` (successor to tmpimage117 ABSENT there).
Now present PASS here (ABSENT-SKIP there): `test-push191.py`.
Still ABSENT-SKIP both sweeps: `test-push192.py`.
Newly listed ABSENT-SKIP here: `test-hangsynth92.py` (successor to hangsynth90 FAIL there, SHAFIX69-resolved TRANSIENT-RACE no-edit quoted above),
`test-release98.py` (successor to release97 ABSENT there),
`test-assets116.py` (successor to assets115 ABSENT there),
`test-status101.py` (successor to status100 ABSENT there).
Not in this run list (in HEALTH128, no claim here): `test-devsess19.py`,
`scripts/test-health126.py`, `scripts/test-photorec16.py`,
`scripts/test-hangsynth90.py`, `scripts/test-release97.py`,
`scripts/test-assets115.py`, `scripts/test-tmpimage117.py`,
`scripts/test-status100.py`.

In-flight state changes since HEALTH128: HEAD `977939417929662d845c80a97eacc12ce922d913` HEALTH128 start/prerun/turns/end →
`977939417929662d845c80a97eacc12ce922d913` HEALTH129 start/prerun/turns, `4eb0bd0302050585f76168a26bdf5b7940336770` at end (moved after turns);
STATUS101 script+audit ABSENT at HEALTH129 prerun/turn, ABSENT-SKIP, PRESENT 15972 B / 45560 B at end (successor to STATUS100 ABSENT-there, script+audit still ABSENT at HEALTH129 prerun, not in run list at end-check);
RELEASE98 script+audit ABSENT at HEALTH129 prerun/turn, ABSENT-SKIP, PRESENT 15588 B / 28264 B at end (successor to RELEASE97 ABSENT-there, predecessor script PRESENT 15707 B + audit PRESENT 28660 B at HEALTH129 prerun/end);
HANGSYNTH92 script ABSENT at HEALTH129 prerun/turn, ABSENT-SKIP, PRESENT 14194 B at end, root audit ABSENT at prerun/end, `acpi/HANGSYNTH92-AUDIT.md` PRESENT 97533 B at prerun → 106085 B at end (successor to HANGSYNTH90 FAIL-there rc1, SHAFIX69 audit/harness-tail TRANSIENT-RACE no-edit resolution quoted above, hangsynth90 script now PRESENT 12591 B);
ASSETS116 script+audit ABSENT at HEALTH129 prerun/turn, ABSENT-SKIP, PRESENT 17014 B / 28846 B at end (successor to ASSETS115 ABSENT-there, predecessor script PRESENT 16343 B + audit PRESENT 27334 B at HEALTH129 prerun/end);
TMPIMAGE118 script PRESENT 4602 B + audit PRESENT 19018 B now, PASS rc0 (successor to TMPIMAGE117 ABSENT-there);
PHONEREADY19 script PRESENT 10951 B + audit PRESENT 9869 B now, PASS rc0 (newly listed here);
PUSH192 script+audit ABSENT at HEALTH129 prerun/turn, ABSENT-SKIP, PRESENT 10389 B / 4425 B at end;
PUSH191 script PRESENT 10364 B + audit PRESENT 4346 B at turn, PASS rc0 (was ABSENT-SKIP there);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health129.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`977939417929662d845c80a97eacc12ce922d913`,
  `4eb0bd0302050585f76168a26bdf5b7940336770`,
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD`,
  `PASS remote-eq-HEAD remote=977939417929662d845c80a97eacc12ce922d913 HEAD=977939417929662d845c80a97eacc12ce922d913 COMMIT=977939417929662d845c80a97eacc12ce922d913`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT passes=131 fails=0 scratch_absent=True`,
  `RESULT passes=81 fails=0 scratch_absent=True`,
  `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`,
  `live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale`,
  `live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51`,
  `audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-68 pattern).`,
  `seed: flipped count PASS: 8->6 rejected`,
  `seed: flipped count PASS: 5->6 rejected`,
  `seed: flipped token TRANSIENT-RACE->TRANSIENTXXXX rejected`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-shafix69.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status101.py`,
  `STATUS101-AUDIT.md`, `scripts/test-release98.py`, `RELEASE98-AUDIT.md`,
  `scripts/test-hangsynth92.py`, `HANGSYNTH92-AUDIT.md`, `acpi/HANGSYNTH92-AUDIT.md`,
  `scripts/test-assets116.py`, `ASSETS116-AUDIT.md`,
  `scripts/test-tmpimage118.py`, `TMPIMAGE118-AUDIT.md`,
  `scripts/test-phoneready19.py`, `PHONEREADY19-AUDIT.md`,
  `scripts/test-push191.py`, `PUSH191-AUDIT.md`,
  `scripts/test-push192.py`, `PUSH192-AUDIT.md`,
  `scripts/test-photorec17.py`, `PHOTOREC17-AUDIT.md`,
  `scripts/test-health128.py`, `HEALTH128-AUDIT.md`,
  `scripts/test-health127.py`, `HEALTH127-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix69.py`, `SHAFIX69-AUDIT.md`,
  `scripts/test-hangsynth90.py`, `HANGSYNTH90-AUDIT.md`, `acpi/HANGSYNTH90-AUDIT.md`,
  `scripts/test-release97.py`, `RELEASE97-AUDIT.md`,
  `scripts/test-assets115.py`, `ASSETS115-AUDIT.md`,
  `scripts/test-photorec16.py`, `PHOTOREC16-AUDIT.md`,
  `scripts/test-health126.py`, `HEALTH126-AUDIT.md`,
  `scripts/test-shafix68.py`, `SHAFIX68-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health129/` with count token
  flipped (`PASS: 8` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health129-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health129-test-health129.log`).

## Cleanup

Scratch `tmp/phase-health129/` removed at lane end, verified absent
(`logs/phase-health129-cleanup.log`).
Deliverables only: `HEALTH129-AUDIT.md`, `scripts/test-health129.py`,
`logs/phase-health129-*.log`.
