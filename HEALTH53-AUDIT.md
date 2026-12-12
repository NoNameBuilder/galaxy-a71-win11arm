# HEALTH53-AUDIT — harness health snapshot #53 (health52, health51, push115, push116, hangsynth30, guide43, webstock2, stocksess3, hangsynth31, release27, assets31, tmpimage19; 11 of 12 listed present at run turns, 1 ABSENT-SKIP push116, substitute safety1 run PASS)

Lane HEALTH53 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health53/`, removed at end). Evidence:
`logs/phase-health53-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

NOTE SHAFIX50 race (per brief): SHAFIX50 in flight may edit
`scripts/test-hangsynth30.py` (HEALTH52: TRANSIENT-RACE on
`scripts/test-guide42.py` L40 verbatim vs GUIDE43 edit). Recorded
verbatim here: HEALTH52 sole hangsynth30 fail was
`FAIL  live: STOCK-READY.md:40 GUIDE42 L40 verbatim live`; this sweep
hangsynth30 is PASS rc0 with log line
`ok    live: STOCK-READY.md:40 GUIDE43 L40 verbatim live`.
Script changed between sweeps (HEALTH52 capture 21004 B sha256
`2b0b0c3ecd7d8e6c1209af123472451fbfdec8a0c5378a7fedf9d7184be4a168`;
this sweep prerun/turn/end 21402 B sha256
`8be7b1e034c3bd0ef4ebf1f4423ba1605f03846b747e5011edf6d5696371c892`,
unchanged prerun→end, no mid-sweep race observed this sweep).
`scripts/test-guide42.py` PRESENT 4946 B at prerun and end,
`STOCK-READY.md` PRESENT 4742 B at prerun and end — stated only,
guide42 not in run list, not run. `SHAFIX50-AUDIT.md` PRESENT 5938 B
at prerun and end.

## HEAD (start/end)

- HEAD start (first check): `77aab12020539101096e68872dcdd302ceebc2d6`
  (expected PUSH115 start per brief; exploratory `git rev-parse HEAD`
  2026-12-12T02:47:07+02:00, before the formal prerun log).
- HEAD formal prerun / every run turn:
  `d70d53af101727418b31ff8ac7774d4b31f17714`
  (`logs/phase-health53-prerun.log`, 2026-12-12T02:47:12+02:00).
  HEAD moved `77aab12020539101096e68872dcdd302ceebc2d6` →
  `d70d53af101727418b31ff8ac7774d4b31f17714` between the first check
  and formal prerun, before any harness turn; every listed harness
  turn log shows `HEAD_at_turn=d70d53af101727418b31ff8ac7774d4b31f17714`.
  No claim about the `d70d53af101727418b31ff8ac7774d4b31f17714` commit
  content (rev-parse only).
- HEAD end: `d70d53af101727418b31ff8ac7774d4b31f17714`
  (`logs/phase-health53-end.log`, 2026-12-12T02:48:00+02:00), unchanged
  prerun→end (prerun/end diff shows no HEAD change).
- PUSH116 landing note (may land per brief): `scripts/test-push116.py`
  ABSENT at prerun and at its run turn, PRESENT at end (9681 B, sha256
  `32bd6b9b4881cbc7c6d756c2c5a5e205cc80babcf3849025b932d564e8aebdb4`,
  landed after its run turn — no retry, not run); `PUSH116-AUDIT.md`
  ABSENT at prerun and end. PUSH115 (listed here, executed) pin
  `remote=77aab12020539101096e68872dcdd302ceebc2d6` is the remote lag
  behind HEAD `d70d53af101727418b31ff8ac7774d4b31f17714` in its sole
  FAIL below.
- ABSENT-SKIP: 1 — `scripts/test-push116.py` ABSENT at prerun and run
  turn (`PUSH116-AUDIT.md` ABSENT at prerun and end); substitute
  `scripts/test-safety1.py` run once PASS rc0 (present 10359 B at
  prerun and end), counted once for the single absent slot. No retry
  (>1 cap respected; each harness run once).

