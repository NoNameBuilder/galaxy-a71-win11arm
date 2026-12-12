# HEALTH259-AUDIT — harness health snapshot #259 (health258, health257, push302, push303, shafix98, stockready53, hangsynth190, release243, assets267, tmpimage280, status204, safety1; 12 enumerated listed, 6 executed PASS listed, 2 executed FAIL listed, 4 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH259 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health259/`, removed at end).
Evidence: `logs/phase-health259-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (2 FAIL this sweep, no retry >1).
This sweep ran exactly the 12 enumerated names plus 1 substitute extra (13 table rows total).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push302 executed PASS rc0 with
`PASS remote-eq-HEAD remote=954e2cfba64019f82c70ec0ead31e60fdf25ffc0 HEAD=954e2cfba64019f82c70ec0ead31e60fdf25ffc0 COMMIT=954e2cfba64019f82c70ec0ead31e60fdf25ffc0` / `OVERALL PASS (0 fail)`,
push303 ABSENT-SKIP at turn (`logs/phase-health259-test-scripts-test-push303.py.log`), no remote-eq-HEAD lag failure line executed.
TRANSIENT-RACE count 0 this sweep.

NOTE HEALTH259 in-flight state: brief states in-flight
STATUS204/RELEASE243/HANGSYNTH190/ASSETS267/TMPIMAGE280/STOCKREADY53/PUSH302
(HEALTH258 HEAD start 31625b10a5c3c1c4945df1c90d28f764ba30c9ce sweep-end same, final 954e2cfba64019f82c70ec0ead31e60fdf25ffc0 PASS8/FAIL0/ABSENT4; actual start governs).
Actual start HEAD `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` governs.
SHAFIX98 live-verdict tokens quoted: `Verdict: TRANSIENT-RACE-STOP-no-edit`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; prior live lines `ok  live assets254 PASS-live rc=0 PASS=True`, `ok  live status194 PASS-live rc=0 PASS=True` (quoted via health258/health257 harness lines).

## HEAD (start/end)

- HEAD start (headstart): `954e2cfba64019f82c70ec0ead31e60fdf25ffc0`
  (`logs/phase-health259-headstart.log`).
- HEAD prerun: `954e2cfba64019f82c70ec0ead31e60fdf25ffc0`.
- HEAD turns: 12 enumerated listed + substitute at `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (HEAD-at-turn in each log; HEAD stable at start value through sweep turns).
- HEAD endprobe: `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (stable through sweep turns and endprobe, `logs/phase-health259-endprobe.log`).
- HEAD end (sweep): `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (`logs/phase-health259-headend.log`; HEAD stable at `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` through all sweep turns/endprobe).
- HEAD cleanup/final: actual start `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` governs; HEALTH258 HEAD start 31625b10a5c3c1c4945df1c90d28f764ba30c9ce sweep-end same, final `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (external HEAD-move after HEALTH258 sweep, before this lane).
- HEALTH258 HEAD 31625b10a5c3c1c4945df1c90d28f764ba30c9ce stable PASS8/FAIL0/ABSENT4 — see delta below (HEALTH258 actual: start 31625b10a5c3c1c4945df1c90d28f764ba30c9ce → sweep-end 31625b10a5c3c1c4945df1c90d28f764ba30c9ce, final 954e2cfba64019f82c70ec0ead31e60fdf25ffc0 PASS8/FAIL0/ABSENT4).
- Delta vs HEALTH258 (PASS8 FAIL0 ABSENT4): now PASS6/FAIL2/ABSENT4 — PASS -2, FAIL +2, ABSENT +0 on listed set (12 listed in HEALTH259 vs 12 enumerated in HEALTH258). health258 new executed PASS; health257 carried PASS; push302 now executed PASS (ABSENT-SKIP in HEALTH258); push303 carried ABSENT-SKIP; shafix98 carried PASS; stockready53 new listed ABSENT-SKIP at turn; hangsynth190 now executed FAIL rc1 9 checks (ABSENT-SKIP in HEALTH258); release243 new listed executed FAIL rc2 BLOCKED audit missing (release242 PASS in HEALTH258); assets267 new listed ABSENT-SKIP at turn (assets266 PASS in HEALTH258); tmpimage280 now executed PASS (ABSENT-SKIP in HEALTH258); status204 new listed ABSENT-SKIP at turn (status203 PASS in HEALTH258); safety1 carried PASS. PASS8 FAIL0 ABSENT4 -> PASS6 FAIL2 ABSENT4.
- ABSENT-SKIP: 4 at turn — `scripts/test-push303.py`, `scripts/test-stockready53.py`, `scripts/test-assets267.py`, `scripts/test-status204.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health259-test-test-shafix71.py-substitute.log`).
  `scripts/test-health258.py` PRESENT 5122 B at prerun/endprobe; `HEALTH258-AUDIT.md` PRESENT 16333 B at prerun/endprobe;
  `scripts/test-health257.py` PRESENT 4981 B at prerun/endprobe; `HEALTH257-AUDIT.md` PRESENT 16094 B at prerun/endprobe;
  `scripts/test-push302.py` PRESENT 10844 B at prerun/endprobe; `PUSH302-AUDIT.md` PRESENT 4901 B at prerun/endprobe;
  `scripts/test-push303.py` ABSENT at prerun/turn/endprobe; `PUSH303-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix98.py` PRESENT 3347 B at prerun/endprobe; `SHAFIX98-AUDIT.md` PRESENT 3375 B at prerun/endprobe;
  `scripts/test-stockready53.py` ABSENT at prerun/turn, PRESENT 11677 B at endprobe (arrived after its ABSENT turn); `STOCKREADY53-AUDIT.md` PRESENT 14131 B at prerun/endprobe;
  `scripts/test-hangsynth190.py` PRESENT 16305 B at prerun/endprobe; `HANGSYNTH190-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release243.py` PRESENT 14767 B at prerun/endprobe; `RELEASE243-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-assets267.py` ABSENT at prerun/turn, PRESENT 12681 B at endprobe (arrived after its ABSENT turn); `ASSETS267-AUDIT.md` ABSENT at prerun, PRESENT 24180 B at endprobe;
  `scripts/test-tmpimage280.py` PRESENT 4339 B at prerun/endprobe; `TMPIMAGE280-AUDIT.md` PRESENT 21241 B at prerun/endprobe;
  `scripts/test-status204.py` ABSENT at prerun/turn/endprobe; `STATUS204-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 4 ABSENT-SKIP at turn, 1 substitute extra; 6 executed listed runs PASS + 2 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health258.py | 0 | (none) | logs/phase-health259-test-scripts-test-health258.py.log |
 | scripts/test-health257.py | 0 | (none) | logs/phase-health259-test-scripts-test-health257.py.log |
 | scripts/test-push302.py | 0 | (none) | logs/phase-health259-test-scripts-test-push302.py.log |
 | scripts/test-push303.py | ABSENT-SKIP | (none) | logs/phase-health259-test-scripts-test-push303.py.log |
 | scripts/test-shafix98.py | 0 | (none) | logs/phase-health259-test-scripts-test-shafix98.py.log |
 | scripts/test-stockready53.py | ABSENT-SKIP | (none) | logs/phase-health259-test-scripts-test-stockready53.py.log |
 | scripts/test-hangsynth190.py | 1 | RESULT FAIL: 9 checks failed; FAIL MISSING token: PHOTOREC46-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED; FAIL MISSING token: PHONEREADY48-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED; FAIL MISSING token: OUTCOME-CURRENT; FAIL MISSING token: 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe; FAIL MISSING token: CHANGED: 0; FAIL MISSING token: UNCHANGED: 7; FAIL MISSING token: 8472 B; FAIL MISSING token: 7047 B; FAIL MISSING token: logs/phase-devsess49-* | logs/phase-health259-test-scripts-test-hangsynth190.py.log |
 | scripts/test-release243.py | 2 | RESULT BLOCKED (audit missing) | logs/phase-health259-test-scripts-test-release243.py.log |
 | scripts/test-assets267.py | ABSENT-SKIP | (none) | logs/phase-health259-test-scripts-test-assets267.py.log |
 | scripts/test-tmpimage280.py | 0 | (none) | logs/phase-health259-test-scripts-test-tmpimage280.py.log |
 | scripts/test-status204.py | ABSENT-SKIP | (none) | logs/phase-health259-test-scripts-test-status204.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health259-test-scripts-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health259-test-test-shafix71.py-substitute.log |

