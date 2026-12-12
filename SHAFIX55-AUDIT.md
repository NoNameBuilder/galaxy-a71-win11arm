# SHAFIX55-AUDIT — scripts/test-status54.py HEALTH75 `RELEASE40-AUDIT.md` PRESENT FAIL already resolved, no edit

Lane SHAFIX55. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix55/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-status54.py` untouched, sha unchanged).
Logs: `logs/phase-shafix55-*.log`.

HEAD: `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` at prehash/cleanup
(`logs/phase-shafix55-diag.log`, `logs/phase-shafix55-cleanup.log`).

## HEALTH75 repro claim (verbatim)

HEALTH75-AUDIT.md Results + FAIL-STATE classification:

```text
| scripts/test-status54.py | 1 | FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT' (+ RESULT FAIL (1 fails)) | logs/phase-health75-test-status54.py.log |
FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'
RESULT FAIL (1 fails)
```

(`logs/phase-health75-test-status54.py.log` same FAIL, `RC=1`.
HEALTH75 also recorded script ABSENT at prerun → PRESENT `18566 B`
at turn/end, and `STATUS54-AUDIT.md` PRESENT `50716 B` at prerun,
`50870 B` at end.)

## Repro now (verbatim; `logs/phase-shafix55-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-status54.py` | 0 | `RESULT PASS` (all audit/source/live checks pass) |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: race, both sides quoted

- Harness side — `scripts/test-status54.py:75` (AUDIT_TOKENS, checked
  by `check()` against `STATUS54-AUDIT.md`):
  `"RELEASE40-AUDIT.md` PRESENT",`
- Audit side (live) — `STATUS54-AUDIT.md:251` (50870 B):
  `` - RELEASE40 sibling carried: `RELEASE40-AUDIT.md` PRESENT committed ``
  Live measured (`logs/phase-shafix55-diag.log`): token
  `'RELEASE40-AUDIT.md` PRESENT'` in text `True`, count 1.

Timing (in-flight STATUS54 landing raced HEALTH75's turn;
`logs/phase-shafix55-diag.log`, `logs/phase-shafix55-diag2.log`):

- HEALTH75 prerun `2026-12-12T03:52:03.684` recorded audit `50716 B`,
  script ABSENT; HEALTH75 turn log mtime `2026-12-12T03:52:13.140`
  rc1 above; HEALTH75 end capture `2026-12-12T03:52:49` recorded
  audit `50870 B`, script `18566 B`.
- `scripts/test-status54.py` mtime `2026-12-12T03:52:06.578`, size
  `18566 B`; `STATUS54-AUDIT.md` mtime `2026-12-12T03:52:22.302`,
  size `50870 B`.
- Delta `50870-50716 = 154` = exactly the 3-line block at
  `STATUS54-AUDIT.md:251-253` (68+54+32 = 154 B measured in diag2 log)
  containing the token, i.e. that block was absent/truncated at
  HEALTH75's turn and present in the completed audit seconds later.
- STATUS54's own logs then PASS: `logs/phase-status54-harness.log`
  (03:52:23.997) `RESULT PASS`; `logs/phase-status54-postclean.log`
  (03:52:45.096) `RESULT PASS`.

So at HEALTH75's turn the audit file was still the in-flight form
without that block and the assert correctly failed; the STATUS54 lane
itself completed the expansion seconds later. The audit is not
corrupt/missing token content now, and the harness token is not stale.

## Classification: ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH75 turn) → NO EDIT

Per SHAFIX54 precedent (status45 race: audit +260B token block after
HEALTH64, harness rc0 untouched STOP no-edit): audit-token asserts are
the live contract and they PASS unchanged; token present at `:251`;
hence no edit. Neither a live-guard token update (pinned wording
already equals live wording at `:251`) nor an OBSOLETE/snapshot-frozen
claim applies — docstring is `"""STATUS54 harness: stdlib only, named audits only, <=200KB each."""`
with no snapshot-frozen statement, and the live audit now satisfies it.

Preserved unchanged: all of `scripts/test-status54.py` (sha256
`e10dde4b7c862524fcee0b91cde64d07b95a18c0d48055400bfdada9460271ca`
pre- and post-lane), incl. the `RELEASE40-AUDIT.md` PRESENT assert
(:75), CLAIMS/delta asserts, seed path, and live checks.

## Verification

| run | result | log |
|---|---|---|
| status54 repro (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix55-repro.log` |
| status-token seed (tmp copy in `tmp/phase-shafix55/`, `SLOT-ORDER-PROVEN`→`SLOT-ORDER-UNKNOWN`, harness `check()` on copy) | `FAIL missing audit token: 'SLOT-ORDER-PROVEN'`, `RESULT FAIL (2 fails)`, rc1 | `logs/phase-shafix55-seed.log` |
| RELEASE40 seed (tmp copy, token→`RELEASE40-AUDIT.md` ABSENT`) | `FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'`, `RESULT FAIL (1 fails)`, rc1 | `logs/phase-shafix55-seed40.log` |
| status54 post-fix (unchanged) | `RESULT PASS`, rc0 | `logs/phase-shafix55-postfix.log` |
| post-cleanup status54 | `RESULT PASS`, rc0 | `logs/phase-shafix55-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix55/` removed, verified absent
(`logs/phase-shafix55-cleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-status54/` absent (manual seeds stayed in lane scratch;
harness `--seed` path not invoked this lane).
Deliverables only: untouched `scripts/test-status54.py`,
`SHAFIX55-AUDIT.md`, `logs/phase-shafix55-*.log`.
