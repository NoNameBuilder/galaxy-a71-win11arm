# HEALTH104-AUDIT — harness health snapshot #104 (health103, health102, push175 ABSENT-SKIP, push176 ABSENT-SKIP, shafix64 ABSENT-SKIP, stocksess13, hangsynth73, release75 FAIL, assets93 ABSENT-SKIP, tmpimage90, status81, safety1, substitute stockready2; 12 listed, 8 executed PASS incl. substitute, 8 listed executed at turn, 9 executed runs incl. substitute, 4 ABSENT-SKIP at turn)

Lane HEALTH104 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each, no
retry; scratch only `tmp/phase-health104/`, removed at end). Evidence:
`logs/phase-health104-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH103-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
push175 and push176 both ABSENT-SKIP at turn (not run, no lag line).
Classified TRANSIENT-RACE: 0.

NOTE HEALTH102 hangsynth72 FAIL-STATE may be race (SHAFIX64 in flight/done;
HEALTH103 PASS10 incl. hangsynth72-check excluded from its list — state):
HEALTH102 recorded `scripts/test-hangsynth72.py` FAIL-STATE rc1
`RESULT FAIL: 13`; that FAIL-STATE may be race — SHAFIX64 was in flight/done
around that window (SHAFIX64 script ABSENT-SKIP here, `SHAFIX64-AUDIT.md`
ABSENT at prerun, PRESENT 6896 B at end). HEALTH103 was PASS10 including a
hangsynth72-check, with hangsynth72 excluded from its run list (successor
hangsynth73 ABSENT-SKIP there); here successor `scripts/test-hangsynth73.py`
executed PASS rc0. No hangsynth72 claim is made from this sweep's table.

## HEAD (start/end)

- HEAD start: `32c1a8d8a76c0588da8f17704df887df88386cb4`
  (first capture this lane, pre-prerun; brief expected HEAD 32c1a8d8 stable
  per HEALTH103).
- HEAD prerun/turns/end: `32c1a8d8a76c0588da8f17704df887df88386cb4`
  (`logs/phase-health104-prerun.log` HEAD-start
  `32c1a8d8a76c0588da8f17704df887df88386cb4`; runner HEAD-at-turn captures
  same at every turn; `logs/phase-health104-end.log` HEAD-end
  `32c1a8d8a76c0588da8f17704df887df88386cb4`). HEAD unchanged
  start→prerun→turns→end capture; HEAD moved after end capture
  (parallel lane commit) before cleanup — final HEAD at cleanup in
  `logs/phase-health104-cleanup.log`.
- ABSENT-SKIP: 4 at turn — `scripts/test-push175.py`,
  `scripts/test-push176.py`, `scripts/test-shafix64.py`,
  `scripts/test-assets93.py` ABSENT at prerun/turn/end (not run).
  Substitute: `scripts/test-stockready2.py` run once PASS rc0 as
  substitute extra row (not in listed 12). No other listed script changed
  presence prerun→turn→end; at end `SHAFIX64-AUDIT.md` and
  `ASSETS93-AUDIT.md` landed PRESENT after their turns (scripts still ABSENT).

## Results (13 table rows: 12 listed incl. 4 ABSENT-SKIP at turn + 1 substitute; 9 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health103.py | 0 | (none) | logs/phase-health104-test-health103.log |
| scripts/test-health102.py | 0 | (none) | logs/phase-health104-test-health102.log |
| scripts/test-push175.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push175.py` absent at turn (not run) | logs/phase-health104-test-push175.log |
| scripts/test-push176.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push176.py` absent at turn (not run) | logs/phase-health104-test-push176.log |
| scripts/test-shafix64.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix64.py` absent at turn (not run) | logs/phase-health104-test-shafix64.log |
| scripts/test-stocksess13.py | 0 | (none) | logs/phase-health104-test-stocksess13.log |
| scripts/test-hangsynth73.py | 0 | (none) | logs/phase-health104-test-hangsynth73.log |
| scripts/test-release75.py | 1 | FAIL asserts verbatim below; `RESULT FAIL: 4 checks failed` | logs/phase-health104-test-release75.log |
| scripts/test-assets93.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-assets93.py` absent at turn (not run) | logs/phase-health104-test-assets93.log |
| scripts/test-tmpimage90.py | 0 | (none) | logs/phase-health104-test-tmpimage90.log |
| scripts/test-status81.py | 0 | (none) | logs/phase-health104-test-status81.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health104-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health104-test-stockready2.log |

release75 fail asserts verbatim (`logs/phase-health104-test-release75.log`):

```
FAIL  token 'd658c63bb6397e1021b272e12fea61d62c19354b' present
FAIL  token 'd658c63' present
FAIL  token '651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe' present
FAIL  token '3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb' present
RESULT FAIL: 4 checks failed
```

Per-log overall lines: health103 `PASS`;
health102 `PASS`;
stocksess13 `PASS`;
hangsynth73 `RESULT PASS`;
release75 `RESULT FAIL: 4 checks failed`;
tmpimage90 `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status81 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-release75.py` rc1 `RESULT FAIL: 4 checks failed` (4 FAIL lines verbatim above); one run, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push175/push176 ABSENT-SKIP not run, per brief push remote-eq-HEAD lag = TRANSIENT-RACE class quoted above, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 4 — `scripts/test-push175.py`, `scripts/test-push176.py`,
  `scripts/test-shafix64.py`, `scripts/test-assets93.py` at prerun/turn/end
  (substitute stockready2 PASS, run once).
- `scripts/test-health103.py` — PASS rc0: script PRESENT 2957 B at prerun/turn/end; `HEALTH103-AUDIT.md` PRESENT 15524 B at prerun/end; `PASS`.
- `scripts/test-health102.py` — PASS rc0: script PRESENT 2825 B at prerun/turn/end; `HEALTH102-AUDIT.md` PRESENT 16443 B at prerun/end; `PASS`.
- `scripts/test-push175.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH175-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-push176.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH176-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-shafix64.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `SHAFIX64-AUDIT.md` ABSENT at prerun, PRESENT 6896 B at end (landed after turn, not run).
- `scripts/test-stocksess13.py` — PASS rc0: script PRESENT 10548 B at prerun/turn/end; `STOCKSESS13-AUDIT.md` PRESENT 11673 B at prerun/end; `PASS`.
- `scripts/test-hangsynth73.py` — PASS rc0: script PRESENT 16701 B at prerun/turn/end; `HANGSYNTH73-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH73-AUDIT.md` PRESENT 48893 B at prerun/end; `RESULT PASS`.
- `scripts/test-release75.py` — FAIL rc1: script PRESENT 15948 B at prerun/turn/end; `RELEASE75-AUDIT.md` PRESENT 28144 B at prerun/end; `RESULT FAIL: 4 checks failed`.
- `scripts/test-assets93.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS93-AUDIT.md` ABSENT at prerun, PRESENT 18821 B at end (landed after turn, not run).
- `scripts/test-tmpimage90.py` — PASS rc0: script PRESENT 4760 B at prerun/turn/end; `TMPIMAGE90-AUDIT.md` PRESENT 18328 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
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
- RELEASE75 — in flight per brief, listed here executed FAIL:
  `scripts/test-release75.py` PRESENT 15948 B at prerun/turn/end (run once FAIL rc1); `RELEASE75-AUDIT.md` PRESENT 28144 B at prerun/end.
