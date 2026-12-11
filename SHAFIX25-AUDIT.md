# SHAFIX25 audit — test-val6035.py + test-vendorpop.py stale-token fixes (host-only)

Lane SHAFIX25 (light). Host-only harness edits, ONLY the 2 chosen
`scripts/test-*.py` edited; no QEMU, no builds/compiles, no mutating git
ops (read-only `git show`/`rev-parse` only). Scratch only
`tmp/phase-shafix25/`, deleted at end, verified absent
(`logs/phase-shafix25-cleanup.log`); harness scratch
`tmp/phase-{val6035,vendorpop}/` also removed, verified absent.
No websearch needed (all tokens grounded locally).

Selection: SHAFIX24 checked-8 table rows `test-val6035.py` rc1 and
`test-vendorpop.py` rc1, both stale-token checked-but-unfixed in the
SHAFIX24 window (HARNSWEEP rows: val6035 `FAIL stacked has exactly one
-vw 6035`; vendorpop `AssertionError: INF count 110 != 109`). Exact
filenames confirmed from that table + `ls scripts` grep
val6035/vendorpop (`scripts/test-val6035.py`,
`scripts/test-vendorpop.py`). No PASS-now substitution needed (both
repro rc1 below), so verify2 was not substituted.

HEAD start=`b7b7a7c9de06c6c2cf493e86ade265c43cdbcb89`,
end=`160bfcc865c3c85c14a55ebf688e5e352a8e9616` (moved mid-lane via
sibling landings; post-move runs below at `6125c0fc…`, delivery
re-verify at end HEAD in groundtruth log; relevant blobs unchanged
throughout, blob-pin pattern applies)
(`logs/phase-shafix25-head-{start,end}.log`).

## Ground truth (`logs/phase-shafix25-groundtruth.log`)

- `scripts/check-acpi.py` live sha = `git show HEAD:` blob sha =
  `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48`
  (start and final HEAD). Live already integrates both patches:
  exactly one `"-vw", "6035"` (:787) and `primary_filter` x3.
- Root cause (val6035): applying `patches/check-acpi-6035fix.patch`
  to the live copy in scratch returns rc0 but GNU patch reports
  `Reversed (or previously applied) patch detected!  Assuming -R.`
  and strips the `-vw 6035` arg (count 0, `.orig` left). The
  historical patch itself is unchanged (adds `-vw 6035` to the
  pre-patch `[iasl, "-p", ...]` line).
- Live checker verdicts: merged6/merged7/merged8 each
  `74/0/45 rc0`, no FAIL lines, `PASS iasl` present.
  `scripts/stage-drivers.py` live = HEAD blob =
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (checked per pattern; neither edited harness pins it).
- Vendor (vendorpop): `vendor/drivers` has 110 INFs (lowercase
  `*.inf` glob also 110). `&SUBSYS_SEC07150` total = 20 over 12 INFs:
  the original 9 INFs unchanged (sum 17) plus landed audio/mcfg:
  `Extensions/Audio/ACDB/qcacsp7150.inf` 1,
  `Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf` 1,
  `Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf` 1.
  Patched set = 12 SEC INFs + PGCM-only `qcpil7150.inf` (0 SEC,
  tokens `0x8D000000`/`0x8C00000` present) = 13.
  `scripts/validate.py` (live = HEAD blob
  `34bc06957806650fa2349156227eb70e60164f104dd71533087932315c74862d`)
  prints `PASS  drivers-present ... 110 INFs`, `FAILURES: iso-present`
  only, rc1.

## Repro (pre-fix, nice -n 10, rc=1 both, verbatim FAILs)

`logs/phase-shafix25-repro-test-val6035.py.log`:
```
FAIL stacked has exactly one -vw 6035
FAIL live6035 merged8 stacked-verdict 74/0/45 rc=1 (73, 1, 45)
FAIL live6035 merged8 no iasl FAIL / has iasl PASS
FAIL stacked merged8 0 FAIL 74/0/45 rc0 rc=1 (73, 1, 45)
FAIL seed iasl FAIL codes exclude 6035 (suppression narrow)
SUMMARY fails=5 result=FAIL
```

