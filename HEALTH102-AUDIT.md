# HEALTH102-AUDIT — harness health snapshot #102 (health101, health100, push174 ABSENT-SKIP, push175 ABSENT-SKIP, stockready12 ABSENT-SKIP, status81 ABSENT-SKIP, hangsynth72 FAIL, release73, assets91, tmpimage88, safety1 substitute-already-listed, stockready2; 12 listed, 8 executed runs, 4 ABSENT-SKIP at turn)

Lane HEALTH102 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each, no
retry; scratch only `tmp/phase-health102/`, removed at end). Evidence:
`logs/phase-health102-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH101-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. The brief
never-run/create instruction for that file was obeyed (short name only here).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push174 and push175 both ABSENT-SKIP at turn (not run, no lag line).
Classified TRANSIENT-RACE: 0.

## HEAD (start/end)

- HEAD start: `43107844183c2db253e5dc80dbba13461bbedc7f`
  (first capture this lane, pre-prerun; brief expected HEAD 43107844
  stable per HEALTH101 — that was HEALTH101 start/prerun/turns/end).
- HEAD prerun/turns/end: `32c1a8d8a76c0588da8f17704df887df88386cb4`
  (`logs/phase-health102-prerun.log` HEAD-start
  `32c1a8d8a76c0588da8f17704df887df88386cb4`; runner HEAD-at-turn captures
  same at every turn; `logs/phase-health102-end.log` HEAD-end
  `32c1a8d8a76c0588da8f17704df887df88386cb4`). HEAD moved
  `43107844183c2db253e5dc80dbba13461bbedc7f` → `32c1a8d8a76c0588da8f17704df887df88386cb4`
  between first capture and prerun (parallel lane commit), then unchanged
  prerun→end capture; final HEAD at cleanup in `logs/phase-health102-cleanup.log`.
- ABSENT-SKIP: 4 at turn — `scripts/test-push174.py`,
  `scripts/test-push175.py`, `scripts/test-stockready12.py`,
  `scripts/test-status81.py` ABSENT at turn (not run). Substitute:
  `scripts/test-safety1.py` already in list, used as substitute, run
  once PASS rc0, counted once as its listed row (no duplicate run, no
  extra row). `scripts/test-hangsynth72.py` ABSENT at prerun but PRESENT
  at its turn (24187 B), executed once FAIL rc1. At end capture
  push174 (9894 B) and stockready12 (8734 B) had landed PRESENT after
  their turns (not run, no retry); push175 and status81 still ABSENT.

## Results (12 table rows: 12 listed incl. 4 ABSENT-SKIP at turn; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health101.py | 0 | (none) | logs/phase-health102-test-health101.log |
| scripts/test-health100.py | 0 | (none) | logs/phase-health102-test-health100.log |
| scripts/test-push174.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push174.py` absent at turn (not run) | logs/phase-health102-test-push174.log |
| scripts/test-push175.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push175.py` absent at turn (not run) | logs/phase-health102-test-push175.log |
| scripts/test-stockready12.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-stockready12.py` absent at turn (not run) | logs/phase-health102-test-stockready12.log |
| scripts/test-status81.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status81.py` absent at turn (not run) | logs/phase-health102-test-status81.log |
| scripts/test-hangsynth72.py | 1 | FAIL asserts verbatim below; `RESULT FAIL: 13` | logs/phase-health102-test-hangsynth72.log |
| scripts/test-release73.py | 0 | (none) | logs/phase-health102-test-release73.log |
| scripts/test-assets91.py | 0 | (none) | logs/phase-health102-test-assets91.log |
| scripts/test-tmpimage88.py | 0 | (none) | logs/phase-health102-test-tmpimage88.log |
| scripts/test-safety1.py (substitute, already listed; run once) | 0 | (none) | logs/phase-health102-test-safety1.log |
| scripts/test-stockready2.py | 0 | (none) | logs/phase-health102-test-stockready2.log |

hangsynth72 fail asserts verbatim (`logs/phase-health102-test-hangsynth72.log`):

```
FAIL  audit: token 'Not `PHOTO-STALE`'
FAIL  audit: token 'PHONEREADY12-folded-v71 (D71-01)'
FAIL  audit: token 'RUNBOOK-CURRENT — no STALE token found'
FAIL  audit: token '5853721210'
FAIL  audit: token 'It is present locally now (5853721210 B)'
FAIL  audit: token 'non-meta AP name'
FAIL  audit: token 'PHONEREADY11 `RUNBOOK-CURRENT`'
FAIL  audit: token 'RELEASE72-AUDIT.md'
FAIL  audit: token 'logs/phase-release72-*'
FAIL  audit: token 'tmp/phase-release72'
FAIL  audit: token 'RELEASE72-snapshot'
FAIL  audit: token 'no RELEASE72 file in set'
FAIL  audit: token 'LIVE-RESIDUALS-V71: 4'
RESULT FAIL: 13
```

Per-log overall lines: health101 `PASS`;
health100 `PASS`;
hangsynth72 `RESULT FAIL: 13`;
release73 `RESULT PASS`;
assets91 `RESULT PASS 153/153`;
tmpimage88 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-hangsynth72.py` rc1 `RESULT FAIL: 13` (13 FAIL lines verbatim above); one run, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push174/push175 ABSENT-SKIP not run, per brief push remote-eq-HEAD lag = TRANSIENT-RACE class quoted above, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 4 — `scripts/test-push174.py`, `scripts/test-push175.py`,
  `scripts/test-stockready12.py`, `scripts/test-status81.py` at turn
  (substitute safety1 already listed PASS, run once).
