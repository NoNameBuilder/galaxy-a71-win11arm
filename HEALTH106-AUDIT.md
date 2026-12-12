# HEALTH106-AUDIT — harness health snapshot #106 (health105, health104, push176, push177 ABSENT-SKIP, photorec12, devsess14, hangsynth75 ABSENT-SKIP, release77, assets94, tmpimage93, status83, safety1, substitute stockready2; 12 listed, 10 executed PASS listed, 2 ABSENT-SKIP at turn, 11 executed runs incl. substitute PASS)

Lane HEALTH106 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential, one run each, no
retry; scratch only `tmp/phase-health106/`, removed at end). Evidence:
`logs/phase-health106-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH105-AUDIT.md` — OBSOLETE-BY-DESIGN set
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
push176 executed PASS rc0 with remote equal to HEAD (line verbatim below);
push177 ABSENT-SKIP at turn (not run, no lag line).
Classified TRANSIENT-RACE: 0.

```
PASS remote-eq-HEAD remote=af53e403713e7e749e434890088656a83caba748 HEAD=af53e403713e7e749e434890088656a83caba748 COMMIT=af53e403713e7e749e434890088656a83caba748
```

## HEAD (start/end)

- HEAD start: `af53e403713e7e749e434890088656a83caba748`
  (first capture this lane, pre-prerun; brief noted HEAD af53e403… sighted
  HEALTH105 cleanup, likely PUSH176).
- HEAD prerun/turns/end: `af53e403713e7e749e434890088656a83caba748`
  (`logs/phase-health106-prerun.log` HEAD-start
  `af53e403713e7e749e434890088656a83caba748`; runner HEAD-at-turn captures
  same at every turn; `logs/phase-health106-end.log` HEAD-end
  `af53e403713e7e749e434890088656a83caba748`). HEAD unchanged
  start→prerun→turns→end.
- ABSENT-SKIP: 2 at turn — `scripts/test-push177.py`,
  `scripts/test-hangsynth75.py` ABSENT at turn
  (not run). Substitute: `scripts/test-stockready2.py` run once PASS rc0 as
  substitute extra row (not in listed 12). Presence churn prerun→turn→end:
  `scripts/test-photorec12.py` ABSENT at prerun, PRESENT at turn (executed PASS), PRESENT at end.

## Results (13 table rows: 12 listed incl. 2 ABSENT-SKIP at turn + 1 substitute; 11 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health105.py | 0 | (none) | logs/phase-health106-test-health105.log |
| scripts/test-health104.py | 0 | (none) | logs/phase-health106-test-health104.log |
| scripts/test-push176.py | 0 | (none) | logs/phase-health106-test-push176.log |
| scripts/test-push177.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push177.py` absent at turn (not run) | logs/phase-health106-test-push177.log |
| scripts/test-photorec12.py | 0 | (none) | logs/phase-health106-test-photorec12.log |
| scripts/test-devsess14.py | 0 | (none) | logs/phase-health106-test-devsess14.log |
| scripts/test-hangsynth75.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-hangsynth75.py` absent at turn (not run) | logs/phase-health106-test-hangsynth75.log |
| scripts/test-release77.py | 0 | (none) | logs/phase-health106-test-release77.log |
| scripts/test-assets94.py | 0 | (none) | logs/phase-health106-test-assets94.log |
| scripts/test-tmpimage93.py | 0 | (none) | logs/phase-health106-test-tmpimage93.log |
| scripts/test-status83.py | 0 | (none) | logs/phase-health106-test-status83.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health106-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health106-test-stockready2.log |

