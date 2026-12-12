# SHAFIX47-AUDIT — test-safety1 census 204 post GUIDE40 + test-guide39 live-guard refresh

Lane SHAFIX47. **NO EMULATION/QEMU, NO builds/compiles.** Python harness only
(`nice -n 10`, ≤60s each). Scratch only `tmp/phase-shafix47/` (self-cleaned
by harnesses / removed, verified absent). Git read-only only. Edited only:
`scripts/test-safety1.py`, `scripts/test-guide39.py`. This audit is the
superseding census record for safety1: `SAFETY1-AUDIT.md`, `SHAFIX46-AUDIT.md`
are not edited in this lane; SAFETY1 prohibition/`CONTRADICTION: 0` tokens
are still asserted by the harness against `SAFETY1-AUDIT.md`, census tokens
against this file. `TEST-GUIDE.md` not edited in this lane.

Sources read: `GUIDE40-AUDIT.md` (TEST-GUIDE :527-530 replaced GUIDE39
both-factor block with `APPLICABLE-4096` / `BOOT_bytes=67108864` /
rejected `8388608`; guide39 rc1 7 stale fails; safety1 rc1 census 204 vs
205), `SHAFIX46-AUDIT.md` (census 205 method), `scripts/test-guide39.py`,
`scripts/test-safety1.py`, `scripts/test-guide40.py` (live token wording),
`TEST-GUIDE.md:527-530` live.

## Repro (pre-fix, verbatim fails)

`safety1` rc1, 7 fails / 43 checks (`logs/phase-shafix47-repro-safety1.log`):

```text
FAIL census total 205 :: total=204
FAIL census per-file 87/17/84/7/10 :: per_file={'TEST-GUIDE.md': 86, 'PHONE-READY.md': 17, 'BISECT-PROTOCOL.md': 84, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}
FAIL SHAFIX46 census token 'Census total: 204 lines'
FAIL SHAFIX46 census token 'SAFE-CONSISTENT: 204'
FAIL SHAFIX46 census token '**NONE.** Coverage: all 204 censused lines'
FAIL SHAFIX46 census token 'TEST-GUIDE.md: 86 token lines'
FAIL expected verdict split 205/0/0 :: safe=204 amb=0
RESULT FAIL: 7 failure(s), 43 checks
```

`guide39` rc1, 7 fails / 16 checks (`logs/phase-shafix47-repro-guide39.log`):

```text
FAIL guide: token present: 'FACTOR-CONFLICT'
FAIL guide: token present: '16384×512=8388608'
FAIL guide: token present: '512 B Samsung S-LK pit_format.h'
FAIL guide: token present: '4096 B DeviceType8 samloader-rs'
FAIL guide: token present: 'heimdall/samsung docs state no factor'
FAIL guide: token present: 'size-GO under BOTH factors'
FAIL guide: order anchor < web-pit < flash-stop (526<None<530)
RESULT FAIL: 7 failure(s), 16 checks
```

No prohibition, `--BOOT`-flag, `.lz4`, or ±3-gate failure in safety1 repro:
contradiction-0 and ungated-[] asserts PASS pre-fix and preserved post-fix.

## Measured live census (snapshot, `logs/phase-shafix47-census.log`)

Same SAFETY1/SHAFIX46 method, re-censused independently of the harness:
token = `heimdall|fastboot|flash|Odin` case-insensitive substring OR
standalone `\bdd\b`; ±3-line `≤ BOOT` gate rule for flash lines
(`heimdall flash --BOOT`).

- Census total: 204 lines
- TEST-GUIDE.md: 86 token lines; PHONE-READY.md: 17 token lines;
  BISECT-PROTOCOL.md: 84 token lines; STOCK-READY.md: 7 token lines;
  PHOTO-INTAKE.md: 10 token lines.
- SAFE-CONSISTENT: 204
- AMBIGUOUS: 0
- CONTRADICTION: 0

**NONE.** Coverage: all 204 censused lines checked; 0 contradictions.

Drift vs SHAFIX46 (205): -1 GUIDE40 token line — TEST-GUIDE.md:529 changed
from GUIDE39 `size-GO under BOTH factors — size-GO only, not flash-GO`
(token `flash`, True) to GUIDE40 `BOOT_bytes=67108864 (16384×4096=67108864 B);
rejected 512B candidate 8388608 B (16384×512) noted as rejected, not
applicable` (token=False); :528 stays True (`heimdall libpit`), :527 False,
:530 True (87→86, file still 661 lines). All other per-file counts unchanged
(PHONE 17, BISECT 84, STOCK 7, PHOTO 10).
Snapshot sha256: TEST-GUIDE.md 661 lines
`bd4b345bc5f05446a58c78c1582f0e10c977f6ebf086b4bb623d1ecc8d1071b7`,
PHONE-READY.md 52 lines
`a565ac1b30c39ffe257b226c48a376ad7618af451bf005ff05b067fc14a5009c`,
BISECT-PROTOCOL.md 543 lines
`22152b69d6e92cf42a5bbf52693380d2a654db7be409e79d925622cab39e2bfe`,
STOCK-READY.md 42 lines
`d99b5e3b3406c3cd5aa20fc96856a71b193af4c58aa17401c0165efe2d4cfa1b`,
PHOTO-INTAKE.md 48 lines
`3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`
(full rows in census log).

