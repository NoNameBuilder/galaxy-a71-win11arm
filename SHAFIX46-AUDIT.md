# SHAFIX46-AUDIT — test-safety1 stale census post GUIDE39 web-PIT lines

Lane SHAFIX46. **NO EMULATION/QEMU, NO builds/compiles.** Python harness only
(`nice -n 10`, ≤60s each). Scratch only `tmp/phase-shafix46/` (seed copy,
self-cleaned / removed, verified absent). Git read-only only. Only edited:
`scripts/test-safety1.py`. This audit is the superseding census record:
`SAFETY1-AUDIT.md`, `SHAFIX45-AUDIT.md` are not edited in this lane; SAFETY1
prohibition/`CONTRADICTION: 0` tokens are still asserted by the harness
against `SAFETY1-AUDIT.md`, census tokens against this file.

Sources read: `GUIDE39-AUDIT.md` (TEST-GUIDE +4 lines 527-530; safety1 rc1,
census 205 vs pinned 202, TEST-GUIDE 87 vs 84, 7 fails / 43 checks),
`SHAFIX45-AUDIT.md` (prior census 202 method: 84/17/84/7/10),
`scripts/test-safety1.py` repro.

## Repro (pre-fix, verbatim fails)

`safety1` rc1, 7 fails / 43 checks (`logs/phase-shafix46-repro-safety1.log`,
HEAD `6c2731a4b0c413f01c3b792b55fae87614217a1f`):

```text
FAIL census total 202 :: total=205
FAIL census per-file 84/17/84/7/10 :: per_file={'TEST-GUIDE.md': 87, 'PHONE-READY.md': 17, 'BISECT-PROTOCOL.md': 84, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}
FAIL SHAFIX45 census token 'Census total: 205 lines'
FAIL SHAFIX45 census token 'SAFE-CONSISTENT: 205'
FAIL SHAFIX45 census token '**NONE.** Coverage: all 205 censused lines'
FAIL SHAFIX45 census token 'TEST-GUIDE.md: 87 token lines'
FAIL expected verdict split 202/0/0 :: safe=205 amb=0
RESULT FAIL: 7 failure(s), 43 checks
```

No prohibition, `--BOOT`-flag, `.lz4`, or ±3-gate failure in repro:
contradiction-0 and ungated-[] asserts PASS pre-fix and preserved post-fix.

## Measured live census (snapshot, `logs/phase-shafix46-census.log`)

Same SAFETY1 method, re-censused independently of the harness: token =
`heimdall|fastboot|flash|Odin` case-insensitive substring OR standalone
`\bdd\b`; ±3-line `≤ BOOT` gate rule for flash lines (`heimdall flash --BOOT`).

- Census total: 205 lines
- TEST-GUIDE.md: 87 token lines; PHONE-READY.md: 17 token lines;
  BISECT-PROTOCOL.md: 84 token lines; STOCK-READY.md: 7 token lines;
  PHOTO-INTAKE.md: 10 token lines.
- SAFE-CONSISTENT: 205
- AMBIGUOUS: 0
- CONTRADICTION: 0

**NONE.** Coverage: all 205 censused lines checked; 0 contradictions.

Drift vs SHAFIX45 (202): +3 GUIDE39 token lines — TEST-GUIDE.md:528
(`heimdall/samsung`), :529 (`flash-GO`), :530 (`Flash gate` +
`heimdall print-pit`) (84→87, file 657→661 lines); :527 measured
token=False. All other per-file counts unchanged (PHONE 17, BISECT 84,
STOCK 7, PHOTO 10).
Snapshot sha256: TEST-GUIDE.md 661 lines
`b5d10af816eb2c80b1f7a0e5b33a174f9f2694bd4882207bfa839d4afe7cc5f6`,
PHONE-READY.md 52 lines
`a565ac1b30c39ffe257b226c48a376ad7618af451bf005ff05b067fc14a5009c`,
BISECT-PROTOCOL.md 543 lines
`22152b69d6e92cf42a5bbf52693380d2a654db7be409e79d925622cab39e2bfe`,
STOCK-READY.md 42 lines
`d99b5e3b3406c3cd5aa20fc96856a71b193af4c58aa17401c0165efe2d4cfa1b`,
PHOTO-INTAKE.md 48 lines
`3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`
(full rows in census log).

Ungated within ±3 lines measured: [] (none). Verdict: 205 safe / 0 amb / 0 contra.

## Fix

- `scripts/test-safety1.py`: expectation tokens → measured census above
  (total 205, per-file 87/17/84/7/10, split 205/0/0, AMBIG = empty set,
  ungated==[] assert preserved, `CONTRADICTION: 0` asserts preserved
  against both audits). Census-token asserts now read this SHAFIX46 audit;
  SAFETY1 prohibition tokens still asserted against `SAFETY1-AUDIT.md`.
  Seed scratch moved to `tmp/phase-shafix46/`, seed copy
  `SHAFIX46-AUDIT-seed.md`. No method weakening: token regex, `--BOOT`-only
  check, `.lz4` check, prohibition source checks, ±3 gate census,
  dd-shorthand absence/expanded-form checks unchanged.

## Harness / seed / cleanup

- Normal: `test-safety1.py` PASS rc0, 0 failures / 43 checks
  (`logs/phase-shafix46-harness-safety1.log`).
- Seed FAIL rc1: safety1 `--seed` flips the census-count token in tmp copy
  `tmp/phase-shafix46/SHAFIX46-AUDIT-seed.md`: FAIL rc1, 1 token failure
  (`logs/phase-shafix46-seed-safety1.log`), production audits + sources
  untouched, seed self-cleans scratch.
- Post-cleanup rerun: PASS rc0, seed rerun FAIL rc1 expected
  (`logs/phase-shafix46-harness-safety1-postclean.log`,
  `logs/phase-shafix46-seed-safety1-postclean.log`), scratch
  `tmp/phase-shafix46/` removed, absent verified
  (`logs/phase-shafix46-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `scripts/test-safety1.py`, this audit,
`logs/phase-shafix46-*.log`.
