# CHECKFIX-AUDIT — checker CAMP fix patch (checker input/mapping bug)

## Verdict

Patch implements the `acpi/CAMP-AUDIT.md` checker-fix spec (steps 1+2)
on a copy of the live checker. Live `scripts/check-acpi.py` was never
edited (sha256 `2c2c46a1d91b2be92579c2ed01622a584c403e36bde45bfe8e379f4f08ac2f6f`
before and after this lane). Stock CPAS SPI459 → ACPI 491 is matched,
VFE secondary-reg drag (497/499) is excluded by primary-window
matching, merged6/merged7 exit 0. No DSL change.

Deliverables: `patches/check-acpi-campfix.patch`,
`scripts/test-checkfix.py`, `logs/phase-checkfix-*.log`, this file.
Host-only, no device ops, no git ops.

## Spec → implementation mapping

| CAMP-AUDIT spec | Patch hunk | Location in patched checker |
|---|---|---|
| 1. Add `sdmmagpie-camera.dtsi` to `default_stock_dts()` candidates (parser does not follow `sdmmagpie.dtsi:3181/:3318` `#include`) | `patches/check-acpi-campfix.patch` hunk 1 (+ help-text hunk 2) | `default_stock_dts()` cands now `[sdmmagpie.dtsi, sdmmagpie-usb.dtsi, sdmmagpie-camera.dtsi]`; `--stock-dts` help updated to match |
| 2. 5e primary-window matching: node counts only if a DSL base equals its first reg entry (unit fallback); fallback to any-reg pool if filtering empties it | hunks 3+4+5 | `primary_addr()` = `_reg_ranges(body)[0][0]` else unit; `primary_filter(pool, bases)` returns filtered pool or original pool when empty; applied to both `matched` and `stock_matched` after pool build, before `stock_expected`/`split_gic` selection |
| 3. Optional: same rule in 5c | NOT implemented | Deliberate: brief requires 5e matching only, minimal diff. 5c CAMP line stays `WARN SKIP matched=2/3` (mainline CCI nodes, WARN-only, no FAIL) |
| 4. Mainline CPAS node would pass without (1) | n/a | Mainline still has no SPI459 node (verified by grep); stock path is the fix |

Primary-window effect on CAMP stock pool: CPAS first reg
`0xAC40000` ∈ CAMP bases → kept (491); `cam_cci0/1` primaries
`0xAC4A000/0xAC4B000` kept (492/493); `cam_vfe0/1` primaries
`0xACAFF000/0xACB6000` ∉ CAMP bases → dropped, so shared second
entry `0xAC42000` no longer drags SPI465/467 (ACPI 497/499) in.
`split_gic` interaction re-checked: CPAS split returns whole-node
`{491}` (covered == all reg stems), CCI nodes return `None`
(no reg-names) → whole-node union unchanged.

## Before / after verdicts (merged6, merged7)

Live checker (baseline, `logs/phase-checkfix-live{6,7}.log`):
exit 1, `SUMMARY pass=72 fail=1 warn=46`, single FAIL:

```
FAIL irq-complete extra-_SB.CAMP ACPI=[491] SPI=[459] expected-n=2 actual-gic-n=3 source-set=mainline:sm7150.dtsi nodes=[cam_cci0: cci@ac4a000 (sm7150.dtsi:512); cam_cci1: cci@ac4b000 (sm7150.dtsi:549)]
```

Patched checker (`logs/phase-checkfix-patched{6,7}.log`): exit 0,
`SUMMARY pass=74 fail=0 warn=45`, CAMP line:

```
PASS irq-complete _SB.CAMP exact gic-n=3 expected=actual source-set=stock:sdmmagpie-camera.dtsi nodes=[cam_cci0: qcom,cci@ac4a000 (sdmmagpie-camera.dtsi:146); cam_cci1: qcom,cci@ac4b000 (sdmmagpie-camera.dtsi:241); qcom,cam-cpas@ac40000 (sdmmagpie-camera.dtsi:1036)]
```

Naive stock-add without primary filtering reproduces the audit's
predicted regression (`FAIL missing-_SB.CAMP ACPI=[497, 499]`,
run in-lane `tmp/naive7` before cleanup); the patch's primary
filter is what clears it.

## Diff proof

Patch stat (`patches/check-acpi-campfix.patch`, sha256
`6c72b44ef899f57c2cf44a2a76a57210f55d9869239986d92c6710f742c3d814`):
5 hunks, +32/−6 lines, all CAMP-related (stock-camera list ×2,
5e comment, `primary_addr`/`primary_filter` helpers, 2 filter
lines):

```
@@ -677,11 +677,15 @@  default_stock_dts docstring + cands
@@ -692,8 +696,9 @@  --stock-dts help text
@@ -1041,6 +1046,14 @@ 5e primary-window comment
@@ -1088,6 +1101,17 @@ primary_addr / primary_filter helpers
@@ -1110,6 +1134,8 @@ matched/stock_matched primary_filter calls
```

