# HEALTH37-AUDIT — harness health snapshot #37 (health36, safety1, guide39, guide40, status22, hangsynth20, push102, status24, assets13, assets14, release19, hangsynth21; 12 of 12 listed present at run turns, 0 ABSENT-SKIP, no substitute run)

Lane HEALTH37 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health37/`, removed at end). Evidence:
`logs/phase-health37-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.

## HEAD (start/end, PUSH103 may land noted)

- HEAD start: `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`
  (`logs/phase-health37-prerun.log`, 2026-12-12T02:15:10+02:00).
  First probe in this lane (before prerun) saw
  `a26d8dfe18f47f12c175bfd148b911990c722da1`, so HEAD had already moved
  `a26d8dfe...` → `bf52108b...` before the prerun capture; no run in
  this sweep straddles a HEAD move (every executed run appends
  `HEAD-at-end=bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`).
- HEAD end: `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`
  (`logs/phase-health37-excluded-end.log`, 2026-12-12T02:16:05+02:00).
  HEAD start = HEAD end, unchanged throughout the 12 runs.
  PUSH103 may land (noted per lane): `scripts/test-push103.py` ABSENT at
  prerun, PRESENT at end (9549 B, mtime 2026-12-12T02:16:00+02:00);
  `PUSH103-AUDIT.md` ABSENT at both; HEAD did not move, so no PUSH103
  commit landed during this sweep and no PUSH103 result claimed.
  `test-push102.py` PASS rc0 with `remote-eq-HEAD remote=bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82 HEAD=bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82 COMMIT=a26d8dfe18f47f12c175bfd148b911990c722da1`
  (its COMMIT is the pre-prerun probe HEAD above).
- ABSENT-SKIP: 0 — all 12 listed scripts PRESENT at prerun, at run turn,
  and at end (`logs/phase-health37-prerun.log`,
  `logs/phase-health37-excluded-end.log`); no substitute
  `scripts/test-stockready.py` run needed or run.

## Results (12 table rows: 12 listed, 12 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health36.py | 0 | (none) | logs/phase-health37-test-health36.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health37-test-safety1.py.log |
| scripts/test-guide39.py | 0 | (none) | logs/phase-health37-test-guide39.py.log |
| scripts/test-guide40.py | 0 | (none) | logs/phase-health37-test-guide40.py.log |
| scripts/test-status22.py | 0 | (none) | logs/phase-health37-test-status22.py.log |
| scripts/test-hangsynth20.py | 0 | (none) | logs/phase-health37-test-hangsynth20.py.log |
| scripts/test-push102.py | 0 | (none) | logs/phase-health37-test-push102.py.log |
| scripts/test-status24.py | 0 | (none) | logs/phase-health37-test-status24.py.log |
| scripts/test-assets13.py | 0 | (none) | logs/phase-health37-test-assets13.py.log |
| scripts/test-assets14.py | 0 | (none) | logs/phase-health37-test-assets14.py.log |
| scripts/test-release19.py | 0 | (none) | logs/phase-health37-test-release19.py.log |
| scripts/test-hangsynth21.py | 0 | (none) | logs/phase-health37-test-hangsynth21.py.log |

Per-log overall lines: health36 `PASS`; safety1
`RESULT PASS: 0 failure(s), 43 checks`; guide39
`RESULT PASS: 0 failure(s), 16 checks`; guide40
`RESULT PASS: 0 failure(s), 22 checks`; status22 `RESULT PASS`;
hangsynth20 `RESULT PASS`; push102 `OVERALL PASS (0 fail)`; status24
`RESULT PASS`; assets13 `RESULT PASS 74/74`; assets14
`RESULT PASS 79/79`; release19 `RESULT PASS`; hangsynth21 `RESULT PASS`.

FAIL classification:

- None. Zero FAIL-STATE, zero TRANSIENT-RACE (push102 `remote-eq-HEAD`
  PASS rc0 at HEAD=`bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`), zero ENV
  (no rc 124/timeout), one run each, no rerun (no retry >1 cap respected).
- `scripts/test-safety1.py` — PASS rc0 at run turn, post-SHAFIX47:
  hypothesis (HEALTH36 delta: safety1/guide39 SHAFIX47-fixed expect PASS)
  CONFIRMED. Census 204 now asserted against `SHAFIX47-AUDIT.md` tokens;
  run-turn script state 10359 B, mtime 2026-12-12T02:11:07+02:00,
  git `M` at prerun and end (SHAFIX47 edit, uncommitted in worktree).
- `scripts/test-guide39.py` — PASS rc0 at run turn, post-SHAFIX47:
  hypothesis CONFIRMED (same expectation as above). Live-guard tokens now
  GUIDE40 wording (`APPLICABLE-4096`, `16384×4096=67108864`); run-turn
  script state 4476 B, mtime 2026-12-12T02:11:58+02:00, git `M` at
  prerun and end.
