# HEALTH52-AUDIT — harness health snapshot #52 (health51, health50, push114, push115, webstock2, guide43, stocksess2, hangsynth30, release26, assets30, tmpimage18, status35; 11 of 12 listed present at run turns, 1 ABSENT-SKIP push115, substitute safety1 run PASS)

Lane HEALTH52 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60`, sequential; scratch only
`tmp/phase-health52/`, removed at end). Evidence:
`logs/phase-health52-*.log`, never staged by this lane.

Read first: `TRIAGE2-AUDIT.md` — OBSOLETE-BY-DESIGN set
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` is EXPECTED rc1 by
design (snapshot-census harnesses whose pending-build pins the GUIDE36
fold-in intentionally flipped); health sweeps must classify them
OBSOLETE-BY-DESIGN, not FAIL-STATE-regression. Excluded/not run here.
EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state below.

NOTE GUIDE43 race (per brief): GUIDE43 in flight may edit STOCK-READY
(guide42 verbatim may race — guide42 not in run list; state here).
`scripts/test-guide42.py` / `GUIDE42-AUDIT.md` / `STOCK-READY.md` L40
guide42 verbatim is NOT a listed harness here; hangsynth30 live-checks
that L40 verbatim, so a GUIDE43 in-place L40 edit races it (see
hangsynth30 TRANSIENT-RACE below). Guide42 not in run list, not run.

## HEAD (start/end)

- HEAD start: `89853522153b77d73100e099cfa066f9b43da329`
  (`logs/phase-health52-prerun.log`, 2026-12-12T02:43:53+02:00).
  Per HEALTH51 brief/verify note: HEAD moved
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` → `89853522153b77d73100e099cfa066f9b43da329`
  before HEALTH51; this sweep starts at the latter.
- HEAD end: `77aab12020539101096e68872dcdd302ceebc2d6`
  (`logs/phase-health52-excluded-end.log`, 2026-12-12T02:44:11+02:00).
  HEAD moved mid/late sweep: every listed harness turn log shows
  `HEAD_at_turn=89853522153b77d73100e099cfa066f9b43da329`; end capture
  shows `77aab12020539101096e68872dcdd302ceebc2d6`. No HEAD claim beyond
  start/end captures.
- PUSH114 landing verified here (do NOT assume, per brief): in
  HEALTH51 `scripts/test-push114.py` + `PUSH114-AUDIT.md` were ABSENT
  at prerun/run-turn/end. Here both PRESENT at prerun, at run turn
  (push114 PASS rc0, see below) and at end: script 9466 B,
  `PUSH114-AUDIT.md` 6630 B. Push114 has landed since HEALTH51
  (file presence + its own harness PASS, not assumption).
  `remote-eq-HEAD remote=89853522153b77d73100e099cfa066f9b43da329 HEAD=89853522153b77d73100e099cfa066f9b43da329 COMMIT=89853522153b77d73100e099cfa066f9b43da329`
  (push114 log line at its turn, HEAD `89853522153b77d73100e099cfa066f9b43da329`).
- ABSENT-SKIP: 1 — `scripts/test-push115.py` ABSENT at prerun, run turn,
  and end (`PUSH115-AUDIT.md` ABSENT at prerun and end); substitute
  `scripts/test-safety1.py` run once PASS rc0 (present 10359 B at
  prerun and end), counted once for the single absent slot. No retry
  (>1 cap respected; each harness run once).

## Results (13 table rows: 12 listed + 1 substitute; fail asserts verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health51.py | 0 | (none) | logs/phase-health52-test-health51.py.log |
| scripts/test-health50.py | 0 | (none) | logs/phase-health52-test-health50.py.log |
| scripts/test-push114.py | 0 | (none) | logs/phase-health52-test-push114.py.log |
| scripts/test-push115.py | ABSENT | ABSENT-SKIP scripts/test-push115.py | logs/phase-health52-test-push115.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health52-test-safety1.py.log |
| scripts/test-webstock2.py | 0 | (none) | logs/phase-health52-test-webstock2.py.log |
| scripts/test-guide43.py | 0 | (none) | logs/phase-health52-test-guide43.py.log |
| scripts/test-stocksess2.py | 0 | (none) | logs/phase-health52-test-stocksess2.py.log |
| scripts/test-hangsynth30.py | 1 | `FAIL  live: STOCK-READY.md:40 GUIDE42 L40 verbatim live`; `RESULT FAIL: 1 checks failed` | logs/phase-health52-test-hangsynth30.py.log |
| scripts/test-release26.py | 0 | (none) | logs/phase-health52-test-release26.py.log |
| scripts/test-assets30.py | 0 | (none) | logs/phase-health52-test-assets30.py.log |
| scripts/test-tmpimage18.py | 0 | (none) | logs/phase-health52-test-tmpimage18.py.log |
| scripts/test-status35.py | 0 | (none) | logs/phase-health52-test-status35.py.log |

Per-log overall lines: health51 `PASS`; health50 `PASS`; push114
`OVERALL PASS (0 fail)`; webstock2 `PASS`; guide43
`RESULT PASS: 0 failure(s), 32 checks`; stocksess2 `PASS`;
hangsynth30 `RESULT FAIL: 1 checks failed` (sole fail verbatim above);
release26 `RESULT PASS`; assets30 `RESULT PASS 144/144`; tmpimage18
`PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status35 `RESULT PASS`; safety1 (substitute)
`RESULT PASS: 0 failure(s), 43 checks`.

