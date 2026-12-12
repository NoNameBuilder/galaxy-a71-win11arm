# HEALTH105-AUDIT — harness health snapshot #105 (health104, health103, push175, push176 ABSENT-SKIP, devsess14 ABSENT-SKIP, pitgate12, hangsynth74, release76, assets93, tmpimage92, status83 ABSENT-SKIP, safety1, substitute stockready2; 12 listed, 9 executed PASS listed, 3 ABSENT-SKIP at turn, 10 executed runs incl. substitute PASS)

Lane HEALTH105 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each, no
retry; scratch only `tmp/phase-health105/`, removed at end). Evidence:
`logs/phase-health105-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH104-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins were intentionally
flipped); health sweeps must classify them OBSOLETE-BY-DESIGN, not
FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane. The brief
never-run/create instruction for that file was obeyed (short name only here).

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push175 executed PASS rc0 with remote equal to HEAD (line verbatim below);
push176 ABSENT-SKIP at turn (not run, no lag line).
Classified TRANSIENT-RACE: 0.

NOTE HEALTH104 release75 FAIL was harness-tail race (SHAFIX65 rc0 STOP
no-edit) per brief: HEALTH104 recorded `scripts/test-release75.py` FAIL-STATE
rc1 `RESULT FAIL: 4 checks failed` (4 tokens); that FAIL was a harness-tail
race, SHAFIX65 rc0 STOP no-edit. Successor `scripts/test-release76.py`
executed PASS rc0 here. Release75 not in this run list, no claim here.

```
PASS remote-eq-HEAD remote=ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a HEAD=ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a COMMIT=ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a
```

## HEAD (start/end)

- HEAD start: `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`
  (first capture this lane, pre-prerun; brief expected HEAD ee07a9ba
  PUSH175 per PUSH175 completion).
- HEAD prerun/turns/end: `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`
  (`logs/phase-health105-prerun.log` HEAD-start
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`; runner HEAD-at-turn captures
  same at every turn; `logs/phase-health105-end.log` HEAD-end
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`). HEAD unchanged
  start→prerun→turns→end capture; HEAD moved after end capture
  (parallel lane commit) before cleanup — final HEAD at cleanup in
  `logs/phase-health105-cleanup.log`.
- ABSENT-SKIP: 3 at turn — `scripts/test-push176.py`,
  `scripts/test-devsess14.py`, `scripts/test-status83.py` ABSENT at turn
  (not run). Substitute: `scripts/test-stockready2.py` run once PASS rc0 as
  substitute extra row (not in listed 12). Presence churn prerun→turn→end:
  `scripts/test-hangsynth74.py` and `scripts/test-tmpimage92.py` ABSENT at
  prerun, PRESENT at turn (executed PASS), PRESENT at end;
  `scripts/test-devsess14.py` ABSENT at prerun/turn, PRESENT at end
  (landed after its turn, not run); `scripts/test-assets93.py` size changed
  prerun→end (12947 B → 12956 B, audit 19020 B → 19038 B, parallel lane).

## Results (13 table rows: 12 listed incl. 3 ABSENT-SKIP at turn + 1 substitute; 10 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health104.py | 0 | (none) | logs/phase-health105-test-health104.log |
| scripts/test-health103.py | 0 | (none) | logs/phase-health105-test-health103.log |
| scripts/test-push175.py | 0 | (none) | logs/phase-health105-test-push175.log |
| scripts/test-push176.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push176.py` absent at turn (not run) | logs/phase-health105-test-push176.log |
| scripts/test-devsess14.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-devsess14.py` absent at turn (not run) | logs/phase-health105-test-devsess14.log |
| scripts/test-pitgate12.py | 0 | (none) | logs/phase-health105-test-pitgate12.log |
| scripts/test-hangsynth74.py | 0 | (none) | logs/phase-health105-test-hangsynth74.log |
| scripts/test-release76.py | 0 | (none) | logs/phase-health105-test-release76.log |
| scripts/test-assets93.py | 0 | (none) | logs/phase-health105-test-assets93.log |
| scripts/test-tmpimage92.py | 0 | (none) | logs/phase-health105-test-tmpimage92.log |
| scripts/test-status83.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-status83.py` absent at turn (not run) | logs/phase-health105-test-status83.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health105-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health105-test-stockready2.log |

Per-log overall lines: health104 `PASS`;
health103 `PASS`;
push175 `OVERALL PASS (0 fail)`;
pitgate12 `RESULT PASS: 0 failure(s), 51 checks`;
hangsynth74 `RESULT PASS`;
release76 `RESULT PASS`;
assets93 `RESULT PASS 177/177`;
tmpimage92 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status83 ABSENT-SKIP above;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.
No FAIL lines in any executed log.

FAIL classification:

- FAIL-STATE: 0 — no executed FAIL; one run each, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push175 PASS remote-eq-HEAD verbatim
  above, push176 ABSENT-SKIP not run, per brief push remote-eq-HEAD lag =
  TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 3 — `scripts/test-push176.py`, `scripts/test-devsess14.py`,
  `scripts/test-status83.py` at turn (substitute stockready2 PASS, run once).
- `scripts/test-health104.py` — PASS rc0: script PRESENT 2945 B at prerun/turn/end; `HEALTH104-AUDIT.md` PRESENT 16768 B at prerun/end; `PASS`.
- `scripts/test-health103.py` — PASS rc0: script PRESENT 2957 B at prerun/turn/end; `HEALTH103-AUDIT.md` PRESENT 15524 B at prerun/end; `PASS`.
- `scripts/test-push175.py` — PASS rc0: script PRESENT 10203 B at prerun/turn/end; `PUSH175-AUDIT.md` PRESENT 4243 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push176.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH176-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-devsess14.py` — ABSENT-SKIP at turn: script ABSENT at prerun/turn, PRESENT 5175 B at end (landed after turn, not run); `DEVSESS14-AUDIT.md` ABSENT at prerun, PRESENT 19408 B at end.
- `scripts/test-pitgate12.py` — PASS rc0: script PRESENT 7439 B at prerun/turn/end; `PITGATE12-AUDIT.md` PRESENT 8580 B at prerun/end; `RESULT PASS: 0 failure(s), 51 checks`.
- `scripts/test-hangsynth74.py` — PASS rc0: script ABSENT at prerun, PRESENT at turn (executed), PRESENT 16701 B at end; `HANGSYNTH74-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH74-AUDIT.md` PRESENT 53501 B at prerun/end; `RESULT PASS`.
- `scripts/test-release76.py` — PASS rc0: script PRESENT 15844 B at prerun/turn/end; `RELEASE76-AUDIT.md` PRESENT 28114 B at prerun/end; `RESULT PASS`.
- `scripts/test-assets93.py` — PASS rc0: script PRESENT 12947 B at prerun, 12956 B at end (size changed parallel lane); `ASSETS93-AUDIT.md` PRESENT 19020 B at prerun, 19038 B at end; `RESULT PASS 177/177`.
- `scripts/test-tmpimage92.py` — PASS rc0: script ABSENT at prerun, PRESENT at turn (executed), PRESENT 5127 B at end; `TMPIMAGE92-AUDIT.md` PRESENT 19809 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status83.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS83-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS83 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status83.py` ABSENT at prerun/turn/end (not run); `STATUS83-AUDIT.md` ABSENT at prerun/end.
- RELEASE76 — in flight per brief, listed here executed PASS:
  `scripts/test-release76.py` PRESENT 15844 B at prerun/turn/end (run once PASS rc0); `RELEASE76-AUDIT.md` PRESENT 28114 B at prerun/end.
- HANGSYNTH74 — in flight per brief, listed here executed PASS:
  `scripts/test-hangsynth74.py` ABSENT at prerun, PRESENT at turn/end 16701 B (run once PASS rc0); root `HANGSYNTH74-AUDIT.md` ABSENT, `acpi/HANGSYNTH74-AUDIT.md` PRESENT 53501 B at prerun/end.
- ASSETS93 — in flight per brief, listed here executed PASS:
  `scripts/test-assets93.py` PRESENT 12947 B at prerun, 12956 B at end (run once PASS rc0); `ASSETS93-AUDIT.md` PRESENT 19020 B at prerun, 19038 B at end.
- TMPIMAGE92 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage92.py` ABSENT at prerun, PRESENT at turn/end 5127 B (run once PASS rc0); `TMPIMAGE92-AUDIT.md` PRESENT 19809 B at prerun/end.
- DEVSESS14 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-devsess14.py` ABSENT at prerun/turn, PRESENT 5175 B at end (not run); `DEVSESS14-AUDIT.md` ABSENT at prerun, PRESENT 19408 B at end.
- PUSH176 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push176.py` ABSENT at prerun/turn/end (not run); `PUSH176-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS83/RELEASE76/HANGSYNTH74/ASSETS93/TMPIMAGE92/DEVSESS14/PUSH176 — state above each (HEAD ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a PUSH175 per PUSH175 completion; HEALTH105 start/prerun/turns/end capture same SHA).

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 3
- TOTAL: 13

TOTAL 13 = 12 listed (9 present executed at turn + 3 ABSENT-SKIP at turn:
`scripts/test-push176.py`, `scripts/test-devsess14.py`,
`scripts/test-status83.py`) + 1 substitute row
`scripts/test-stockready2.py` PASS run once;
10 executed runs, 0 FAIL among them.
PASS 10 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 3 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH104 (PASS8/FAIL1-release75-race/ABSENT4)