- `scripts/test-health101.py` — PASS rc0: script PRESENT 2841 B at prerun/turn/end; `HEALTH101-AUDIT.md` PRESENT 15722 B at prerun/end.
- `scripts/test-health100.py` — PASS rc0: script PRESENT 2900 B at prerun/turn/end; `HEALTH100-AUDIT.md` PRESENT 16532 B at prerun/end.
- `scripts/test-push174.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 9894 B at end (landed after turn, not run); `PUSH174-AUDIT.md` ABSENT at prerun, PRESENT 4040 B at end.
- `scripts/test-push175.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH175-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-stockready12.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 8734 B at end (landed after turn, not run); `STOCKREADY12-AUDIT.md` ABSENT at prerun, PRESENT 8274 B at end.
- `scripts/test-status81.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS81-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-hangsynth72.py` — FAIL rc1: script ABSENT at prerun, PRESENT 24187 B at turn/end (landed before its turn, run once); `HANGSYNTH72-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH72-AUDIT.md` PRESENT 64324 B at prerun, 64943 B at end; `RESULT FAIL: 13`.
- `scripts/test-release73.py` — PASS rc0: script PRESENT 15907 B at prerun/turn/end; `RELEASE73-AUDIT.md` PRESENT 28962 B at prerun/end; `RESULT PASS`.
- `scripts/test-assets91.py` — PASS rc0: script PRESENT 11620 B at prerun/turn/end; `ASSETS91-AUDIT.md` PRESENT 17277 B at prerun/end; `RESULT PASS 153/153`.
- `scripts/test-tmpimage88.py` — PASS rc0: script PRESENT 4523 B at prerun/turn/end; `TMPIMAGE88-AUDIT.md` PRESENT 18467 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-safety1.py` — PASS rc0 substitute already listed: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`; run once only, no duplicate substitute run.
- `scripts/test-stockready2.py` — PASS rc0: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; listed row here (substitute in HEALTH101), run once.

## Deliberately excluded / in-flight (not run or run as listed, state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS81 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status81.py` ABSENT at prerun/turn/end (not run); `STATUS81-AUDIT.md` ABSENT at prerun/end.
- RELEASE73 — in flight per brief, listed here executed PASS:
  `scripts/test-release73.py` PRESENT 15907 B at prerun/turn/end (run once PASS rc0); `RELEASE73-AUDIT.md` PRESENT 28962 B at prerun/end.