FAIL classification:

- `scripts/test-hangsynth30.py` — TRANSIENT-RACE (rc1, sole fail):
  `FAIL  live: STOCK-READY.md:40 GUIDE42 L40 verbatim live`.
  Cause stated per brief race NOTE: GUIDE43 (in flight, listed here
  and PASS rc0 this sweep) edits STOCK-READY.md L40 in place
  (WEBSTOCK2 supply sentence folded in; guide43 log
  `RESULT PASS: 0 failure(s), 32 checks`). Hangsynth30 pins the prior
  GUIDE42 L40 verbatim (`sl[39] == L40`, guide42 sentence without the
  GUIDE43 supply-source clause), so the live STOCK-READY L40 no longer
  matches its verbatim expectation. Guide42 not in run list
  (`scripts/test-guide42.py` PRESENT 4946 B, `GUIDE42-AUDIT.md`
  PRESENT 4313 B, `STOCK-READY.md` PRESENT 4742 B at prerun/end —
  stated only, not run). Classified TRANSIENT-RACE, not FAIL-STATE:
  sole assert, explained by the concurrent GUIDE43 L40 edit in this
  sweep; no retry (>1 cap respected, run once).
- Zero FAIL-STATE, zero ENV (no rc 124/timeout), one run each.
- `scripts/test-push115.py` — ABSENT-SKIP at run turn: ABSENT at
  prerun, run turn and end; `PUSH115-AUDIT.md` ABSENT at prerun and
  end. Substitute `scripts/test-safety1.py` PASS rc0:
  `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-push114.py` — PASS rc0 at run turn (landed since
  HEALTH51, verified above): script PRESENT 9466 B at prerun and end;
  `PUSH114-AUDIT.md` PRESENT 6630 B at prerun and end;
  `remote-eq-HEAD remote=89853522153b77d73100e099cfa066f9b43da329 HEAD=89853522153b77d73100e099cfa066f9b43da329 COMMIT=89853522153b77d73100e099cfa066f9b43da329`.
