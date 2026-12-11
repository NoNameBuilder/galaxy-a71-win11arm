# Phase-merge7 report — round 7 onto `acpi/merged6/a71-merged6.dsl`

Host-only, no device. Candidate: `acpi/merged7/a71-merged7.dsl`
(3564 lines, 155793 bytes, sha256
`315e300a32274bef2fd99cb8179890c2b3933fb4822915fd4f827ea54e514f8c`).
Harness: `scripts/test-merged7.py` (stdlib verify-mode, **73 PASS / 0 FAIL**,
`logs/phase-merge7-harness.log`, mode **BASELINE-FAIL-IDENTICAL** — see
Validator section; exit-0 was expected per brief but the merged6
baseline itself no longer exits 0, for an external reason proved below).
Build was Python in `tmp/phase-merge7/` (removed at end of lane); logs:
`logs/phase-merge7-*.log`. No source DSL, fragment, patch or checker was
edited by this lane; every resolution lives only in the merged7 copy.
Recipe: merged6 copy → gpu-imm real patch (offset +60) → extra-audio
verbatim → extra-sensors NEGATIVE skip → extra-touchwin TSC1 transplant
→ header swap.

## Snapshot (start / build / final)

Three snapshots (`logs/phase-merge7-inventory.log` start+build,
`logs/phase-merge7-final-inventory.log` final). Shas identical across
start and build (no drift); checker and gpu-imm patch also stable across
the harness run (start/end shas asserted in harness). Final snapshot
(post-prune, see Prune event) shows several tracked inputs absent from
the worktree (skip-worktree) with git-HEAD blob shas unchanged.

| File | Start (build script) | Build | Final |
|---|---|---|---|
| `acpi/merged6/a71-merged6.dsl` (base, 3420 lines) | present sha `428b5937…` | present, same | worktree-pruned; git-HEAD blob same sha |
| `patches/gpu-imm-complete.patch` (DK, 3978 B) | present sha `7f29e09a…` | same | present, same |
| `acpi/extra-audio.dsl` (CT, 2249 B) | present sha `41001334…` | same | present, same |
| `acpi/extra-sensors.dsl` (DM, 2743 B) | present sha `2f2b6c7a…` | same | present, same |
| `acpi/extra-touchwin.dsl` (CY, 6352 B) | present sha `7f9e192b…` | same | present, same |
| `acpi/extra-sdslot.dsl` (DJ NEGATIVE, 3486 B) | present sha `2ab48f84…` | same | present, same |
| `patches/pwrbtn-complete.patch` (DF NEGATIVE, 1284 B) | present sha `35e4200f…` | same | worktree-pruned; git-HEAD blob same sha |
| `scripts/check-acpi.py` | v8 sha `2c2c46a1…` (57552 B) | same | worktree-pruned; git-HEAD blob same sha |
| `acpi/AUDIO-AUDIT.md` (verdict source) | present sha `8c6787ea…` | same | present, same |
| `acpi/SENSORS-AUDIT.md` / `acpi/TOUCHWIN-AUDIT.md` / `acpi/GPUIMM-AUDIT.md` | present (`29ae2a5c…` / `47078892…` / `c48aeb8e…`) | same | present, same |
| `scripts/fd-build-windows9.sh` | present sha `bf58209c…` | same | worktree-pruned; git-HEAD blob same sha |

## Included / omitted