- `scripts/test-status22.py` — PASS rc0 at run turn, post-SHAFIX48 edits:
  HEALTH36 FAIL-STATE actual now flipped. SHAFIX48 in flight at prerun
  (see in-flight section): script PRESENT 12632 B, mtime
  2026-12-12T02:13:47+02:00, git `M` at prerun and end, unchanged
  between run turn and end. SHAFIX48 classified it LIVE-GUARD → FIXED
  (not OBSOLETE-BY-DESIGN; `SHAFIX48-AUDIT.md` §Classification, present
  at end), so it is counted PASS here, not OBSOLETE-BY-DESIGN.
- `scripts/test-hangsynth20.py` — PASS rc0 at run turn, post-SHAFIX48
  edits: same state as status22. Script PRESENT 14350 B, mtime
  2026-12-12T02:13:57+02:00, git `M` at prerun and end, unchanged
  between run turn and end. SHAFIX48 classified it LIVE-GUARD → FIXED
  (not OBSOLETE-BY-DESIGN), counted PASS here.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
  SHAFIX48-classified obsolete: none — SHAFIX48 classified both of its
  targets (status22, hangsynth20) LIVE-GUARD → FIXED, explicitly
  rejecting OBSOLETE-BY-DESIGN (`SHAFIX48-AUDIT.md` §Classification);
  no other SHAFIX48-classified obsolete harness exists to state.
- STATUS25 — in flight (listed harnesses here are status22/status24, both
  run PASS above): `scripts/test-status25.py` PRESENT at prerun and end
  (12316 B); `STATUS25-AUDIT.md` PRESENT at both (32147 B). Not run.
- RELEASE20 — in flight (listed harness here is release19, run PASS):
  `scripts/test-release20.py` PRESENT at prerun and end (21564 B, mtime
  2026-12-12T02:15:09+02:00); `RELEASE20-AUDIT.md` PRESENT at both
  (29858 B). Not run.
- HANGSYNTH22 — in flight (listed harnesses here are hangsynth20/
  hangsynth21, both run PASS above): `scripts/test-hangsynth22.py`
  PRESENT at prerun and end (16695 B); `HANGSYNTH22-AUDIT.md` ABSENT at
  both; `acpi/HANGSYNTH22-AUDIT.md` PRESENT at both (30842 B). Not run.
- ASSETS15 — in flight (listed harnesses here are assets13/assets14, both
  run PASS above): `scripts/test-assets15.py` ABSENT at prerun, PRESENT
  at end (10296 B, mtime 2026-12-12T02:15:53+02:00, landed mid-sweep);
  `ASSETS15-AUDIT.md` ABSENT at prerun, PRESENT at end (11010 B, mtime
  2026-12-12T02:15:16+02:00, landed mid-sweep). Not run.
- PUSH103 — in flight (listed harness here is push102, run PASS above):
  `scripts/test-push103.py` ABSENT at prerun, PRESENT at end (9549 B,
  mtime 2026-12-12T02:16:00+02:00, landed mid-sweep);
  `PUSH103-AUDIT.md` ABSENT at both. Not run. HEAD start=end
  `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`, so PUSH103 did not land a
  commit during this sweep.
- SHAFIX48 — in flight (listed harnesses here are status22/hangsynth20,
  both run PASS above at their edited run-turn states — record state per
  lane note): `scripts/test-shafix48.py` ABSENT at prerun and end;
  `SHAFIX48-AUDIT.md` ABSENT at prerun, PRESENT at end (7781 B, mtime
  2026-12-12T02:15:12+02:00, landed mid-sweep between prerun and the
  run turns). Its edited harnesses were already `M` in git status at
  prerun (`scripts/test-status22.py` 12632 B mtime
  2026-12-12T02:13:47+02:00; `scripts/test-hangsynth20.py` 14350 B mtime
  2026-12-12T02:13:57+02:00) and unchanged at end. SHAFIX47's edited
  harnesses (`scripts/test-safety1.py`, `scripts/test-guide39.py`) likewise
  `M` at prerun and end; `SHAFIX47-AUDIT.md` PRESENT at both (7305 B);
  `GUIDE40-AUDIT.md` PRESENT at both (3864 B).

## Summary counts

- PASS: 12
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 0
- TOTAL: 12

TOTAL 12 = 12 executed runs (12 PASS), 0 ABSENT-SKIP, no
substitute run. PASS 12 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 +
TRANSIENT-RACE 0 + ENV 0 + ABSENT 0 = 12.

FAIL harnesses (0): (none)

## Delta vs HEALTH36 (PASS 8, FAIL-STATE 4 at 4957a0e2→c33cb634)