- HANGSYNTH73 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth73.py` PRESENT 16701 B at prerun/turn/end (run once PASS rc0); `HANGSYNTH73-AUDIT.md` ABSENT, `acpi/HANGSYNTH73-AUDIT.md` PRESENT 48893 B at prerun/end.
- ASSETS93 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets93.py` ABSENT at prerun/turn/end (not run); `ASSETS93-AUDIT.md` ABSENT at prerun, PRESENT 18821 B at end.
- TMPIMAGE90 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage90.py` PRESENT 4760 B at prerun/turn/end (run once PASS rc0); `TMPIMAGE90-AUDIT.md` PRESENT 18328 B at prerun/end.
- STOCKSESS13 — in flight per brief, listed here executed PASS:
  `scripts/test-stocksess13.py` PRESENT 10548 B at prerun/turn/end (run once PASS rc0); `STOCKSESS13-AUDIT.md` PRESENT 11673 B at prerun/end.
- PUSH175 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push175.py` ABSENT at prerun/turn/end (not run); `PUSH175-AUDIT.md` ABSENT at prerun/end.
- SHAFIX64 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-shafix64.py` ABSENT at prerun/turn/end (not run); `SHAFIX64-AUDIT.md` ABSENT at prerun, PRESENT 6896 B at end.

In-flight set per brief: STATUS81/RELEASE75/HANGSYNTH73/ASSETS93/TMPIMAGE90/STOCKSESS13/PUSH175/SHAFIX64 — state above each (HEAD 32c1a8d8a76c0588da8f17704df887df88386cb4 stable per HEALTH103; HEALTH104 start/prerun/turns/end capture same SHA).

## Summary counts

- PASS: 8
- FAIL-STATE: 1
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 4
- TOTAL: 13

TOTAL 13 = 12 listed (8 present executed at turn + 4 ABSENT-SKIP at turn:
`scripts/test-push175.py`, `scripts/test-push176.py`,
`scripts/test-shafix64.py`, `scripts/test-assets93.py`) + 1 substitute row
`scripts/test-stockready2.py` PASS run once;
9 executed runs, 1 FAIL among them.
PASS 8 + FAIL-STATE 1 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 4 = 13.

FAIL harnesses (1): scripts/test-release75.py

## Delta vs HEALTH103 (PASS10/ABSENT3-push175,hangsynth73,release75)

HEALTH103 was PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13 at HEAD start/prerun/turns/end
`32c1a8d8a76c0588da8f17704df887df88386cb4` (3 ABSENT-SKIP at turn push175 +
hangsynth73 + release75; substitute stockready2 PASS extra row run once;
its predecessor chain includes HEALTH102 at HEAD
`43107844183c2db253e5dc80dbba13461bbedc7f` → `32c1a8d8a76c0588da8f17704df887df88386cb4`
and HEALTH101 at HEAD `43107844183c2db253e5dc80dbba13461bbedc7f`).
HEALTH104 is PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13, HEAD start/prerun/turns/end
`32c1a8d8a76c0588da8f17704df887df88386cb4` (4 ABSENT-SKIP at turn push175 +
push176 + shafix64 + assets93; substitute stockready2 PASS extra row run once).
Delta vs HEALTH103 = PASS -2, FAIL-STATE +1, TRANSIENT-RACE 0,
ABSENT +1, TOTAL 0
(both TOTAL 13 incl. 1 substitute extra row stockready2;
listed present 9→8 at turn, listed PASS 9→7, listed FAIL 0→1).

Overlap PASS→PASS both sweeps (listed): `test-health102.py`,
`test-stocksess13.py`, `test-status81.py`, `test-safety1.py`;
`test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT-SKIP→PASS here: `test-hangsynth73.py` (HEALTH103 ABSENT-SKIP at turn, now present executed PASS rc0).
ABSENT-SKIP→FAIL here: `test-release75.py` (HEALTH103 ABSENT-SKIP at turn, now present executed FAIL rc1 `RESULT FAIL: 4 checks failed`).
Newly listed PASS here: `test-health103.py` (own predecessor), `test-tmpimage90.py`.
Newly listed FAIL here: `test-release75.py` (counted above as ABSENT-SKIP→FAIL).
Still ABSENT-SKIP here: `test-push175.py` (ABSENT-SKIP in HEALTH103 too).
Newly listed ABSENT-SKIP here: `test-push176.py`, `test-shafix64.py`, `test-assets93.py`.
Not in this run list (in HEALTH103, no claim here): `test-health101.py`,
`test-push174.py`, `test-stockready12.py`, `test-assets92.py`,
`test-tmpimage89.py`.