- `scripts/test-health51.py` — PASS rc0 (new sweep's own predecessor):
  script PRESENT 2873 B at prerun and end, sha256
  `295419473a1cfc711787969ecfd199a65e610623b1cdc80042173734c6ea6e78`
  at prerun and end captures; `HEALTH51-AUDIT.md` present.
- `scripts/test-health50.py` — PASS rc0: script PRESENT 2875 B at
  prerun and end.
- `scripts/test-webstock2.py` — PASS rc0: script PRESENT 3529 B at
  prerun and end; `WEBSTOCK2-AUDIT.md` PRESENT 11914 B.
- `scripts/test-guide43.py` — PASS rc0: script PRESENT 5388 B at
  prerun and end (landed during/just before prerun; absent in the
  very first exploratory `ls` minutes earlier — in-flight landing,
  stated, not retried); sha256
  `14bf2e64ded3aa53a0dc6abf7380c8fb02aa0c939a6da3804f7652109273a8cd`
  at end capture; `GUIDE43-AUDIT.md` ABSENT at prerun, PRESENT at end
  (5640 B, landed after its run turn — no claim at run turn beyond
  script presence). Its harness cleaned `tmp/phase-guide43`
  (`exists=False` in its log).
- `scripts/test-stocksess2.py` — PASS rc0: script PRESENT 6230 B at
  prerun and end; `STOCKSESS2-AUDIT.md` present in prior lane.
- `scripts/test-hangsynth30.py` — TRANSIENT-RACE rc1 (above): script
  PRESENT 21004 B at prerun and end, sha256
  `2b0b0c3ecd7d8e6c1209af123472451fbfdec8a0c5378a7fedf9d7184be4a168`
  at prerun and end captures (script itself unchanged; live
  STOCK-READY L40 moved under it); root `HANGSYNTH30-AUDIT.md` ABSENT;
  `acpi/HANGSYNTH30-AUDIT.md` PRESENT (34224 B in prior lane capture).
- `scripts/test-release26.py` — PASS rc0: script PRESENT 22340 B at
  prerun and end; `RELEASE26-AUDIT.md` PRESENT.
- `scripts/test-assets30.py` — PASS rc0 (assets29 successor, was
  in-flight ABSENT in HEALTH51, now landed): script PRESENT 11429 B
  at prerun and end; `ASSETS30-AUDIT.md` PRESENT 17885 B.
- `scripts/test-tmpimage18.py` — PASS rc0 (tmpimage17 successor, was
  in-flight ABSENT in HEALTH51, now landed): script PRESENT 3571 B
  at prerun and end.
- `scripts/test-status35.py` — PASS rc0 (status34 successor, was
  in-flight ABSENT in HEALTH51, script landed just before prerun —
  absent in first exploratory `ls`, PRESENT 13994 B at prerun/run
  turn/end, sha256
  `a53d671ce1baa35fa3ff69d9074a5081043637abdd1d8e28b43df5da41600c63`
  at prerun and end captures); `STATUS35-AUDIT.md` PRESENT 36865 B
  at prerun and end.

## Deliberately excluded / in-flight (not run, state at prerun / end capture)

- EXCLUDED obsolete exact4 (TRIAGE2, OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — all PRESENT at
  prerun and end (5225 B, 3673 B, 10706 B, 4930 B, unchanged);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS35 — in flight per brief, and listed/run here PASS above:
  `scripts/test-status35.py` PRESENT at prerun and end (13994 B);
  `STATUS35-AUDIT.md` PRESENT at prerun and end (36865 B).
- RELEASE27 — in flight (listed harness here is release26, run PASS above):
  `scripts/test-release27.py` PRESENT at prerun and end (22194 B);
  `RELEASE27-AUDIT.md` PRESENT at prerun and end (32876 B). Not run.
- HANGSYNTH31 — in flight (listed harness here is hangsynth30,
  TRANSIENT-RACE above): `scripts/test-hangsynth31.py` ABSENT at
  prerun, PRESENT at end (22701 B, landed after hangsynth30's turn —
  no retry, not run); `HANGSYNTH31-AUDIT.md` ABSENT at root at prerun
  and end; `acpi/HANGSYNTH31-AUDIT.md` PRESENT at prerun and end
  (37240 B). Not run.
- ASSETS30 — in flight per brief, and listed/run here PASS above:
  `scripts/test-assets30.py` PRESENT at prerun and end (11429 B);
  `ASSETS30-AUDIT.md` PRESENT at prerun and end (17885 B).
- TMPIMAGE19 — in flight (listed harness here is tmpimage18, run PASS
  above): `scripts/test-tmpimage19.py` ABSENT at prerun, PRESENT at
  end (3630 B, landed after tmpimage18's turn — not run);
  `TMPIMAGE19-AUDIT.md` ABSENT at prerun, PRESENT at end (16232 B).
  Not run.
- GUIDE43 — in flight per brief, and listed/run here PASS above:
  `scripts/test-guide43.py` PRESENT at prerun and end (5388 B);
  `GUIDE43-AUDIT.md` ABSENT at prerun, PRESENT at end (5640 B).
  GUIDE43 STOCK-READY L40 edit is the stated cause of the
  hangsynth30 TRANSIENT-RACE (guide42 verbatim race; guide42 not in
  run list — `scripts/test-guide42.py` PRESENT, not run).
- PUSH114-landing — in flight per brief, verified landed here:
  `scripts/test-push114.py` PRESENT at prerun/run turn/end (9466 B);
  `PUSH114-AUDIT.md` PRESENT at prerun and end (6630 B) — both ABSENT
  throughout HEALTH51. PUSH115 (next push harness, listed here) is
  the new ABSENT-SKIP: script+audit ABSENT at prerun/run turn/end.

In-flight set per brief: STATUS35/RELEASE27/HANGSYNTH31/ASSETS30/TMPIMAGE19/GUIDE43/PUSH114-landing — state above each.

## Summary counts

- PASS: 11
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 1
- ENV: 0
- ABSENT: 1
- TOTAL: 13

TOTAL 13 = 13 table rows: 12 executed runs (10 listed present PASS +
1 listed TRANSIENT-RACE hangsynth30 + 1 substitute safety1 PASS) +
1 ABSENT-SKIP (push115).
PASS 11 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 1 +
ENV 0 + ABSENT 1 = 13.

FAIL harnesses (1): scripts/test-hangsynth30.py

## Delta vs HEALTH51 (PASS12/ABSENT1-push114)

HEALTH51 was PASS: 12, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13 at HEAD start
`89853522153b77d73100e099cfa066f9b43da329` → sweep-end
`89853522153b77d73100e099cfa066f9b43da329` (push114 ABSENT-SKIP,
substitute safety1 PASS).
HEALTH52 is PASS: 11, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 1, ENV: 0, ABSENT: 1, TOTAL: 13, HEAD start
`89853522153b77d73100e099cfa066f9b43da329` → end
`77aab12020539101096e68872dcdd302ceebc2d6` (HEAD moved late in sweep,
after all run turns at `89853522153b77d73100e099cfa066f9b43da329`;
push115 ABSENT-SKIP, substitute safety1 PASS).
Delta = PASS -1, FAIL-STATE 0, TRANSIENT-RACE +1, ABSENT 0, TOTAL 0
(executed runs 12 in both sweeps).

Overlaps PASS→PASS rc0 (both sweeps, executed): `test-health50.py`,
`test-stocksess2.py`, `test-release26.py` (safety1 substitute PASS in
both sweeps, counted once each).
Overlap TRANSIENT-RACE (was PASS in HEALTH51): `test-hangsynth30.py`
was not listed in HEALTH51 (hangsynth29 was, PASS); hangsynth30 itself
is newly listed here and TRANSIENT-RACE rc1 on the GUIDE43/STOCK-READY
L40 race stated above.
COMPLETE queue executed here: `test-health51.py` PASS (new sweep's own
predecessor); `test-push114.py` PASS (was ABSENT-SKIP in HEALTH51 —
verified landed, script+audit PRESENT); `test-push115.py`
ABSENT-SKIP (new absent slot); `test-webstock2.py` PASS (was in-flight
ABSENT in HEALTH51); `test-guide43.py` PASS (newly listed, in-flight
per brief); `test-assets30.py` PASS (was in-flight ABSENT in HEALTH51);
`test-tmpimage18.py` PASS (was in-flight ABSENT in HEALTH51);
`test-status35.py` PASS (was in-flight ABSENT in HEALTH51).
Not in this run list (in HEALTH51, no claim here): `test-health49.py`,
`test-push113.py`, `test-stocksess1.py`, `test-devsess2.py`,
`test-hangsynth29.py`, `test-assets29.py`, `test-tmpimage17.py`,
`test-status34.py`, `test-guide42.py`.

In-flight state changes since HEALTH51 captures: STATUS35/ASSETS30/
TMPIMAGE18/WEBSTOCK2 scripts+audit now PRESENT and run PASS here
(status35 script landed just before this prerun); RELEASE27 script
now PRESENT (was ABSENT in HEALTH51, audit PRESENT both sweeps);
HANGSYNTH31 replaces HANGSYNTH30 as in-flight (hangsynth31 script
ABSENT at prerun → PRESENT at end 22701 B, root audit ABSENT,
acpi audit PRESENT 37240 B); TMPIMAGE19 replaces TMPIMAGE18
(tmpimage19 script ABSENT at prerun → PRESENT at end 3630 B, audit
ABSENT at prerun → PRESENT at end 16232 B); GUIDE43 new in-flight
(script PRESENT at prerun, audit ABSENT at prerun → PRESENT at end);
PUSH114-landing verified landed (script+audit PRESENT, push114 PASS);
PUSH115 new absent slot (script+audit ABSENT throughout); HEAD start
unchanged from HEALTH51 end (`89853522153b77d73100e099cfa066f9b43da329`),
HEAD end advanced to `77aab12020539101096e68872dcdd302ceebc2d6` late
in sweep; excluded obsolete TRIAGE2 set unchanged, not run.

## Harness

- `scripts/test-health52.py` (stdlib): asserts count tokens
  (`PASS: 11`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 1`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`), HEAD SHAs
  (`89853522153b77d73100e099cfa066f9b43da329` start,
  `77aab12020539101096e68872dcdd302ceebc2d6` end,
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5` pre-HEALTH51 move),
  `ABSENT-SKIP`, `OBSOLETE-BY-DESIGN`,
  `FAIL harnesses (1): scripts/test-hangsynth30.py`,
  `remote-eq-HEAD`,
  every table harness name incl. `scripts/test-safety1.py` (substitute
  run statement),
  each excluded name, and each in-flight name (`scripts/test-status35.py`,
  `STATUS35-AUDIT.md`, `scripts/test-release27.py`, `RELEASE27-AUDIT.md`,
  `scripts/test-hangsynth31.py`, `HANGSYNTH31-AUDIT.md`,
  `acpi/HANGSYNTH31-AUDIT.md`, `scripts/test-assets30.py`, `ASSETS30-AUDIT.md`,
  `scripts/test-tmpimage19.py`, `TMPIMAGE19-AUDIT.md`,
  `scripts/test-guide43.py`, `GUIDE43-AUDIT.md`,
  `scripts/test-push114.py`, `PUSH114-AUDIT.md`,
  `scripts/test-guide42.py`, `GUIDE42-AUDIT.md`, `STOCK-READY.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health52/` with count token
  flipped (`PASS: 11` → `PASS: 10`) must FAIL rc1
  (`logs/phase-health52-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health52-test-health52.py.log`).

## Cleanup

Scratch `tmp/phase-health52/` removed at lane end, verified absent
(`logs/phase-health52-cleanup.log`).
Deliverables only: `HEALTH52-AUDIT.md`, `scripts/test-health52.py`,
`logs/phase-health52-*.log`.