`logs/phase-shafix25-repro-test-vendorpop.py.log`:
```
AssertionError: INF count 110 != 109
```

## Fixes (minimal, ground-truth landed state)

- `test-val6035.py`: in `build()`, skip applying
  `check-acpi-6035fix.patch` when `"-vw", "6035"` is already in the
  live tree (rc=0), mirroring the existing campfix skip-if-integrated
  guard (+ponytail comment naming the reversed-patch trap). Stacked /
  live6035 copies are now byte-identical to live (both patches
  integrated); the pre-existing `live_camp`/`live_6035` verdict
  branches already expect `74/0/45 rc0` for integrated live.
- `test-vendorpop.py`: `EXPECTED_INF_COUNT` 109 -> 110,
  `EXPECTED_SEC_LINES` 17 -> 20; added the 3 landed SEC per-INF
  entries (audio 2 + mcfg 1, each 1) to `EXPECTED_SEC_PER_INF`;
  docstring and patched-count comment updated 10 -> 13
  (`EXPECTED_PATCHED` derives from the SEC map + qcpil, now 13);
  +ponytail comment. The `validate.py` token assert uses the count
  constant, so it now expects `110 INFs` as live prints.

Untouched: all other asserts, live scripts, patches, vendor trees.

## Verification (nice -n 10, timeout 120s each)

| Run | val6035 | vendorpop | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix25-harness-{val6035,vendorpop}.log` |
| seed | no CLI seed mode (internal duplicate-SPK1 seed in default run: `seed stacked rc1` PASS, checker rc1 with 6074 included / 6035 excluded); flip under scratch `tmp/phase-shafix25/flip-val6035/` (flipped `seed stacked rc1` expectation `rc==1`->`rc==0`, real copy of live check-acpi.py + symlinked patches/acpi) FAIL rc1 `FAILURES: seed stacked rc1` only (`SUMMARY fails=1`) | `--seed-only` FAIL rc1 expected (`SEED-ONLY RESULT: FAIL (expected: SEC count 0 != 1 after seed flip)`); internal seed sub-check in default run PASS | `logs/phase-shafix25-seedflip-val6035.log`, `logs/phase-shafix25-seed-vendorpop.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `…-harness-{val6035,vendorpop}-postclean.log` |
| seed post-cleanup | flip FAIL rc1 expected (sole FAIL `seed stacked rc1`) | `--seed-only` FAIL rc1 expected | `…-seedflip-val6035-postclean.log`, `…-seed-vendorpop-postclean.log` |
| default post-move (HEAD `6125c0fc…`; blobs re-verified unchanged at delivery HEAD above) | PASS rc0 | PASS rc0 | `…-harness-{val6035,vendorpop}-postmove.log` |

## Cleanup / NO-QEMU

- `tmp/phase-shafix25/` deleted, verified absent; harness scratch
  `tmp/phase-{val6035,vendorpop}/` also removed, verified absent
  (`logs/phase-shafix25-cleanup.log`, phase1 + final + postmove
  sections). Post-cleanup/post-move runs ran after first deletion;
  flip dir recreated under lane scratch for post-cleanup seed run,
  then deleted again. Final verify: all three ABSENT.
- Harnesses invoke only read-only checker/validate runs on live
  files and tmp copies (`patch` on tmp copies, `iasl` via the
  checker); no QEMU/build invoked by this lane.
- Remaining pool (honest, segment only): SHAFIX24 checked-window
  leftovers after these two fixes are `test-verify2.py`,
  `test-verify3.py`, `test-verifydrv.py` (all rc1 stale-token,
  checked unfixed in SHAFIX24), plus `winpechk`/`winpeploy`
  unchecked in that lane. No global estimate claimed beyond the
  sweep's 58 stale total.
- Deliverables: edited `scripts/test-val6035.py`,
  `scripts/test-vendorpop.py`, this audit, `logs/phase-shafix25-*.log`
  (head-start/end, groundtruth, repro ×2, harness ×2, seed ×2,
  postclean harness/seed ×4, postmove harness ×2, cleanup).