Apply-test (`logs/phase-checkfix-patch-apply.log`): `patch -p1`
on a fresh copy of the live checker rc=0, result byte-identical
(`cmp` clean, sha256 `202ba3fc…`) to the tested patched copy.

Checker-output diff (`logs/phase-checkfix-diff{6,7}.log`, identical
for merged6/merged7): only these lines differ —

1. `INFO stock-dts…` → `INFO input stock-dts=…/sdmmagpie-camera.dtsi`
   + nodes `425/51` → `502/70` (new default input, expected).
2. CAMP `FAIL extra 491` → `PASS exact gic-n=3` (the fix).
3. `_SB.JPGE` irq-complete `WARN SKIP …, matches no DT node base`
   → `PASS exact gic-n=2 source-set=stock:sdmmagpie-camera.dtsi`.
4. `_SB.MPCS` irq-complete `PASS` → `PASS` (verdict unchanged;
   source-set text `mainline:…v8-split=…` → `stock:sdmmagpie-camera.dtsi`).
5. `SUMMARY/RESULT` → `pass=74 fail=0 warn=45 / PASS`.

Disclosed deviation from the brief's "only CAMP lines differ"
expectation: lines (3) and (4) are direct, unavoidable
consequences of CAMP-AUDIT spec step 1 (the camera file also
carries the JPGE jpeg and MPCS csiphy stock nodes). (3) is a
WARN→PASS coverage improvement, (4) is PASS→PASS; no new FAIL
anywhere, and the harness asserts the verdict-tuple delta is
exactly {CAMP FAIL→PASS, JPGE WARN→PASS}. Scoping the camera
file to CAMP alone would deviate from spec step 1 as written.

Note: during this lane the concurrent MERGE8 lane edited
`sm7150.dtsi`/`sm7150-samsung-a71.dts` in the mainline tree
(INFO node counts and an IPA descriptor line-number shifted
between intermediate runs). Final live/patched log pairs were
rerun back-to-back after tree edits settled; the diffs above are
from those paired runs.

## Negative controls

- Seed (`logs/phase-checkfix-seed.log`): merged7 copy in scratch
  with CAMP `0x000001EB` (491) → `0x000001EC` (492). Patched
  checker rc=1, `FAIL irq-complete missing-_SB.CAMP ACPI=[491] …
  expected-n=3 actual-gic-n=2`. CAMP is not blanket-suppressed.
- Perfect2-era: `acpi/perfect2/` does not exist in the tree.
  Substitute control `acpi/a71.dsl` (era base, no CAMP device):
  live and patched both rc=1 with identical FAIL set
  (`iasl` 3141 warning + `_CLS` FAIL, `pass=34 fail=2 warn=2`);
  diff is INFO stock lines only
  (`logs/phase-checkfix-a71-control.log`). Patch introduces no
  regression on the era DSL; its pre-existing FAILs are unchanged.

## Harness (`scripts/test-checkfix.py`)

Stdlib only. Applies the patch to a fresh copy of the live
checker in a `TemporaryDirectory` (apply-check rc=0; byte-compare
vs the tested tmp copy when still present), runs live vs patched
on merged7, asserts patched exit 0 + CAMP PASS + zero FAIL lines,
asserts the verdict-tuple delta is limited to CAMP/JPGE as above,
and asserts the seed FAIL. Post-cleanup mode needs only the patch
file + read-only live checker; it creates no project scratch.

Results: pre-cleanup PASS (`logs/phase-checkfix-harness-pre.log`),
post-cleanup PASS (`logs/phase-checkfix-harness.log`, rc=0).

## Integration instruction

1. Land after the MERGE8 lane (which uses live
   `scripts/check-acpi.py` sha256 `2c2c46a1…` as baseline
   concurrently). Before applying, re-verify the live hash; if
   MERGE8 moved the checker, rebase the 5 localized hunks by hand
   (stock list, help text, 5e comment/helper/filter lines).
2. Apply: `patch -p1 < patches/check-acpi-campfix.patch`
   (paths `a/scripts/check-acpi.py` → `b/scripts/check-acpi.py`).
3. FD11 validator gate: `python3 scripts/check-acpi.py
   acpi/merged8/a71-merged8.dsl` must exit 0 with
   `PASS irq-complete _SB.CAMP exact gic-n=3`, then
   `python3 scripts/test-checkfix.py` must PASS (its delta assert
   self-skips the live-baseline check once integrated).
4. No DSL rebuild is required for this fix; merged6/7/8 DSLs are
   unchanged.

## Cleanup

Scratch `tmp/phase-checkfix/` deleted after testing; verified
empty (`ls -A` → 0 entries) following the post-cleanup harness
run. Live checker untouched (sha256 above).