- HANGSYNTH72 — in flight per brief, listed here executed FAIL:
  `scripts/test-hangsynth72.py` ABSENT at prerun, PRESENT 24187 B at turn/end (run once FAIL rc1); `HANGSYNTH72-AUDIT.md` ABSENT, `acpi/HANGSYNTH72-AUDIT.md` PRESENT 64324 B at prerun, 64943 B at end.
- ASSETS91 — in flight per brief, listed here executed PASS:
  `scripts/test-assets91.py` PRESENT 11620 B at prerun/turn/end (run once PASS rc0); `ASSETS91-AUDIT.md` PRESENT 17277 B at prerun/end.
- TMPIMAGE88 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage88.py` PRESENT 4523 B at prerun/turn/end (run once PASS rc0); `TMPIMAGE88-AUDIT.md` PRESENT 18467 B at prerun/end.
- STOCKREADY12 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-stockready12.py` ABSENT at prerun/turn, PRESENT 8734 B at end (landed after turn, not run); `STOCKREADY12-AUDIT.md` ABSENT at prerun, PRESENT 8274 B at end.
- PUSH174 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-push174.py` ABSENT at prerun/turn, PRESENT 9894 B at end (landed after turn, not run); `PUSH174-AUDIT.md` ABSENT at prerun, PRESENT 4040 B at end.

In-flight set per brief: STATUS81/RELEASE73/HANGSYNTH72/ASSETS91/TMPIMAGE88/STOCKREADY12/PUSH174 — state above each (HEAD 43107844 stable per HEALTH101 at its start/prerun/turns/end; HEALTH102 first capture same SHA, prerun/turns/end capture `32c1a8d8a76c0588da8f17704df887df88386cb4`).

## Summary counts

- PASS: 7
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 12

TOTAL 12 = 12 listed (8 present executed at turn + 4 ABSENT-SKIP at turn:
`scripts/test-push174.py`, `scripts/test-push175.py`,
`scripts/test-stockready12.py`, `scripts/test-status81.py`);
substitute `scripts/test-safety1.py` already in list, run once as its
listed row (no extra row, no duplicate run);
8 executed runs with 1 FAIL among them.
PASS 7 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 12.

FAIL harnesses (1): scripts/test-hangsynth72.py

## Delta vs HEALTH101 (PASS8/ABSENT5-push174,phoneready13,hangsynth72,assets91,tmpimage88)

HEALTH101 was PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13 at HEAD start/prerun/turns/end
`43107844183c2db253e5dc80dbba13461bbedc7f` (5 ABSENT-SKIP push174 +
phoneready13 + hangsynth72 + assets91 + tmpimage88 at turn +
substitute stockready2 PASS; its predecessor chain includes
HEALTH100 at HEAD start `d658c63bb6397e1021b272e12fea61d62c19354b`).
HEALTH102 is PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 12, HEAD first capture
`43107844183c2db253e5dc80dbba13461bbedc7f` → prerun/turns/end
`32c1a8d8a76c0588da8f17704df887df88386cb4` (4 ABSENT-SKIP at turn push174 +
push175 + stockready12 + status81; substitute safety1 already listed PASS run once).
Delta = PASS -1, FAIL-STATE +1, TRANSIENT-RACE 0, ABSENT -1, TOTAL -1
(HEALTH101 TOTAL 13 included 1 substitute extra row stockready2;
HEALTH102 substitute safety1 already listed, no extra row;
listed present 7→8 at turn, listed PASS 7→7 counting substitute row in 101,
listed FAIL 0→1).

Overlap PASS→PASS both sweeps (listed): `test-health100.py`, `test-release73.py`, `test-safety1.py`;
stockready2 PASS both sweeps (substitute extra row in HEALTH101 → listed row here).
ABSENT-SKIP→PASS here: `test-assets91.py`, `test-tmpimage88.py` (HEALTH101 ABSENT-SKIP at turn, now present executed PASS rc0).
ABSENT-SKIP→FAIL here: `test-hangsynth72.py` (HEALTH101 ABSENT-SKIP, now present at turn executed FAIL rc1 `RESULT FAIL: 13`).
Newly listed PASS here: `test-health101.py` (own predecessor), `test-stockready2.py` (as listed row).
Still ABSENT-SKIP at turn here: `test-push174.py` (ABSENT-SKIP in HEALTH101 too; PRESENT at end, landed after turn, not run).
Newly listed ABSENT-SKIP here: `test-push175.py`, `test-stockready12.py`, `test-status81.py`.
Not in this run list (in HEALTH101, no claim here): `test-health99.py`,
`test-push173.py`, `test-phoneready13.py`, `test-photorec11.py`,
`test-status80.py`.

In-flight state changes since HEALTH101: PUSH174 script+audit ABSENT at turn (PRESENT at end, not run; was ABSENT-SKIP in HEALTH101);
STATUS81 script+audit still ABSENT at end (not run; successor to STATUS80 PASS);
RELEASE73 script+audit PRESENT, executed PASS (unchanged PASS);
HANGSYNTH72 script PRESENT at turn executed FAIL, root audit ABSENT, acpi audit PRESENT (was ABSENT-SKIP in HEALTH101);
ASSETS91 script+audit PRESENT, executed PASS (was ABSENT-SKIP in HEALTH101);
TMPIMAGE88 script+audit PRESENT, executed PASS (was ABSENT-SKIP in HEALTH101);
STOCKREADY12 script+audit ABSENT at turn, PRESENT at end (not run);
HEAD `43107844183c2db253e5dc80dbba13461bbedc7f` HEALTH101 start/prerun/turns/end and HEALTH102 first capture → `32c1a8d8a76c0588da8f17704df887df88386cb4` HEALTH102 prerun/turns/end (unchanged prerun→end capture);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health102.py` (stdlib): asserts count tokens
  (`PASS: 7`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 12`), HEAD SHAs
  (`43107844183c2db253e5dc80dbba13461bbedc7f`,
  `32c1a8d8a76c0588da8f17704df887df88386cb4`,
  `d658c63bb6397e1021b272e12fea61d62c19354b`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-hangsynth72.py`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT FAIL: 13`,
  `RESULT PASS 153/153`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `PASS`,
  every table harness name (12 listed incl. `scripts/test-safety1.py`
  substitute-already-listed statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status81.py`,
  `STATUS81-AUDIT.md`, `scripts/test-release73.py`, `RELEASE73-AUDIT.md`,
  `scripts/test-hangsynth72.py`, `HANGSYNTH72-AUDIT.md`, `acpi/HANGSYNTH72-AUDIT.md`,
  `scripts/test-assets91.py`, `ASSETS91-AUDIT.md`,
  `scripts/test-tmpimage88.py`, `TMPIMAGE88-AUDIT.md`,
  `scripts/test-stockready12.py`, `STOCKREADY12-AUDIT.md`,
  `scripts/test-push174.py`, `PUSH174-AUDIT.md`,
  `scripts/test-push175.py`, `PUSH175-AUDIT.md`,
  `scripts/test-health101.py`, `HEALTH101-AUDIT.md`,
  `scripts/test-health100.py`, `HEALTH100-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health102/` with count token
  flipped (`PASS: 7` → `PASS: 6`) must FAIL rc1
  (`logs/phase-health102-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health102-test-health102.log`).

## Cleanup

Scratch `tmp/phase-health102/` removed at lane end, verified absent
(`logs/phase-health102-cleanup.log`).
Deliverables only: `HEALTH102-AUDIT.md`, `scripts/test-health102.py`,
`logs/phase-health102-*.log`.
