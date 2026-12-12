# SHAFIX63-AUDIT — scripts/test-assets85.py HEALTH97 36-token FAIL already resolved, no edit

Lane SHAFIX63. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix63/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-assets85.py` untouched — STOP-as-fix,
race proven below).
Logs: `logs/phase-shafix63-*.log`.

HEAD: `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` now
(`logs/phase-shafix63-diag.log`; HEALTH97 turn HEAD was
`093a3aec29c966d0f660da13fcca2df228e27078`). HEAD snapshot token is
printed-only by harness, never asserted live.

## HEALTH97 repro claim (verbatim)

HEALTH97-AUDIT.md Results table + FAIL asserts:

```text
| scripts/test-assets85.py | 1 | RESULT FAIL 128/164 — FAIL lines verbatim below | logs/phase-health97-test-assets85.log |
FAIL arithmetic ASSETS83 start in audit :: missing '8340934656-8352276480=-11341824'
FAIL delta ASSETS83 start in audit :: missing '-11341824'
FAIL arithmetic ASSETS82 start in audit :: missing '8340934656-8361074688=-20140032'
FAIL ASSETS82 start margin in audit :: missing '919154688'
FAIL arithmetic gate in audit :: missing '8340934656-7441920000=899014656'
FAIL end arithmetic in audit :: missing '8340336640-8340934656=-598016'
FAIL TMPIMAGE78 PRESENT in audit :: missing 'TMPIMAGE78-AUDIT.md` PRESENT'
FAIL STATUS76 ABSENT in audit :: missing 'STATUS76-AUDIT.md` ABSENT'
FAIL hours tmpimage77 fd10 in audit :: missing '15.711'
RESULT FAIL 128/164
```

36 FAIL asserts total (`HEALTH97-AUDIT.md:96-133`), rc1, no retry.
HEALTH97 recorded script ABSENT at first listing, `11839 B` at
prerun/turn, `12560 B` at end; `ASSETS85-AUDIT.md` `19218 B` at
prerun/end (`HEALTH97-AUDIT.md:54-56,154,175`).

## Repro now (verbatim; `logs/phase-shafix63-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-assets85.py` | 0 | `RESULT PASS 178/178` |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: harness-tail + audit-tail race, both sides quoted

- Harness side (live, `12560 B`) — `scripts/test-assets85.py:25`
  `DF_TOKEN = "DF_FREE 8333631488"`, `:47-67` arithmetics on that
  base, e.g. `("8333631488-8352276480=-18644992", "arithmetic ASSETS83 start")`
  (`:49`), `("919154688", "ASSETS82 start margin")` (`:51`),
  `("8333631488-7441920000=891711488", "arithmetic gate")` (`:65`).
- Audit side (live, `19275 B`; `logs/phase-shafix63-diag.log`):
  - `DF_FREE 8333631488` byte 1680 line 36, count 3 (`:36` `DF_FREE 8333631488`)
  - `8333631488-8352276480=-18644992` byte 1798 line 40, count 1
  - `8333631488-7441920000=891711488` byte 2500 line 56, count 2
  - `919154688` byte 4761 line 99, count 1
  - Old HEALTH97-base tokens absent by design in final form:
    `8340934656-8352276480=-11341824` count 0,
    `TMPIMAGE78-AUDIT.md\` PRESENT` count 0, `15.711` count 0.

Timing (`logs/phase-shafix63-diag.log`):

- HEALTH97 turn log `logs/phase-health97-test-assets85.log` mtime
  `2026-12-12T04:52:55`, `RESULT FAIL 128/164`, rc1, against the
  in-flight `11839 B` harness (164 checks, old `8340934656` base).
- `scripts/test-assets85.py` final mtime `04:52:56` (~1 s after the
  HEALTH97 turn log), size `12560 B` — edited after the turn by the
  in-flight ASSETS85 lane (178 checks, `8333631488` base).
- `ASSETS85-AUDIT.md` final mtime `04:53:03`, size `19275 B`
  (HEALTH97 recorded `19218 B` prerun/end; delta +57 B), sha256 below.
- ASSETS85 own logs then PASS: `logs/phase-assets85-harness.log`
  (mtime `04:53:06`) `RESULT PASS 178/178`;
  `logs/phase-assets85-harness-postclean.log` (mtime `04:53:41`)
  `RESULT PASS 178/178`; seed logs `RESULT FAIL 177/178 seed rc1 expected=1`.

So at HEALTH97's turn the harness was still the in-flight form and
the asserts correctly failed against the in-flight audit; the
ASSETS85 lane itself completed both seconds later. Audit tokens now
present (above), harness tokens not stale.

## Classification: ALREADY-RESOLVED (harness/audit-tail TRANSIENT-RACE at HEALTH97 turn) → STOP, NO EDIT

Per SHAFIX54/55/56/57/58/59/60/61 precedent (audit/harness completed
after health turn, harness correct rc0, STOP no-edit): audit-token
asserts are the live contract and they PASS unchanged; hence no
edit. Neither a live-guard token update (pinned wording already
equals live wording, `:25,47-67`) nor an OBSOLETE/snapshot-frozen
claim applies — docstring (`scripts/test-assets85.py:2-6`) is
`"""ASSETS85 snapshot tokens: df deltas/gate vs ASSETS84, img census 15 stat 1564672, feeds 2+symlink, mu du unchanged, reclaim dirs present (depth1 listdir+stat only), HEAD 093a3aec parent be06d14c (PUSH170 may land). Stdlib only..."""` with no snapshot-frozen statement, and the live audit now satisfies it.

Preserved unchanged: all of `scripts/test-assets85.py` (sha256
`3af7862fd2cb9ca01c9a069cc4af4c2581b4bcceb99d78bdc295db440c0db396`
pre- and post-lane, incl. gate asserts, seed path, and live checks)
and `ASSETS85-AUDIT.md` (sha256
`bb929b93020d4280e3786fd00e9f8d09dfdd3837c8b89dd2dcf480a70c95f511`
pre- and post-lane).

## Verification

| run | result | log |
|---|---|---|
| assets85 repro (unchanged harness, live audit) | `RESULT PASS 178/178`, rc0 | `logs/phase-shafix63-repro.log` |
| DF seed (tmp copy in `tmp/phase-shafix63/seed-audit.md`, `DF_FREE 8333631488`→`DF_FREE 8333631489` ×3, harness `verify()` on copy) | sole `FAIL df token as found in audit :: missing 'DF_FREE 8333631488'`, `RESULT FAIL 176/177 seed fails=1`, rc1 | `logs/phase-shafix63-seed.log` |
| assets85 post-fix (unchanged) | `RESULT PASS 178/178`, rc0 | `logs/phase-shafix63-postfix.log` |
| post-cleanup assets85 | `RESULT PASS 178/178`, rc0 | `logs/phase-shafix63-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix63/` removed, verified absent
(`logs/phase-shafix63-cleanup.log` `SCRATCH_ABSENT_OK` +
`ABSENT_AFTER_POSTCLEAN_OK`); `tmp/phase-assets85/` absent (manual
seed stayed in lane scratch; harness `--seed` path not invoked).
Deliverables only: untouched `scripts/test-assets85.py`,
`SHAFIX63-AUDIT.md`, `logs/phase-shafix63-*.log`.