Per-log overall lines: health105 `PASS`;
health104 `PASS`;
push176 `OVERALL PASS (0 fail)`;
photorec12 `RESULT passes=87 fails=0 scratch_absent=True` / `OVERALL PASS`;
devsess14 `RESULT PASS: 0 failure(s), 72 checks`;
release77 `RESULT PASS`;
assets94 `RESULT PASS 127/127`;
tmpimage93 `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status83 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No Traceback in any executed log.
No FAIL lines in any executed log.

FAIL classification:

- FAIL-STATE: 0 — no executed FAIL; one run each, no retry.
- TRANSIENT-RACE: 0 — no occurrence; push176 PASS remote-eq-HEAD verbatim
  above, push177 ABSENT-SKIP not run, per brief push remote-eq-HEAD lag =
  TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout, no Traceback), one run each, no retry.
- ABSENT: 2 — `scripts/test-push177.py`, `scripts/test-hangsynth75.py`
  at turn (substitute stockready2 PASS, run once).
- `scripts/test-health105.py` — PASS rc0: script PRESENT 3102 B at prerun/turn/end; `HEALTH105-AUDIT.md` PRESENT 16369 B at prerun/end; `PASS`.
- `scripts/test-health104.py` — PASS rc0: script PRESENT 2945 B at prerun/turn/end; `HEALTH104-AUDIT.md` PRESENT 16768 B at prerun/end; `PASS`.
- `scripts/test-push176.py` — PASS rc0: script PRESENT 10203 B at prerun/turn/end; `PUSH176-AUDIT.md` PRESENT 4086 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push177.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH177-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-photorec12.py` — PASS rc0: script ABSENT at prerun, PRESENT at turn (executed), PRESENT 7228 B at end; `PHOTOREC12-AUDIT.md` PRESENT 13213 B at prerun/end; `RESULT passes=87 fails=0 scratch_absent=True` / `OVERALL PASS`.
- `scripts/test-devsess14.py` — PASS rc0: script PRESENT 5175 B at prerun/turn/end; `DEVSESS14-AUDIT.md` PRESENT 19408 B at prerun/end; `RESULT PASS: 0 failure(s), 72 checks`.
- `scripts/test-hangsynth75.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `HANGSYNTH75-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH75-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release77.py` — PASS rc0: script PRESENT 15541 B at prerun/turn/end; `RELEASE77-AUDIT.md` PRESENT 29592 B at prerun/end; `RESULT PASS`.
- `scripts/test-assets94.py` — PASS rc0: script PRESENT 10345 B at prerun/turn/end; `ASSETS94-AUDIT.md` PRESENT 16253 B at prerun/end; `RESULT PASS 127/127`.
- `scripts/test-tmpimage93.py` — PASS rc0: script PRESENT 5235 B at prerun/turn/end; `TMPIMAGE93-AUDIT.md` PRESENT 19754 B at prerun/end; `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status83.py` — PASS rc0: script PRESENT 15285 B at prerun/turn/end; `STATUS83-AUDIT.md` PRESENT 45084 B at prerun/end; `RESULT PASS`.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS83 — in flight per brief, listed here executed PASS:
  `scripts/test-status83.py` PRESENT 15285 B at prerun/turn/end (run once PASS rc0); `STATUS83-AUDIT.md` PRESENT 45084 B at prerun/end.
- RELEASE77 — in flight per brief, listed here executed PASS:
  `scripts/test-release77.py` PRESENT 15541 B at prerun/turn/end (run once PASS rc0); `RELEASE77-AUDIT.md` PRESENT 29592 B at prerun/end.
- HANGSYNTH75 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth75.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH75-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH75-AUDIT.md` ABSENT at prerun/end.
- ASSETS94 — in flight per brief, listed here executed PASS:
  `scripts/test-assets94.py` PRESENT 10345 B at prerun/turn/end (run once PASS rc0); `ASSETS94-AUDIT.md` PRESENT 16253 B at prerun/end.
- TMPIMAGE93 — in flight per brief, listed here executed PASS:
  `scripts/test-tmpimage93.py` PRESENT 5235 B at prerun/turn/end (run once PASS rc0); `TMPIMAGE93-AUDIT.md` PRESENT 19754 B at prerun/end.
- PHOTOREC12 — in flight per brief, listed here executed PASS:
  `scripts/test-photorec12.py` ABSENT at prerun, PRESENT at turn/end 7228 B (run once PASS rc0); `PHOTOREC12-AUDIT.md` PRESENT 13213 B at prerun/end.
- PUSH176 — in flight per brief, listed here executed PASS:
  `scripts/test-push176.py` PRESENT 10203 B at prerun/turn/end (run once PASS rc0); `PUSH176-AUDIT.md` PRESENT 4086 B at prerun/end; HEAD af53e403… confirmed by push176 PASS remote-eq-HEAD line verbatim above.

In-flight set per brief: STATUS83/RELEASE77/HANGSYNTH75/ASSETS94/TMPIMAGE93/PHOTOREC12/PUSH176 — state above each (HEAD af53e403713e7e749e434890088656a83caba748 PUSH176 per push176 PASS; HEALTH106 start/prerun/turns/end capture same SHA).

## Summary counts

- PASS: 11
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 12 listed (10 present executed at turn + 2 ABSENT-SKIP at turn:
`scripts/test-push177.py`, `scripts/test-hangsynth75.py`) + 1 substitute row
`scripts/test-stockready2.py` PASS run once;
11 executed runs, 0 FAIL among them.
PASS 11 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 2 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH105 (PASS10/ABSENT3-push176,devsess14,status83)

