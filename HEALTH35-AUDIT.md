# HEALTH35-AUDIT — harness health snapshot #35 (health34, health33, push99, push100 ABSENT-SKIP, safety1, shafix46 ABSENT-SKIP, status21, release18, assets11, guide39, webpit2, hangsynth19, stockready substitute; 10 of 12 listed present at run turns, 2 ABSENT-SKIP + substitute run once)

Lane HEALTH35 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health35/`, removed at end). Evidence:
`logs/phase-health35-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.

## HEAD (start/end, PUSH100 landing noted)

- HEAD start: `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`
  (`logs/phase-health35-prerun.log`, 2026-12-12T02:07:10+02:00).
- HEAD end: `4957a0e296c01e4cf7a63f2428174331b262ce6c`
  (`logs/phase-health35-excluded-end.log`, 2026-12-12T02:07:33+02:00).
  HEAD moved mid-sweep, between pre-run capture and `test-push99.py`
  run; every executed run appends
  `HEAD-at-end=4957a0e296c01e4cf7a63f2428174331b262ce6c`.
  PUSH100 may land (noted per lane): `scripts/test-push100.py` and
  `PUSH100-AUDIT.md` ABSENT at pre-run, run turn, and end, so the
  observed HEAD landing is not evidenced here as PUSH100; no PUSH100
  result claimed.
- PUSH99 verified (not assumed): `PUSH99-AUDIT.md` PRESENT at pre-run
  and end captures (5977 B). `scripts/test-push99.py` run rc1
  TRANSIENT-RACE (see Results; sole fail `remote-eq-HEAD` lag after
  the mid-sweep HEAD move).
- ABSENT-SKIP (2): `scripts/test-push100.py` and
  `scripts/test-shafix46.py` absent at pre-run, run turn, end
  (`logs/phase-health35-prerun.log`,
  `logs/phase-health35-test-push100.py.log`,
  `logs/phase-health35-test-shafix46.py.log`,
  `logs/phase-health35-excluded-end.log`);
  `scripts/test-stockready.py` run once as substitute for both absent
  slots (single substitute run, counted once).