Ungated within ±3 lines measured: [] (none). Verdict: 204 safe / 0 amb / 0 contra.

## guide39 disposition — FIXED (live-guard, not OBSOLETE-BY-DESIGN)

Evidence for live-guard reading (pre-fix `scripts/test-guide39.py`):
docstring "Asserts WEBPIT2 factor-conflict arithmetic folded into
TEST-GUIDE.md"; code sets `DOC = ROOT / "TEST-GUIDE.md"` and `verify()`
asserts tokens/order against that live doc text (seed copies live doc);
it never reads `GUIDE39-AUDIT.md` and never pins a snapshot file.
Structure mirrors `test-guide40.py`. Arithmetic still present live
(`16384×4096=67108864`, standalone `67108864`/`8388608`), only the
both-factor wording was replaced by GUIDE40 measured wording at
TEST-GUIDE.md:527-530. Therefore stale tokens updated minimally to
GUIDE40 live tokens; not classified obsolete.

## Fix

- `scripts/test-safety1.py`: expectation tokens → measured census above
  (total 204, per-file 86/17/84/7/10, split 204/0/0, AMBIG = empty set,
  ungated==[] assert preserved, `CONTRADICTION: 0` asserts preserved
  against both audits). Census-token asserts now read this SHAFIX47 audit;
  SAFETY1 prohibition tokens still asserted against `SAFETY1-AUDIT.md`.
  Seed scratch moved to `tmp/phase-shafix47/`, seed copy
  `SHAFIX47-AUDIT-seed.md`. No method weakening: token regex, `--BOOT`-only
  check, `.lz4` check, prohibition source checks, ±3 gate census,
  dd-shorthand absence/expanded-form checks unchanged.
- `scripts/test-guide39.py`: stale both-factor tokens → GUIDE40 live
  (`APPLICABLE-4096`, `BOOT_bytes=67108864`, `16384×4096=67108864`,
  `rejected 512B candidate 8388608 B`, `samloader-rs type8=UFS/4096B`,
  `S-LK 512B Exynos lk3rd context not SM7150`,
  `heimdall libpit no block-size field`); `WEB` prefix → `WEBPIT1/WEBPIT2/WEBPIT3`;
  docstring/seed updated (flips `16384×4096=67108864` →
  `16384×4096=67108865` in tmp copy); scratch → `tmp/phase-shafix47/`.
  Check count preserved (16): token set size, standalone-token and
  anchor<web<flash order asserts unchanged in form.

## Harness / seed / cleanup

- Normal safety1: PASS rc0, 0 failures / 43 checks
  (`logs/phase-shafix47-harness-safety1.log`).
- Normal guide39: PASS rc0, 0 failures / 16 checks
  (`logs/phase-shafix47-harness-guide39.log`).
- Seed FAIL rc1: safety1 `--seed` flips `Census total: 204 lines` → 999 in
  tmp copy `tmp/phase-shafix47/SHAFIX47-AUDIT-seed.md` (expected FAIL
  `logs/phase-shafix47-seed-safety1.log`); guide39 `--seed` flips
  `16384×4096=67108864` → `...67108865` in tmp TEST-GUIDE copy (expected
  FAIL `logs/phase-shafix47-seed-guide39.log`); production audits/sources/
  TEST-GUIDE untouched, seeds self-clean scratch.
- Post-cleanup reruns: safety1 PASS rc0
  (`logs/phase-shafix47-harness-safety1-postclean.log`), guide39 PASS rc0
  (`logs/phase-shafix47-harness-guide39-postclean.log`), safety1 seed
  FAIL rc1 expected (`logs/phase-shafix47-seed-safety1-postclean.log`),
  guide39 seed FAIL rc1 expected
  (`logs/phase-shafix47-seed-guide39-postclean.log`), scratch
  `tmp/phase-shafix47/` removed, absent verified
  (`logs/phase-shafix47-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `scripts/test-safety1.py`,
`scripts/test-guide39.py`, this audit, `logs/phase-shafix47-*.log`.
