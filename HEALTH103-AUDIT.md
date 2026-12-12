# HEALTH103-AUDIT — harness health snapshot #103 (health102, health101, push174, push175 ABSENT-SKIP, stocksess13, stockready12, hangsynth73 ABSENT-SKIP, release75 ABSENT-SKIP, assets92, tmpimage89, status81, safety1, substitute stockready2; 12 listed, 9 executed PASS, 3 ABSENT-SKIP at turn, 10 executed runs incl. substitute)

Lane HEALTH103 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each, no
retry; scratch only `tmp/phase-health103/`, removed at end). Evidence:
`logs/phase-health103-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH102-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
push174 executed PASS with remote-eq-HEAD equal (line below); push175
ABSENT-SKIP at turn (not run, no lag line).
Classified TRANSIENT-RACE: 0.

## HEAD (start/end)

- HEAD start: `32c1a8d8a76c0588da8f17704df887df88386cb4`
  (first capture this lane, pre-prerun; brief expected HEAD 32c1a8d8
  PUSH174 per PUSH174 completion).
- HEAD prerun/turns/end: `32c1a8d8a76c0588da8f17704df887df88386cb4`
  (`logs/phase-health103-prerun.log` HEAD-start
  `32c1a8d8a76c0588da8f17704df887df88386cb4`; runner HEAD-at-turn captures
  same at every turn; `logs/phase-health103-end.log` HEAD-end
  `32c1a8d8a76c0588da8f17704df887df88386cb4`). HEAD unchanged
  start→prerun→turns→end capture; final HEAD at cleanup in
  `logs/phase-health103-cleanup.log`.
- ABSENT-SKIP: 3 at turn — `scripts/test-push175.py`,
  `scripts/test-hangsynth73.py`, `scripts/test-release75.py` ABSENT at
  prerun/turn/end (not run). Substitute: `scripts/test-stockready2.py`
  run once PASS rc0 as substitute extra row (not in listed 12).
  No other listed script changed presence prerun→turn→end.

## Results (13 table rows: 12 listed incl. 3 ABSENT-SKIP at turn + 1 substitute; 10 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health102.py | 0 | (none) | logs/phase-health103-test-health102.log |
| scripts/test-health101.py | 0 | (none) | logs/phase-health103-test-health101.log |
| scripts/test-push174.py | 0 | (none) | logs/phase-health103-test-push174.log |
| scripts/test-push175.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push175.py` absent at turn (not run) | logs/phase-health103-test-push175.log |
| scripts/test-stocksess13.py | 0 | (none) | logs/phase-health103-test-stocksess13.log |
| scripts/test-stockready12.py | 0 | (none) | logs/phase-health103-test-stockready12.log |
| scripts/test-hangsynth73.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-hangsynth73.py` absent at turn (not run) | logs/phase-health103-test-hangsynth73.log |
| scripts/test-release75.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-release75.py` absent at turn (not run) | logs/phase-health103-test-release75.log |
| scripts/test-assets92.py | 0 | (none) | logs/phase-health103-test-assets92.log |
| scripts/test-tmpimage89.py | 0 | (none) | logs/phase-health103-test-tmpimage89.log |
| scripts/test-status81.py | 0 | (none) | logs/phase-health103-test-status81.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health103-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health103-test-stockready2.log |

Per-log overall lines: health102 `PASS`;
health101 `PASS`;
push174 `PASS remote-eq-HEAD remote=32c1a8d8a76c0588da8f17704df887df88386cb4 HEAD=32c1a8d8a76c0588da8f17704df887df88386cb4 COMMIT=32c1a8d8a76c0588da8f17704df887df88386cb4` then `OVERALL PASS (0 fail)`;
stocksess13 `PASS`;
stockready12 `PASS`;
assets92 `RESULT PASS 164/164`;
tmpimage89 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status81 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 0 — none; 10 executed runs all rc0, one run each, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push174 remote-eq-HEAD equal PASS (line above), push175 ABSENT-SKIP not run, per brief push remote-eq-HEAD lag = TRANSIENT-RACE class quoted above, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 3 — `scripts/test-push175.py`, `scripts/test-hangsynth73.py`,
  `scripts/test-release75.py` at prerun/turn/end (substitute stockready2 PASS, run once).
