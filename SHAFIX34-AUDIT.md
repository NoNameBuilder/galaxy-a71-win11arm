# SHAFIX34-AUDIT — test-safety1 stale census post GUIDE32 phone G-lines

Lane SHAFIX34. **NO EMULATION/QEMU, NO builds/compiles.** Python harness only
(`nice -n 10`, ≤60s each). Scratch only `tmp/phase-shafix34/` (seed copy,
self-cleaned / removed, verified absent). Git read-only only. Only edited:
`scripts/test-safety1.py`. This audit is the superseding census record:
`SAFETY1-AUDIT.md`, `SHAFIX30-AUDIT.md` and `SHAFIX32-AUDIT.md` are not
edited in this lane; SAFETY1 prohibition/`CONTRADICTION: 0` tokens are still
asserted by the harness against `SAFETY1-AUDIT.md`, census tokens against
this file.

Sources read: `HEALTH10-AUDIT.md` (safety1 rc1, 7 fails verbatim,
PHONE 14→17, total 195→198), `GUIDE32-AUDIT.md` (PHONE-READY +3 G lines
L30/L33/L39), `SHAFIX32-AUDIT.md` (prior census 195 method),
`scripts/test-safety1.py`.

## Repro (pre-fix, verbatim fails)

`safety1` rc1, 7 fails / 43 checks (`logs/phase-shafix34-repro-safety1.log`):

```text
FAIL census total 195 :: total=198
FAIL census per-file 81/14/83/7/10 :: per_file={'TEST-GUIDE.md': 81, 'PHONE-READY.md': 17, 'BISECT-PROTOCOL.md': 83, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}
FAIL SHAFIX32 census token 'Census total: 198 lines'
FAIL SHAFIX32 census token 'SAFE-CONSISTENT: 198'
FAIL SHAFIX32 census token '**NONE.** Coverage: all 198 censused lines'
FAIL SHAFIX32 census token 'PHONE-READY.md: 17 token lines'
FAIL expected verdict split 195/0/0 :: safe=198 amb=0
RESULT FAIL: 7 failure(s), 43 checks
```

No prohibition, `--BOOT`-flag, `.lz4`, or ±3-gate failure in repro:
contradiction-0 and ungated-[] asserts PASS pre-fix and preserved post-fix.

## Measured live census (snapshot, `logs/phase-shafix34-census.log`)

Same SAFETY1 method: token = `heimdall|fastboot|flash|Odin` case-insensitive
substring OR standalone `\bdd\b`; ±3-line `≤ BOOT` gate rule for flash lines
(`heimdall flash --BOOT`); re-censused independently of the harness.

- Census total: 198 lines
- TEST-GUIDE.md: 81 token lines; PHONE-READY.md: 17 token lines;
  BISECT-PROTOCOL.md: 83 token lines; STOCK-READY.md: 7 token lines;
  PHOTO-INTAKE.md: 10 token lines.
- SAFE-CONSISTENT: 198
- AMBIGUOUS: 0
- CONTRADICTION: 0

**NONE.** Coverage: all 198 censused lines checked; 0 contradictions.

Drift vs SHAFIX32 (195): +3 PHONE-READY G-lines from GUIDE32 (14→17):
G2 L30 (print-pit rc, `heimdall`/`flash`), G3 L33 (BOOT size unit,
`flash-pit`/`do not flash`), G1 L39 (no-reboot, `flash output`).
All other per-file counts unchanged (TEST-GUIDE 81, BISECT 83, STOCK 7,
PHOTO 10). Snapshot sha256: TEST-GUIDE.md 651 lines `e70b6dcdc364…`,
PHONE-READY.md 52 lines `a565ac1b30c3…`, BISECT-PROTOCOL.md 542 lines
`74dc5de0a4ac…`, STOCK-READY.md 42 lines `d99b5e3b3406…`,
PHOTO-INTAKE.md 48 lines `f09a59dc1672…` (full hashes in census log).
Other four sha256 identical to SHAFIX32 snapshot; PHONE-READY changed
by GUIDE32.

Flash lines: 15 total, all `heimdall flash --BOOT`, no `.lz4` image;
ungated within ±3 lines measured: [] (none). Verdict: 198 safe / 0 amb / 0 contra.

## Fix

- `scripts/test-safety1.py`: expectation tokens → measured census above
  (total 198, per-file 81/17/83/7/10, split 198/0/0, AMBIG = empty set,
  ungated==[] assert preserved, `CONTRADICTION: 0` asserts preserved
  against both audits). Census-token asserts now read this SHAFIX34 audit;
  SAFETY1 prohibition tokens still asserted against `SAFETY1-AUDIT.md`.
  Seed scratch moved to `tmp/phase-shafix34/`, seed copy
  `SHAFIX34-AUDIT-seed.md`. No method weakening: token regex, `--BOOT`-only
  check, `.lz4` check, prohibition source checks, ±3 gate census,
  dd-shorthand absence/expanded-form checks unchanged.

## Harness / seed / cleanup

- Normal: `test-safety1.py` PASS rc0, 0 failures / 43 checks
  (`logs/phase-shafix34-harness-safety1.log`).
- Seed FAIL rc1: safety1 `--seed` flips `Census total: 198 lines`
  → `999` in tmp copy `tmp/phase-shafix34/SHAFIX34-AUDIT-seed.md`:
  FAIL rc1, 1 token failure (`logs/phase-shafix34-seed-safety1.log`),
  production audits + sources untouched, seed self-cleans scratch.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-shafix34-harness-safety1-postclean.log`), scratch
  `tmp/phase-shafix34/` removed, absent verified
  (`logs/phase-shafix34-cleanup.log`, `SCRATCH_ABSENT_OK`).
- End-state re-census (`logs/phase-shafix34-census2.log`): all 5 source
  sha256 + line counts identical to lane-start snapshot above (no
  sibling drift during lane).

Deliverables only: edited `scripts/test-safety1.py`, this audit,
`logs/phase-shafix34-*.log`.