## Results (13 table rows: 12 listed + 1 substitute; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health52.py | 0 | (none) | logs/phase-health53-test-health52.py.log |
| scripts/test-health51.py | 0 | (none) | logs/phase-health53-test-health51.py.log |
| scripts/test-push115.py | 1 | `FAIL remote-eq-HEAD remote=77aab12020539101096e68872dcdd302ceebc2d6 HEAD=d70d53af101727418b31ff8ac7774d4b31f17714 COMMIT=77aab12020539101096e68872dcdd302ceebc2d6`; `OVERALL FAIL (1 fail)` | logs/phase-health53-test-push115.py.log |
| scripts/test-push116.py | ABSENT | ABSENT-SKIP scripts/test-push116.py | logs/phase-health53-test-push116.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health53-test-safety1.py.log |
| scripts/test-hangsynth30.py | 0 | (none) | logs/phase-health53-test-hangsynth30.py.log |
| scripts/test-guide43.py | 0 | (none) | logs/phase-health53-test-guide43.py.log |
| scripts/test-webstock2.py | 0 | (none) | logs/phase-health53-test-webstock2.py.log |
| scripts/test-stocksess3.py | 0 | (none) | logs/phase-health53-test-stocksess3.py.log |
| scripts/test-hangsynth31.py | 0 | (none) | logs/phase-health53-test-hangsynth31.py.log |
| scripts/test-release27.py | 0 | (none) | logs/phase-health53-test-release27.py.log |
| scripts/test-assets31.py | 0 | (none) | logs/phase-health53-test-assets31.py.log |
| scripts/test-tmpimage19.py | 0 | (none) | logs/phase-health53-test-tmpimage19.py.log |