- `scripts/test-health102.py` — PASS rc0: script PRESENT 2825 B at prerun/turn/end; `HEALTH102-AUDIT.md` PRESENT 16443 B at prerun/end; `PASS`.
- `scripts/test-health101.py` — PASS rc0: script PRESENT 2841 B at prerun/turn/end; `HEALTH101-AUDIT.md` PRESENT 15722 B at prerun/end; `PASS`.
- `scripts/test-push174.py` — PASS rc0: script PRESENT 9894 B at prerun/turn/end; `PUSH174-AUDIT.md` PRESENT 4040 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push175.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH175-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-stocksess13.py` — PASS rc0: script PRESENT 10548 B at prerun/turn/end; `STOCKSESS13-AUDIT.md` PRESENT 11673 B at prerun/end; `PASS`.
- `scripts/test-stockready12.py` — PASS rc0: script PRESENT 8734 B at prerun/turn/end; `STOCKREADY12-AUDIT.md` PRESENT 8274 B at prerun/end; `PASS`.
- `scripts/test-hangsynth73.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `HANGSYNTH73-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH73-AUDIT.md` PRESENT 44118 B at prerun/end.
- `scripts/test-release75.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `RELEASE75-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-assets92.py` — PASS rc0: script PRESENT 12259 B at prerun/turn/end; `ASSETS92-AUDIT.md` PRESENT 17905 B at prerun/end; `RESULT PASS 164/164`.
- `scripts/test-tmpimage89.py` — PASS rc0: script PRESENT 4718 B at prerun/turn/end; `TMPIMAGE89-AUDIT.md` PRESENT 18923 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status81.py` — PASS rc0: script PRESENT 14020 B at prerun/turn/end; `STATUS81-AUDIT.md` PRESENT 43854 B at prerun/end; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS81 — in flight per brief, listed here executed PASS:
  `scripts/test-status81.py` PRESENT 14020 B at prerun/turn/end (run once PASS rc0); `STATUS81-AUDIT.md` PRESENT 43854 B at prerun/end.
- RELEASE75 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release75.py` ABSENT at prerun/turn/end (not run); `RELEASE75-AUDIT.md` ABSENT at prerun/end.
- HANGSYNTH73 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth73.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH73-AUDIT.md` ABSENT, `acpi/HANGSYNTH73-AUDIT.md` PRESENT 44118 B at prerun/end.
- ASSETS92 — in flight per brief, listed here executed PASS:
  `scripts/test-assets92.py` PRESENT 12259 B at prerun/turn/end (run once PASS rc0); `ASSETS92-AUDIT.md` PRESENT 17905 B at prerun/end.