HEALTH36 was PASS: 8, FAIL-STATE: 4, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 0, TOTAL: 12 at
`4957a0e296c01e4cf7a63f2428174331b262ce6c` → end
`c33cb634b9b46a817c299c46d4bbd1c5ae936d6d` (mid-sweep landing);
safety1/guide39/status22/hangsynth20 FAIL-STATE there, all post-GUIDE40
APPLICABLE-4096 fold edges.
HEALTH37 is PASS: 12, FAIL-STATE: 0, TRANSIENT-RACE: 0, ABSENT: 0,
TOTAL: 12, HEAD start `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` = end
`bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` (no mid-sweep HEAD move;
pre-prerun probe `a26d8dfe18f47f12c175bfd148b911990c722da1` →
`bf52108b...` landing noted above).
Delta = PASS +4, FAIL-STATE −4, TOTAL ±0.

Hypotheses vs actual (HEALTH36 4 FAILs):

- safety1 — hypothesis: SHAFIX47-fixed expect PASS. ACTUAL PASS rc0
  (`RESULT PASS: 0 failure(s), 43 checks`, census 204). CONFIRMED.
- guide39 — hypothesis: SHAFIX47-fixed expect PASS. ACTUAL PASS rc0
  (`RESULT PASS: 0 failure(s), 16 checks`, GUIDE40 live tokens).
  CONFIRMED.
- status22 — hypothesis: SHAFIX48 TBD. ACTUAL PASS rc0 (`RESULT PASS`)
  at the SHAFIX48-edited run-turn state (12632 B, git `M`); SHAFIX48
  then classified it LIVE-GUARD → FIXED, not obsolete. Resolution
  PASS-via-fix, not OBSOLETE-BY-DESIGN.
- hangsynth20 — hypothesis: SHAFIX48 TBD. ACTUAL PASS rc0
  (`RESULT PASS`) at the SHAFIX48-edited run-turn state (14350 B, git
  `M`); classified LIVE-GUARD → FIXED as above. Resolution PASS-via-fix.

Overlaps PASS→PASS rc0 (both sweeps): `test-guide40.py`, `test-release19.py`
(plus `test-health36.py` here validating HEALTH36 counts at
`4957a0e296c01e4cf7a63f2428174331b262ce6c` →
`c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`).
Overlap changed FAIL-STATE→PASS rc0: `test-safety1.py`, `test-guide39.py`
(SHAFIX47), `test-status22.py`, `test-hangsynth20.py` (SHAFIX48) — the
entire HEALTH36 FAIL set, all four now PASS, none reclassified obsolete.

Newly listed here (in-flight in HEALTH36): `test-push102.py` PASS
(HEALTH36 listed push100); `test-status24.py` PASS; `test-assets13.py`
PASS (was in-flight, landed mid-HEALTH36-sweep); `test-assets14.py` PASS;
`test-hangsynth21.py` PASS (was in-flight in HEALTH36); `test-health36.py`
PASS (new sweep's own predecessor). Not in this run list (in HEALTH36,
no claim here): `test-health35.py`, `test-health34.py`, `test-push100.py`,
`test-webpit3.py`, `test-assets12.py`, `test-tmpimage9.py`.

In-flight state changes since HEALTH36 captures: STATUS25/RELEASE20/
HANGSYNTH22/ASSETS15/PUSH103/SHAFIX48 now the in-flight set (above);
STATUS23/HANGSYNTH21/ASSETS13/PUSH101/SHAFIX47/WEBPIT3 no longer in
flight as such (their successors/scripts run or landed here);
ASSETS15 script+audit and PUSH103 script landed mid-sweep
(prerun ABSENT → end PRESENT), SHAFIX48 audit landed mid-sweep,
status22/hangsynth20 already SHAFIX48-edited (`M`) at prerun;
excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health37.py` (stdlib): asserts count tokens
  (`PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`), HEAD SHAs
  (`bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`,
  `a26d8dfe18f47f12c175bfd148b911990c722da1`,
  `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`,
  `4957a0e296c01e4cf7a63f2428174331b262ce6c`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (0): (none)`,
  `remote-eq-HEAD`, `post-GUIDE40`,
  every table harness name incl. `scripts/test-stockready.py`, each
  excluded name, and each in-flight name (`scripts/test-status25.py`,
  `STATUS25-AUDIT.md`, `scripts/test-release20.py`, `RELEASE20-AUDIT.md`,
  `scripts/test-hangsynth22.py`, `HANGSYNTH22-AUDIT.md`,
  `acpi/HANGSYNTH22-AUDIT.md`, `scripts/test-assets15.py`,
  `ASSETS15-AUDIT.md`, `scripts/test-push103.py`, `PUSH103-AUDIT.md`,
  `scripts/test-shafix48.py`, `SHAFIX48-AUDIT.md`, `SHAFIX47-AUDIT.md`,
  `GUIDE40-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health37/` with count token
  flipped (`PASS: 12` → `PASS: 11`) must FAIL rc1.
- Post-cleanup rerun expected PASS rc0.

## Cleanup

Scratch `tmp/phase-health37/` removed at lane end, verified absent.
Deliverables only: `HEALTH37-AUDIT.md`, `scripts/test-health37.py`,
`logs/phase-health37-*.log`.
