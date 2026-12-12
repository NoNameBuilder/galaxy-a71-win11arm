# SHAFIX68-AUDIT — scripts/test-release94.py HEALTH124 FAIL already resolved, no edit

Lane SHAFIX68. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix68/` (removed, verified absent below).
Edited: NOTHING in the subject harness/audit (`scripts/test-release94.py`
and `RELEASE94-AUDIT.md` untouched — STOP-as-fix, race proven below).
Release95 lane files not edited/touched (in-flight; `RELEASE95-AUDIT.md`
landed during this lane, `scripts/test-release95.py` absent at last check).
Logs: `logs/phase-shafix68-*.log`.

HEAD: `734e6ab1271e2e0bb0a49171027612666fdbaa8d` now
(`logs/phase-shafix68-diag.log`; HEALTH124 mid-sweep move
`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` →
`734e6ab1271e2e0bb0a49171027612666fdbaa8d`, `HEALTH124-AUDIT.md:30-33`).
HEAD printed-only, never asserted.

## HEALTH124 repro claim (verbatim)

HEALTH124-AUDIT.md Results + FAIL classification
(`logs/phase-health124-test-release94.log`):

```text
| scripts/test-release94.py | 1 | FAIL  token 'RELEASE90' present; FAIL  token 'STOCKSESS16' present; RESULT FAIL: 2 checks failed | logs/phase-health124-test-release94.log |
- FAIL-STATE: 1 — `scripts/test-release94.py` rc1 one run, no retry:
  `FAIL  token 'RELEASE90' present`, `FAIL  token 'STOCKSESS16' present`,
  `RESULT FAIL: 2 checks failed`.
```

rc1, one run no retry, no Traceback (`HEALTH124-AUDIT.md:76,99-101,121`).
HEALTH124 recorded script `15357 B` at prerun/turn/end,
`RELEASE94-AUDIT.md` `27667 B` at prerun/end (`HEALTH124-AUDIT.md:121,139`),
with presence churn: release94 script+audit ABSENT at initial probe,
PRESENT at prerun/turn/end (`HEALTH124-AUDIT.md:59-63`) — still in-flight
at probe. RELEASE94 lane had reported PASS rc0 post-cleanup earlier
(brief; its own logs rechecked below).

## Repro now (verbatim; `logs/phase-shafix68-repro1.log`, `-repro2.log`)

STEP0 rerun twice now, both on the now-stable files:

| harness | run | rc | result |
|---|---|---|---|
| `scripts/test-release94.py` | rerun1 | 0 | `RESULT PASS` |
| `scripts/test-release94.py` | rerun2 | 0 | `RESULT PASS` |

No `FAIL` lines, no Traceback in either rerun. Discrepancy is timing,
not a live token bug — see Diagnosis.

## Diagnosis: audit-tail race, both sides quoted

- Missing form at HEALTH124 turn (log above, lines 134-137):
  `ok    token 'RELEASE89' present`, `FAIL  token 'RELEASE90' present`,
  `ok    token 'STOCKREADY15' present`, `FAIL  token 'STOCKSESS16' present`
  — neighbors present, exactly the two tokens absent.
- Live form now (`27691 B`, `logs/phase-shafix68-diag.log`): line 170 =
  `Carried tokens also checked: DEVSESS16, RELEASE89, RELEASE90, STOCKREADY15, STOCKSESS16, STOCK-READY.md sha \`4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0\` (42 lines, unchanged).`
  `RELEASE90` byte 26917 line 170 count 1;
  `STOCKSESS16` byte 26942 line 170 count 1;
  `RELEASE89` byte 26906, `STOCKREADY15` byte 26928 (same order as the
  HEALTH124 log's ok/FAIL sequence).
- Harness side unchanged (`15357 B`, matches HEALTH124 prerun/turn/end):
  `scripts/test-release94.py:37` token list ends
  `'RELEASE89','RELEASE90','STOCKREADY15','STOCKSESS16',`;
  `RELEASE90` byte 3961 line 37, `STOCKSESS16` byte 3988 line 37.
  Harness token logic matches live audit wording (`RELEASE94-AUDIT.md:170`).
- Delta vs HEALTH124 turn size: `27691 − 27667 = +24 B` — exactly
  `len(', RELEASE90') + len(', STOCKSESS16') = 11 + 13 = 24`
  (`logs/phase-shafix68-diag.log`).

Timing (`logs/phase-shafix68-diag.log`):

- HEALTH124 turn log `logs/phase-health124-test-release94.log` mtime
  `2026-12-12 05:42:41.538278332 +0200` (mtime_ns `1797046961538278332`),
  header `HEAD-at-turn 734e6ab1271e2e0bb0a49171027612666fdbaa8d`, rc1
  FAIL lines above. At that moment the audit tail line 170 lacked the
  two tokens (recorded size `27667 B`).
- `RELEASE94-AUDIT.md` final mtime
  `2026-12-12 05:42:50.121372230 +0200` (mtime_ns `1797046970121372230`),
  ~8.6 s after the HEALTH124 turn log, size `27691 B` (+24 B) — the two
  carried tokens landed after the turn by the in-flight RELEASE94 lane.
- `RELEASE94-AUDIT.md` sha256
  `8ffcebe3e291d222533e07144de99f2103a91b58d05b89eab5959a0dd9bd542b`,
  size `27691`, mtime_ns `1797046970121372230`; poll stability verified
  this lane: two polls 2 s apart at `05:44:08`/`05:44:10 +0200` identical
  sha/size/mtime, and sha unchanged again at last check
  (`logs/phase-shafix68-diag.log`). No truncation: file ends at line 174
  `Deliverables only: this audit, scripts/test-release94.py, logs/phase-release94-*.log. No tag created, nothing pushed.`
- RELEASE94 own logs then PASS: `logs/phase-release94-harness.log`
  (mtime `05:42:53.238`, mtime_ns `1797046973238406293`) `RESULT PASS`;
  `logs/phase-release94-seed.log` (mtime `05:42:53.439`)
  `RESULT FAIL (seed expected): 2 checks failed`;
  `logs/phase-release94-harness-postclean.log` (mtime `05:42:53.657`)
  `RESULT PASS`;
  `logs/phase-release94-cleanup.log` (mtime `05:42:53.889`)
  `scratch absent pre-postclean` / `tmp/phase-release94 ABSENT verified`.

So at HEALTH124's turn the audit file was still mid-write (line 170 tail
tokens not yet landed) and Python correctly reported the then-live bytes
missing `RELEASE90`/`STOCKSESS16`; the RELEASE94 lane itself completed
the audit seconds later and PASSed unchanged. No harness fix is warranted
now — the complete audit+harness pair is live and PASSes unchanged twice.

