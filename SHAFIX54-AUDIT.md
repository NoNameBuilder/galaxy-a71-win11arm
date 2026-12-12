# SHAFIX54-AUDIT — scripts/test-status45.py HEALTH64 `STATUS43-AUDIT.md` PRESENT FAIL already resolved, no edit

Lane SHAFIX54. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix54/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-status45.py` untouched, sha unchanged).
Logs: `logs/phase-shafix54-*.log`.

HEAD: `79b8ffe5996e591fda3bd304638d98c3d291a3cd` at prehash/cleanup
(`logs/phase-shafix54-prehash.log`, `logs/phase-shafix54-cleanup.log`).

## HEALTH64 repro claim (verbatim)

HEALTH64-AUDIT.md Results + FAIL-STATE classification:

```text
| scripts/test-status45.py | 1 | FAIL missing audit token: 'STATUS43-AUDIT.md` PRESENT' / RESULT FAIL (1 fails) | logs/phase-health64-test-status45.py.log |
FAIL missing audit token: 'STATUS43-AUDIT.md` PRESENT'
RESULT FAIL (1 fails)
```

(`logs/phase-health64-test-status45.py.log` same FAIL, turn
`2026-12-12T03:18:08+02:00`, `rc=1`. HEALTH64 also recorded script
`16542 B` at prerun/turn → `16823 B` at end capture, and
`STATUS45-AUDIT.md` PRESENT `39467 B` at prerun/end.)

## Repro now (verbatim; `logs/phase-shafix54-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-status45.py` | 0 | `RESULT PASS` (all audit/source/live checks pass) |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: race, both sides quoted

- Harness side — `scripts/test-status45.py:169` (AUDIT_TOKENS, checked
  by `check()` against `STATUS45-AUDIT.md`):
  `"STATUS43-AUDIT.md` PRESENT",`
- Audit side (live) — `STATUS45-AUDIT.md:295` (39727 B):
  `` `STATUS43-AUDIT.md` PRESENT committed in parent chain (40773 B; ``
  Live measured (`logs/phase-shafix54-prehash.log` /
  `logs/phase-shafix54-diag.log`): token
  `'STATUS43-AUDIT.md` PRESENT'` in text `True`, count 1.

Timing (in-flight STATUS45 landing raced HEALTH64's turn;
`logs/phase-shafix54-diag.log`):

- HEALTH64 turn `2026-12-12T03:18:08+02:00`, rc1 above; HEALTH64 end
  capture `2026-12-12T03:18:52+02:00` recorded audit `39467 B`.
- `STATUS45-AUDIT.md` mtime `2026-12-12T03:18:56`, size `39727 B`.
- Delta `39727-39467 = 260` = exactly the 4-line block at
  `STATUS45-AUDIT.md:295-298` (260 B measured in diag log) containing
  the token, i.e. that block was absent/truncated at HEALTH64's turn
  and present in the completed audit seconds later.
- STATUS45's own logs then PASS: `logs/phase-status45-harness.log`
  (03:19:00) `RESULT PASS`; `logs/phase-status45-postclean.log`
  (03:19:40) `RESULT PASS`.

So at HEALTH64's turn the audit file was still the in-flight form
without that block and the assert correctly failed; the STATUS45 lane
itself completed the expansion seconds later. The audit is not
corrupt/missing token content now, and the harness token is not stale.

## Classification: ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH64 turn) → NO EDIT

Per SHAFIX53 precedent (status41 race: audit truncated then expanded,
harness correct rc0, STOP no-edit): audit-token asserts are the live
contract and they PASS unchanged; token present at `:295`; hence no
edit. Neither a live-guard token update (pinned wording already equals
live wording at `:295`) nor an OBSOLETE/snapshot-frozen claim applies —
docstring is `"""STATUS45 harness: stdlib only, named audits only, <=200KB each."""`
with no snapshot-frozen statement, and the live audit now satisfies it.

Preserved unchanged: all of `scripts/test-status45.py` (sha256
`08ca9109004871975420a1e5ae0a4bdff80c1a7b0c61a12361ef82127246a87c`
pre- and post-lane), incl. the `STATUS43-AUDIT.md` PRESENT assert
(:169), CLAIMS/delta asserts, seed path, and live checks.

## Verification

| run | result | log |
|---|---|---|
| status45 repro (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix54-repro.log` |
| status-token seed (tmp copy in `tmp/phase-shafix54/`, `SLOT-ORDER-PROVEN`→`SLOT-ORDER-UNKNOWN`, harness `check()` on copy) | `FAIL missing audit token: 'SLOT-ORDER-PROVEN'`, `RESULT FAIL (2 fails)`, rc1 | `logs/phase-shafix54-seed.log` |
| STATUS43 seed (tmp copy, token→`STATUS43-AUDIT.md` ABSENT`) | `FAIL missing audit token: 'STATUS43-AUDIT.md` PRESENT'`, `RESULT FAIL (1 fails)`, rc1 | `logs/phase-shafix54-seed43.log` |
| status45 post-fix (unchanged) | `RESULT PASS`, rc0 | `logs/phase-shafix54-postfix.log` |
| post-cleanup status45 | `RESULT PASS`, rc0 | `logs/phase-shafix54-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix54/` removed, verified absent
(`logs/phase-shafix54-cleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-status45/` absent (manual seeds stayed in lane scratch;
harness `--seed` path not invoked this lane).
Deliverables only: untouched `scripts/test-status45.py`,
`SHAFIX54-AUDIT.md`, `logs/phase-shafix54-*.log`.
