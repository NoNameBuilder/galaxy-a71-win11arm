# SHAFIX70-AUDIT — scripts/test-hangsynth97.py + scripts/test-status105.py HEALTH133 FAIL already resolved, no edit

Lane SHAFIX70. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix70/` (removed, verified absent below).
Edited: NOTHING in either subject harness/audit (`scripts/test-hangsynth97.py`,
`acpi/HANGSYNTH97-AUDIT.md`, `scripts/test-status105.py`,
`STATUS105-AUDIT.md` untouched — STOP-as-fix, race proven below).
Logs: `logs/phase-shafix70-*.log`.

HEAD: STEP0 turns `329b31ec857478b29510eb0e336f76d547dc5f0b` (HEALTH133
HEAD, stable start/end there); HEAD mid-lane moved to
`24df06a69a2937cf9f18dbc8788b46e7671af0f1` (PUSH196 commit,
`logs/phase-shafix70-head.log`) after STEP0 runs, before end poll.
Subject files sha/size/mtime unchanged across the move (poll below).
HEAD printed-only, never asserted by either subject harness.

## Verdict

audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-69 pattern),
per harness:

- `scripts/test-status105.py`: TRANSIENT-RACE / HEAD-move, no edit.
  HEALTH133 ran pre-final audit+script; final pair landed ~5-8 s after
  the HEALTH133 test log. Reruns rc0 twice on settled files.
- `scripts/test-hangsynth97.py`: TRANSIENT-RACE re HEALTH133, no edit.
  HEALTH133 ran pre-final audit+script; final pair landed ~15-18 s
  after the HEALTH133 test log and the lane post-cleanup PASS rc0
  followed. Current reruns rc1 twice on a NEW fail (successor
  PITGATE19 landed ~9 s after that PASS): intentional
  snapshot-or-absent guard, identical predecessor logic, bug NOT
  proven — no edit (see Diagnosis). Current rc1 verbatim below;
  HEALTH133's 9 tokens do not reproduce.

## HEALTH133 claim (verbatim)

hangsynth97 (`logs/phase-health133-test-hangsynth97.log`, rc1):
`FAIL`
`- MISSING token: STOCKSESS20-AUDIT.md`
`- MISSING token: DEVSESS20-FOLDED-SPEC-CURRENT-67566C6-STALE0-FLASH-STOP-UNCHANGED`
`- MISSING token: DEVSESS20-AUDIT.md`
`- MISSING token: test-devsess20.py`
`- MISSING token: STOCKSESS19-FOLDED-SPEC-CURRENT-4EB0BD0-STALE0-FLASH-STOP-UNCHANGED`
`- MISSING token: No `STALE` DEVSESS1 token to list`
`- MISSING token: logs/phase-hangsynth96-*.log`
`- MISSING token: 63367 B`
`- MISSING token: 12895 B`

status105 (`logs/phase-health133-test-status105.log`, rc1):
`FAIL audit token missing: 'DELTA-ROWS: 1'`
`FAIL audit token missing: 'scripts/test-release100.py'`
`FAIL audit token missing: 'scripts/test-hangsynth94.py'`
`FAIL audit token missing: 'scripts/test-pitgate17.py'`
`FAIL source token missing PUSH194-AUDIT.md: '4eb0bd0302050585f76168a26bdf5b7940336770'`
`RESULT FAIL (5 fails)`

No Traceback in either HEALTH133 log. Both lanes had reported PASS rc0
post-cleanup at delivery (`logs/phase-hangsynth97-harness-postclean.log`,
`logs/phase-status105-pass-postclean.log`).

## Repro now (verbatim, STEP0 twice each)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-hangsynth97.py` | 1 | 1 | `logs/phase-shafix70-hangsynth97-run1.log` | `FAIL` + `- live PITGATE19 present but audit states carried PITGATE18` |
| `scripts/test-hangsynth97.py` | 2 | 1 | `logs/phase-shafix70-hangsynth97-run2.log` | same FAIL line |
| `scripts/test-status105.py` | 1 | 0 | `logs/phase-shafix70-status105-run1.log` | `RESULT PASS` |
| `scripts/test-status105.py` | 2 | 0 | `logs/phase-shafix70-status105-run2.log` | `RESULT PASS` |

HEALTH133 verbatim fails reproduce in neither harness: status105
tokens now present in final audit, hangsynth97 tokens absent from
final audit (next section).

## Diagnosis: pre-final tails, then PITGATE19 successor (diag log)

Stable settled files (`logs/phase-shafix70-prerun.log`,
`logs/phase-shafix70-poll.log`, `logs/phase-shafix70-diag.log`;
sha/size/mtime identical prerun→poll→postrun):

- `acpi/HANGSYNTH97-AUDIT.md` sha256
  `d34795dc2218b20f4396cb27e552c25bb36d595e9c316f5c6332ad167ec0cf37`,
  size `43355 B`, mtime_ns `1797048484075615736`.
