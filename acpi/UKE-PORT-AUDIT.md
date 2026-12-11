# UKE UFS SM7150 source port (host-only, patch only)

Lane BR. Scratch `tmp/phase-ukeport/` only (clones removed at lane end).
No device touched, no flashing. **No Windows driver compilation performed:
no MSVC ARM64 / WDK on this Linux host.** This lane delivers source patch +
audit + harness only; build instructions below are for a Windows host.
Deliverables: `patches/uke-ufs-sm7150-port.patch`,
`scripts/test-uke-port.py`, this file, `logs/phase-ukeport-*.log`.
Base: `MuxYang/uke-woa-repository@7051f4a6b0376fd01fc9b2f9d90ec65c7d826060`
(audit: `acpi/UKE-UFS-AUDIT.md`, verdict REBUILD-WITH-PORT).

## Runtime SoC selection (no _HRV invented)

perfect3 UFS0 (`acpi/perfect3/a71-perfect3.dsl:407-429`): `_HID "QCOM24A5"`,
`_UID 0`, `_CRS` mem `0x01D84000` len `0x14000` + IRQ `{297}`, `_DEP PEP0`.
**No `_HRV` inside UFS0** (the file's other `_HRV` lines 284/383/715 belong
to other devices) — none invented here, no DSDT change in this lane.

Selection is runtime, keyed on `REG_UFS_HW_VERSION @0xE4` major
(mainline `ufs-qcom.h:70,235-239`), read first in `UkeUfsInitController`
(patched `uke_ufs_hwinit.c:689-691`, telemetry `uke_ufs.h:78`, version 2->3):
`HwMajor>=4` retains the SM7675 path untouched where structure allowed;
`HwMajor<4` is the SM7150-era pre-V4 path (expected on SM7150; numeric major
itself NO-SOURCE in audit, thresholds mirror mainline branches). One INF
binary therefore serves both `ACPI\UKE0001` (Pad 7) and `ACPI\QCOM24A5` (A71),
which is why **INF is unchanged**: it still binds plain `ACPI\QCOM24A5`
(audit W1's INF lane edit is superseded by the runtime force below; editing
INF to lanes=1/RO=0 would break the Pad 7 binding in the same package).

## Per-item implementation table

Patched-tree lines are in the uke clone after `git apply`. DT = local mainline
`arch/arm64/boot/dts/qcom/sm7150.dtsi`; ML = `drivers/ufs/host/ufs-qcom.{c,h}`
(+ `include/ufs/unipro.h`) in `/home/signalss/a71-mainline/linux-mainline`.