## Classification: audit/harness-tail TRANSIENT-RACE → STOP, NO EDIT

Per SHAFIX53-67 precedent (audit/harness completed after health turn,
harness correct rc0, STOP no-edit): token/gate asserts are the live
contract and they PASS unchanged; hence no live-guard fix and no re-land.
Neither OBSOLETE/snapshot-frozen claim applies — docstring
(`scripts/test-release94.py:2-3`) is
`"""test-release94.py — stdlib harness for RELEASE94-AUDIT.md (gate delta since RELEASE93). Tokens PRESENT-L1-L5 + SPEC-CURRENT + BOOT-SIZE-NOT-FOUND; live PIT stat+parser rc2, chain L1-L5 stat, tags. NO img hashing. --seed flips PRESENT-L1-L5 in tmp copy (FAIL rc1). Exit 0 PASS, 1 FAIL, 2 BLOCKED."""`
with no snapshot-frozen statement, and the live audit satisfies it.

Preserved unchanged: all of `scripts/test-release94.py` (sha256
`3728bedd237256e063dad4b8e92c9a6a8ac718ed764bd82c5e4097d00b951c2b`,
`15357 B`, mtime_ns `1797046930764923158`, pre- and post-lane) and
`RELEASE94-AUDIT.md` (sha256
`8ffcebe3e291d222533e07144de99f2103a91b58d05b89eab5959a0dd9bd542b`,
`27691 B`, pre- and post-lane; never edited by this lane).

## Verification

| run | result | log |
|---|---|---|
| release94 rerun1 (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix68-repro1.log` |
| release94 rerun2 (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix68-repro2.log` |
| RELEASE90 seed (tmp copy in `tmp/phase-shafix68/seed-SHAFIX68-AUDIT.md`, `RELEASE90`→`RELEASEXX` via `test-shafix68.py <seedpath>`) | FAIL rc1 | `logs/phase-shafix68-seed.log` |
| PRESENT-L1-L5 seed (tmp copy `tmp/phase-shafix68/seed-RELEASE94-AUDIT.md`, `PRESENT-L1-L5`→`PRESENT-L1-L4`, harness `verify()` on copy) | `RESULT FAIL (seed expected)`, rc1, production sha unchanged | `logs/phase-shafix68-seed-release94.log` |
| post-cleanup release94 | `RESULT PASS`, rc0 | `logs/phase-shafix68-postcleanup.log` |
| post-cleanup test-shafix68 | PASS rc0 | `logs/phase-shafix68-test-shafix68-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix68/` removed, verified absent
(`logs/phase-shafix68-cleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-release94/` absent (manual seeds stayed in lane scratch;
harness `--seed` path not invoked).
Deliverables only: untouched `scripts/test-release94.py`,
untouched `RELEASE94-AUDIT.md`, `SHAFIX68-AUDIT.md`,
`scripts/test-shafix68.py`, `logs/phase-shafix68-*.log`.
