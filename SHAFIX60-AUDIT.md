# SHAFIX60-AUDIT — scripts/test-assets79.py HEALTH91 12-token FAIL already resolved, no edit

Lane SHAFIX60. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix60/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-assets79.py` untouched — STOP-as-fix,
race proven below).
Logs: `logs/phase-shafix60-*.log`.

HEAD: `091054c9523f6d7ae5a0162f50cc8c838f351d98` at diag/cleanup
(`logs/phase-shafix60-diag.log`;
HEALTH91 turn HEAD was `36cbb9636f2256aaafe85f37249f2a323549e95e`).

## HEALTH91 repro claim (verbatim)

HEALTH91-AUDIT.md Results table + FAIL-STATE classification:

```text
| scripts/test-assets79.py | 1 | FAIL ASSETS77 start margin in audit :: missing '954900480'; FAIL ASSETS77 end margin in audit :: missing '956301312'; FAIL TMPIMAGE71 margin in audit :: missing '955322368'; FAIL TMPIMAGE69 margin in audit :: missing '962007040'; FAIL STATUS70 end token in audit :: missing '8396357632'; FAIL STATUS70 end margin in audit :: missing '954437632'; FAIL hours assets77 fd10 in audit :: missing '15.875'; FAIL hours assets77 drivers2 in audit :: missing '17.379'; FAIL hours assets77 pack10 in audit :: missing '15.879'; FAIL hours tmpimage72 fd10 in audit :: missing '15.867'; FAIL hours tmpimage72 drivers2 in audit :: missing '17.371'; FAIL hours tmpimage72 pack10 in audit :: missing '15.871' | logs/phase-health91-test-assets79.log |
assets79 `RESULT FAIL 183/195`
```

(`logs/phase-health91-test-assets79.log` same 12 FAILs, `rc=1`.
HEALTH91 also recorded script `13718 B` and `ASSETS79-AUDIT.md`
`19545 B` at prerun/turn/end.)

## Repro now (verbatim; `logs/phase-shafix60-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-assets79.py` | 0 | `RESULT PASS 195/195` |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: race, both sides quoted

- Harness side — `scripts/test-assets79.py:52-53,61,63,66,109-110`
  (pairs checked by `verify()` against `ASSETS79-AUDIT.md`):
  `("954900480", "ASSETS77 start margin"), ("956301312", "ASSETS77 end margin"),`
  `("955322368", "TMPIMAGE71 margin"), ("962007040", "TMPIMAGE69 margin"),`
  `("8396357632", "STATUS70 end token"), ("954437632", "STATUS70 end margin"),`
  `("15.875", "hours assets77 fd10"), ("17.379", "hours assets77 drivers2"), ("15.879", "hours assets77 pack10"),`
  `("15.867", "hours tmpimage72 fd10"), ("17.371", "hours tmpimage72 drivers2"), ("15.871", "hours tmpimage72 pack10"),`
- Audit side (live, `19838 B`; `logs/phase-shafix60-diag.log`):
  - `:101` (byte 4799/4831, count 1 each): `ASSETS77 start margin +954900480, ASSETS77 end margin +956301312,`
  - `:102` (byte 4867/4903): `TMPIMAGE71 probe margin +955322368, TMPIMAGE69 probe margin +962007040,`
  - `:103` (byte 4927/4946): `STATUS70 end 8396357632 margin +954437632 carried.`
  - `:191` (byte 9576/9583/9590): `at TMPIMAGE72 probe 15.867/17.371/15.871h remaining;`
  - `:192` (byte 9627/9634/9641): `at ASSETS77 start 15.875/17.379/15.879h remaining;`

Timing (in-flight ASSETS79 landing raced HEALTH91's turn;
`logs/phase-shafix60-diag.log`, `HEALTH91-AUDIT.md:95,116`):

- HEALTH91 turn log `logs/phase-health91-test-assets79.log` mtime
  `2026-12-12T04:39:39`, `RESULT FAIL 183/195`, `rc=1`; HEALTH91
  recorded audit `19545 B` at prerun/end, script `13718 B` at
  prerun/turn/end. HEALTH91 passed `:190` hours-tmpimage73 and
  `:194` hours-now at its turn, so only the `:191-192` lines were absent.
- `ASSETS79-AUDIT.md` final mtime `2026-12-12T04:40:47`, size
  `19838 B`, sha256
  `96e2b98173110c57a016e18380ca090c34942b6be19d44a70777ca0abf979a47`;
  `scripts/test-assets79.py` mtime `2026-12-12T04:40:55`, size
  `13718 B`; `HEALTH91-AUDIT.md` mtime `2026-12-12T04:40:07`.
  Delta `19838-19545 = 293 B` = exactly `:101-103` (`189 B`) +
  `:191-192` (`53+51 = 104 B`), measured in diag log — i.e. those
  two segments were absent in the `19545 B` in-flight form HEALTH91
  ran against, and present in the completed audit after HEALTH91's
  turn (`04:39:39`) and after `HEALTH91-AUDIT.md` (`04:40:07`).
- ASSETS79's own logs then PASS: `logs/phase-assets79-harness.log`
  (mtime `04:40:57`) `RESULT PASS 195/195`;
  `logs/phase-assets79-harness-postclean.log` (mtime `04:41:00`)
  `RESULT PASS 195/195`.

So at HEALTH91's turn the audit was still the in-flight form without
those segments and the asserts correctly failed; the ASSETS79 lane
itself completed them ~1 min later. Audit not corrupt/missing tokens
now, harness tokens not stale.

## Classification: ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH91 turn) → STOP, NO EDIT

Per SHAFIX54/55/56/57/58 precedent (audit completed after health turn,
harness correct rc0, STOP no-edit): audit-token asserts are the live
contract and they PASS unchanged; all 12 tokens present at
`:101-103,191-192`; hence no edit. Neither a live-guard token update
(pinned wording already equals live wording) nor an
OBSOLETE/snapshot-frozen claim applies — docstring
(`scripts/test-assets79.py:2-4`) is `"""ASSETS79 snapshot tokens: df
deltas/gate vs ASSETS77, img census 15 stat 1564672, feeds 2+symlink,
mu du unchanged, reclaim dirs present (depth1 listdir+stat only), HEAD
9c3d5ff parent cc38b5bb (PUSH164 may land).` with no snapshot-frozen
statement, and the live audit now satisfies it.

Preserved unchanged: all of `scripts/test-assets79.py` (sha256
`d18e12ae7bc2e0c3bb1286d37931e244ae61d20f62905f289bb1c6cc9fe9a52b`
pre- and post-lane, incl. the 12 token asserts :52-53,61,63,66,109-110,
gate asserts, seed path, and live checks) and `ASSETS79-AUDIT.md`
(sha256 `96e2b98173110c57a016e18380ca090c34942b6be19d44a70777ca0abf979a47`
pre- and post-lane).

## Verification

| run | result | log |
|---|---|---|
| assets79 repro (unchanged harness, live audit) | `RESULT PASS 195/195`, rc0 | `logs/phase-shafix60-repro.log` |
| DF seed (tmp copy in `tmp/phase-shafix60/seed-audit.md`, `DF_FREE 8383721472`→`DF_FREE 8383721473` ×3, harness `verify()` on copy) | sole `FAIL df token as found in audit :: missing 'DF_FREE 8383721472'`, `RESULT FAIL 193/194`, rc1 | `logs/phase-shafix60-seed.log` |
| assets79 post-fix (unchanged) | `RESULT PASS 195/195`, rc0 | `logs/phase-shafix60-postfix.log` |
| post-cleanup assets79 | `RESULT PASS 195/195`, rc0 | `logs/phase-shafix60-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix60/` removed, verified absent
(`logs/phase-shafix60-cleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-assets79/` absent (manual seed stayed in lane scratch;
harness `--seed` path not invoked this lane).
Deliverables only: untouched `scripts/test-assets79.py`,
`SHAFIX60-AUDIT.md`, `logs/phase-shafix60-*.log`.
