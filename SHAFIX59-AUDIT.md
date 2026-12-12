# SHAFIX59-AUDIT — scripts/test-release63.py HEALTH91 cfdb/STATUS71-token FAIL already resolved, no edit

Lane SHAFIX59. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix59/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-release63.py` untouched, sha unchanged).
Logs: `logs/phase-shafix59-*.log`.

HEAD: `36cbb9636f2256aaafe85f37249f2a323549e95e` at diag (HEALTH91 turn HEAD);
`091054c9523f6d7ae5a0162f50cc8c838f351d98` at cleanup
(`logs/phase-shafix59-diag.log`, `logs/phase-shafix59-cleanup.log`;
HEAD is printed-only by the harness, never asserted live).

## HEALTH91 repro claim (verbatim)

HEALTH91-AUDIT.md Results table + FAIL-STATE classification:

```text
| scripts/test-release63.py | 1 | FAIL  token 'cfdbd53255a7923924e467483b7e52ccb9d1950f' present; FAIL  token 'cfdbd53' present; FAIL  token '`STATUS71-AUDIT.md` sibling | ABSENT at snapshot' present | logs/phase-health91-test-release63.log |
FAIL  token 'cfdbd53255a7923924e467483b7e52ccb9d1950f' present
FAIL  token 'cfdbd53' present
FAIL  token '`STATUS71-AUDIT.md` sibling | ABSENT at snapshot' present
RESULT FAIL: 3 checks failed
```

(`logs/phase-health91-test-release63.log` same 3 FAILs, `rc=1`.
HEALTH91 also recorded script `16297 B` at prerun/turn/end and
`RELEASE63-AUDIT.md` PRESENT `29676 B` at prerun/end.)

## Repro now (verbatim; `logs/phase-shafix59-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-release63.py` | 0 | `RESULT PASS` (all audit/source/live checks pass) |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: race, both sides quoted

- Harness side — `scripts/test-release63.py:28` (TOKENS, checked by
  `verify()` against `RELEASE63-AUDIT.md`):
  `'cfdbd53255a7923924e467483b7e52ccb9d1950f','cfdbd53',`
  and `:31`: `` '`STATUS71-AUDIT.md` sibling | ABSENT at snapshot', ``
- Audit side (live, `RELEASE63-AUDIT.md` 29706 B;
  `logs/phase-shafix59-diag.log`):
  - `cfdbd53255a7923924e467483b7e52ccb9d1950f` present, count 1, byte
    offset 2490, `:54`:
    `` `cfdbd53255a7923924e467483b7e52ccb9d1950f` short `cfdbd53`; ``
  - `cfdbd53` present, count 2 (sha prefix + short form), first at
    byte offset 2490, `:54` (same line above).
  - `` `STATUS71-AUDIT.md` sibling | ABSENT at snapshot `` present,
    count 1, byte offset 5659, `:96`:
    `` | `STATUS71-AUDIT.md` sibling | ABSENT at snapshot — STATUS71 ABSENT at snapshot; snapshot-or-absent printed only by harness (never asserted live for size) | ``

Timing (in-flight RELEASE63 landing raced HEALTH91's turn;
`logs/phase-shafix59-diag.log`):

- `scripts/test-release63.py` mtime `2026-12-12T04:39:05.870`, `16297 B`.
- HEALTH91 prerun log mtime `2026-12-12T04:39:37.438`: audit `29676 B`.
- HEALTH91 turn log mtime `2026-12-12T04:39:39.233`, rc1 above; its
  end capture mtime `04:39:39.639` still recorded audit `29676 B`.
- `HEALTH91-AUDIT.md` mtime `2026-12-12T04:40:07.467`.
- `RELEASE63-AUDIT.md` final mtime `2026-12-12T04:40:43.803`, size
  `29706 B`. Delta `29706-29676 = 30` B net: the completed audit grew
  past the `29676 B` in-flight form HEALTH91 ran against, after
  HEALTH91's turn/end capture. (The failing tokens sit at `:54` and
  `:96`, so the net +30 B completion edit spans token wording at both
  places; the intermediate `29676 B` content is no longer retained, so
  no exact single-segment byte-diff is claimed — timing, size delta,
  token locations, and the own-lane logs below agree.)
- RELEASE63's own logs then PASS: `logs/phase-release63-harness.log`
  (mtime `04:40:45`) `RESULT PASS`;
  `logs/phase-release63-pass-postclean.log` (mtime `04:40:49`)
  `RESULT PASS`.

So at HEALTH91's turn the audit file was still the in-flight form
without the completed token wording and the asserts correctly failed;
the RELEASE63 lane itself completed it ~64s later. The audit is not
missing token content now, and the harness tokens are not stale.

## Classification: ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH91 turn) → STOP, NO EDIT

Per SHAFIX54/55/56/57/58 precedent (audit completed after health turn,
harness correct rc0, STOP no-edit): audit-token asserts are the live
contract and they PASS unchanged; tokens present at `:54` (byte 2490)
and `:96` (byte 5659); hence no edit. Neither a live-guard token
update (pinned wording already equals live wording) nor an
OBSOLETE/snapshot-frozen claim applies — docstring
(`scripts/test-release63.py:2-3`) is
`"""test-release63.py — stdlib harness for RELEASE63-AUDIT.md (gate delta since RELEASE62). Tokens PRESENT-L1-L5 + PHOTO-CURRENT + RUNBOOK-CURRENT; live PIT stat+parser rc2, chain L1-L5 stat, tags. NO img hashing. --seed flips PRESENT-L1-L5 in tmp copy (FAIL rc1). Exit 0 PASS, 1 FAIL, 2 BLOCKED."""`
with no snapshot-frozen statement, and the live audit now satisfies it.

Preserved unchanged: all of `scripts/test-release63.py` (sha256
`34514be7491ce7a38d7a08769f9c2331a2f8bb43e7a40963487f9bd64d003aa0`
pre- and post-lane, incl. the `cfdbd53…` asserts :28, the
`` `STATUS71-AUDIT.md` sibling | ABSENT at snapshot `` assert :31,
gate-verdict/count asserts, seed path, and live checks) and
`RELEASE63-AUDIT.md` (sha256
`ee8a8797d7197ed7a1ce19cf1d582a4f5067aeae8192adf49bd1691b67def8e8`
pre- and post-lane).

## Verification

| run | result | log |
|---|---|---|
| release63 repro (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix59-repro.log` |
| cfdb seed (tmp copy in `tmp/phase-shafix59/`, full-sha token last digit `f`→`e`, harness `verify()` on copy) | sole `FAIL  token 'cfdbd53255a7923924e467483b7e52ccb9d1950f' present`, `seed fails=1`, rc1 | `logs/phase-shafix59-seed.log` |
| release63 post-fix (unchanged) | `RESULT PASS`, rc0 | `logs/phase-shafix59-postfix.log` |
| post-cleanup release63 | `RESULT PASS`, rc0 | `logs/phase-shafix59-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix59/` removed, verified absent
(`logs/phase-shafix59-cleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-release63/` absent (manual seed stayed in lane scratch;
harness `--seed` path not invoked this lane).
Deliverables only: untouched `scripts/test-release63.py`,
`SHAFIX59-AUDIT.md`, `logs/phase-shafix59-*.log`.
