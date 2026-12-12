# SHAFIX57-AUDIT — scripts/test-status63.py HEALTH83 `ea8116b0…` FAIL already resolved, no edit

Lane SHAFIX57. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix57/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-status63.py` untouched, sha unchanged).
Logs: `logs/phase-shafix57-*.log`.

HEAD: `5efe6ea39e8687e0f57edc74187e46877770c1e6` at diag/cleanup
(`logs/phase-shafix57-diag.log`, `logs/phase-shafix57-cleanup.log`;
HEALTH83 turn HEAD was `c0e2c639188cbcc371b5e4228f37469c50739356`).

## HEALTH83 repro claim (verbatim)

HEALTH83-AUDIT.md Results table + FAIL-STATE classification:

```text
| scripts/test-status63.py | 1 | `FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'` | logs/phase-health83-test-status63.log |
FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'
RESULT FAIL (1 fails)
```

(`logs/phase-health83-test-status63.log` same FAIL, `rc=1`.
HEALTH83 also recorded script `14054 B` at prerun → `14153 B` at
turn/end, and `STATUS63-AUDIT.md` PRESENT `40567 B` at prerun/end.)

## Repro now (verbatim; `logs/phase-shafix57-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-status63.py` | 0 | `RESULT PASS` (all audit/source/live checks pass) |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: race, both sides quoted

- Harness side — `scripts/test-status63.py:56` (AUDIT_TOKENS, checked
  by `check()` against `STATUS63-AUDIT.md`):
  `"ea8116b0c7cec75e35359ac709abfc5e1d67835d",`
- Audit side (live) — `STATUS63-AUDIT.md:197` (40662 B, token at
  byte offset 19716, line 401 B):
  `` `RELEASE51-AUDIT.md` PRESENT committed carried (31141 B, blob `ea8116b0c7cec75e35359ac709abfc5e1d67835d` @HEAD, unchanged — not in `c0e2c639` bundle); ``
  Live measured (`logs/phase-shafix57-diag.log`): token
  `'ea8116b0c7cec75e35359ac709abfc5e1d67835d'` in text `True`, count 1.

Timing (in-flight STATUS63 landing raced HEALTH83's turn;
`logs/phase-shafix57-diag.log`):

- HEALTH83 prerun `2026-12-12T04:15:05.903` recorded audit `40567 B`,
  script `14054 B`; HEALTH83 turn log mtime `04:15:11.082` rc1 above;
  HEALTH83 end capture `04:15:47.181` recorded audit still `40567 B`,
  script `14153 B`.
- `scripts/test-status63.py` mtime `2026-12-12T04:15:12.974`, size
  `14153 B`; `STATUS63-AUDIT.md` mtime `2026-12-12T04:15:51.761`,
  size `40662 B`.
- Delta `40662-40567 = 95` = exactly the 95-byte segment at
  `STATUS63-AUDIT.md:197`
  (`, blob \`ea8116b0c7cec75e35359ac709abfc5e1d67835d\` @HEAD, unchanged — not in \`c0e2c639\` bundle`,
  measured in diag log) containing the token, i.e. that segment was
  absent at HEALTH83's turn and present in the completed audit
  seconds later (after HEALTH83 end capture, before STATUS63's own
  harness run). Not a tail append: a mid-line insertion at :197.
- STATUS63's own logs then PASS: `logs/phase-status63-harness.log`
  (04:15:54.305) `RESULT PASS`; `logs/phase-status63-postclean.log`
  (04:16:02.917) `RESULT PASS`.

So at HEALTH83's turn the audit file was still the in-flight form
without that segment and the assert correctly failed; the STATUS63
lane itself completed the insertion seconds later. The audit is not
corrupt/missing token content now, and the harness token is not stale.

## Classification: ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH83 turn) → NO EDIT

Per SHAFIX54/55/56 precedent (audit truncated then expanded, harness
correct rc0, STOP no-edit): audit-token asserts are the live contract
and they PASS unchanged; token present at `:197`; hence no edit.
Neither a live-guard token update (pinned wording already equals live
wording at `:197`) nor an OBSOLETE/snapshot-frozen claim applies —
docstring is `"""STATUS63 harness: stdlib only, named audits only, <=200KB each."""`
with no snapshot-frozen statement, and the live audit now satisfies it.

Preserved unchanged: all of `scripts/test-status63.py` (sha256
`118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`
pre- and post-lane), incl. the `ea8116b0…` assert (:56), CLAIMS/delta
asserts, seed path, and live checks.

## Verification

| run | result | log |
|---|---|---|
| status63 repro (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix57-repro.log` |
| ea8116b0 seed (tmp copy in `tmp/phase-shafix57/`, token last digit `d`→`e`, harness `check()` on copy) | `FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'`, `RESULT FAIL (1 fails)`, rc1 | `logs/phase-shafix57-seed.log` |
| status63 post-fix (unchanged) | `RESULT PASS`, rc0 | `logs/phase-shafix57-postfix.log` |
| post-cleanup status63 | `RESULT PASS`, rc0 | `logs/phase-shafix57-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix57/` removed, verified absent
(`logs/phase-shafix57-cleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-status63/` absent (manual seed stayed in lane scratch;
harness `--seed` path not invoked this lane).
Deliverables only: untouched `scripts/test-status63.py`,
`SHAFIX57-AUDIT.md`, `logs/phase-shafix57-*.log`.
