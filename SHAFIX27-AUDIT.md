# SHAFIX27 audit — test-verify3.py + test-verifydrv.py stale-token fixes (host-only)

Lane SHAFIX27 (light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU/emulation, no builds/compiles,
no mutating git ops (read-only `git show`/`rev-parse` only).
Scratch only `tmp/phase-shafix27/`, deleted at end, verified absent
(`logs/phase-shafix27-cleanup.log`); harness scratch
`tmp/phase-{verify3,verifydrv}/` also removed, verified absent.

Selection: SHAFIX24 checked-window leftovers `test-verify3.py` +
`test-verifydrv.py` (SHAFIX24-AUDIT.md checked table; exact filenames
confirmed via `ls scripts/` grep). SHAFIX25 sibling owns
val6035/vendorpop + verify2-substitute — untouched here.
`SHAFIX25-AUDIT.md` absent at lane start and end
(`logs/phase-shafix27-groundtruth.log`), and both picks reproduced
rc1, so no verify2 substitute was needed.

HEAD start=`6125c0fc69cb499560e1166a4f24194dea12dea8`,
end=`160bfcc865c3c85c14a55ebf688e5e352a8e9616` (PUSH61 landing
mid-lane; `160bfcc8 … push61 record`,
`logs/phase-shafix27-head-{start,end}.log`). Relevant blob pin
unchanged at both HEADs — blob-pin pattern applies.

## Ground truth (`logs/phase-shafix27-groundtruth.log`)

- `scripts/stage-drivers.py` worktree sha256 =
  `git show HEAD:scripts/stage-drivers.py` sha256 =
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (at start HEAD and re-verified at end HEAD `160bfcc8…`).
- Live allowlist is the evolved 3-entry tuple (tas256X_win +
  fingertips556a + uke_ufs); all three tokens present.
- `out/driver-manifest.json`: 109 entries, schema 1; all 3 delta INF
  hashes (qcacsp7150, qcaudminiport_Extension7150,
  mcfg_subsys_ext7150) now match live vendor — manifest is current
  (patched 13, SEC 20), no longer pre-AUDINT/MCFGINT stale.
- Vendor: 110 INFs on disk (lowercase `*.inf` glob also 110) =
  109 staged + fingertips556a trio INF; `&SUBSYS_SEC07150` total 20.
  Seed INF `Extensions/Bluetooth/qcbtfmuart_ext7150.inf` has 1 SEC line.
- `scripts/validate.py`: rc1, sole fail `iso-present`,
  `PASS drivers-present … 110 INFs`.

## Repro (pre-fix, `nice -n 10 timeout 120`, rc=1 both, verbatim FAILs)

`logs/phase-shafix27-repro-test-verify3.log`:
```
FAIL  live-sha-db6c118e  7b45ef9cee6bdc29...
FAIL  real-verify-out-stale-3delta  rc=0
FAILURES: live-sha-db6c118e, real-verify-out-stale-3delta
```
(`iso-present` FAIL line in output is validate.py subprocess output,
not a harness `FAILS` entry; `validate-iso-fail-sole` PASS.)

`logs/phase-shafix27-repro-test-verifydrv.log`:
```
AssertionError: INF count 110 != 109
```

## Fixes (minimal, ground-truth landed state; diff in `logs/phase-shafix27-diff.log`)

- `test-verify3.py`: `POST_SHA` bumped `db6c118e…` → `7b45ef9c…`
  (HEAD-blob pin, +ponytail comment), check renamed
  `live-sha-7b45ef9c`; `real-verify-out-stale-3delta` (expected rc1 /
  `VERIFY FAIL: 3 mismatch(es)` / HASH-MISMATCH ×3) replaced by
  `real-verify-out-pass-109` (rc0 + `VERIFY PASS: 109 INFs match`
  vs current out manifest); `DELTA_SHA_MISMATCH` → `DELTA_INFS`
  (keys still drive the passing `DELTA_SEC` vendor checks);
  docstring/comment updated, no other asserts touched.
- `test-verifydrv.py`: `EXPECTED_INF_COUNT` 109 → 110 and
  `EXPECTED_SEC_LINES` 17 → 20 (+ponytail comment: on-disk counts,
  110 = 109 staged + fingertip trio INF); validate token follows
  the constant (`110 INFs`); docstring updated.

Untouched: all other asserts, live scripts, patches, vendor trees,
val6035/vendorpop/verify2 harnesses, push57/58 harnesses
(SHAFIX26 context only).

## Verification (nice -n 10, timeout 120)

| Run | verify3 | verifydrv | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 (`ALL PASS`) | PASS rc0 (`RESULT: PASS`) | `logs/phase-shafix27-harness-test-{verify3,verifydrv}.log` |
| seed (`--seed-only`, built-in) | FAIL rc1 expected (`SEED-ONLY RESULT: FAIL (expected: seeded verify rc=1…)`) | FAIL rc1 expected (`SEED-ONLY RESULT: FAIL (expected: SEC count 0 != 1 after seed flip)`) | `logs/phase-shafix27-seed-test-{verify3,verifydrv}.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-test-{verify3,verifydrv}-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `…-seed-test-{verify3,verifydrv}-postclean.log` |
| default post-move (HEAD `160bfcc8…`) | PASS rc0 | PASS rc0 | `…-harness-test-{verify3,verifydrv}-postmove.log` |

Internal seed sub-checks in default runs also PASS (verify3
`seed-fixture-fails`, verifydrv seed flip drops SEC count to 0).

## Cleanup / NO-QEMU

- `tmp/phase-shafix27/` deleted, verified absent; harness scratch
  `tmp/phase-{verify3,verifydrv}/` also removed (verifydrv harness
  leaves its empty parent; removed by lane), verified absent —
  `SCRATCH_ABSENT_OK` (`logs/phase-shafix27-cleanup.log`).
  Post-cleanup/post-move runs above ran after first deletion;
  final deletion after them; no scratch recreated since.
- Harnesses invoke only read-only `--verify` on tmp fixtures,
  read-only vendor/out reads, and `validate.py`; no QEMU/build invoked.
- Deliverables: edited `scripts/test-verify3.py`,
  `scripts/test-verifydrv.py`, this audit,
  `logs/phase-shafix27-*.log` (head-start/end, groundtruth,
  repro ×2, diff, harness ×2, seed ×2, postclean harness/seed ×4,
  postmove harness ×2, cleanup).