Per-log overall lines: health258 `PASS`;
health257 `PASS`;
push302 `PASS remote-eq-HEAD remote=954e2cfba64019f82c70ec0ead31e60fdf25ffc0 HEAD=954e2cfba64019f82c70ec0ead31e60fdf25ffc0 COMMIT=954e2cfba64019f82c70ec0ead31e60fdf25ffc0` / `OVERALL PASS (0 fail)`;
push303 `ABSENT-SKIP scripts/test-push303.py absent at turn`;
shafix98 `PASS`;
stockready53 `ABSENT-SKIP scripts/test-stockready53.py absent at turn`;
hangsynth190 `RESULT FAIL: 9 checks failed`;
release243 `RESULT BLOCKED (audit missing)`;
assets267 `ABSENT-SKIP scripts/test-assets267.py absent at turn`;
tmpimage280 `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`;
status204 `ABSENT-SKIP scripts/test-status204.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `RESULT PASS`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
2 FAIL logs this sweep (hangsynth190 rc1, release243 rc2; no retry).
Traceback count: 0
Push302 executed PASS remote-eq-HEAD exact, push303 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line executed (TRANSIENT-RACE count 0).

FAIL classification:

- FAIL-STATE: 0 — (none) this sweep.
- FAIL: 2 — `scripts/test-hangsynth190.py` rc1 `RESULT FAIL: 9 checks failed`; `scripts/test-release243.py` rc2 `RESULT BLOCKED (audit missing)`.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push302 PASS exact remote-eq-HEAD, push303 ABSENT-SKIP at turn).
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried (2 FAIL this sweep).
- ABSENT: 4 — `scripts/test-push303.py`, `scripts/test-stockready53.py`, `scripts/test-assets267.py`, `scripts/test-status204.py` absent at turn.
- PASS: 6 — `scripts/test-health258.py`, `scripts/test-health257.py`, `scripts/test-push302.py`, `scripts/test-shafix98.py`, `scripts/test-tmpimage280.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (2): scripts/test-hangsynth190.py, scripts/test-release243.py
- FAIL-STATE harnesses (0): (none)
- TRANSIENT-RACE harnesses (0): (none)
- ABSENT harnesses (4): scripts/test-push303.py, scripts/test-stockready53.py, scripts/test-assets267.py, scripts/test-status204.py
- PASS harnesses (6): scripts/test-health258.py, scripts/test-health257.py, scripts/test-push302.py, scripts/test-shafix98.py, scripts/test-tmpimage280.py, scripts/test-safety1.py
- `scripts/test-health258.py` — PASS rc0: script PRESENT 5122 B; `HEALTH258-AUDIT.md` PRESENT 16333 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->7 rejected`.
- `scripts/test-health257.py` — PASS rc0: script PRESENT 4981 B; `HEALTH257-AUDIT.md` PRESENT 16094 B; `PASS`; seed line `ok   seed: flipped count PASS: 7->6 rejected`.
- `scripts/test-push302.py` — PASS rc0: script PRESENT 10844 B; `PUSH302-AUDIT.md` PRESENT 4901 B; `PASS remote-eq-HEAD remote=954e2cfba64019f82c70ec0ead31e60fdf25ffc0 HEAD=954e2cfba64019f82c70ec0ead31e60fdf25ffc0 COMMIT=954e2cfba64019f82c70ec0ead31e60fdf25ffc0`; overall `OVERALL PASS (0 fail)`.
- `scripts/test-push303.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `PUSH303-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-shafix98.py` — PASS rc0: script PRESENT 3347 B; `SHAFIX98-AUDIT.md` PRESENT 3375 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`; live line `ok  live assets260 PASS-live rc=0 PASS=True`; overall tokens `RESULT PASS`, `Verdict: TRANSIENT-RACE-STOP-no-edit`. Prior HEALTH254 fail verbatim `IndentationError: expected an indented block after 'for' statement on line 29` now TRANSIENT-RACE per SHAFIX98. Prior fail lines quoted by shafix98/health258/health257: `RESULT FAIL: 9 checks failed`; `RESULT FAIL (3 fails)`; assets254 prior fail verbatim `RESULT FAIL missing=['34848.464/40263.464/34862.464', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5']` now TRANSIENT-RACE per SHAFIX97.
- `scripts/test-stockready53.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 11677 B at endprobe (arrived after its ABSENT turn); `STOCKREADY53-AUDIT.md` PRESENT 14131 B at prerun/endprobe.
- `scripts/test-hangsynth190.py` — FAIL rc1: script PRESENT 16305 B at prerun/endprobe; `HANGSYNTH190-AUDIT.md` ABSENT at prerun/endprobe; verbatim `RESULT FAIL: 9 checks failed`; `FAIL MISSING token: PHOTOREC46-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: PHONEREADY48-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: OUTCOME-CURRENT`; `FAIL MISSING token: 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`; `FAIL MISSING token: CHANGED: 0`; `FAIL MISSING token: UNCHANGED: 7`; `FAIL MISSING token: 8472 B`; `FAIL MISSING token: 7047 B`; `FAIL MISSING token: logs/phase-devsess49-*`; not retried.
- `scripts/test-release243.py` — FAIL rc2: script PRESENT 14767 B at prerun/endprobe; `RELEASE243-AUDIT.md` ABSENT at prerun/endprobe; verbatim `RESULT BLOCKED (audit missing)`; not retried.
- `scripts/test-assets267.py` — ABSENT-SKIP: script ABSENT at prerun/turn, PRESENT 12681 B at endprobe (arrived after its ABSENT turn); `ASSETS267-AUDIT.md` ABSENT at prerun, PRESENT 24180 B at endprobe.
- `scripts/test-tmpimage280.py` — PASS rc0: script PRESENT 4339 B at prerun/endprobe; `TMPIMAGE280-AUDIT.md` PRESENT 21241 B at prerun/endprobe; overall `PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356`.
- `scripts/test-status204.py` — ABSENT-SKIP: script ABSENT at prerun/turn/endprobe; `STATUS204-AUDIT.md` ABSENT at prerun/endprobe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe; overall `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at prerun/endprobe (5225 B, 10706 B, 4930 B); forbidden-name not created/edited/run here;
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS204 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-status204.py` ABSENT at prerun/turn/endprobe; `STATUS204-AUDIT.md` ABSENT at prerun/endprobe.
- RELEASE243 — in flight per brief, executed FAIL rc2 here:
  `scripts/test-release243.py` PRESENT 14767 B at prerun/turn/endprobe; `RELEASE243-AUDIT.md` ABSENT at prerun/endprobe; `RESULT BLOCKED (audit missing)`.
- HANGSYNTH190 — in flight per brief, executed FAIL rc1 here:
  `scripts/test-hangsynth190.py` PRESENT 16305 B at prerun/turn/endprobe; `HANGSYNTH190-AUDIT.md` ABSENT at prerun/endprobe; `RESULT FAIL: 9 checks failed`.
- ASSETS267 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-assets267.py` ABSENT at prerun/turn, PRESENT 12681 B at endprobe (arrived after its ABSENT turn); `ASSETS267-AUDIT.md` ABSENT at prerun, PRESENT 24180 B at endprobe.
- TMPIMAGE280 — in flight per brief, executed PASS here:
  `scripts/test-tmpimage280.py` PRESENT 4339 B at prerun/turn/endprobe; `TMPIMAGE280-AUDIT.md` PRESENT 21241 B at prerun/endprobe.
- STOCKREADY53 — in flight per brief, listed here ABSENT-SKIP at turn:
  `scripts/test-stockready53.py` ABSENT at prerun/turn, PRESENT 11677 B at endprobe (arrived after its ABSENT turn); `STOCKREADY53-AUDIT.md` PRESENT 14131 B at prerun/endprobe.
- PUSH302 — in flight per brief, executed PASS here:
  `scripts/test-push302.py` PRESENT 10844 B at prerun/turn/endprobe; `PUSH302-AUDIT.md` PRESENT 4901 B at prerun/endprobe; push303 also ABSENT-SKIP at turn.

## Harness / seed / cleanup

- Harness: `scripts/test-health259.py` (stdlib only, token asserts on this audit; default validates `HEALTH259-AUDIT.md`, `<path>` validates that file instead).
- Seed: flipped count token in tmp copy must FAIL rc1; harness internal seed line `ok   seed: flipped count PASS: 6->5 rejected` (flips `PASS: 6` to `PASS: 5`, count token rejected). tmp audit FAIL rc1 expected via seed run (`logs/phase-health259-seed.log`).
- Post-cleanup PASS: `scripts/test-health259.py` PASS rc0 after tmp seed copy removed (`logs/phase-health259-cleanup.log`).
- Scratch `tmp/phase-health259/` removed at end; verify absent recorded in cleanup log.
- Delta vs HEALTH258: PASS8/FAIL0/ABSENT4 (HEALTH258) -> PASS6/FAIL2/ABSENT4 (HEALTH259); PASS8 FAIL0 ABSENT4; now PASS6 FAIL2 ABSENT4. Compact: PASS6/FAIL2/ABSENT4-push303,stockready53,assets267,status204; prior compact PASS8/FAIL0/ABSENT4-push302,push303,hangsynth190,tmpimage280.
- Runner note: HEALTH259 harness seed flips `PASS: 6` -> `PASS: 5`; also quoted prior seed lines `ok   seed: flipped count PASS: 5->4 rejected`, `ok   seed: flipped count PASS: 6->5 rejected`, `ok   seed: flipped count PASS: 7->6 rejected`, `ok   seed: flipped count PASS: 8->7 rejected`, `ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`, `ok   seed: flipped token 329b31ec->329b31XX rejected`.
- Prior tmpimage line quoted via health258: `PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356`.