| Item | In merged7? |
|---|---|
| `patches/gpu-imm-complete.patch` (DK) | yes — IMM0/IMM1 header-only `QCOM149B` + GPU0 `_DEP` 10-target sister set `{MMU0,MMU1,IMM0,IMM1,PEP0,PMIC,PILC,RPEN,TREE,SCM0}` (real patch, below) |
| `acpi/extra-audio.dsl` (CT) | yes, verbatim (ARPD `QCOM148A`, `_DEP {ADSP,ARPC}`) — audit verdict POSITIVE + fragment device count agree |
| `acpi/extra-sensors.dsl` (DM) | **deliberately NOT added** (ZERO-SCOPE NEGATIVE; SEN2 from merged6 retained once) |
| `acpi/extra-touchwin.dsl` (CY) | yes — `Device (TSC1)` `STFT556A` block transplanted before `Device (IC10)` (ST @0x49 only) |
| `acpi/extra-sdslot.dsl` (DJ) | **verified zero-scope, skipped** (no code tokens at all; no SDC1 device) |
| `patches/pwrbtn-complete.patch` (DF) | **verified comment-only, skipped/no-op** (5 added lines, 0 non-comment) |

Pending lanes at build: **none** (every lane file present at start and
build snapshots; exact pending list built by the build script was empty).

## Transplants (manual vs patch)

All in the merged7 copy only, logged in `logs/phase-merge7-build.log`:

1. **GPU-IMM DK — real patch** (manual fallback not needed): merged6
   copy in tmp under the patch's merged5 path; `patch -p1` rc=0, no
   `.rej`, all 3 hunks offset +60 (`logs/phase-merge7-build.log`).
   Final GPU0 `_DEP`: `Package (0x0A) { \_SB.MMU0, \_SB.MMU1,
   \_SB.IMM0, \_SB.IMM1, \_SB.PEP0, \_SB.PMIC, \_SB.PILC, \_SB.RPEN,
   \_SB.TREE, \_SB.SCM0 }` exactly once. IMM0/IMM1 each once,
   header-only (`_HID QCOM149B`, `_SUB` alias to PSUB, `_UID` Zero/One;
   no `_CRS`/`_STA`/`_DEP`/`_HRV`). GPU0 `AVS0` deliberately not added.
   GPU0 comment hunk ("`_DEP` restored above") applied as in patch.
2. **Audio CT — verbatim insertion**: whole `extra-audio.dsl` (comments
   + `Scope (\_SB)`) inserted before the extra-auds-clean marker, i.e.
   immediately after the extra-adspcdsp block per fragment recipe
   (`ADSP`/`ARPC` defined above ARPD's `_DEP`). Harness asserts fragment
   text verbatim in merged7. BAM5/SPK1/CDI deliberately absent.
3. **Sensors DM — skip**: non-comment Device count 0, audit zero-scope;
   empty `Scope` not even inserted. SEN2 (`QCOM149F`/`_CID QCOM146C`,
   `_DEP {IPC0,ADSP,ARPC}`) inherited once; zero SNS/SHUB/ALS/ACC/GYR/MAG.
4. **Touchwin CY — block transplant**: `Device (TSC1)` block extracted
   from its `Scope` wrapper and inserted before `Device (IC10)` per the
   fragment's own merge recipe, with a MERGED7 marker. `_DEP {GIO0,I2C8,
   PEP0}`, `_CRS` I2cSerialBusV2 `0x0049` on `\_SB.I2C8` + GpioInt pin 9 +
   GpioIo reset pin 8, `_S1D/_S2D/_S3D` Return(0x03). Single TSC child.
5. **SDslot DJ / PWRBTN DF — verify only**: sdslot fragment has zero
   code tokens (comment-only); pwrbtn patch adds only `//` lines.
   No SDC1, no PNP0C0C/D/E added; SDC2 and BTNS (pins 0/2/1) inherited.
6. **Header**: merged6 header block replaced with a merged7 header
   (base merged6 sha, transplant order/notes). Original
   merged6/merged5/perfect3 header text follows unchanged.

## Collisions

