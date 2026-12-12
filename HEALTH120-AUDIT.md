# HEALTH120-AUDIT — harness health snapshot #120 (health119, health118, push186, push187, phoneready17, photorec15, hangsynth85, release90, assets109, tmpimage110, status94, safety1, substitute stockready2; 12 listed, 7 executed PASS listed, 8 executed PASS incl. substitute, 5 ABSENT at turn)

Lane HEALTH120 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, one run
each, no retry; scratch only `tmp/phase-health120/`, removed at end).
Evidence: `logs/phase-health120-*.log`, never staged by this lane.

Read first via predecessor format: `HEALTH119-AUDIT.md` — OBSOLETE-BY-DESIGN set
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

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push186 PASS with remote-eq-HEAD equal at turn (quoted
below). Classified TRANSIENT-RACE: 0.

NOTE HEALTH119 in-flight state: brief states in-flight
STATUS94/RELEASE90/HANGSYNTH85/ASSETS109/TMPIMAGE110/PHONEREADY17/PUSH187
at HEAD `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` per HEALTH119 final
(sighted there); state at prerun/turn/end below. HEAD stable:
`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` at this lane start, stable within lane.

## HEAD (start/end)

- HEAD start (first capture this lane, pre-prerun probe):
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` (brief-noted HEAD
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` per HEALTH119 final; no commit by
  this lane).
- HEAD prerun/turns: `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`
  (`logs/phase-health120-prerun.log` HEAD
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`; runner HEAD-at-turn captures
  same at every turn).
- HEAD end: `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`
  (`logs/phase-health120-end.log` HEAD-end
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`). HEAD stable
  start→prerun→turns→end-capture; final captured at cleanup in
  `logs/phase-health120-cleanup.log` (no commit by this lane).
- ABSENT-SKIP: 5 at turn — `scripts/test-push187.py`,
  `scripts/test-hangsynth85.py`, `scripts/test-assets109.py`,
  `scripts/test-tmpimage110.py`, `scripts/test-status94.py`
  ABSENT at turn (not run). Substitute:
  `scripts/test-stockready2.py` run once PASS rc0 as substitute extra row
  (not in listed 12; condition met: absent listed slots).
- Presence churn prerun→turn→end: `acpi/HANGSYNTH85-AUDIT.md` ABSENT at
  prerun/turn → PRESENT 75534 B at end (script still ABSENT at turn/end,
  ABSENT-SKIP stands, not run).

## Results (13 table rows: 12 listed, 5 ABSENT-SKIP at turn + 1 substitute; 8 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health119.py | 0 | (none) | logs/phase-health120-test-health119.log |
| scripts/test-health118.py | 0 | (none) | logs/phase-health120-test-health118.log |
| scripts/test-push186.py | 0 | (none) | logs/phase-health120-test-push186.log |
| scripts/test-push187.py | ABSENT-SKIP | (not run) | logs/phase-health120-test-push187.log |
| scripts/test-phoneready17.py | 0 | (none) | logs/phase-health120-test-phoneready17.log |
| scripts/test-photorec15.py | 0 | (none) | logs/phase-health120-test-photorec15.log |
| scripts/test-hangsynth85.py | ABSENT-SKIP | (not run) | logs/phase-health120-test-hangsynth85.log |
| scripts/test-release90.py | 0 | (none) | logs/phase-health120-test-release90.log |
| scripts/test-assets109.py | ABSENT-SKIP | (not run) | logs/phase-health120-test-assets109.log |
| scripts/test-tmpimage110.py | ABSENT-SKIP | (not run) | logs/phase-health120-test-tmpimage110.log |
| scripts/test-status94.py | ABSENT-SKIP | (not run) | logs/phase-health120-test-status94.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health120-test-safety1.log |
| scripts/test-stockready2.py (substitute for absent listed slots) | 0 | (none) | logs/phase-health120-test-stockready2.log |

Per-log overall lines: health119 `PASS`;
health118 `PASS`;
push186 `OVERALL PASS (0 fail)`;
phoneready17 `OVERALL PASS`;
photorec15 `OVERALL PASS`;
release90 `RESULT PASS`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
stockready2 (substitute) `PASS`. No FAIL assert lines, no Traceback, no
SyntaxError in any executed log here (only `ok` token lines naming
FAIL-STATE token inside health119/health118 logs).
Push remote-eq-HEAD line verbatim:
`PASS remote-eq-HEAD remote=6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 HEAD=6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 COMMIT=6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` (push186).

FAIL classification:

- FAIL-STATE: 0 (no rc1 executed run; no retry).
- TRANSIENT-RACE: 0 — no occurrence; push186 PASS remote-eq-HEAD
  equal at turn, per brief push remote-eq-HEAD lag =
  TRANSIENT-RACE class quoted, not FAIL-STATE for pure HEAD-move lag.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT: 5 — `scripts/test-push187.py`, `scripts/test-hangsynth85.py`,
  `scripts/test-assets109.py`, `scripts/test-tmpimage110.py`,
  `scripts/test-status94.py`
  absent at turn (ABSENT-SKIP, not run);
  substitute stockready2 PASS, run once.
- `scripts/test-health119.py` — PASS rc0: script PRESENT 2976 B at prerun/turn/end; `HEALTH119-AUDIT.md` PRESENT 15904 B at prerun/end; `PASS`. Prior HEAD in that audit: `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`, final there `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`.
- `scripts/test-health118.py` — PASS rc0: script PRESENT 3094 B at prerun/turn/end; `HEALTH118-AUDIT.md` PRESENT 16210 B at prerun/end; `PASS`.
- `scripts/test-push186.py` — PASS rc0: script PRESENT 10122 B at prerun/turn/end (run once); `PUSH186-AUDIT.md` PRESENT 4135 B at prerun/end; `OVERALL PASS (0 fail)`.
- `scripts/test-push187.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `PUSH187-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-phoneready17.py` — PASS rc0: script PRESENT 11100 B at prerun/turn/end (run once); `PHONEREADY17-AUDIT.md` PRESENT 9320 B at prerun/end; `OVERALL PASS`.
- `scripts/test-photorec15.py` — PASS rc0: script PRESENT 7543 B at prerun/turn/end (run once); `PHOTOREC15-AUDIT.md` PRESENT 13211 B at prerun/end; `OVERALL PASS`.
- `scripts/test-hangsynth85.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `HANGSYNTH85-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH85-AUDIT.md` ABSENT at prerun, PRESENT 75534 B at end.
- `scripts/test-release90.py` — PASS rc0: script PRESENT 16016 B at prerun/turn/end (run once); `RELEASE90-AUDIT.md` PRESENT 27835 B at prerun/end; `RESULT PASS`.
- `scripts/test-assets109.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `ASSETS109-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-tmpimage110.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `TMPIMAGE110-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-status94.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end (not run); `STATUS94-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/end; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-stockready2.py` — PASS rc0 substitute: script PRESENT 8236 B at prerun/turn/end; `STOCKREADY2-AUDIT.md` PRESENT 5881 B at prerun/end; run once only.

## Deliberately excluded / in-flight (state at prerun / turn / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/end (5225 B, 10706 B, 4930 B, sizes unchanged);
  forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS94 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status94.py` ABSENT at prerun/turn/end (not run); `STATUS94-AUDIT.md` ABSENT at prerun/end.
- RELEASE90 — in flight per brief, listed here executed PASS:
  `scripts/test-release90.py` PRESENT 16016 B at prerun/turn/end (run once PASS rc0); `RELEASE90-AUDIT.md` PRESENT 27835 B at prerun/end.
- HANGSYNTH85 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth85.py` ABSENT at prerun/turn/end (not run); `HANGSYNTH85-AUDIT.md` ABSENT at prerun/end, `acpi/HANGSYNTH85-AUDIT.md` ABSENT at prerun, PRESENT 75534 B at end.
- ASSETS109 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets109.py` ABSENT at prerun/turn/end (not run); `ASSETS109-AUDIT.md` ABSENT at prerun/end.
- TMPIMAGE110 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage110.py` ABSENT at prerun/turn/end (not run); `TMPIMAGE110-AUDIT.md` ABSENT at prerun/end.
- PHONEREADY17 — in flight per brief, listed here executed PASS:
  `scripts/test-phoneready17.py` PRESENT 11100 B at prerun/turn/end (run once PASS rc0); `PHONEREADY17-AUDIT.md` PRESENT 9320 B at prerun/end.
- PUSH187 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push187.py` ABSENT at prerun/turn/end (not run); `PUSH187-AUDIT.md` ABSENT at prerun/end.

In-flight set per brief: STATUS94/RELEASE90/HANGSYNTH85/ASSETS109/TMPIMAGE110/PHONEREADY17/PUSH187 — state above each (HEAD `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` per HEALTH119 final / HEALTH120 start/prerun/turns/end `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`).

## Summary counts

- PASS: 8
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 5
- TOTAL: 13

TOTAL 13 = 12 listed (7 present executed PASS + 5 ABSENT-SKIP at turn)
+ 1 substitute row `scripts/test-stockready2.py` PASS run once;
8 executed runs, 0 FAIL among them.
PASS 8 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 5 = 13.

FAIL harnesses (0): (none)

## Delta vs HEALTH119 (PASS: 9, ABSENT: 4)

