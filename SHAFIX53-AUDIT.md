# SHAFIX53-AUDIT — scripts/test-status41.py HEALTH60 `7091c6ea…` FAIL already resolved, no edit

Lane SHAFIX53. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix53/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-status41.py` untouched, sha unchanged).
Logs: `logs/phase-shafix53-*.log`.

HEAD: `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` at prehash/repro/post-fix/
post-cleanup/cleanup (`logs/phase-shafix53-prehash.log`,
`logs/phase-shafix53-cleanup.log`).

## HEALTH60 repro claim (verbatim)

HEALTH60-AUDIT.md Results + FAIL-STATE classification:

```text
| scripts/test-status41.py | 1 | FAIL missing audit token: '7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23' | logs/phase-health60-test-status41.py.log |
FAIL missing audit token: '7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23'
RESULT FAIL (1 fails)
```

(`logs/phase-health60-test-status41.py.log` same FAIL, date
`2026-12-12T03:00:02+02:00`, rc=1.)

## Repro now (verbatim; `logs/phase-shafix53-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-status41.py` | 0 | `RESULT PASS` (all audit/source/live checks pass) |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: token identity, both sides quoted

Token meaning (NOT a sha of STATUS41-AUDIT.md):

- Harness side 1 — `scripts/test-status41.py:57` (SOURCES):
  `("SHAFIX51-AUDIT.md", "7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23")`
- Harness side 2 — `scripts/test-status41.py:305` (AUDIT_TOKENS, checked
  by `check()` against `STATUS41-AUDIT.md`):
  `"7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23",`
- Audit/source side — `SHAFIX51-AUDIT.md:107`:
  `` `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`. ``
  under its "Post-fix harness sha256" for `scripts/test-phoneready2.py`.
- `STATUS41-AUDIT.md:221` (live, 52561 B):
  `` post-GUIDE44 (post-fix sha `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`), counted once at RELEASE31 ``
- Live measured (`logs/phase-shafix53-prehash.log` /
  `logs/phase-shafix53-cleanup.log`):
  `sha256sum scripts/test-phoneready2.py` =
  `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`
  — identical to the pinned token. `STATUS41-AUDIT.md` sha256 is
  `2ee1aeee07178023b729753997b478c8765c41a2833e1caa700a51a243ba2334`
  (different value, confirming token is not STATUS41's own sha).

Timing (in-flight STATUS41 landing raced HEALTH60's turn;
`logs/phase-shafix53-diag.log` / `logs/phase-shafix53-diag2.log`):

- HEALTH60 turn log date `2026-12-12T03:00:02+02:00`, rc1 above.
  HEALTH60 recorded `STATUS41-AUDIT.md` PRESENT `52508 B → 52561 B`.
- `STATUS41-AUDIT.md` mtime `2026-12-12T03:00:05` (3 s after HEALTH60
  turn), size 52561 B.
- Delta `52561-52508 = 53` = `64 - len("7091c6ea…".encode()) = 64-11`:
  i.e. the truncated `7091c6ea…` form (still present descriptively at
  `STATUS41-AUDIT.md:597`) expanded to the full 64-char sha at `:221`,
  exactly satisfying the harness assert.
- STATUS41's own logs then PASS: `logs/phase-status41-harness.log`
  (03:00:08) `RESULT PASS`; `logs/phase-status41-postclean.log`
  (03:00:16) `RESULT PASS`.

So at HEALTH60's turn the audit file was still the in-flight truncated
form and the full-token assert correctly failed; the STATUS41 lane
itself completed the expansion seconds later. The audit file is not
corrupt/missing token content now, and the harness frozen token is not
stale: live phoneready2 sha == pinned token.

## Classification: ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH60 turn) → NO EDIT

Decision rule (TRIAGE2, via SHAFIX49/50/51/52-AUDIT.md §Classification):
"LIVE-GUARD: fix stale tokens minimal to measured live values → FIXED.
SNAPSHOT-CENSUS: NO edit → OBSOLETE-BY-DESIGN". In SHAFIX49–52 the live
value differed from the pin (GUIDE42/43/44/45 folds), so an update was
warranted. Here neither branch fires: the pinned value already equals
the measured live value, so the minimal live-guard update would be a
no-op identical string. Per brief branches: audit-token asserts are
the live contract and they PASS unchanged; audit is not corrupt
(token present at `:221`); hence no edit, with PASS proof below.

Preserved unchanged: all of `scripts/test-status41.py` (sha256
`0387611a76d8da23ef4e9644b26e9ad5bc86256c2b1c31c906aa2379af6e0106`
pre- and post-lane), incl. both `7091c6ea…` asserts (:57 SOURCES,
:305 AUDIT_TOKENS), seed path, and live checks.

## Verification

| run | result | log |
|---|---|---|
| status41 repro (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix53-repro.log` |
| status-token seed (tmp copy in `tmp/phase-shafix53/`, `SLOT-ORDER-PROVEN`→`SLOT-ORDER-UNKNOWN`, harness `check()` on copy) | `FAIL missing audit token: 'SLOT-ORDER-PROVEN'`, `RESULT FAIL (2 fails)`, rc1 | `logs/phase-shafix53-seed.log` |
| 7091 seed (tmp copy, token→`000…0`) | `FAIL missing audit token: '7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23'`, `RESULT FAIL (1 fails)`, rc1 | `logs/phase-shafix53-seed7091.log` |
| status41 post-fix (unchanged; identical-token no-op) | `RESULT PASS`, rc0 | `logs/phase-shafix53-postfix.log` |
| post-cleanup status41 | `RESULT PASS`, rc0 | `logs/phase-shafix53-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix53/` removed, verified absent
(`logs/phase-shafix53-cleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-status41/` absent (manual seed stayed in lane scratch;
harness `--seed` path not invoked this lane).
Deliverables only: untouched `scripts/test-status41.py`,
`SHAFIX53-AUDIT.md`, `logs/phase-shafix53-*.log`.