| Collision | Resolution in merged7 copy |
|---|---|
| GPU0 `_DEP` dup | **None**: merged6 GPU0 had no `_DEP` (comment only, count 0 in code); final exactly 1. |
| IMM0/IMM1 vs merged6 | **None**: both absent before; single insertion each via patch. |
| ARPD vs merged6 | **None**: absent before; single verbatim insertion; `_DEP` targets ADSP/ARPC present once each. |
| TSC1 vs merged6 | **None**: absent before; single TSC device; `_DEP` targets GIO0/I2C8/PEP0 present once each; inserted before IC10 per recipe. |
| Sensor names vs SEN2 | **None added**: SEN2 retained exactly once; final scan 648 objects, 0 duplicates (seed `\_SB.TSC1._HID` dup detected by harness). |
| Touchwin `_CRS` child names (RBUF) | Path-scoped under `TSC1._CRS`; no duplicate paths. |

Delta vs merged6 (`logs/phase-merge7-diff-merged6.log`): 6 hunks
(header, TSC1 block, IMM0/IMM1, GPU0 `_DEP`, GPU0 comment, ARPD block);
3420 → 3564 lines. Nothing else changed.

## iasl result

`logs/phase-merge7-iasl.log`: **0 Errors, 0 Warnings, 97 Remarks**
(merged6: 95). Harness: PASS — iasl 0/0, AML produced, 0 duplicate
namespace paths among 648 objects (seed detected).

## Validator before/after (`scripts/check-acpi.py` v8 sha256 `2c2c46a1…`, default mode, run as-is)

| Run | Exit | pass | fail | warn |
|---|---|---|---|---|
| merged6 (base, at merge7 build time) | 1 | 72 | 1 | 46 |
| **merged7** | **1** | **72** | **1** | **46** |

Exact FAIL line (identical on both, `logs/phase-merge7-validator-merged6.log`
and `-merged7.log`):
`FAIL irq-complete extra-_SB.CAMP ACPI=[491] SPI=[459] expected-n=2 actual-gic-n=3 source-set=mainline:sm7150.dtsi nodes=[cam_cci0: cci@ac4a000 (sm7150.dtsi:511); cam_cci1: cci@ac4b000 (sm7150.dtsi:548)]`

**Discrepancy vs brief/MERGE6-REPORT**: exit 0 was expected (MERGE6
recorded merged6 validator exit 0, 66/0/58), but at merge7 build time
the **merged6 baseline itself exits 1** with the single CAMP line above.
Checker sha is unchanged (`2c2c46a1…`); the external DTS input moved:
MERGE6-era log (`logs/phase-merge6-validator-merged6.log`) shows CAMP as
`WARN irq-complete SKIP … carry no GIC_SPI expected set` (cci nodes at
si:dtsi:510/514), whereas the current `sm7150.dtsi` cci0/cci1 nodes
(:511/:548) now carry `interrupts = <GIC_SPI 460/461 …>`, so expected
`{492,493}` vs CAMP actual `{491,492,493}` → extra 491. Merged7
introduces **zero new FAILs** (FAIL sets identical, summaries identical).
Harness mode **BASELINE-FAIL-IDENTICAL**: passes on identical-set, and
would pass strict exit-0 if the baseline returns to exit 0. This is a
pre-existing external-DTS/checker-input drift, not a merged7 defect —
but it is load-bearing for any gate that expects validator exit 0.

## Prune event (mid-lane)

