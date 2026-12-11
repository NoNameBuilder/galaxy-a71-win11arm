# SHAFIX45-AUDIT — test-safety1 stale census post GUIDE38 decision table

Lane SHAFIX45. **NO EMULATION/QEMU, NO builds/compiles.** Python harness only
(`nice -n 10`, ≤60s each). Scratch only `tmp/phase-shafix45/` (seed copy,
self-cleaned / removed, verified absent). Git read-only only. Only edited:
`scripts/test-safety1.py`. This audit is the superseding census record:
`SAFETY1-AUDIT.md`, `SHAFIX43-AUDIT.md` are not edited in this lane; SAFETY1
prohibition/`CONTRADICTION: 0` tokens are still asserted by the harness
against `SAFETY1-AUDIT.md`, census tokens against this file.

Sources read: `GUIDE38-AUDIT.md` (TEST-GUIDE +5 lines 522-526; safety1 rc1,
census 202 vs pinned 200), `SHAFIX43-AUDIT.md` (prior census 200 method:
82/17/84/7/10), `scripts/test-safety1.py` repro.

## Repro (pre-fix, verbatim fails)

`safety1` rc1, 7 fails / 43 checks (`logs/phase-shafix45-repro-safety1.log`,
HEAD `0953a546e20ed4baebbedf989f2e6b5441884bfb`):

```text
FAIL census total 200 :: total=202
FAIL census per-file 82/17/84/7/10 :: per_file={'TEST-GUIDE.md': 84, 'PHONE-READY.md': 17, 'BISECT-PROTOCOL.md': 84, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}
FAIL SHAFIX43 census token 'Census total: 202 lines'
FAIL SHAFIX43 census token 'SAFE-CONSISTENT: 202'
FAIL SHAFIX43 census token '**NONE.** Coverage: all 202 censused lines'
FAIL SHAFIX43 census token 'TEST-GUIDE.md: 84 token lines'
FAIL expected verdict split 200/0/0 :: safe=202 amb=0
RESULT FAIL: 7 failure(s), 43 checks
```

No prohibition, `--BOOT`-flag, `.lz4`, or ±3-gate failure in repro:
contradiction-0 and ungated-[] asserts PASS pre-fix and preserved post-fix.

## Measured live census (snapshot, `logs/phase-shafix45-census.log`)

Same SAFETY1 method, re-censused independently of the harness: token =
`heimdall|fastboot|flash|Odin` case-insensitive substring OR standalone
`\bdd\b`; ±3-line `≤ BOOT` gate rule for flash lines (`heimdall flash --BOOT`).

- Census total: 202 lines
- TEST-GUIDE.md: 84 token lines; PHONE-READY.md: 17 token lines;
  BISECT-PROTOCOL.md: 84 token lines; STOCK-READY.md: 7 token lines;
  PHOTO-INTAKE.md: 10 token lines.
- SAFE-CONSISTENT: 202
- AMBIGUOUS: 0
- CONTRADICTION: 0

**NONE.** Coverage: all 202 censused lines checked; 0 contradictions.

Drift vs SHAFIX43 (200): +2 GUIDE38 token lines — TEST-GUIDE.md:523
(`do not flash`) and :526 (`one flash`) (82→84, file 652→657 lines);
:522/:524/:525 measured token=False. All other per-file counts unchanged
(PHONE 17, BISECT 84, STOCK 7, PHOTO 10).
Snapshot sha256: TEST-GUIDE.md 657 lines
`f96bc8d920f6194ca748c193c9230df3069494f4dd0a3725e6ad4405518f52ce`,
PHONE-READY.md 52 lines
`a565ac1b30c39ffe257b226c48a376ad7618af451bf005ff05b067fc14a5009c`,
BISECT-PROTOCOL.md 543 lines
`22152b69d6e92cf42a5bbf52693380d2a654db7be409e79d925622cab39e2bfe`,
STOCK-READY.md 42 lines
`d99b5e3b3406c3cd5aa20fc96856a71b193af4c58aa17401c0165efe2d4cfa1b`,
PHOTO-INTAKE.md 48 lines
`3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`
(full rows in census log).

Ungated within ±3 lines measured: [] (none). Verdict: 202 safe / 0 amb / 0 contra.

## Fix

- `scripts/test-safety1.py`: expectation tokens → measured census above
  (total 202, per-file 84/17/84/7/10, split 202/0/0, AMBIG = empty set,
  ungated==[] assert preserved, `CONTRADICTION: 0` asserts preserved
  against both audits). Census-token asserts now read this SHAFIX45 audit;
  SAFETY1 prohibition tokens still asserted against `SAFETY1-AUDIT.md`.
  Seed scratch moved to `tmp/phase-shafix45/`, seed copy
  `SHAFIX45-AUDIT-seed.md`. No method weakening: token regex, `--BOOT`-only
  check, `.lz4` check, prohibition source checks, ±3 gate census,
  dd-shorthand absence/expanded-form checks unchanged.

## Harness / seed / cleanup

- Normal: `test-safety1.py` PASS rc0, 0 failures / 43 checks
  (`logs/phase-shafix45-harness-safety1.log`).
- Seed FAIL rc1: safety1 `--seed` flips the census-count token in tmp copy
  `tmp/phase-shafix45/SHAFIX45-AUDIT-seed.md`: FAIL rc1, 1 token failure
  (`logs/phase-shafix45-seed-safety1.log`), production audits + sources
  untouched, seed self-cleans scratch.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-shafix45-harness-safety1-postclean.log`), scratch
  `tmp/phase-shafix45/` removed, absent verified
  (`logs/phase-shafix45-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `scripts/test-safety1.py`, this audit,
`logs/phase-shafix45-*.log`.
