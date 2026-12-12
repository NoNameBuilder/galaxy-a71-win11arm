# HEALTH67-AUDIT — harness health snapshot #67 (health66, health65, push135, push136, devsess5, pitgate3, hangsynth41, release37, assets48, tmpimage39, status47, safety1; 12 of 12 listed present at turn, 0 ABSENT-SKIP, substitute stockready2 not needed)

Lane HEALTH67 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health67/`, removed at end). Evidence:
`logs/phase-health67-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, forbidden-name (short: outcome4),
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.
Full forbidden filename not reproduced in this audit/harness per brief;
that file was not created, edited, or run by this lane.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief): push
remote-eq-HEAD lag = TRANSIENT-RACE class with line quoted verbatim, do
NOT call FAIL-STATE for pure HEAD-move lag. No occurrence this sweep:
push135 PASS rc0 with verbatim
`PASS remote-eq-HEAD remote=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d HEAD=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d COMMIT=21f52228c47fe68576884334584304d372cc4968`;
push136 PASS rc0 with verbatim
`PASS remote-eq-HEAD remote=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d HEAD=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d COMMIT=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d`.
Classified TRANSIENT-RACE: 0, below.

## HEAD (start/end)

- HEAD start (first probe this turn): `c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d`
  (= HEAD c7a74b76 per HEALTH66 cleanup, stated in brief).
  HEAD at start/prerun/turns: prerun
  (`logs/phase-health67-prerun.log`, 2026-12-12T03:29:51+02:00), every
  listed harness turn (headers in each log), and first end capture
  (`logs/phase-health67-end.log`, 2026-12-12T03:30:02+02:00) all
  `c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d`. Concurrent HEAD move after
  turns, before seed/harness67 runs: final HEAD
  `d49afff77607e5071d812178de04157ae1e52f20` (rev-parse only, no claim
  about commit contents; listed harnesses NOT rerun — one run each at
  c7a74b76). HEAD start/end therefore differ: start
  `c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d`, end
  `d49afff77607e5071d812178de04157ae1e52f20`.
- Prior HEAD `21f52228c47fe68576884334584304d372cc4968` (HEALTH66
  start/prerun/turns/end) recorded for delta only.
- ABSENT-SKIP: 0 at run turn — all 12 listed scripts PRESENT at
  prerun/turn/end; substitute `scripts/test-stockready2.py` PRESENT
  8236 B at prerun/end but NOT run (no absent slot). No retry (>1 cap
  respected; each harness run once).

## Results (12 table rows: 12 listed; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health66.py | 0 | (none) | logs/phase-health67-test-health66.py.log |
| scripts/test-health65.py | 0 | (none) | logs/phase-health67-test-health65.py.log |
| scripts/test-push135.py | 0 | (none) | logs/phase-health67-test-push135.py.log |
| scripts/test-push136.py | 0 | (none) | logs/phase-health67-test-push136.py.log |
| scripts/test-devsess5.py | 0 | (none) | logs/phase-health67-test-devsess5.py.log |
| scripts/test-pitgate3.py | 0 | (none) | logs/phase-health67-test-pitgate3.py.log |
| scripts/test-hangsynth41.py | 0 | (none) | logs/phase-health67-test-hangsynth41.py.log |
| scripts/test-release37.py | 0 | (none) | logs/phase-health67-test-release37.py.log |
| scripts/test-assets48.py | 0 | (none) | logs/phase-health67-test-assets48.py.log |
| scripts/test-tmpimage39.py | 0 | (none) | logs/phase-health67-test-tmpimage39.py.log |
| scripts/test-status47.py | 0 | (none) | logs/phase-health67-test-status47.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health67-test-safety1.py.log |