During this lane a parallel cleanup set git skip-worktree on many tracked
files and removed them from the worktree (merged6 DSL, checker, pwrbtn
patch, several audits/scripts, and this lane's first build logs).
Contents were recovered byte-identical from git HEAD (shas verified
equal to the start probe, e.g. merged6 `428b5937…`, checker `2c2c46a1…`),
the build was rerun producing the identical candidate sha, and the
temporarily restored inputs were re-removed afterwards. The harness
resolves merged6/checker/moorea-patch from git HEAD into scratch when
the worktree copies are absent and was verified PASS (73/73) in that
pruned state; the final harness log is that pruned-state run. No
deliverable depends on the restored copies remaining in the worktree.

## Pending / blockers

Pending round-7 inputs: **none**.

Blockers owned elsewhere (none is a merged7 DSL defect):

1. **FD rebuild** (FD10 lane): FD files untouched by this lane; merged7
   is the FD10 candidate input (below), not yet in any FD.
2. **Validator baseline FAIL**: CAMP `irq-complete` extra ACPI 491 (above)
   fails merged6 and merged7 identically. Fix belongs to the CAMP/checker
   lane (DT cci IRQ mapping), not to this merge copy.
3. Standing merged6 blockers unchanged: `_TMP` stub bodies `Zero`, PEP
   stub bodies, PEP0 IRQ 613 dropped, iasl remarks gate (97 remarks),
   SVMJ sister contradiction, SDC2 `_CID PNP0D40` device test,
   IPA/GSI windows unproven until device test.
4. Round-7 device caveats (lane audits): IMM0/IMM1 bind via
   `qciommu7150.inf` unproven on device (distinct from MMU0/MMU1; no
   `_CRS` invented); GPU0 acceleration still placeholder (MDSS window
   only, no AVS0); ARPD enumerates only — TAS2562 speaker amp still has
   no Windows driver (AUDIO-AUDIT load-bearing gap), codec endpoints
   depend on ADSP-loaded PDOs; TSC1 covers only the ST @0x49 population
   (SEC @0x48 driver exists but deliberately not emitted — pin-9 sharing
   untraced; Synaptics @0x20 negative), reset GpioIo pin 8 inert if the
   FingerTip driver never claims it, no `_PS0/_PS3` PEP episode writer;
   sensors beyond SEN2 remain SSC-hosted with no Windows per-chip INF.

## FD10-ready statement

`scripts/fd-build-windows10.sh` (landed during this lane) takes the DSDT
from **`MERGED7_DSDT` env if set, else `MERGED6_DSDT` env** (default
`acpi/merged6/a71-merged6.dsl`). Merged7 is FD10-ready as a candidate
input via the override:

```
MERGED7_DSDT=$PWD/acpi/merged7/a71-merged7.dsl bash scripts/fd-build-windows10.sh
```

(`MERGED6_DSDT=<merged7 path>` also works when `MERGED7_DSDT` is unset.)
Merged7 state for FD10: iasl 0/0, 0 duplicate paths (648 objects),
GPU0 `_DEP` 10-target set in once with all targets resolving, IMM0/IMM1
header-only in once each, ARPD in once, TSC1 in once before IC10,
sensors/SDC1/PWRBTN negatives verified absent, checker v8 sha
`2c2c46a1…` stable across the harness run with **no new validator FAIL
vs merged6** (but see baseline FAIL above — exit is 1, not 0, at build
time). **DSDT.aml size: merged7 16173 B vs merged6 15792 B (+381 B).**
Blockers for an actual FD10 build: the FD lane must run it (env inputs
`A71_STOCK_XBL`, `MU_EDK2_DIR`, `A71_CLANG_BIN`, `MU_SILICIUM_SRC` not
exercised by this host-only lane); FD10's default merged6 path is
currently worktree-pruned (irrelevant when `MERGED7_DSDT` is set, as
above); and any FD10 gate requiring validator exit 0 will trip on the
pre-existing CAMP baseline FAIL until the CAMP/checker lane resolves it.

## Files produced by this lane

- `acpi/merged7/a71-merged7.dsl` — merged7 candidate
- `scripts/test-merged7.py` — verify-mode harness (73 PASS / 0 FAIL, BASELINE-FAIL-IDENTICAL, git-HEAD fallback for pruned inputs)
- `MERGE7-REPORT.md` — this file
- `logs/phase-merge7-inventory.log`, `logs/phase-merge7-build.log`,
  `logs/phase-merge7-final-inventory.log`,
  `logs/phase-merge7-harness.log`, `logs/phase-merge7-iasl.log`,
  `logs/phase-merge7-validator-merged6.log`,
  `logs/phase-merge7-validator-merged7.log`,
  `logs/phase-merge7-diff-merged6.log`

Scratch `tmp/phase-merge7/` removed at end of lane.