- `scripts/test-hangsynth97.py` sha256
  `24f2617bb43011745181a8df420643ce4485d3ae89ad657bfe7e25de60ad2fba`,
  size `9888 B`, mtime_ns `1797048487734927441`.
- `STATUS105-AUDIT.md` sha256
  `0fc10690625f0b3c3fb8187f99cf4977b0ec500b8111d7b3b5c7806108b14e4f`,
  size `49923 B`, mtime_ns `1797048475199802319`.
- `scripts/test-status105.py` sha256
  `f18826e9bda500966ec135d1154be0772c69c9b97d27b38b631f866600ee6027`,
  size `18125 B`, mtime_ns `1797048477449824779`.

Timeline (mtime_ns `logs/phase-shafix70-diag.log`): HEALTH133
hangsynth97 log `1797048469299743421`, status105 log
`1797048469872749142`; final STATUS105 audit `1797048475199802319`
(~5 s after its HEALTH133 log), script `1797048477449824779`;
final HANGSYNTH97 audit `1797048484075615736` (~15 s after its
HEALTH133 log), script `1797048487734927441` (~18 s after), lane
post-cleanup PASS log `1797048496030010231` (`PITGATE19 ABSENT`,
`PASS hangsynth97: chain PASS-L5`); STATUS105 lane post-cleanup
PASS log `1797048487299923099`.

status105: all four HEALTH133 audit tokens present in final audit
(`DELTA-ROWS: 1`, `scripts/test-release100.py`,
`scripts/test-hangsynth94.py`, `scripts/test-pitgate17.py`); final
script line 39 expects `67566c6d297be3c4ddb700d1294692d533bcf411`
from PUSH194 (present there), not HEALTH133-time
`4eb0bd0302050585f76168a26bdf5b7940336770` (absent there).
Pre-final tail race proven; no live bug remains.

hangsynth97 HEALTH133 tokens: all 9 absent from final audit; 7 of 9
absent from final script TOKENS (`DEVSESS20-AUDIT.md`,
`test-devsess20.py` occur only as live/snapshot names at
`scripts/test-hangsynth97.py:108,113`, not audit tokens). Pre-final
tail race proven for HEALTH133.

Current hangsynth97 rc1 cause: `PITGATE19-AUDIT.md` sha256
`a4a10385b4b9269c36048e36df4ac1b45cdb683dded79fb99a1a25e2f8d784df`,
size `8670 B`, mtime_ns `1797048505340103143` (~9 s AFTER v97
post-cleanup PASS) — successor landed post-delivery. Logic quoted
(`scripts/test-hangsynth97.py:91-95`):
`# PITGATE19: snapshot-or-absent; if present now, newest would supersede carried PITGATE18 — flag mismatch`
`errs.append("live PITGATE19 present but audit states carried PITGATE18")`.
Audit snapshot quoted (`acpi/HANGSYNTH97-AUDIT.md:21,57`):
`v97 delta facts: PITGATE19 ABSENT at snapshot this lane`
`` `PITGATE19-AUDIT.md` sibling snapshot-or-absent: ABSENT at snapshot ``.
Identical predecessor design `scripts/test-hangsynth96.py:92-96`
(STOCKSESS20 guard; v96 likewise rc1 now, `logs/phase-shafix70-hangsynth96-check.log`).
PITGATE19 gate facts identical to PITGATE18 (all 8 tokens present in
both, diag log) — a v98 fold, not a v97 harness bug. Removing the
guard would falsely PASS a stale snapshot claim; bug NOT proven, no
edit. Settled audits never edited.

## Seed + post-cleanup

- Seed hangsynth97: tmp copy `PASS-L5`→`PASS-L9` via
  `HANGSYNTH97_AUDIT` env FAIL rc1 (`MISSING token: PASS-L5`,
  `logs/phase-shafix70-seed-hangsynth97.log`).
- Seed status105: tmp copy flip `SLOT-ORDER-PROVEN` rejected FAIL
  rc1 (`RESULT FAIL (2 fails)`,
  `logs/phase-shafix70-seed-status105.log`).
- Post-cleanup: scratch removed first, then
  `scripts/test-status105.py` PASS rc0 and
  `scripts/test-shafix70.py` PASS rc0
  (`logs/phase-shafix70-postcleanup.log` contains
  `SCRATCH_ABSENT_OK`); `scripts/test-hangsynth97.py` rerun rc1
  verbatim successor fail above (expected, no-edit — a PASS rerun
  claim for it would be false).

Deliverables: `SHAFIX70-AUDIT.md`, `scripts/test-shafix70.py`,
`logs/phase-shafix70-*.log`. Scratch `tmp/phase-shafix70/` removed
and verified absent (`SCRATCH_ABSENT_OK` in postcleanup log).
