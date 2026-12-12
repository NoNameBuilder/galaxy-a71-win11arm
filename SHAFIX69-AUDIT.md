# SHAFIX69-AUDIT — scripts/test-hangsynth90.py HEALTH128 FAIL already resolved, no edit

Lane SHAFIX69. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix69/` (removed, verified absent below).
Edited: NOTHING in the subject harness/audit (`scripts/test-hangsynth90.py`
and `acpi/HANGSYNTH90-AUDIT.md` untouched — STOP-as-fix, race proven below).
HANGSYNTH91 lane files not edited/touched (in-flight;
`acpi/HANGSYNTH91-AUDIT.md` landed during this lane,
`scripts/test-hangsynth91.py` absent at last check).
Logs: `logs/phase-shafix69-*.log`.

HEAD: `97793941` (full from HEALTH128 log below). HEAD printed-only,
never asserted.

## Verdict

audit/harness-tail TRANSIENT-RACE — STOP, NO EDIT (SHAFIX53-68 pattern).
HEALTH128 ran the pre-final hangsynth90 harness; the final harness tail
landed ~18 s after the HEALTH128 test log. Reruns on the settled files
pass rc0 twice. Harness untouched by this lane.

## HEALTH128 claim (verbatim)

`logs/phase-health128-test-hangsynth90.log` (header + FAIL lines):

```text
HEAD-at-turn 977939417929662d845c80a97eacc12ce922d913
rc=1
FAIL
 - live STOCKSESS18-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale
 - live STOCKREADY17-AUDIT.md missing: No STALE token found — nothing to quote verbatim as stale
 - live DEVSESS18-AUDIT.md missing: 010b8177d0ba24b3c1a23accaa5e1540a7774f51
```

No Traceback, stderr empty. HANGSYNTH90 lane had reported PASS rc0
post-cleanup earlier.

## Repro now (verbatim; `logs/phase-shafix69-run1.log`, `logs/phase-shafix69-run2.log`)

STEP0 rerun twice now (`logs/phase-shafix69-run1.log`,
`logs/phase-shafix69-run2.log`), both rc0 on the settled files:

| harness | run | rc | result |
|---|---|---|---|
| `scripts/test-hangsynth90.py` | rerun1 | 0 | `PASS hangsynth90: chain PASS-L5, D90-01 STOCKSESS18 SPEC-CURRENT 010b817 STOP stale0, DEVSESS18/PITGATE16/RELEASE96/RELEASE95 carried/snapshot, residuals/tree/obsolete confirmed` |
| `scripts/test-hangsynth90.py` | rerun2 | 0 | same PASS line |

No FAIL lines, no Traceback in either rerun.

## Diagnosis: harness tail landed after HEALTH128 sweep

Stable audit, changing harness (`logs/phase-shafix69-diag.log`):

- `acpi/HANGSYNTH90-AUDIT.md` sha256
  `60105075432341261fd8d0708b95b6118080c53eab3c459bd3d5b37c533c4458`,
  size `86388 B`, mtime_ns `1797047485761817733`
  (2026-12-12 05:51:25 +0200) — before HEALTH128, unchanged on poll.
- HEALTH128 prerun (`logs/phase-health128-prerun.log`, mtime_ns
  `1797047518680186441`) recorded harness `12637 B`.
- HEALTH128 test log mtime_ns `1797047519161592672`
  (2026-12-12 05:51:59 +0200), rc1 with the three fails above.
- Final harness sha256
  `43010cda8335957cd696287492056ce08c3bcbbcd0f3c2729580318195bb688c`,
  size `12591 B`, mtime_ns `1797047537525349717`
  (2026-12-12 05:52:17 +0200) — ~18 s after the HEALTH128 log,
  46 B smaller than the prerun capture.

Why the pre-final harness failed, quoted against live files now:

- STOCKSESS18: live phrase wraps lines 30-31 —
  `No STALE token found` (line 30) / `— nothing to quote verbatim as stale.`
  (line 31). The single-line combined token cannot match across the wrap.
- STOCKREADY17: live phrase wraps lines 21-22 —
  `No STALE token` (line 21) / `found — nothing to quote verbatim as stale.`
  (line 22). Same single-line mismatch.
- DEVSESS18: live file count for
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51` is 0 (that HEAD token
  belongs to STOCKSESS18), so requiring it of DEVSESS18 always fails.

Current harness fixes exactly those three live checks
(`scripts/test-hangsynth90.py:109-112`): STOCKSESS18 tokens split as
`No STALE token found` + `nothing to quote verbatim as stale`;
STOCKREADY17 tokens split as `No STALE token` +
`found — nothing to quote verbatim as stale`; DEVSESS18 list no longer
requires `010b8177d0ba24b3c1a23accaa5e1540a7774f51`. Both split tokens
verified present in the live files (`logs/phase-shafix69-diag.log`).
No live bug remains on stable files, so no edit is warranted;
`acpi/HANGSYNTH90-AUDIT.md` settled record never edited.

## Seed + post-cleanup

- Seed: tmp copy with `TRANSIENT-RACE` flipped to `TRANSIENTXXXX`
  rejected FAIL rc1 (`logs/phase-shafix69-seed.log`); also hangsynth90
  harness `--seed` semantics spot-checked via env-pointed tmp copy
  (`PASS-L5`→`PASS-L9`) FAIL rc1 (`logs/phase-shafix69-seed90.log`) —
  production audit untouched either way.
- Post-cleanup: `nice -n 10 timeout 60 python3 scripts/test-shafix69.py`
  PASS rc0, scratch removed first
  (`logs/phase-shafix69-postcleanup.log`, contains `SCRATCH_ABSENT_OK`).

Deliverables: `SHAFIX69-AUDIT.md`, `scripts/test-shafix69.py`,
`logs/phase-shafix69-*.log`. Scratch `tmp/phase-shafix69/` removed and
verified absent (`SCRATCH_ABSENT_OK` in postcleanup log).
