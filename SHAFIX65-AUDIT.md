# SHAFIX65-AUDIT — scripts/test-release75.py HEALTH104 4-token FAIL already resolved, no edit

Lane SHAFIX65. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix65/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-release75.py` untouched — STOP-as-fix,
race proven below).
Logs: `logs/phase-shafix65-*.log`.

HEAD: `ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` now
(`logs/phase-shafix65-diag.log`/`-postcleanup.log`; HEALTH104 turn HEAD was
`32c1a8d8a76c0588da8f17704df887df88386cb4`). HEAD printed-only, never asserted.

## HEALTH104 repro claim (verbatim)

HEALTH104-AUDIT.md Results + FAIL asserts (`logs/phase-health104-test-release75.log`):

```text
| scripts/test-release75.py | 1 | FAIL asserts verbatim below; `RESULT FAIL: 4 checks failed` | logs/phase-health104-test-release75.log |
FAIL  token 'd658c63bb6397e1021b272e12fea61d62c19354b' present
FAIL  token 'd658c63' present
FAIL  token '651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe' present
FAIL  token '3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb' present
RESULT FAIL: 4 checks failed
```

4 FAIL asserts, rc1, one run no retry. HEALTH104 recorded script
`15948 B` at prerun/turn/end; `RELEASE75-AUDIT.md` `28144 B` at
prerun/end (`HEALTH104-AUDIT.md:109,127`).

## Repro now (verbatim; `logs/phase-shafix65-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-release75.py` | 0 | `RESULT PASS` |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: harness-tail race, both sides quoted

- Harness side (live, `15761 B`): 4 failed full tokens count 0
  (`logs/phase-shafix65-diag.log`): `d658c63bb6397e1021b272e12fea61d62c19354b`,
  `d658c63`, `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
  `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` —
  byte -1 in both harness and audit. Surviving short token
  `651c755c` byte 2417 line 29 count 1 in harness (`scripts/test-release75.py:29`).
- Audit side (live, `28144 B`, unchanged since `05:04:57`): same 4 full
  tokens count 0; `651c755c…fa90ebe` byte 13611 line 130 count 1
  (``sha256 651c755c…fa90ebe, LIVE-GUARD → FIXED, passes=100``);
  `PRESENT-L1-L5` byte 600 line 11 count 11.

Timing (`logs/phase-shafix65-diag.log`):

- HEALTH104 turn log `logs/phase-health104-test-release75.log` mtime
  `2026-12-12T05:05:29+0200`, `RESULT FAIL: 4 checks failed`, rc1,
  `script size-at-turn 15948`; HEALTH104 end capture `05:05:45` still
  recorded `15948 B`.
- `scripts/test-release75.py` final mtime `05:05:47` (~18 s after the
  HEALTH104 turn log), size `15761 B` (delta −187 B) — edited after the
  turn by the in-flight RELEASE75 lane (4 stale full tokens dropped,
  `651c755c` short kept).
- `RELEASE75-AUDIT.md` final mtime/size unchanged: `05:04:57`, `28144 B`
  (matches HEALTH104 prerun/end `28144 B`).
- RELEASE75 own logs then PASS: `logs/phase-release75-harness.log`
  (mtime `05:05:50`) `RESULT PASS`;
  `logs/phase-release75-postclean.log` (mtime `05:05:50`) `RESULT PASS`;
  `logs/phase-release75-seed.log` `RESULT FAIL (seed expected): 2 checks failed`;
  `logs/phase-release75-cleanup.log` (mtime `05:05:54`).

So at HEALTH104's turn the harness was still the in-flight form and the
asserts correctly failed against the final audit; the RELEASE75 lane
itself completed the harness seconds later. Audit tokens now present
(above), harness tokens not stale.

## Classification: ALREADY-RESOLVED (harness-tail TRANSIENT-RACE at HEALTH104 turn) → STOP, NO EDIT

Per SHAFIX54/55/56/57/58/59/60/61/62/63/64 precedent (audit/harness
completed after health turn, harness correct rc0, STOP no-edit):
audit-token asserts are the live contract and they PASS unchanged;
hence no edit. Neither a live-guard token update (pinned `651c755c`
short already equals live audit truncated wording, `:29`) nor an
OBSOLETE/snapshot-frozen claim applies — docstring
(`scripts/test-release75.py:2-3`) is
`"""test-release75.py — stdlib harness for RELEASE75-AUDIT.md (gate delta since RELEASE74). Tokens PRESENT-L1-L5 + RUNBOOK-CURRENT; live PIT stat+parser rc2, chain L1-L5 stat, tags. NO img hashing. --seed flips PRESENT-L1-L5 in tmp copy (FAIL rc1). Exit 0 PASS, 1 FAIL, 2 BLOCKED."""`
with no snapshot-frozen statement, and the live audit satisfies it.

Preserved unchanged: all of `scripts/test-release75.py` (sha256
`e7673d0ce738654f264672cda6cdb6a1ebb6c5097d6a496994c89a56bc632ca5`
pre- and post-lane, incl. gate asserts, seed path, and live checks)
and `RELEASE75-AUDIT.md` (sha256
`934b7fe55fba31d54dbd06f4dfdefeb002284dc8c25ff3b09d51df572dd7cf1a`
pre- and post-lane).

## Verification

| run | result | log |
|---|---|---|
| release75 repro (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix65-repro.log` |
| PRESENT-L1-L5 seed (tmp copy in `tmp/phase-shafix65/seed-RELEASE75-AUDIT.md`, `PRESENT-L1-L5`→`PRESENT-L1-L4`, harness `verify()` on copy) | 2 FAIL (`READINESS-CHAIN: PRESENT-L1-L5`, `PRESENT-L1-L5`), `RESULT FAIL (seed expected): 2 checks failed`, rc1 | `logs/phase-shafix65-seed.log` |
| release75 post-fix (unchanged) | `RESULT PASS`, rc0 | `logs/phase-shafix65-postfix.log` |
| post-cleanup release75 | `RESULT PASS`, rc0 | `logs/phase-shafix65-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix65/` removed, verified absent
(`logs/phase-shafix65-cleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-release75/` absent (manual seed stayed in lane scratch;
harness `--seed` path not invoked).
Deliverables only: untouched `scripts/test-release75.py`,
`SHAFIX65-AUDIT.md`, `logs/phase-shafix65-*.log`.