In-flight state changes since HEALTH103: PUSH175 script+audit still ABSENT at end (not run);
PUSH176 script+audit ABSENT at end (not run, newly listed);
SHAFIX64 script ABSENT at end (not run), audit PRESENT 6896 B at end;
STATUS81 script+audit PRESENT, executed PASS (PASS in HEALTH103 too);
RELEASE75 script+audit PRESENT, executed FAIL (was ABSENT-SKIP in HEALTH103);
HANGSYNTH73 script PRESENT, executed PASS (was ABSENT-SKIP in HEALTH103), root audit ABSENT, acpi audit PRESENT;
ASSETS93 successor to ASSETS92 PASS — script ABSENT at end (not run), audit PRESENT 18821 B at end;
TMPIMAGE90 successor to TMPIMAGE89 PASS — script+audit PRESENT, executed PASS;
STOCKSESS13 script+audit PRESENT, executed PASS (PASS in HEALTH103 too);
HEAD `32c1a8d8a76c0588da8f17704df887df88386cb4` HEALTH103 start/prerun/turns/end → HEALTH104 start/prerun/turns/end unchanged;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health104.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 4`, `TOTAL: 13`), HEAD SHAs
  (`32c1a8d8a76c0588da8f17704df887df88386cb4`,
  `43107844183c2db253e5dc80dbba13461bbedc7f`,
  `d658c63bb6397e1021b272e12fea61d62c19354b`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-release75.py`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `RESULT FAIL: 4 checks failed`,
  `FAIL  token 'd658c63bb6397e1021b272e12fea61d62c19354b' present`,
  `PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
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
  `scripts/test-assets93.py`, `ASSETS93-AUDIT.md`,
  `scripts/test-tmpimage90.py`, `TMPIMAGE90-AUDIT.md`,
  `scripts/test-stocksess13.py`, `STOCKSESS13-AUDIT.md`,
  `scripts/test-push175.py`, `PUSH175-AUDIT.md`,
  `scripts/test-push176.py`, `PUSH176-AUDIT.md`,
  `scripts/test-shafix64.py`, `SHAFIX64-AUDIT.md`,
  `scripts/test-health103.py`, `HEALTH103-AUDIT.md`,
  `scripts/test-health102.py`, `HEALTH102-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health104/` with count token
  flipped (`PASS: 8` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health104-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health104-test-health104.log`).

## Cleanup

Scratch `tmp/phase-health104/` removed at lane end, verified absent
(`logs/phase-health104-cleanup.log`).
Deliverables only: `HEALTH104-AUDIT.md`, `scripts/test-health104.py`,
`logs/phase-health104-*.log`.