## Results (13 table rows: 12 listed incl. 2 ABSENT-SKIP + 1 substitute = 11 executed runs; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health34.py | 0 | (none) | logs/phase-health35-test-health34.py.log |
| scripts/test-health33.py | 0 | (none) | logs/phase-health35-test-health33.py.log |
| scripts/test-push99.py | 1 | `FAIL remote-eq-HEAD remote=4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9 HEAD=4957a0e296c01e4cf7a63f2428174331b262ce6c COMMIT=4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`; `OVERALL FAIL (1 fail)` | logs/phase-health35-test-push99.py.log |
| scripts/test-push100.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-push100.py` absent at pre-run `ls` and at run turn (no such file); substituted `scripts/test-stockready.py` run once below | logs/phase-health35-test-push100.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health35-test-safety1.py.log |
| scripts/test-shafix46.py | ABSENT-SKIP | ABSENT-SKIP: `scripts/test-shafix46.py` absent at pre-run `ls` and at run turn (no such file); substituted `scripts/test-stockready.py` run once below | logs/phase-health35-test-shafix46.py.log |
| scripts/test-status21.py | 0 | (none) | logs/phase-health35-test-status21.py.log |
| scripts/test-release18.py | 0 | (none) | logs/phase-health35-test-release18.py.log |
| scripts/test-assets11.py | 0 | (none) | logs/phase-health35-test-assets11.py.log |
| scripts/test-guide39.py | 0 | (none) | logs/phase-health35-test-guide39.py.log |
| scripts/test-webpit2.py | 0 | (none) | logs/phase-health35-test-webpit2.py.log |
| scripts/test-hangsynth19.py | 0 | (none) | logs/phase-health35-test-hangsynth19.py.log |
| scripts/test-stockready.py (substitute for test-push100.py/test-shafix46.py) | 0 | (none) | logs/phase-health35-test-stockready.py.log |

Per-log overall lines: health34 `PASS`; health33 `PASS`; push99
`OVERALL FAIL (1 fail)` (sole fail `remote-eq-HEAD` above; all other
checks PASS incl. `commit-ancestor-of-HEAD 4957a0e296c0`);
safety1 `RESULT PASS: 0 failure(s), 43 checks` (post-SHAFIX46
expectation confirmed, safety1 PASS confirmed); status21 `RESULT PASS`;
release18 `RESULT PASS`; assets11 `RESULT PASS 64/64`; guide39
`RESULT PASS: 0 failure(s), 16 checks`; webpit2
`RESULT PASS: 0 failure(s), 25 checks`; hangsynth19 `RESULT PASS`;
stockready (substitute) `PASS`.

FAIL classification:

- `scripts/test-push99.py` — TRANSIENT-RACE (rc 1): sole fail
  `remote-eq-HEAD` — remote still
  `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9` (start HEAD / its COMMIT)
  while HEAD had landed to
  `4957a0e296c01e4cf7a63f2428174331b262ce6c` before its run. Remote-only
  mid-sweep landing lag, not FAIL-STATE; one run each, no rerun
  (no retry >1 cap respected).
- Zero FAIL-STATE (no other rc 1, no other `FAIL ` assert line in any
  executed log; `FAIL` grep hits only token-echo/seed lines plus the
  push99 TRANSIENT-RACE lines above). Zero ENV (no rc 124/timeout).

## Deliberately excluded / in-flight (not run, state at pre-run / end capture)

- EXCLUDED obsolete (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  pre-run and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS22 — in flight (listed harness here is status21, run PASS):
  `scripts/test-status22.py` PRESENT at pre-run and end (12650 B);
  `STATUS22-AUDIT.md` PRESENT at pre-run and end (31621 B). Not run.
- RELEASE19 — in flight (listed harness here is release18, run PASS):
  `scripts/test-release19.py` ABSENT at pre-run and end;
  `RELEASE19-AUDIT.md` ABSENT at pre-run, PRESENT at end (31576 B,
  landed mid-sweep). Not run.
- HANGSYNTH20 — in flight (listed harness here is hangsynth19, run PASS):
  `scripts/test-hangsynth20.py` PRESENT at pre-run and end (14271 B);
  `HANGSYNTH20-AUDIT.md` ABSENT at both;
  `acpi/HANGSYNTH20-AUDIT.md` PRESENT at both (27786 B). Not run.
- WEBPIT3 — in flight (listed harness here is webpit2, run PASS):
  `scripts/test-webpit3.py` PRESENT at pre-run and end (4085 B);
  `WEBPIT3-AUDIT.md` PRESENT at both (12531 B). Not run.
- ASSETS12 — in flight (listed harness here is assets11, run PASS):
  `scripts/test-assets12.py` PRESENT at pre-run and end (9750 B);
  `ASSETS12-AUDIT.md` PRESENT at pre-run and end (10369 B). Not run.
- PUSH100 — in flight / absent slot (listed harness here is push99,
  run TRANSIENT-RACE above): `scripts/test-push100.py` ABSENT at
  pre-run and end; `PUSH100-AUDIT.md` ABSENT at both. Not run.
- SHAFIX46 — absent slot: `SHAFIX46-AUDIT.md` PRESENT at pre-run and
  end (4584 B); `scripts/test-shafix46.py` ABSENT at both;
  `scripts/test-safety1.py` PRESENT, run PASS rc0 above.

## Summary counts

- PASS: 10
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 1
- ENV: 0
- ABSENT: 2
- TOTAL: 13

TOTAL 13 = 11 executed runs (10 listed present: 9 PASS + push99
TRANSIENT-RACE rc1; plus substitute stockready PASS, run once for
both absent slots = 10 PASS total) + 2 ABSENT-SKIP
(`scripts/test-push100.py`, `scripts/test-shafix46.py`).
PASS 10 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 1 +
ENV 0 + ABSENT 2 = 13.

FAIL harnesses (1): scripts/test-push99.py

## Delta vs HEALTH34 (clean 12/0 at 4a55e37d stable)

HEALTH34 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at
`4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`, HEAD stable start→end;
safety1 PASS confirmed there.
HEALTH35 is PASS: 10, FAIL-STATE: 0, TRANSIENT-RACE: 1, ABSENT: 2,
TOTAL: 13, HEAD start same
`4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9` → end
`4957a0e296c01e4cf7a63f2428174331b262ce6c` (mid-sweep landing).
Delta = PASS −2, TRANSIENT-RACE +1, ABSENT +1, TOTAL unchanged;
safety1 PASS confirmed again (`RESULT PASS: 0 failure(s), 43 checks`,
post-SHAFIX46). PASS drop explained structurally, not new FAIL-STATE:
push100 newly listed here is ABSENT-SKIP (+1 ABSENT vs HEALTH34, where
push99 was the newest push harness listed), and push99 PASS→
TRANSIENT-RACE rc1 (remote-only lag after the HEAD landing; all its
other checks PASS).

Overlaps PASS→PASS rc0 (both sweeps): `test-health33.py`,
`test-safety1.py`, `test-guide39.py`, `test-status21.py`,
`test-assets11.py`, `test-release18.py`, `test-hangsynth19.py`,
`test-webpit2.py`, substitute `test-stockready.py`; shafix46
ABSENT-SKIP in both (substitute PASS in both).

Newly listed here: `test-health34.py` PASS (`PASS`, validates
HEALTH34 counts at `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`);
`test-push100.py` ABSENT-SKIP (script + audit absent at pre-run/run/end).

Overlap changed: `test-push99.py` PASS rc0 in HEALTH34
(`OVERALL PASS (0 fail)`, remote=HEAD=`4a55e37d...`) →
TRANSIENT-RACE rc1 here (sole `remote-eq-HEAD` fail, remote lagging
the mid-sweep landing to `4957a0e296c01e4cf7a63f2428174331b262ce6c`).

Not in this run list (in HEALTH34, no claim here): `test-health32.py`,
`test-tmpimage8.py`.

In-flight state changes since HEALTH34 captures: STATUS22 script now
PRESENT at both (was ABSENT both), WEBPIT3 script now PRESENT at both
(was ABSENT both), ASSETS12 script now PRESENT at pre-run (was
ABSENT pre / PRESENT end), RELEASE19-AUDIT.md now PRESENT at end
(was ABSENT both); release19/hangsynth20-root/push100 scripts+audit
still ABSENT at end (hangsynth20 script present), excluded obsolete
set unchanged, not run.

## Harness

- `scripts/test-health35.py` (stdlib): asserts count tokens
  (`PASS: 10`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 1`, `ENV: 0`, `ABSENT: 2`, `TOTAL: 13`), HEAD SHAs
  (`4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`,
  `4957a0e296c01e4cf7a63f2428174331b262ce6c`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (1): scripts/test-push99.py`,
  `post-SHAFIX46`, `safety1 PASS confirmed`, `remote-eq-HEAD`,
  every table harness name incl. `scripts/test-stockready.py`, each
  excluded name, and each in-flight name (`scripts/test-status22.py`,
  `scripts/test-release19.py`, `scripts/test-hangsynth20.py`,
  `scripts/test-webpit3.py`, `scripts/test-assets12.py`,
  `scripts/test-push100.py`, `STATUS22-AUDIT.md`, `RELEASE19-AUDIT.md`,
  `HANGSYNTH20-AUDIT.md`, `acpi/HANGSYNTH20-AUDIT.md`, `WEBPIT3-AUDIT.md`,
  `ASSETS12-AUDIT.md`, `PUSH99-AUDIT.md`, `PUSH100-AUDIT.md`,
  `SHAFIX46-AUDIT.md`). Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health35/` with count token
  flipped (`PASS: 10` → `PASS: 9`) must FAIL rc1.
- Post-cleanup rerun expected PASS rc0.

## Cleanup

Scratch `tmp/phase-health35/` removed at lane end, verified absent.
Deliverables only: `HEALTH35-AUDIT.md`, `scripts/test-health35.py`,
`logs/phase-health35-*.log`.
