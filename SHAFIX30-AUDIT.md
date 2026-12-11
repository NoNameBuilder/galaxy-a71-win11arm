# SHAFIX30-AUDIT — test-safety1 stale census fix post GUIDE26/GUIDE27

Lane SHAFIX30. Python harness only (`nice -n 10`, ≤60s): no emulation/QEMU,
no builds/compiles, no device commands. Scratch only `tmp/phase-shafix30/`
(seed copy, self-cleaned; removed, verified absent). Only edited file:
`scripts/test-safety1.py`. This audit is the superseding census record:
`SAFETY1-AUDIT.md` is not edited in this lane, its prohibition tokens are
still asserted by the harness, and its census counts are superseded below.

## Repro (pre-fix, `logs/phase-shafix30-repro.log`, rc1, 8 fails / 53 checks)

```text
FAIL census: phone-ready 49 lines
FAIL audit token 'Census total: 187 lines'
FAIL audit token 'SAFE-CONSISTENT: 179'
FAIL audit token 'AMBIGUOUS: 8'
FAIL audit token 'TEST-GUIDE.md: 78 token lines'
FAIL audit token 'PHONE-READY.md: 14 token lines'
FAIL audit token 'BISECT-PROTOCOL.md: 80 token lines'
FAIL expected verdict split 155/18/0 :: safe=179 amb=8
RESULT FAIL: 8 failure(s), 53 checks
```

(GUIDE26-AUDIT recorded the pre-GUIDE27/GUIDE28 subset of these census-only
fails; no prohibition, `--BOOT`-flag, or `.lz4` failure in either.)

## GUIDE28 snapshot at lane start

GUIDE28 had already landed at lane-start census: `GUIDE28-AUDIT.md` present,
`PHONE-READY.md` 52 lines (sha256 `2467efea821e…`), gate at `:34` immediately
before flash at `:35`. Census below includes GUIDE28.

Mid-lane drift (same pattern): GUIDE29 edited `TEST-GUIDE.md` at 01:15:58
(+8 lines, flash census unchanged) after the lane-start census
(`logs/phase-shafix30-census.log`: 187 total, TEST-GUIDE 78 token lines /
643 lines). End-state re-census (`logs/phase-shafix30-census2.log`):
TEST-GUIDE.md 651 lines / 81 token lines, sha256 `e70b6dcdc364…`.
Tokens below are the end-state measured census; all other sources
unchanged sha256 throughout (PHONE `2467efea…`, BISECT `da3f747…`,
STOCK `52e6217…`, PHOTO `f09a59d…`).

## Measured post-fix census (`logs/phase-shafix30-census.log`)

Same SAFETY1 token method (`heimdall|fastboot|flash|Odin` case-insensitive
OR standalone `\bdd\b`), re-censused independently:

- Census total: 190 lines
- TEST-GUIDE.md: 81 token lines; PHONE-READY.md: 14 token lines;
  BISECT-PROTOCOL.md: 80 token lines; STOCK-READY.md: 5 token lines;
  PHOTO-INTAKE.md: 10 token lines.
- SAFE-CONSISTENT: 188
- AMBIGUOUS: 2
- CONTRADICTION: 0

**NONE.** Coverage: all 190 censused lines checked; 0 contradictions
(stays asserted in harness against both audits + source checks).

### Remaining ambiguities (±3 `≤ BOOT` gate rule, lines listed)

Flash lines = lines containing `heimdall flash --BOOT` (15 total, all
`--BOOT`, no `.lz4` image). Ungated within ±3 lines, measured:

- STOCK-READY.md:10 — `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`
  (SAFETY1 A-9, unchanged)
- STOCK-READY.md:36 — stock boot-only `heimdall flash --BOOT
  out/stock-boot-DXB1.img` pattern (SAFETY1 A-10, unchanged)

All other flash lines gated within ±3: TEST-GUIDE.md:437,438 (gate :435),
464 (:462), 473 (:471), 482 (:480) per GUIDE26; BISECT-PROTOCOL.md:63,218,
283,331,397,448,538 per GUIDE27; PHONE-READY.md:35 (:34) per GUIDE28.
SAFETY1 A-11 dd shorthand: absent, expanded
`dd if=out/a71-winpe.img of=<host_esp_slice> bs=512 skip=34 count=1638400`
present at TEST-GUIDE.md:284 (GUIDE26) — asserted in harness.

## Fix (`scripts/test-safety1.py` only)

Count/expectation tokens updated to the measured census above: total 190,
per-file 81/14/80/5/10, verdict split 188/2/0, PHONE-READY 52 lines,
coverage token `all 190 censused lines`, AMBIG set = the 2 remaining
STOCK lines. Census-token asserts now read this SHAFIX30 audit (the
superseding census record); SAFETY1 prohibition/`CONTRADICTION: 0` tokens
still asserted against `SAFETY1-AUDIT.md`. No method weakening: token
census regex, `--BOOT`-only flag check, `.lz4` check, prohibition source
checks unchanged; ±3 gate census and dd-shorthand absence/expanded-form
checks asserted explicitly; contradictions 0 stays asserted. Seed scratch
moved to lane scratch `tmp/phase-shafix30/`, self-cleaning.

## Harness / seed / cleanup

- Normal: PASS rc0 (`logs/phase-shafix30-harness.log`).
- Seed `--seed`: flips `Census total: 190 lines` → `999` in tmp copy
  `tmp/phase-shafix30/SHAFIX30-AUDIT-seed.md`: FAIL rc1 expected
  (`logs/phase-shafix30-seed.log`); production audits + sources untouched.
- Post-cleanup rerun: PASS rc0 (`logs/phase-shafix30-harness-postclean.log`),
  scratch absent verified (`logs/phase-shafix30-cleanup.log`).

Deliverables only: edited `scripts/test-safety1.py`, this audit,
`logs/phase-shafix30-*.log`.