HEALTH105 was PASS: 10, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 3, TOTAL: 13 at HEAD start/prerun/turns/end
`ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (3 ABSENT-SKIP at turn push176 +
devsess14 + status83; substitute stockready2 PASS extra row run once;
10 PASS incl. substitute, 9 listed PASS).
HEALTH106 is PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 2, TOTAL: 13, HEAD start/prerun/turns/end
`af53e403713e7e749e434890088656a83caba748` (2 ABSENT-SKIP at turn push177 +
hangsynth75; substitute stockready2 PASS extra row run once).
Delta vs HEALTH105 = PASS +1, FAIL-STATE 0, TRANSIENT-RACE 0,
ABSENT -1, TOTAL 0
(both TOTAL 13 incl. 1 substitute extra row stockready2;
listed present 9→10 at turn, listed PASS 9→10, listed FAIL 0→0).

Overlap PASS→PASS both sweeps (listed): `test-health104.py`,
`test-safety1.py`; `test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT-SKIP→PASS here: `test-push176.py` (HEALTH105 ABSENT-SKIP at turn, now present executed PASS rc0), `test-devsess14.py` (HEALTH105 ABSENT-SKIP at turn, now present executed PASS rc0), `test-status83.py` (HEALTH105 ABSENT-SKIP at turn, now present executed PASS rc0).
Newly listed PASS here: `test-health105.py` (own predecessor), `test-photorec12.py`, `test-release77.py`, `test-assets94.py`, `test-tmpimage93.py`.
Still ABSENT-SKIP here: (none from HEALTH105 set; all three now PASS).
Newly listed ABSENT-SKIP here: `test-push177.py`, `test-hangsynth75.py`.
Not in this run list (in HEALTH105, no claim here): `test-health103.py`,
`test-push175.py`, `test-pitgate12.py`, `test-hangsynth74.py`,
`test-release76.py`, `test-assets93.py`, `test-tmpimage92.py`.

In-flight state changes since HEALTH105: PUSH176 script+audit PRESENT, executed PASS (was ABSENT-SKIP; HEAD af53e403… sighted HEALTH105 cleanup, likely PUSH176, now confirmed);
DEVSESS14 script+audit PRESENT, executed PASS (was ABSENT-SKIP at turn);
STATUS83 script+audit PRESENT, executed PASS (was ABSENT-SKIP);
RELEASE77 script+audit PRESENT, executed PASS (successor to RELEASE76 PASS);
HANGSYNTH75 script+audit ABSENT at end (not run, newly listed ABSENT-SKIP), successor to HANGSYNTH74 PASS;
ASSETS94 script+audit PRESENT, executed PASS (successor to ASSETS93 PASS);
TMPIMAGE93 script+audit PRESENT, executed PASS (successor to TMPIMAGE92 PASS);
PHOTOREC12 script PRESENT at turn/end, executed PASS, audit PRESENT;
PUSH177 script+audit ABSENT at end (not run, newly listed ABSENT-SKIP);
HEAD `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` HEALTH105 start/prerun/turns/end → `af53e403713e7e749e434890088656a83caba748` HEALTH106 start/prerun/turns/end;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health106.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`af53e403713e7e749e434890088656a83caba748`,
  `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD remote=af53e403713e7e749e434890088656a83caba748 HEAD=af53e403713e7e749e434890088656a83caba748 COMMIT=af53e403713e7e749e434890088656a83caba748`,
  `RESULT PASS 127/127`,
  `RESULT passes=87 fails=0 scratch_absent=True`,
  `RESULT PASS: 0 failure(s), 72 checks`,
  `PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  `RESULT PASS`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status83.py`,
  `STATUS83-AUDIT.md`, `scripts/test-release77.py`, `RELEASE77-AUDIT.md`,
  `scripts/test-hangsynth75.py`, `HANGSYNTH75-AUDIT.md`, `acpi/HANGSYNTH75-AUDIT.md`,
  `scripts/test-assets94.py`, `ASSETS94-AUDIT.md`,
  `scripts/test-tmpimage93.py`, `TMPIMAGE93-AUDIT.md`,
  `scripts/test-photorec12.py`, `PHOTOREC12-AUDIT.md`,
  `scripts/test-devsess14.py`, `DEVSESS14-AUDIT.md`,
  `scripts/test-push176.py`, `PUSH176-AUDIT.md`,
  `scripts/test-push177.py`, `PUSH177-AUDIT.md`,
  `scripts/test-health105.py`, `HEALTH105-AUDIT.md`,
  `scripts/test-health104.py`, `HEALTH104-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health106/` with count token
  flipped (`PASS: 11` → `PASS: 12`) must FAIL rc1
  (`logs/phase-health106-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health106-test-health106.log`).

## Cleanup

Scratch `tmp/phase-health106/` removed at lane end, verified absent
(`logs/phase-health106-cleanup.log`).
Deliverables only: `HEALTH106-AUDIT.md`, `scripts/test-health106.py`,
`logs/phase-health106-*.log`.