Per-log overall lines: health52 `PASS`; health51 `PASS`; push115
`OVERALL FAIL (1 fail)` (sole fail verbatim above); webstock2 `PASS`;
guide43 `RESULT PASS: 0 failure(s), 32 checks`; stocksess3 `PASS`;
hangsynth30 `RESULT PASS`; hangsynth31 `RESULT PASS`; release27
`RESULT PASS`; assets31 `RESULT PASS 156/156`; tmpimage19
`PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356`;
safety1 (substitute) `RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- `scripts/test-push115.py` — TRANSIENT-RACE (rc1, sole fail):
  `FAIL remote-eq-HEAD remote=77aab12020539101096e68872dcdd302ceebc2d6 HEAD=d70d53af101727418b31ff8ac7774d4b31f17714 COMMIT=77aab12020539101096e68872dcdd302ceebc2d6`.
  Cause, verbatim from captures: remote still
  `77aab12020539101096e68872dcdd302ceebc2d6` (its COMMIT, the
  first-check HEAD) while HEAD had already advanced to
  `d70d53af101727418b31ff8ac7774d4b31f17714` before formal prerun and
  before its turn (`HEAD_at_turn=d70d53af101727418b31ff8ac7774d4b31f17714`
  in its log; all other checks PASS incl.
  `commit-ancestor-of-HEAD`). Remote-only HEAD-lag, sole assert in
  its log — TRANSIENT-RACE, not FAIL-STATE; no retry (>1 cap
  respected, run once).
- Zero FAIL-STATE, zero ENV (no rc 124/timeout), one run each.
- `scripts/test-push116.py` — ABSENT-SKIP at run turn: ABSENT at
  prerun and run turn; `PUSH116-AUDIT.md` ABSENT at prerun and end;
  script PRESENT at end (9681 B, landed after its turn — no retry,
  not run). Substitute `scripts/test-safety1.py` PASS rc0:
  `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-health52.py` — PASS rc0 (new sweep's own predecessor):
  script PRESENT 3018 B at prerun and end, sha256
  `6e3615acc0a19d80448b1ff552464e35328a1dcfd11eb016420877ee240e277c`
  at prerun and end captures; `HEALTH52-AUDIT.md` PRESENT 16321 B.
- `scripts/test-health51.py` — PASS rc0: script PRESENT 2873 B at
  prerun and end.
- `scripts/test-push115.py` — TRANSIENT-RACE rc1 (above): script
  PRESENT 9886 B at prerun and end; `PUSH115-AUDIT.md` PRESENT 6310 B
  at prerun and end (was ABSENT-SKIP in HEALTH52, now landed).
- `scripts/test-hangsynth30.py` — PASS rc0 this sweep (was
  TRANSIENT-RACE rc1 in HEALTH52 on the GUIDE42 L40 verbatim race,
  see NOTE above): script PRESENT 21402 B at prerun/turn/end, sha256
  `8be7b1e034c3bd0ef4ebf1f4423ba1605f03846b747e5011edf6d5696371c892`
  unchanged prerun→end; log line
  `ok    live: STOCK-READY.md:40 GUIDE43 L40 verbatim live`;
  `acpi/HANGSYNTH30-AUDIT.md` PRESENT 34224 B at prerun and end.
- `scripts/test-guide43.py` — PASS rc0: script PRESENT 5388 B at
  prerun and end; `GUIDE43-AUDIT.md` PRESENT 5640 B at prerun and end.
  Its harness cleaned `tmp/phase-guide43` (`exists=False` in its log).
- `scripts/test-webstock2.py` — PASS rc0: script PRESENT 3529 B at
  prerun and end; `WEBSTOCK2-AUDIT.md` PRESENT 11914 B.
- `scripts/test-stocksess3.py` — PASS rc0 (stocksess2 successor):
  script PRESENT 7249 B at prerun and end; `STOCKSESS3-AUDIT.md`
  PRESENT 9773 B at prerun and end.
- `scripts/test-hangsynth31.py` — PASS rc0 (was in-flight ABSENT at
  HEALTH52 prerun, PRESENT at its end; now listed): script PRESENT
  23041 B at prerun and end; root `HANGSYNTH31-AUDIT.md` ABSENT at
  prerun and end; `acpi/HANGSYNTH31-AUDIT.md` PRESENT 37435 B at
  prerun and end.
- `scripts/test-release27.py` — PASS rc0 (was in-flight, not run, in
  HEALTH52; now listed): script PRESENT 22194 B at prerun and end;
  `RELEASE27-AUDIT.md` PRESENT 32876 B at prerun and end.
- `scripts/test-assets31.py` — PASS rc0 (assets30 successor): script
  PRESENT 12212 B at prerun and end; `ASSETS31-AUDIT.md` PRESENT
  19054 B at prerun and end.
- `scripts/test-tmpimage19.py` — PASS rc0 (tmpimage18 successor, was
  in-flight ABSENT at HEALTH52 prerun → PRESENT at its end; now
  listed): script PRESENT 3630 B at prerun and end;
  `TMPIMAGE19-AUDIT.md` PRESENT 16232 B at prerun and end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS36 — in flight (not in run list; no status harness listed
  here, not run): `scripts/test-status36.py` PRESENT at prerun and
  end (15603 B); `STATUS36-AUDIT.md` PRESENT at prerun and end
  (41305 B). Not run.
- RELEASE28 — in flight (listed harness here is release27, run PASS
  above): `scripts/test-release28.py` PRESENT at prerun and end
  (23259 B); `RELEASE28-AUDIT.md` PRESENT at prerun and end (34461 B).
  Not run.
- HANGSYNTH32 — in flight (listed harness here is hangsynth31, run
  PASS above): `scripts/test-hangsynth32.py` PRESENT at prerun
  (27751 B, sha256
  `aaa286a7051d52b5dbf003592351764dfaffc8e0d4cb9930db348eb5be1ed334`)
  and at end (27575 B, sha256
  `bcaa61b0ad4b8caff2fd05e164899071b6637eb479795776dc3c611292303ee5`
  — changed during sweep, in-flight edit in prerun/end diff);
  `HANGSYNTH32-AUDIT.md` ABSENT at root at prerun and end;
  `acpi/HANGSYNTH32-AUDIT.md` PRESENT at prerun (42447 B) and end
  (42548 B, also changed). Not run.
- ASSETS32 — in flight (listed harness here is assets31, run PASS
  above): `scripts/test-assets32.py` PRESENT at prerun and end
  (12886 B); `ASSETS32-AUDIT.md` PRESENT at prerun and end (20189 B).
  Not run.
- TMPIMAGE20 — in flight (listed harness here is tmpimage19, run PASS
  above): `scripts/test-tmpimage20.py` PRESENT at prerun and end
  (3724 B); `TMPIMAGE20-AUDIT.md` PRESENT at prerun and end (16676 B).
  Not run.
- PUSH116 — in flight (listed here): `scripts/test-push116.py`
  ABSENT at prerun and run turn, PRESENT at end (9681 B, landed after
  its turn — no retry, not run); `PUSH116-AUDIT.md` ABSENT at prerun
  and end. HEAD may move with it (per brief); HEAD this sweep moved
  `77aab12020539101096e68872dcdd302ceebc2d6` →
  `d70d53af101727418b31ff8ac7774d4b31f17714` before formal prerun.
- SHAFIX50 — in flight per brief (may edit test-hangsynth30.py):
  `SHAFIX50-AUDIT.md` PRESENT at prerun and end (5938 B);
  `scripts/test-hangsynth30.py` 21402 B sha256
  `8be7b1e034c3bd0ef4ebf1f4423ba1605f03846b747e5011edf6d5696371c892`
  at prerun, run turn and end (changed vs HEALTH52's 21004 B /
  `2b0b0c3ecd7d8e6c1209af123472451fbfdec8a0c5378a7fedf9d7184be4a168`;
  no change within this sweep). Listed hangsynth30 run PASS here
  (GUIDE43 L40 verbatim now ok; HEALTH52 GUIDE42 L40 fail verbatim
  in NOTE above). Guide42 not in run list —
  `scripts/test-guide42.py` PRESENT, not run; `STOCK-READY.md`
  PRESENT at prerun and end.

In-flight set per brief: STATUS36/RELEASE28/HANGSYNTH32/ASSETS32/TMPIMAGE20/PUSH116/SHAFIX50 — state above each.

## Summary counts

- PASS: 11
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 1
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 13 table rows: 12 executed runs (10 listed present PASS +
1 listed TRANSIENT-RACE push115 + 1 substitute safety1 PASS) +
1 ABSENT-SKIP (push116).
PASS 11 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 1 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (1): scripts/test-push115.py

## Delta vs HEALTH52 (PASS11/TRACE1/ABSENT1)

HEALTH52 was PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 1, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start
`89853522153b77d73100e099cfa066f9b43da329` → sweep-end
`77aab12020539101096e68872dcdd302ceebc2d6` (push115 ABSENT-SKIP,
substitute safety1 PASS; hangsynth30 TRANSIENT-RACE on GUIDE42 L40).
HEALTH53 is PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 1, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD first-check
`77aab12020539101096e68872dcdd302ceebc2d6` → formal prerun/every
turn/end `d70d53af101727418b31ff8ac7774d4b31f17714` (push116
ABSENT-SKIP, substitute safety1 PASS; push115 TRANSIENT-RACE
remote-eq-HEAD sole fail).
Delta = PASS 0, FAIL-STATE 0, TRANSIENT-RACE 0, ABSENT 0, TOTAL 0
(executed runs 12 in both sweeps); TRANSIENT-RACE moved:
hangsynth30 TRACE→PASS (SHAFIX50-era script 21004 B/`2b0b0c3e…` →
21402 B/`8be7b1e0…`, GUIDE43 L40 now ok) and push115
ABSENT-SKIP→TRANSIENT-RACE (landed script+audit executed; sole
remote-eq-HEAD lag behind HEAD `d70d53af101727418b31ff8ac7774d4b31f17714`).

Overlaps PASS→PASS rc0 (both sweeps, executed): `test-health51.py`,
`test-guide43.py`, `test-webstock2.py` (safety1 substitute PASS in
both sweeps, counted once each).
Overlap TRACE→PASS: `test-hangsynth30.py` (HEALTH52 TRANSIENT-RACE
GUIDE42 L40 verbatim; here PASS GUIDE43 L40 verbatim, script changed
between sweeps, unchanged within this sweep).
COMPLETE queue executed here: `test-health52.py` PASS (new sweep's own
predecessor); `test-push115.py` TRANSIENT-RACE (was ABSENT-SKIP in
HEALTH52 — verified landed, script+audit PRESENT); `test-push116.py`
ABSENT-SKIP (new absent slot; script PRESENT only at end after its
turn); `test-stocksess3.py` PASS (stocksess2 successor);
`test-hangsynth31.py` PASS (was in-flight ABSENT at HEALTH52 prerun);
`test-release27.py` PASS (was in-flight not run in HEALTH52);
`test-assets31.py` PASS (assets30 successor);
`test-tmpimage19.py` PASS (was in-flight ABSENT at HEALTH52 prerun).
Not in this run list (in HEALTH52, no claim here): `test-health50.py`,
`test-push114.py`, `test-stocksess2.py`, `test-release26.py`,
`test-assets30.py`, `test-tmpimage18.py`, `test-status35.py`,
`test-guide42.py`.

In-flight state changes since HEALTH52 captures: STATUS35 replaced by
STATUS36 in-flight (status36 script+audit PRESENT, not run);
RELEASE28 replaces RELEASE27 as in-flight successor state
(release27 now listed PASS; release28 script+audit PRESENT, not run);
HANGSYNTH32 replaces HANGSYNTH31 (hangsynth31 now listed PASS;
hangsynth32 script+audit changed prerun→end this sweep, not run);
ASSETS32 successor state (assets31 now listed PASS; assets32
script+audit PRESENT, not run); TMPIMAGE20 replaces TMPIMAGE19
(tmpimage19 now listed PASS; tmpimage20 script+audit PRESENT, not
run); PUSH116 new in-flight/absent slot (script ABSENT prerun/turn →
PRESENT end, audit ABSENT throughout); SHAFIX50 in flight
(hangsynth30 script changed since HEALTH52, PASS here, unchanged
within sweep; `SHAFIX50-AUDIT.md` PRESENT); HEAD start
`77aab12020539101096e68872dcdd302ceebc2d6` (HEALTH52 end) → HEAD
advanced to `d70d53af101727418b31ff8ac7774d4b31f17714` before formal
prerun, unchanged to end; excluded obsolete TRIAGE2 set unchanged,
not run.

## Harness

- `scripts/test-health53.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 1`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`77aab12020539101096e68872dcdd302ceebc2d6` first-check/start,
  `d70d53af101727418b31ff8ac7774d4b31f17714` prerun/turns/end,
  `89853522153b77d73100e099cfa066f9b43da329` pre-HEALTH52),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-push115.py`,
  `remote-eq-HEAD remote=77aab12020539101096e68872dcdd302ceebc2d6 HEAD=d70d53af101727418b31ff8ac7774d4b31f17714 COMMIT=77aab12020539101096e68872dcdd302ceebc2d6`,
  every table harness name incl. `scripts/test-safety1.py` (substitute
  run statement),
  each excluded name, and each in-flight name (`scripts/test-status36.py`,
  `STATUS36-AUDIT.md`, `scripts/test-release28.py`, `RELEASE28-AUDIT.md`,
  `scripts/test-hangsynth32.py`, `HANGSYNTH32-AUDIT.md`,
  `acpi/HANGSYNTH32-AUDIT.md`, `scripts/test-assets32.py`, `ASSETS32-AUDIT.md`,
  `scripts/test-tmpimage20.py`, `TMPIMAGE20-AUDIT.md`,
  `scripts/test-push116.py`, `PUSH116-AUDIT.md`,
  `SHAFIX50-AUDIT.md`, `scripts/test-hangsynth30.py`,
  `scripts/test-guide42.py`, `STOCK-READY.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health53/` with count token
  flipped (`PASS: 11` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health53-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health53-test-health53.py.log`).

## Cleanup

Scratch `tmp/phase-health53/` removed at lane end, verified absent
(`logs/phase-health53-cleanup.log`).
Deliverables only: `HEALTH53-AUDIT.md`, `scripts/test-health53.py`,
`logs/phase-health53-*.log`.