- TMPIMAGE89 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage89.py` PRESENT 4718 B at prerun/turn/end (run once PASS rc0); `TMPIMAGE89-AUDIT.md` PRESENT 18923 B at prerun/end.
- STOCKSESS13 — in flight per brief, listed here executed PASS:
  `scripts/test-stocksess13.py` PRESENT 10548 B at prerun/turn/end (run once PASS rc0); `STOCKSESS13-AUDIT.md` PRESENT 11673 B at prerun/end.
- PUSH175 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push175.py` ABSENT at prerun/turn/end (not run); `PUSH175-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS81/RELEASE75/HANGSYNTH73/ASSETS92/TMPIMAGE89/STOCKSESS13/PUSH175 — state above each (HEAD 32c1a8d8a76c0588da8f17704df887df88386cb4 stable start/prerun/turns/end this sweep; HEAD 32c1a8d8 PUSH174 per PUSH174 completion, push174 executed PASS remote-eq-HEAD here).

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed at turn + 3 ABSENT-SKIP at turn:
`scripts/test-push175.py`, `scripts/test-hangsynth73.py`,
`scripts/test-release75.py`) + 1 substitute row `scripts/test-stockready2.py`
PASS run once;
10 executed runs, 0 FAIL among them.
PASS 10 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH102 (PASS7/ABSENT4 per HEALTH102 file; brief parenthetical PASS7/ABSENT6 conflicts with file — file evidence prevails)

HEALTH102 was PASS: 7, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 12 at HEAD first capture
`43107844183c2db253e5dc80dbba13461bbedc7f` → prerun/turns/end
`32c1a8d8a76c0588da8f17704df887df88386cb4` (4 ABSENT-SKIP at turn push174 +
push175 + stockready12 + status81; substitute safety1 already listed PASS run once;
its predecessor chain includes HEALTH101 at HEAD
`43107844183c2db253e5dc80dbba13461bbedc7f` and HEALTH100 at HEAD start
`d658c63bb6397e1021b272e12fea61d62c19354b`).
Brief stated delta baseline PASS7/ABSENT6 per HEALTH102 completion;
HEALTH102-AUDIT.md file counts are PASS: 7 / ABSENT: 4 / TOTAL: 12 above,
so delta computed from file, not the conflicting parenthetical.
HEALTH103 is PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13, HEAD start/prerun/turns/end
`32c1a8d8a76c0588da8f17704df887df88386cb4` (3 ABSENT-SKIP at turn push175 +
hangsynth73 + release75; substitute stockready2 PASS extra row run once).
Delta vs HEALTH102 file = PASS +3, FAIL-STATE -1, TRANSIENT-RACE 0,
ABSENT -1, TOTAL +1
(HEALTH103 TOTAL 13 includes 1 substitute extra row stockready2;
HEALTH102 substitute safety1 already listed, no extra row;
listed present 8→9 at turn, listed PASS 7→9, listed FAIL 1→0).

Overlap PASS→PASS both sweeps (listed): `test-health101.py`,
`test-safety1.py`; `test-stockready2.py` PASS both sweeps (listed row in HEALTH102 → substitute extra row here).
FAIL→PASS here: none direct (HEALTH102 FAIL `test-hangsynth72.py` not in this run list; successor `test-hangsynth73.py` ABSENT-SKIP here).
ABSENT-SKIP→PASS here: `test-push174.py`, `test-stockready12.py`, `test-status81.py` (HEALTH102 ABSENT-SKIP at turn, now present executed PASS rc0).
Newly listed PASS here: `test-health102.py` (own predecessor), `test-stocksess13.py`, `test-assets92.py`, `test-tmpimage89.py`.
Still ABSENT-SKIP here: `test-push175.py` (ABSENT-SKIP in HEALTH102 too).
Newly listed ABSENT-SKIP here: `test-hangsynth73.py`, `test-release75.py`.
Not in this run list (in HEALTH102, no claim here): `test-health100.py`,
`test-hangsynth72.py`, `test-release73.py`, `test-assets91.py`,
`test-tmpimage88.py`.

In-flight state changes since HEALTH102: PUSH175 script+audit still ABSENT at end (not run);
STATUS81 script+audit PRESENT, executed PASS (was ABSENT-SKIP in HEALTH102);
RELEASE75 successor to RELEASE73 PASS — script+audit ABSENT at end (not run);
HANGSYNTH73 successor to HANGSYNTH72 FAIL — script ABSENT, root audit ABSENT, acpi audit PRESENT (not run);
ASSETS92 successor to ASSETS91 PASS — script+audit PRESENT, executed PASS;
TMPIMAGE89 successor to TMPIMAGE88 PASS — script+audit PRESENT, executed PASS;
STOCKSESS13 script+audit PRESENT, executed PASS;
PUSH174 script+audit PRESENT, executed PASS remote-eq-HEAD (was ABSENT-SKIP at turn in HEALTH102);
HEAD `32c1a8d8a76c0588da8f17704df887df88386cb4` HEALTH102 prerun/turns/end → HEALTH103 start/prerun/turns/end unchanged;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health103.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`32c1a8d8a76c0588da8f17704df887df88386cb4`,
  `43107844183c2db253e5dc80dbba13461bbedc7f`,
  `d658c63bb6397e1021b272e12fea61d62c19354b`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `remote-eq-HEAD remote=32c1a8d8a76c0588da8f17704df887df88386cb4`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS 164/164`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status81.py`,
  `STATUS81-AUDIT.md`, `scripts/test-release75.py`, `RELEASE75-AUDIT.md`,
  `scripts/test-hangsynth73.py`, `HANGSYNTH73-AUDIT.md`, `acpi/HANGSYNTH73-AUDIT.md`,
  `scripts/test-assets92.py`, `ASSETS92-AUDIT.md`,
  `scripts/test-tmpimage89.py`, `TMPIMAGE89-AUDIT.md`,
  `scripts/test-stocksess13.py`, `STOCKSESS13-AUDIT.md`,
  `scripts/test-push175.py`, `PUSH175-AUDIT.md`,
  `scripts/test-push174.py`, `PUSH174-AUDIT.md`,
  `scripts/test-health102.py`, `HEALTH102-AUDIT.md`,
  `scripts/test-health101.py`, `HEALTH101-AUDIT.md`,
  `scripts/test-stockready12.py`, `STOCKREADY12-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health103/` with count token
  flipped (`PASS: 10` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health103-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health103-test-health103.log`).

## Cleanup

Scratch `tmp/phase-health103/` removed at lane end, verified absent
(`logs/phase-health103-cleanup.log`).
Deliverables only: `HEALTH103-AUDIT.md`, `scripts/test-health103.py`,
`logs/phase-health103-*.log`.