HEALTH119 was PASS: 9, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 4, TOTAL: 13 at HEAD start/prerun/turns/end-capture
`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` → final (cleanup)
`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` (4 ABSENT-SKIP at turn
push187/release90/assets108/tmpimage109; substitute stockready2
PASS extra row run once).
HEALTH120 is PASS: 8, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 5, TOTAL: 13, HEAD start/prerun/turns/end-capture
`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` → final (cleanup)
captured in cleanup log (5 ABSENT-SKIP at turn push187/hangsynth85/assets109/tmpimage110/status94; substitute stockready2
PASS extra row run once).
Delta vs HEALTH119 = PASS -1, FAIL-STATE 0, TRANSIENT-RACE 0,
ABSENT +1, TOTAL 0
(HEALTH119 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
HEALTH120 TOTAL 13 incl. 1 substitute extra row stockready2, 12 listed;
listed present 8→7 at turn, listed PASS 8→7, listed FAIL 0→0).

Overlap PASS→PASS both sweeps (listed): `test-health118.py`,
`test-push186.py`, `test-photorec15.py`, `test-safety1.py`;
`test-stockready2.py` PASS both sweeps (substitute extra row both).
ABSENT→PASS here: `test-release90.py` (ABSENT-SKIP at turn in HEALTH119, now PASS listed).
Newly listed PASS here: `test-health119.py` (predecessor harness),
`test-phoneready17.py`.
Newly listed FAIL here: none.
Newly listed ABSENT-SKIP here: `test-hangsynth85.py`, `test-assets109.py`, `test-tmpimage110.py`, `test-status94.py`; continuing ABSENT-SKIP: `test-push187.py`.
Not in this run list (in HEALTH119, no claim here): `test-health117.py`,
`test-phoneready16.py`, `test-hangsynth84.py`,
`test-assets108.py`, `test-tmpimage109.py`, `test-status93.py`.

In-flight state changes since HEALTH119: STATUS94 script+audit still ABSENT, ABSENT-SKIP (successor to STATUS93 PASS there);
RELEASE90 script PRESENT 16016 B + audit PRESENT 27835 B executed PASS (ABSENT-SKIP at turn there);
HANGSYNTH85 script still ABSENT, ABSENT-SKIP, root audit still ABSENT, acpi audit PRESENT 75534 B at end (successor to HANGSYNTH84 PASS there);
ASSETS109 script+audit still ABSENT, ABSENT-SKIP (successor to ASSETS108 ABSENT-SKIP there);
TMPIMAGE110 script+audit still ABSENT, ABSENT-SKIP (successor to TMPIMAGE109 ABSENT-SKIP there);
PHONEREADY17 script PRESENT 11100 B + audit PRESENT 9320 B executed PASS (successor to PHONEREADY16 PASS there);
PUSH187 script+audit still ABSENT, ABSENT-SKIP (ABSENT-SKIP there);
HEAD `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` HEALTH119 start/prerun/turns/end-capture →
`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` HEALTH120
start/prerun/turns/end-capture → final HEALTH120 (cleanup);
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health120.py` (stdlib): asserts count tokens
  (`PASS: 8`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`), HEAD SHAs
  (`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `PASS remote-eq-HEAD`,
  `PASS remote-eq-HEAD remote=6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 HEAD=6ba012e9a1378bd96f3a83325801fcd8ab7e1f35 COMMIT=6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`,
  `OVERALL PASS (0 fail)`,
  `OVERALL PASS`,
  `RESULT PASS`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `PASS`,
  every table harness name (13 rows incl. `scripts/test-stockready2.py`
  substitute statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status94.py`,
  `STATUS94-AUDIT.md`, `scripts/test-release90.py`, `RELEASE90-AUDIT.md`,
  `scripts/test-hangsynth85.py`, `HANGSYNTH85-AUDIT.md`, `acpi/HANGSYNTH85-AUDIT.md`,
  `scripts/test-assets109.py`, `ASSETS109-AUDIT.md`,
  `scripts/test-tmpimage110.py`, `TMPIMAGE110-AUDIT.md`,
  `scripts/test-phoneready17.py`, `PHONEREADY17-AUDIT.md`,
  `scripts/test-push186.py`, `PUSH186-AUDIT.md`,
  `scripts/test-push187.py`, `PUSH187-AUDIT.md`,
  `scripts/test-health119.py`, `HEALTH119-AUDIT.md`,
  `scripts/test-health118.py`, `HEALTH118-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health120/` with count token
  flipped (`PASS: 8` → `PASS: 9`) must FAIL rc1
  (`logs/phase-health120-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health120-test-health120.log`).

## Cleanup

Scratch `tmp/phase-health120/` removed at lane end, verified absent
(`logs/phase-health120-cleanup.log`).
Deliverables only: `HEALTH120-AUDIT.md`, `scripts/test-health120.py`,
`logs/phase-health120-*.log`.
