# SHAFIX43-AUDIT — test-safety1 stale census post GUIDE37 fd12 rows

Lane SHAFIX43. **NO EMULATION/QEMU, NO builds/compiles.** Python harness only
(`nice -n 10`, ≤60s each). Scratch only `tmp/phase-shafix43/` (seed copy,
self-cleaned / removed, verified absent). Git read-only only. Only edited:
`scripts/test-safety1.py`. This audit is the superseding census record:
`SAFETY1-AUDIT.md`, `SHAFIX34-AUDIT.md` are not edited in this lane; SAFETY1
prohibition/`CONTRADICTION: 0` tokens are still asserted by the harness
against `SAFETY1-AUDIT.md`, census tokens against this file.

Sources read: `HEALTH21-AUDIT.md` (safety1 rc1, 8 fails verbatim, total
200 vs pinned 198, per-file 82/17/84/7/10), `GUIDE37-AUDIT.md` (TEST-GUIDE
+1 row :645, BISECT +1 row 3-FD12 :26), `SHAFIX34-AUDIT.md` (prior census
198 method: 81/17/83/7/10), `scripts/test-safety1.py` repro.

## Repro (pre-fix, verbatim fails)

`safety1` rc1, 8 fails / 43 checks (`logs/phase-shafix43-repro-safety1.log`,
HEAD `3e27fd582091cb146f951722faacf58194908477`):

```text
FAIL census total 198 :: total=200
FAIL census per-file 81/17/83/7/10 :: per_file={'TEST-GUIDE.md': 82, 'PHONE-READY.md': 17, 'BISECT-PROTOCOL.md': 84, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}
FAIL SHAFIX34 census token 'Census total: 200 lines'
FAIL SHAFIX34 census token 'SAFE-CONSISTENT: 200'
FAIL SHAFIX34 census token '**NONE.** Coverage: all 200 censused lines'
FAIL SHAFIX34 census token 'TEST-GUIDE.md: 82 token lines'
FAIL SHAFIX34 census token 'BISECT-PROTOCOL.md: 84 token lines'
FAIL expected verdict split 198/0/0 :: safe=200 amb=0
RESULT FAIL: 8 failure(s), 43 checks
```

No prohibition, `--BOOT`-flag, `.lz4`, or ±3-gate failure in repro:
contradiction-0 and ungated-[] asserts PASS pre-fix and preserved post-fix.

## Measured live census (snapshot, `logs/phase-shafix43-census.log`)

Same SAFETY1 method, re-censused independently of the harness: token =
`heimdall|fastboot|flash|Odin` case-insensitive substring OR standalone
`\bdd\b`; ±3-line `≤ BOOT` gate rule for flash lines (`heimdall flash --BOOT`).

- Census total: 200 lines
- TEST-GUIDE.md: 82 token lines; PHONE-READY.md: 17 token lines;
  BISECT-PROTOCOL.md: 84 token lines; STOCK-READY.md: 7 token lines;
  PHOTO-INTAKE.md: 10 token lines.
- SAFE-CONSISTENT: 200
- AMBIGUOUS: 0
- CONTRADICTION: 0

**NONE.** Coverage: all 200 censused lines checked; 0 contradictions.

Drift vs SHAFIX34 (198): +2 GUIDE37 token lines — TEST-GUIDE.md:645 fd12
row (81→82, file 651→652 lines) and BISECT-PROTOCOL.md:26 `3-FD12` row
(83→84, file 542→543 lines); both measured token=True in census log.
All other per-file counts unchanged (PHONE 17, STOCK 7, PHOTO 10).
Snapshot sha256: TEST-GUIDE.md 652 lines
`e2b7446a274819ce4c31db4a83127c19ffa9b15fccc39cf129d43a572aa0d992`,
PHONE-READY.md 52 lines
`a565ac1b30c39ffe257b226c48a376ad7618af451bf005ff05b067fc14a5009c`,
BISECT-PROTOCOL.md 543 lines
`22152b69d6e92cf42a5bbf52693380d2a654db7be409e79d925622cab39e2bfe`,
STOCK-READY.md 42 lines
`d99b5e3b3406c3cd5aa20fc96856a71b193af4c58aa17401c0165efe2d4cfa1b`,
PHOTO-INTAKE.md 48 lines
`3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`
(full hashes in census log).

Flash lines: 15 total, all `heimdall flash --BOOT`, no `.lz4` image;
ungated within ±3 lines measured: [] (none). Verdict: 200 safe / 0 amb / 0 contra.

## Fix

- `scripts/test-safety1.py`: expectation tokens → measured census above
  (total 200, per-file 82/17/84/7/10, split 200/0/0, AMBIG = empty set,
  ungated==[] assert preserved, `CONTRADICTION: 0` asserts preserved
  against both audits). Census-token asserts now read this SHAFIX43 audit;
  SAFETY1 prohibition tokens still asserted against `SAFETY1-AUDIT.md`.
  Seed scratch moved to `tmp/phase-shafix43/`, seed copy
  `SHAFIX43-AUDIT-seed.md`. No method weakening: token regex, `--BOOT`-only
  check, `.lz4` check, prohibition source checks, ±3 gate census,
  dd-shorthand absence/expanded-form checks unchanged.

## Harness / seed / cleanup

- Normal: `test-safety1.py` PASS rc0, 0 failures / 43 checks
  (`logs/phase-shafix43-harness-safety1.log`).
- Seed FAIL rc1: safety1 `--seed` flips the census-count token in tmp copy
  `tmp/phase-shafix43/SHAFIX43-AUDIT-seed.md`: FAIL rc1, 1 token failure
  (`logs/phase-shafix43-seed-safety1.log`), production audits + sources
  untouched, seed self-cleans scratch.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-shafix43-harness-safety1-postclean.log`), scratch
  `tmp/phase-shafix43/` removed, absent verified
  (`logs/phase-shafix43-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `scripts/test-safety1.py`, this audit,
`logs/phase-shafix43-*.log`.