Per-log overall lines: health66 `PASS`; health65 `PASS`; push135
`OVERALL PASS (0 fail)`; push136 `OVERALL PASS (0 fail)`; devsess5
`RESULT PASS: 0 failure(s), 53 checks`; pitgate3
`RESULT PASS: 0 failure(s), 46 checks`; hangsynth41 `RESULT PASS`;
release37 `RESULT PASS`; assets48 `RESULT PASS 132/132`;
tmpimage39 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
status47 `RESULT PASS`; safety1 `RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- FAIL-STATE: 0 — none.
- TRANSIENT-RACE: 0 — no occurrence; push135/push136 remote-eq-HEAD PASS
  verbatim above (remote=HEAD=c7a74b76), per brief not FAIL-STATE in any case.
- ENV: 0 (no rc 124/timeout), one run each, no retry.
- ABSENT-SKIP: 0 — none; `scripts/test-stockready2.py` substitute not run.
- `scripts/test-health66.py` — PASS rc0 (own predecessor): script
  PRESENT 3572 B at prerun and end; `HEALTH66-AUDIT.md` PRESENT
  14460 B at prerun/end.
- `scripts/test-health65.py` — PASS rc0: script PRESENT 3453 B at
  prerun and end; `HEALTH65-AUDIT.md` PRESENT 15046 B at prerun/end.
- `scripts/test-push135.py` — PASS rc0: script PRESENT 9742 B at
  prerun/turn/end; `PUSH135-AUDIT.md` PRESENT 3890 B at prerun/end.
- `scripts/test-push136.py` — PASS rc0: script PRESENT 9739 B at
  prerun/turn/end; `PUSH136-AUDIT.md` PRESENT 4045 B at prerun/end.
- `scripts/test-devsess5.py` — PASS rc0: script PRESENT 4458 B at
  prerun/turn/end; `DEVSESS5-AUDIT.md` PRESENT 19707 B at prerun/end.
- `scripts/test-pitgate3.py` — PASS rc0: script PRESENT 7527 B at
  prerun/turn/end; `PITGATE3-AUDIT.md` PRESENT 8155 B at prerun/end.
- `scripts/test-hangsynth41.py` — PASS rc0: script PRESENT 19885 B at
  prerun/turn/end; `acpi/HANGSYNTH41-AUDIT.md` PRESENT 62572 B at
  prerun/end; root `HANGSYNTH41-AUDIT.md` ABSENT at prerun/end.
- `scripts/test-release37.py` — PASS rc0: script PRESENT 26687 B at
  prerun/turn/end; `RELEASE37-AUDIT.md` PRESENT 36183 B at prerun/end.
- `scripts/test-assets48.py` — PASS rc0: script PRESENT 10708 B at
  prerun/turn/end; `ASSETS48-AUDIT.md` PRESENT 16291 B at prerun/end.
- `scripts/test-tmpimage39.py` — PASS rc0: script PRESENT 4145 B at
  prerun/turn/end; `TMPIMAGE39-AUDIT.md` PRESENT 18181 B at prerun/end.
- `scripts/test-status47.py` — PASS rc0: script PRESENT 18843 B at
  prerun/turn/end; `STATUS47-AUDIT.md` PRESENT 44673 B at prerun/end.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT
  10359 B at prerun/turn/end; `SAFETY1-AUDIT.md` PRESENT 51598 B at
  prerun/end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun and end (5225 B, 10706 B, 4930 B, sizes unchanged
  vs prerun); forbidden-name file not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded,
  not executed).
- STATUS48 — in flight per brief, not listed/run here:
  `scripts/test-status48.py` ABSENT at prerun/end;
  `STATUS48-AUDIT.md` ABSENT at prerun/end. Not run.
- RELEASE38 — in flight per brief, not listed/run here (release37 listed PASS):
  `scripts/test-release38.py` PRESENT 17989 B at prerun/end;
  `RELEASE38-AUDIT.md` PRESENT 34707 B at prerun/end. Not run.
- HANGSYNTH42 — in flight per brief, not listed/run here (hangsynth41
  listed PASS): `scripts/test-hangsynth42.py` PRESENT 19824 B at prerun/end;
  `acpi/HANGSYNTH42-AUDIT.md` PRESENT 58832 B at prerun/end;
  `HANGSYNTH42-AUDIT.md` ABSENT at prerun/end. Not run.
- ASSETS49 — in flight per brief, not listed/run here (assets48 listed PASS):
  `scripts/test-assets49.py` PRESENT 11639 B at prerun/end;
  `ASSETS49-AUDIT.md` PRESENT 17697 B at prerun/end. Not run.
- TMPIMAGE40 — in flight per brief, not listed/run here (tmpimage39 listed PASS):
  `scripts/test-tmpimage40.py` PRESENT 4281 B at prerun/end;
  `TMPIMAGE40-AUDIT.md` PRESENT 18058 B at prerun/end. Not run.
- OUTCOMERC1 — in flight per brief, not listed/run here:
  `scripts/test-outcomerc1.py` ABSENT at prerun/end;
  `OUTCOMERC1-AUDIT.md` ABSENT at prerun/end. Not run.
- PUSH136 — in flight per brief, listed here executed PASS:
  `scripts/test-push136.py` PRESENT 9739 B at prerun/turn/end;
  `PUSH136-AUDIT.md` PRESENT 4045 B at prerun/end. Executed above.

In-flight set per brief: STATUS48/RELEASE38/HANGSYNTH42/ASSETS49/TMPIMAGE40/OUTCOMERC1/PUSH136 (HEAD c7a74b76 per HEALTH66 cleanup brief) — state above each.

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 table rows: 12 listed (12 PASS + 0 FAIL-STATE +
0 TRANSIENT-RACE + 0 ENV + 0 ABSENT-SKIP); substitute stockready2 not run.
PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 0 = 12.

FAIL harnesses (0): (none)

## Delta vs HEALTH66 (PASS12 clean)

HEALTH66 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12 at HEAD
`21f52228c47fe68576884334584304d372cc4968` (no ABSENT-SKIP; safety1 listed
PASS rc0; push134/push135 PASS remote-eq-HEAD verbatim there).
HEALTH67 is PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12, HEAD start/prerun/turns
`c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d`, end
`d49afff77607e5071d812178de04157ae1e52f20` (concurrent move after turns;
no ABSENT-SKIP; safety1 listed
PASS rc0; push135/push136 PASS remote-eq-HEAD verbatim above).
Delta = PASS 0, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT 0, TOTAL 0
(clean repeat at new HEAD; run-list rollover offsetting).

Overlap PASS→PASS rc0 (both sweeps, executed): `test-health65.py`,
`test-push135.py`, `test-pitgate3.py`, `test-hangsynth41.py`,
`test-release37.py`, `test-safety1.py`.
Newly listed PASS here: `test-health66.py` (own predecessor),
`test-push136.py`, `test-devsess5.py`, `test-assets48.py`,
`test-tmpimage39.py`, `test-status47.py`.
Newly listed FAIL-STATE here: (none).
New ABSENT-SKIP here: (none).
Not in this run list (in HEALTH66, no claim here): `test-health64.py`,
`test-push134.py`, `test-stocksess4.py`, `test-assets47.py`,
`test-tmpimage38.py`, `test-status46.py`.

In-flight state changes since HEALTH66 brief captures: STATUS47 landed
and executed PASS (script+audit PRESENT, was in flight in HEALTH66);
RELEASE38 landed (script+audit PRESENT at end, not run; was ABSENT in
HEALTH66; release37 listed PASS); HANGSYNTH42 landed (script+acpi audit
PRESENT, not run; was ABSENT in HEALTH66; hangsynth41 listed PASS);
ASSETS48 landed and executed PASS (was in flight in HEALTH66);
ASSETS49 present (script+audit, not run); TMPIMAGE39 landed and executed
PASS (was in flight in HEALTH66); TMPIMAGE40 present (script+audit,
not run); DEVSESS5 landed and executed PASS (was ABSENT→PRESENT
mid-sweep in HEALTH66, in flight there); PUSH136 landed and executed PASS;
STATUS48 still in flight (script+audit ABSENT, not run);
OUTCOMERC1 still in flight (script+audit ABSENT, not run); HEAD
`c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d` (was
`21f52228c47fe68576884334584304d372cc4968` HEALTH66); excluded
obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health67.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHAs
  (`c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d` start/prerun/turns,
  `d49afff77607e5071d812178de04157ae1e52f20` end after concurrent move,
  `21f52228c47fe68576884334584304d372cc4968` HEALTH66),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `PASS remote-eq-HEAD remote=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d HEAD=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d COMMIT=21f52228c47fe68576884334584304d372cc4968`,
  `PASS remote-eq-HEAD remote=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d HEAD=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d COMMIT=c7a74b7612ad88c2dc9dca0f94d50ef3b5e1a77d`,
  `RESULT PASS: 0 failure(s), 53 checks`,
  `RESULT PASS: 0 failure(s), 46 checks`,
  `RESULT PASS 132/132`,
  `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `OVERALL PASS (0 fail)`,
  every table harness name incl. `scripts/test-stockready2.py`
  (substitute not run statement),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight name (`scripts/test-status48.py`,
  `STATUS48-AUDIT.md`, `scripts/test-release38.py`, `RELEASE38-AUDIT.md`,
  `scripts/test-hangsynth42.py`, `acpi/HANGSYNTH42-AUDIT.md`,
  `HANGSYNTH42-AUDIT.md`, `scripts/test-assets49.py`, `ASSETS49-AUDIT.md`,
  `scripts/test-tmpimage40.py`, `TMPIMAGE40-AUDIT.md`,
  `scripts/test-outcomerc1.py`, `OUTCOMERC1-AUDIT.md`,
  `scripts/test-push136.py`, `PUSH136-AUDIT.md`,
  `scripts/test-push135.py`, `PUSH135-AUDIT.md`,
  `scripts/test-devsess5.py`, `DEVSESS5-AUDIT.md`,
  `scripts/test-pitgate3.py`, `PITGATE3-AUDIT.md`,
  `acpi/HANGSYNTH41-AUDIT.md`, `HANGSYNTH41-AUDIT.md`,
  `scripts/test-release37.py`, `RELEASE37-AUDIT.md`,
  `scripts/test-assets48.py`, `ASSETS48-AUDIT.md`,
  `scripts/test-tmpimage39.py`, `TMPIMAGE39-AUDIT.md`,
  `scripts/test-status47.py`, `STATUS47-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-stockready2.py`, `STOCKREADY2-AUDIT.md`,
  `HEALTH66-AUDIT.md`, `HEALTH65-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health67/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1
  (`logs/phase-health67-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health67-test-health67.py.log`).

## Cleanup

Scratch `tmp/phase-health67/` removed at lane end, verified absent
(`logs/phase-health67-cleanup.log`).
Deliverables only: `HEALTH67-AUDIT.md`, `scripts/test-health67.py`,
`logs/phase-health67-*.log`.