| Item | Action (patched file:line) | Source citation | Status |
|---|---|---|---|
| W1 lanes 2->1 | `uke_ufs_hwinit.c:697` pre-V4 forces `NumLanes=1` (+ DumpData sync :699-702); INF unchanged (see above) | DT:1138 `lanes-per-direction=<1>` | DONE |
| W2 RO 1->0 + A71 window | Pre-V4 fail-safe `ReadOnlyMode=1` forced `uke_ufs_hwinit.c:698`; Pad7 window retained hw>=4 only (`uke_ufs_hw.h:129-135` TODO) | A71 GPT window **NO-SOURCE** (audit W2/U4) | TODO-NO-SOURCE |
| W3 SYS1CLK=403 | hw>=4 writes 403 retained (`uke_ufs_hwinit.c:772-774`); pre-V4 skips (no intr-aggregation in uke, `UTRIACR` never written); traced value 200 defined `uke_ufs_hw.h:69` | ML `ufs-qcom.c:643-644,673-675`; DT:1163-1164 core 200 MHz | DONE |
| W4 CORECLKCTRL | `uke_ufs_hwinit.c:490-499`: hw<4 bits[7:0]=150 + DIV_EN clear; hw>=4 bits[27:16]=403 retained; masks `uke_ufs_hw.h:72-74` | ML `ufs-qcom.h:169-171`, `ufs-qcom.c:1523,1548-1561`; DT:1167 unipro 150 MHz | DONE |
| W5 9007 clkdiv | hw>=4 `0x10` retained (`uke_ufs_hwinit.c:504-519`); pre-V4 skipped entirely, result=0 | ML `ufs-qcom.c:1452-1453` (skip), `:1473-1474` (150MHz->6, `uke_ufs_hw.h:78`) | DONE |
| W6 CFG split | `uke_ufs_hwinit.c:730-745`: QUNIPRO_SEL bit0 @CFG1 `0xDC` always; G4_SEL bit5 @CFG0 `0xD8` only `HwMajor>=5`; defines `uke_ufs_hw.h:45-46,57-58` | ML `ufs-qcom.h:67-68,124,127`, `ufs-qcom.c:424-430` | DONE |
| W7 PHY/clock/GDSC | TODO comment only, no code (`uke_ufs_hwinit.c:705-709`); no PHY tables fabricated | Windows mechanism **NO-SOURCE** (perfect3 UFS0: no GCC/PHY resource); tables exist ML `phy-qcom-qmp-ufs.c:431,450,1440,2206`, DT:1149-1188 | TODO-NO-SOURCE |
| W8 device reset GPIO | TODO comment only (`uke_ufs_hwinit.c:710-711`); QUERY DEVICE_INIT retained | Windows GPIO mechanism **NO-SOURCE**; DT board `sm7150-samsung-a71.dts:1413` TLMM119 ACTIVE_LOW | TODO-NO-SOURCE |
| W9 Samsung quirks | Pre-V4: peer `PA_TX_HSG1_SYNC_LENGTH=0x4A` + per-lane TX equalizer 0 (`uke_ufs_hwinit.c:560-568`, `DmePeerSet` :231-234); defines `uke_ufs_hw.h:85-88` | ML `ufs-qcom.h:163,166,186`, `ufs-qcom.c:910,1013-1021,1047-1050` | DONE* |
| W10 ICE | TODO comment only (`uke_ufs_hwinit.c:712-714`); no ICE code | Exact reg seq **NO-SOURCE**; DT:1198-1206 ice @0x1D90000, ML `ufs-qcom.c:611-612` call site | TODO-NO-SOURCE |
| W11 USERDATA5 | Pre-V4 `0x7FFF`, hw>=4 retains `0xFFFF` (`uke_ufs_hwinit.c:553-555`); define `uke_ufs_hw.h:82` | ML `include/ufs/unipro.h:189` 32767 | DONE |
| W12 rebuild ARM64 | Not built (no MSVC/WDK here); instructions below. Host-test fixtures unchanged (window constants unmoved) | `drivers/uke-ufs/build.py:15-24,77-154` | TODO-NO-SOURCE |
| W13 HW_VERSION telemetry | Read + store `HwVersion/HwMajor` (`uke_ufs.h:97-98`), telemetry field+version3 (`uke_ufs.h:78,82`), read `uke_ufs_hwinit.c:689-691` | ML `ufs-qcom.h:70,235-239` | DONE |
| W14 INF cosmetics | Skipped deliberately (INF unchanged, see selection note) | optional, audit W14 | TODO (optional) |

\* W9 caveat: mainline gates these quirks on Samsung manufacturer ID
(`ufs-qcom.c:1047-1050,1030,973`); uke does not read manufacturer ID, so the
pre-V4 path applies them unconditionally — TODO verify A71 device ID before
relying on this (residual risk below).

