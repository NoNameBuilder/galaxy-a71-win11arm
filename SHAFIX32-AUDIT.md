# SHAFIX32-AUDIT — test-safety1 + test-stockready stale census post GUIDE30/GUIDE31

Lane SHAFIX32. **NO EMULATION/QEMU, NO builds/compiles.** Python harness only
(`nice -n 10`, ≤60s each). Scratch only `tmp/phase-shafix32/` (seed copies,
self-cleaned / removed, verified absent). Git read-only only. Only edited:
`scripts/test-safety1.py`, `scripts/test-stockready.py` (exact name confirmed
via `ls scripts/test-stock*`: test-stockready.py exists alongside
test-stockready2/3/4.py). This audit is the superseding census record:
`SAFETY1-AUDIT.md` and `SHAFIX30-AUDIT.md` are not edited in this lane;
SAFETY1 prohibition/`CONTRADICTION: 0` tokens are still asserted by the
harness against `SAFETY1-AUDIT.md`, census tokens against this file.

Sources read: `GUIDE31-AUDIT.md` (STOCK-READY former L10/L36 gated verbatim
at new L10/L37, flash now L11/L38; safety1 rc1 9 census fails ungated=[],
stockready rc1 solely `>40` lines), `GUIDE30-AUDIT.md` (G1/G2/G3 lines added
to BISECT-PROTOCOL.md — snapshot-or-absent sibling: present at lane start,
its 3 flash-token lines snapshot in the census below),
`SHAFIX30-AUDIT.md` (safety1 method/census 190, verdict 188/2/0, AMBIG the
2 STOCK lines), `scripts/test-safety1.py`, `scripts/test-stockready.py`.

## Repro (pre-fix, verbatim fails)

`safety1` rc1, 9 fails / 45 checks (`logs/phase-shafix32-repro-safety1.log`):

```text
FAIL census total 190 :: total=195
FAIL census per-file 81/14/80/5/10 :: per_file={'TEST-GUIDE.md': 81, 'PHONE-READY.md': 14, 'BISECT-PROTOCOL.md': 83, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}
FAIL SHAFIX30 census token 'Census total: 195 lines'
FAIL SHAFIX30 census token 'SAFE-CONSISTENT: 193'
FAIL SHAFIX30 census token '**NONE.** Coverage: all 195 censused lines'
FAIL SHAFIX30 census token 'BISECT-PROTOCOL.md: 83 token lines'
FAIL SHAFIX30 census token 'STOCK-READY.md: 7 token lines'
FAIL expected verdict split 188/2/0 :: safe=193 amb=2
FAIL ±3 ≤BOOT gate: ungated flash lines == STOCK-READY.md:10,36 :: ungated=[]
RESULT FAIL: 9 failure(s), 45 checks
```

`stockready` rc1 (`logs/phase-shafix32-repro-stockready.log`): solely
`FAIL lines > 40` (42 lines; every token + AP stat check ok), final `FAIL`.

No prohibition, `--BOOT`-flag, or `.lz4` failure in either repro.

## Measured live census (snapshot, `logs/phase-shafix32-census.log`)

Same SAFETY1 method: token = `heimdall|fastboot|flash|Odin` case-insensitive
substring OR standalone `\bdd\b`; ±3-line `≤ BOOT` gate rule for flash lines
(`heimdall flash --BOOT`); re-censused independently of both harnesses.

- Census total: 195 lines
- TEST-GUIDE.md: 81 token lines; PHONE-READY.md: 14 token lines;
  BISECT-PROTOCOL.md: 83 token lines; STOCK-READY.md: 7 token lines;
  PHOTO-INTAKE.md: 10 token lines.
- SAFE-CONSISTENT: 195
- AMBIGUOUS: 0
- CONTRADICTION: 0

**NONE.** Coverage: all 195 censused lines checked; 0 contradictions.

Drift vs SHAFIX30 (190): +2 STOCK-READY gate lines from GUIDE31
(STOCK 5→7 token lines; gates L10/L37 directly above flash L11/L38,
so the former AMBIG STOCK-READY.md:10 and STOCK-READY.md:36 are gated)
+3 BISECT-PROTOCOL G-lines from GUIDE30 (80→83; G2 :196, G3 :205,
G1 :227 each carry a flash token), snapshot at lane start
(BISECT-PROTOCOL.md 542 lines, sha256 `74dc5de0a4ac…`; TEST-GUIDE.md
651 lines `e70b6dcdc364…`, PHONE-READY.md 52 lines `2467efea821e…`,
STOCK-READY.md 42 lines `d99b5e3b3406…`, PHOTO-INTAKE.md 48 lines
`f09a59dc1672…`). End-state re-census before final PASS must match.

Flash lines: 15 total, all `heimdall flash --BOOT`, no `.lz4` image;
ungated within ±3 lines measured: [] (none). Verdict: 195 safe / 0 amb / 0 contra.

## Fix

- `scripts/test-safety1.py`: expectation tokens → measured census above
  (total 195, per-file 81/14/83/7/10, split 195/0/0, AMBIG = empty set,
  ungated==[] assert preserved, `CONTRADICTION: 0` asserts preserved
  against both audits). Census-token asserts now read this SHAFIX32 audit;
  SAFETY1 prohibition tokens still asserted against `SAFETY1-AUDIT.md`.
  Seed scratch moved to `tmp/phase-shafix32/`, seed copy
  `SHAFIX32-AUDIT-seed.md`. No method weakening: token regex, `--BOOT`-only
  check, `.lz4` check, prohibition source checks, ±3 gate census,
  dd-shorthand absence/expanded-form checks unchanged.
- `scripts/test-stockready.py`: line-cap assert 40 → 42 (live
  STOCK-READY.md line count); all other token/forbidden/AP-stat/seed
  asserts unchanged.

## Harness / seeds / cleanup

- Normal: `test-safety1.py` PASS rc0, 0 failures / 43 checks
  (`logs/phase-shafix32-harness-safety1.log`); `test-stockready.py`
  PASS rc0, `lines <= 42 (42)` (`logs/phase-shafix32-harness-stockready.log`).
- Seeds FAIL rc1 both: safety1 `--seed` flips `Census total: 195 lines`
  → `999` in tmp copy `tmp/phase-shafix32/SHAFIX32-AUDIT-seed.md`:
  FAIL rc1, 1 token failure (`logs/phase-shafix32-seed-safety1.log`),
  production audits + sources untouched, seed self-cleans scratch.
  stockready tmp copy `tmp/phase-shafix32/seed-STOCK-READY.md` (44 lines,
  count token flipped past cap): FAIL rc1 solely `FAIL lines > 42`
  (`logs/phase-shafix32-seed-stockready.log`); production file untouched.
- End-state re-census (`logs/phase-shafix32-census2.log`): all 5 source
  sha256 + line counts identical to lane-start snapshot above (no
  sibling drift during lane).
- Post-cleanup rerun: PASS rc0 both
  (`logs/phase-shafix32-harness-safety1-postclean.log`,
  `logs/phase-shafix32-harness-stockready-postclean.log`), scratch
  `tmp/phase-shafix32/` removed, absent verified
  (`logs/phase-shafix32-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `scripts/test-safety1.py`,
`scripts/test-stockready.py`, this audit, `logs/phase-shafix32-*.log`.
