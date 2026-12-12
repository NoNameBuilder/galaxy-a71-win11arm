# SHAFIX62-AUDIT — scripts/test-release69.py HEALTH97 8-token FAIL already resolved, no edit

Lane SHAFIX62. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix62/` (removed, verified absent below).
Edited: NOTHING — `scripts/test-release69.py` untouched and
`RELEASE69-AUDIT.md` untouched (no audit-token append, no harness
live-guard edit; STOP-as-fix, harness-tail race proven below).
Logs: `logs/phase-shafix62-*.log`.

HEAD: `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` at prehash/cleanup
(`logs/phase-shafix62-prehash.log`, `logs/phase-shafix62-cleanup.log`;
HEALTH97 turn HEAD was `093a3aec29c966d0f660da13fcca2df228e27078` —
HEAD printed only by the harness, never asserted).

## HEALTH97 repro claim (verbatim)

HEALTH97-AUDIT.md Results table + FAIL asserts:

```text
| scripts/test-release69.py | 1 | RESULT FAIL: 8 checks failed — FAIL lines verbatim below | logs/phase-health97-test-release69.log |
FAIL  token '389B' present
FAIL  token 'STOP MATCH' present
FAIL  token '`DEVSESS12-AUDIT.md` sibling | PRESENT at snapshot' present
FAIL  token '`PITGATE10-AUDIT.md` source | PRESENT at snapshot' present
FAIL  token 'PITGATE10-AUDIT.md' present
FAIL  token '8626 B 179 lines' present
FAIL  token '`STATUS76-AUDIT.md` sibling | ABSENT at snapshot' present
FAIL  token 'STATUS76 ABSENT at snapshot' present
RESULT FAIL: 8 checks failed
```

(`logs/phase-health97-test-release69.log:81-89,214`, same 8 FAILs,
`RC=1`. HEALTH97 also recorded script `16716 B` at prerun →
`16672 B` at end (executed FAIL at turn, no re-run), and
`RELEASE69-AUDIT.md` PRESENT `30970 B` at prerun/end.)

## Repro now (verbatim; `logs/phase-shafix62-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-release69.py` | 0 | `RESULT PASS` (all audit/source/live checks pass, 0 FAIL lines) |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: harness-tail race (not audit-tail), both sides quoted

- Harness side (live, `16672 B`) — superseded tokens are gone from
  TOKENS; current equivalents:
  - `scripts/test-release69.py:28`: `'389 B junk','PITGATE10',`
  - `scripts/test-release69.py:30`: `` '`DEVSESS12-AUDIT.md` source | PRESENT','DEVSESS12 `SPEC-CURRENT`','`OUTCOMERC7-AUDIT.md` sibling | PRESENT at snapshot', ``
  - `scripts/test-release69.py:31`: `` '`STATUS76-AUDIT.md` sibling | PRESENT at snapshot', ``
  - `scripts/test-release69.py:32`: `'STOP all',` (the `STOP MATCH`
    token has no live equivalent; audit carries `STOP all` / `STOP` only)
- Audit side (live, `30970 B`; `logs/phase-shafix62-diag.log`): all 8
  HEALTH97 tokens absent (count 0) and current equivalents present —
  `'389 B junk'` count 9, first byte 1851 line 34;
  `` '`DEVSESS12-AUDIT.md` source | PRESENT' `` count 1, byte 5857
  line 107 (§0 row);
  `` '`STATUS76-AUDIT.md` sibling | PRESENT at snapshot' `` count 1,
  byte 6053 line 108 (§0 row, PRESENT not ABSENT);
  `'PITGATE10'` count 5, first byte 4136 line 85 (carried words only,
  no §0 `PITGATE10-AUDIT.md` row); `'STOP all'` count 1, byte 13684
  line 141. The `8626 B 179 lines` token is exactly live
  `PITGATE10-AUDIT.md` size/lines (8626 B, 179 lines, diag log) —
  wording the final RELEASE69 §0 simply does not carry.
- `'389B'` survives only inside live-check labels
  (`scripts/test-release69.py:99,108`), not in TOKENS.

Timing (`logs/phase-shafix62-diag.log`, HEALTH97-AUDIT.md:153,171):

- `RELEASE69-AUDIT.md` mtime `2026-12-12T04:51:59`, `30970 B` —
  complete ~55 s before the HEALTH97 turn, size unchanged
  prerun→turn→end. Not an audit-tail race: audit was not truncated
  at turn.
- HEALTH97 turn log `logs/phase-health97-test-release69.log` mtime
  `2026-12-12T04:52:54.864`, script `16716 B`, 8 FAILs above, rc1.
- `scripts/test-release69.py` final mtime `2026-12-12T04:52:57.253`
  (2.4 s after the turn log), size `16672 B` — edited after the turn
  by the in-flight RELEASE69 lane (HEALTH97 end capture at
  `04:53:00` already records `16672 B`). Its own logs then PASS:
  `logs/phase-release69-harness.log` (mtime `04:52:59`)
  `RESULT PASS`; `logs/phase-release69-seed.log` (04:53:01)
  `RESULT FAIL (seed expected): 2 checks failed`;
  `logs/phase-release69-pass-postclean.log` (04:53:03)
  `RESULT PASS`.

So at HEALTH97's turn the harness was still the in-flight form
pinning inventory wording (`DEVSESS12 sibling`, `STATUS76 ABSENT`,
a `PITGATE10-AUDIT.md` §0 row) that the completed audit does not
carry, and the asserts correctly failed; the RELEASE69 lane itself
completed the harness seconds later. Audit not corrupt/missing
tokens now (above), harness guard not stale now.

## Classification: ALREADY-RESOLVED (harness-tail race at HEALTH97 turn) → STOP, NO EDIT

Per SHAFIX54/55/56/57/58/59/60/61 precedent (audit/harness completed
after health turn, harness correct rc0, STOP no-edit): audit-token
and live-guard asserts are the live contract and they PASS
unchanged; current tokens present in audit (§0 :107-108 byte
5857/6053, `389 B junk` byte 1851); hence no edit. Neither an
audit-token append (8 old tokens genuinely absent from final §0
wording — appending them would falsify the snapshot) nor a harness
live-guard update (pinned wording already equals live wording at
`:28,30-32`) applies — docstring
(`scripts/test-release69.py:2-3`) is
`"""test-release69.py — stdlib harness for RELEASE69-AUDIT.md (gate delta since RELEASE68). Tokens PRESENT-L1-L5 + RUNBOOK-CURRENT; live PIT stat+parser rc2, chain L1-L5 stat, tags. NO img hashing. --seed flips PRESENT-L1-L5 in tmp copy (FAIL rc1). Exit 0 PASS, 1 FAIL, 2 BLOCKED."""`
with no snapshot-frozen statement, and the live audit now satisfies it.

Preserved unchanged: all of `scripts/test-release69.py` (sha256
`eab147c59085b47055428377dfd91c3e101401f20e4d27d4ebf2566e147526b7`
pre- and post-lane, incl. TOKENS :28,30-32, gate-verdict/count
asserts, seed path, and live checks) and `RELEASE69-AUDIT.md`
(sha256
`c7c50eea1c569954d3cb8d3b6f5fa02d12833d44c50aee48b6d2133037d7ef4a`
pre- and post-lane).

## Verification

| run | result | log |
|---|---|---|
| release69 repro (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix62-repro.log` |
| seed flip (tmp copy in `tmp/phase-shafix62/seed-RELEASE69-AUDIT.md`, `PRESENT-L1-L5`→`PRESENT-L1-L4`, harness `verify()` on copy) | sole FAILs `token 'READINESS-CHAIN: PRESENT-L1-L5' present` + `token 'PRESENT-L1-L5' present`, `seed fails=2`, rc1 | `logs/phase-shafix62-seed.log` |
| release69 post-fix (unchanged) | `RESULT PASS`, rc0 | `logs/phase-shafix62-postfix.log` |
| post-cleanup release69 | `RESULT PASS`, rc0 | `logs/phase-shafix62-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix62/` removed, verified absent
(`logs/phase-shafix62-cleanup.log` `SCRATCH_ABSENT_OK` +
`ABSENT_AFTER_POSTCLEAN_OK` in postcleanup log);
`tmp/phase-release69/` absent (manual seed stayed in lane scratch;
harness `--seed` path not invoked this lane).
Deliverables only: untouched `scripts/test-release69.py`,
`SHAFIX62-AUDIT.md`, `logs/phase-shafix62-*.log`.