U-items: **U1**=W7 TODO, **U2**=W8 TODO, **U3**=W10 TODO,
**U4** TODO (`uke_ufs_codec.c:445-446` exponent-12 gate retained + TODO;
A71 unit-desc exponent NO-SOURCE), **U5** TODO (`uke_ufs_hw.h:221` CAP.NUTRS
never read; SM7150 CAP NO-SOURCE), **U6** DONE (=W11).
S-items: S1=W3, S2=W4, S3=W5, S4=W6 DONE; S5=W1 DONE; S6/S7 partial
(fail-safe RO + Pad7 window hw>=4-only; writable A71 window TODO=W2);
S8 DONE (pre-V4 gear clamp to HS-G3 `uke_ufs_hwinit.c:630-632`, ML
`ufs-qcom.c:480-484`; hw>=4 G4 attempt retained). G-items unchanged except
G9 BAR_MIN rename to `UFS_QCOM_BAR_MIN_LEN` (value `0x3000`, DT:1134;
`uke_ufs_storport.c:26`, `uke_ufs_hw.h:59`).

Patch shape: 6 files (`uke_ufs_hw.h`, `uke_ufs_hwinit.c`, `uke_ufs.h`,
`uke_ufs_storport.c`, `uke_ufs_codec.{c,h}` comments), INF untouched.
Local sanity (not a driver build): gcc host test of codec only,
`UKE_UFS_HOST_TEST=PASS (238 assertions)` — WDK/MSVC build NOT attempted.

## Build instructions (Windows host only)

1. Clone uke-woa @7051f4a, `git apply patches/uke-ufs-sm7150-port.patch`.
2. Install VS 2022 (MSVC 14.51) + WDK/SDK 10.0.26100 ARM64; set env
   `UKE_MSVC_DIR`, `UKE_WDK_ROOT` (see `drivers/uke-ufs/build.py:15-24`).
3. From `drivers/uke-ufs`: `python build.py` → x64 host test, ARM64
   `uke_ufs_unsigned.sys`, Inf2Cat catalog `uke_ufs.cat` (`build.py:77-154`).
4. Signing: output is **unsigned** (`build.py` manifest `signing: unsigned`);
   sign `.sys` + catalog with a code-signing cert (test-signing for dev),
   re-run Inf2Cat/signtool per WDK docs before Secure Boot deployment.
   Do not claim boot-readiness from an unsigned build.

## Residual risks (unproven without device)

- **PHY training/clocks (U1/W7)**: driver still assumes UFSDxe leaves QMP
  PHY + GCC clocks live across the Stop->HCE cycle; no PHY init ported.
- **Gear negotiation**: pre-V4 clamped to HS-G3; HS training unproven.
- **ICE (U3/W10)**: if stock UFSDxe enables ICE on the boot LUN, this path
  could corrupt data — undetermined.
- **Writable boot disk (W2)**: pre-V4 forced read-only until an A71 GPT
  window is sourced; Windows install/hiber writes will fail (boot reads OK
  in principle). Hiber-resume remains refused upstream.
- **W9 manufacturer gate**: Samsung quirks applied pre-V4 unconditionally.
- `HwMajor==0` (HW_VERSION reads 0) falls into the pre-V4 fail-safe path.

## Harness

`python3 scripts/test-uke-port.py` (stdlib): fresh tmp clone @7051f4a,
`git apply` rc=0, INF plain `ACPI\QCOM24A5` bind + INF-not-in-diff,
live DT/mainline-parsed traced constants vs C defines (lanes/reg/freqs,
CFG0/CFG1/HW_VERSION, sync-length/equalizer/40ns/userdata5), SM7675
constants removed-or-gated checks, no SM7675 strings in pre-V4 branches,
brace balance per changed file. `--seed` reverts `uke_ufs_hwinit.c` in the
tmp clone → must FAIL. No compile attempted/claimed.

- Live: `logs/phase-ukeport-harness.log` → PASS 23/23
- Seed: `logs/phase-ukeport-seed.log` → RESULT FAIL (8 checks), exit 1

Recreate scratch:

```sh
mkdir -p tmp/phase-ukeport
git clone --depth 1 https://github.com/MuxYang/uke-woa-repository tmp/phase-ukeport/uke
git -C tmp/phase-ukeport/uke checkout 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
```