HEALTH104 was PASS: 8, FAIL-STATE: 1, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13 at HEAD start/prerun/turns/end
`32c1a8d8a76c0588da8f17704df887df88386cb4` (4 ABSENT-SKIP at turn push175 +
push176 + shafix64 + assets93; substitute stockready2 PASS extra row run once;
its FAIL was release75 only, harness-tail race per SHAFIX65 rc0 STOP no-edit).
HEALTH105 is PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13, HEAD start/prerun/turns/end
`ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (3 ABSENT-SKIP at turn push176 +
devsess14 + status83; substitute stockready2 PASS extra row run once).
Delta vs HEALTH104 = PASS +2, FAIL-STATE -1, TRANSIENT-RACE 0,
ABSENT -1, TOTAL 0
(both TOTAL 13 incl. 1 substitute extra row stockready2;
listed present 8→9 at turn, listed PASS 7→9, listed FAIL 1→0).

Overlap PASS→PASS both sweeps (listed): `test-health103.py`,
`test-safety1.py`; `test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT-SKIP→PASS here: `test-push175.py` (HEALTH104 ABSENT-SKIP at turn, now present executed PASS rc0), `test-assets93.py` (HEALTH104 ABSENT-SKIP at turn, now present executed PASS rc0).
Newly listed PASS here: `test-health104.py` (own predecessor), `test-pitgate12.py`, `test-hangsynth74.py`, `test-release76.py`, `test-tmpimage92.py`.
Still ABSENT-SKIP here: `test-push176.py` (ABSENT-SKIP in HEALTH104 too).
Newly listed ABSENT-SKIP here: `test-devsess14.py`, `test-status83.py`.
Not in this run list (in HEALTH104, no claim here): `test-health102.py`,
`test-shafix64.py`, `test-stocksess13.py`, `test-hangsynth73.py`,
`test-release75.py`, `test-tmpimage90.py`, `test-status81.py`.
Release75 FAIL→release76 PASS successor note: HEALTH104 release75 FAIL was
harness-tail race (SHAFIX65 rc0 STOP no-edit); release76 PASS rc0 here.

In-flight state changes since HEALTH104: PUSH175 script+audit PRESENT, executed PASS (was ABSENT-SKIP);
PUSH176 script+audit ABSENT at end (not run, ABSENT-SKIP in HEALTH104 too);
DEVSESS14 script ABSENT at turn (not run), PRESENT 5175 B at end, audit PRESENT 19408 B at end;
STATUS83 script+audit ABSENT at end (not run, newly listed);
RELEASE76 script+audit PRESENT, executed PASS (successor to RELEASE75 FAIL-race);
HANGSYNTH74 script PRESENT at turn/end, executed PASS (successor hangsynth73 PASS in HEALTH104), root audit ABSENT, acpi audit PRESENT 53501 B;
ASSETS93 script+audit PRESENT, executed PASS (was ABSENT-SKIP in HEALTH104);
TMPIMAGE92 script PRESENT at turn/end, executed PASS, audit PRESENT (successor to TMPIMAGE90 PASS);
HEAD `32c1a8d8a76c0588da8f17704df887df88386cb4` HEALTH104 start/prerun/turns/end → `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` HEALTH105 start/prerun/turns/end;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health105.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 3`, `TOTAL: 13`), HEAD SHAs
  (`ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`,
  `32c1a8d8a76c0588da8f17704df887df88386cb4`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a HEAD=ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a COMMIT=ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`,
  `harness-tail race`,
  `SHAFIX65 rc0 STOP no-edit`,
  `RESULT PASS: 0 failure(s), 51 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `RESULT PASS 177/177`,
  `RESULT PASS`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status83.py`,
  `STATUS83-AUDIT.md`, `scripts/test-release76.py`, `RELEASE76-AUDIT.md`,
  `scripts/test-hangsynth74.py`, `HANGSYNTH74-AUDIT.md`, `acpi/HANGSYNTH74-AUDIT.md`,
  `scripts/test-assets93.py`, `ASSETS93-AUDIT.md`,
  `scripts/test-tmpimage92.py`, `TMPIMAGE92-AUDIT.md`,
  `scripts/test-devsess14.py`, `DEVSESS14-AUDIT.md`,
  `scripts/test-push175.py`, `PUSH175-AUDIT.md`,
  `scripts/test-push176.py`, `PUSH176-AUDIT.md`,
  `scripts/test-pitgate12.py`, `PITGATE12-AUDIT.md`,
  `scripts/test-health104.py`, `HEALTH104-AUDIT.md`,
  `scripts/test-health103.py`, `HEALTH103-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health105/` with count token
  flipped (`PASS: 10` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health105-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health105-test-health105.log`).

## Cleanup

Scratch `tmp/phase-health105/` removed at lane end, verified absent
(`logs/phase-health105-cleanup.log`).
Deliverables only: `HEALTH105-AUDIT.md`, `scripts/test-health105.py`,
`logs/phase-health105-*.log`.
