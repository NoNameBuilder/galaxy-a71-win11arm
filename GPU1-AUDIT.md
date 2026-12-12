# GPU1-AUDIT — Adreno 618 (SM7150) Windows bringup gap vs merged9

Lane GPU1 (user pivot from capture-pit fuzz; fuzz WIP discarded, its
scratch was already absent). Read-only analysis + patch SPEC only: no
tree/script edits except this audit + harness. `nice -n 10`, stdlib
only, no emulation/QEMU/builds/devices. Scratch only
`tmp/phase-gpu1/` (removed at lane end). Prior lanes read:
`acpi/GPUWIN-AUDIT.md` (merged8 binds, verbatim Models),
`acpi/GPUIMM-AUDIT.md` (IMM0/IMM1 distinct, sister `_DEP`),
`acpi/PILWIN-AUDIT.md` (PIL binds, GFXSUC negative),
`acpi/DISPDXE-AUDIT.md` §4 (stock DisplayDxe GOP),
`FD16BUILD-AUDIT.md` (merged9 AML byte-equal in FD16).

## Verdict: GPU-GAP-NAMED

GPU0 scope exists in merged9 and binds statically (plain HID + driver
binary + firmware images all FOUND in the Moorea BSP tree — not
blocked on a missing binary), but merged9 `_CRS` carries **only the
MDSS window**; the sister (surya SM7150-AC) GPU0 `_CRS` additionally
lists the KGSL GPU window + IRQ, GMU window, GPUCC, RSCC and PDC
windows that DXKM needs to start. Top gap G1 below; minimal
copy-based patch SPEC in §5 (merged10 does not exist — spec only).

## 1. ACPI: merged9 GPU scope EXISTS (but `_CRS` incomplete vs sister)

`acpi/merged9/a71-merged9.dsl` — checker PASS (`logs/phase-gpu1-merged9-checker.log`:
`SUMMARY pass=74 fail=0 warn=38`, `RESULT PASS`, rc0):

```asl
Device (GPU0)   // :994
{
    Name (_HID, "QCOM143A")                       // :996
    Alias (\_SB.PSUB, _SUB)                       // :997  PSUB="SEC07150"
    Name (_UID, Zero)                             // :998
    Name (_CLS, Package (0x03) { 0x01, 0x03, 0x00 })  // :999
    Name (_HRV, 0x7C)                             // :1000
    Device (MON0) { Method (_ADR, 0, NotSerialized) { Return (Zero) } }  // :1001-1004, no _HID
    Name (_DEP, Package (0x0A) { \_SB.MMU0, \_SB.MMU1, \_SB.IMM0, \_SB.IMM1,
        \_SB.PEP0, \_SB.PMIC, \_SB.PILC, \_SB.RPEN, \_SB.TREE, \_SB.SCM0 })  // :1009-1021
    Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)                       // :1037 MDSS only
    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x73 }  // :1038
    Name (_DOD, Package (0x01) { Zero })          // :1046 stub
}
```

Adjacent stack in merged9: `IMM0`/`IMM1` `QCOM149B` header-only
(:976-988, `_SUB` alias + `_UID` 0/1, no `_CRS` — GPUIMM sister-exact);
`MMU0` `QCOM1409` `_CRS 0x15000000+0x100000` (:299-313);
`MMU1` `QCOM1409` "Adreno SMMU" `_CRS 0x05040000+0x10000` (:400-412).

Sister evidence (stock/sister DSDT, tree-only):
`Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl:30018-30110`
GPU0 identical header/`_DEP`, but full `_CRS`:

```asl
Memory32Fixed (ReadWrite, 0x0AE00000, 0x00151000)          // surya:30050 + IRQ 0x73 :30058
Memory32Fixed (ReadWrite, 0x088E0000, 0x000F4000)          // surya:30054
Memory32Fixed (ReadWrite, 0x05000000, 0x0003F010)          // surya:30062 KGSL GPU
Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x0000014C }  // surya:30070 (SPI300+32)
Memory32Fixed (ReadWrite, 0x05060000, 0x0003F000)          // surya:30066 GMU window
Memory32Fixed (ReadWrite, 0x0B290000, 0x0000FFFF)          // surya:30074 PDC
Memory32Fixed (ReadWrite, 0x0B490000, 0x00010000)          // surya:30078
Memory32Fixed (ReadWrite, 0x05090000, 0x00009000)          // surya:30082 GPUCC
Memory32Fixed (ReadWrite, 0x0508D000, 0x00001C00)          // surya:30086 RSCC
Memory32Fixed (ReadWrite, 0x0C200000, 0x0000FFFF)          // surya:30090
Memory32Fixed (ReadWrite, 0x0AA00000, 0x00200000)          // surya:30094
Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x000000CE }  // surya:30098
GpioIo (Shared, PullUp, 0x0000, 0x0000, IoRestrictionNone, "\\_SB.GIO0", 0x00, ResourceConsumer, , ) { 0x0021 }  // surya:30102
```

Merged9's own comment states the deferral (:1029-1032): "Only this
window/IRQ: other sister GPU0 windows/IRQs deferred. _DEP restored
above (GPUIMM lane); no GpioIo (sister pin 0x21 != A71 panel
TLMM11/10; deferred)." No MDP/DSI/DSS/DPU/PANEL/ADRENO/KGSL Device
scope exists in merged9 (GPUWIN §1 negatives carry over; GPU0 header
token grep this lane: `ADRENO` only in the MMU1 comment :399).

## 2. INF bind table (staged vendor INFs, live census)

Method (`logs/phase-gpu1-census.log`): all 110 `vendor/drivers/**/*.inf`
decoded (UTF-16LE BOM or ASCII), Models lines + `Class=` + token
counts extracted read-only. Tokens searched: `ACPI\QCOM143A`,
`VEN_QCOM&DEV_143A`, `QCOM149B`, `VEN_QCOM&DEV_1409`, `GMU`, `gmu`.

| ACPI device (merged9 HID) | INF hit | Verdict |
|---|---|---|
| GPU0 `QCOM143A` | `Drivers/Graphics/DXKM/qcdx7150.inf:102` `ACPI\QCOM143A` (plain), `:103` `ACPI\VEN_QCOM&DEV_143A`, `:107` `…&DEV_143A&SUBSYS_SEC07150` — the **only** `Class = Display` INF of 110 (`display_class_infs=[qcdx7150.inf]`) | **BIND** |
| IMM0/IMM1 `QCOM149B` | `Drivers/SOC/IOMMU/qciommu7150.inf:40` `ACPI\QCOM149B` plain | **BIND** |
| MMU0/MMU1 `QCOM1409` | `Drivers/SOC/SMMU/qcsmmu7150.inf:44,47` `ACPI\VEN_QCOM&DEV_1409&REV_0001` ×2 (no plain line) | **BIND (REV-qualified)** |
| MON0 (no `_HID`), panel/DSI | none | NEGATIVE by design (no HID to match; no panel INF in tree) |
| other 107 INFs | 0 hits for `143A`/`149B`/`1409` Models tokens | NEGATIVE |

INF hit count for the GPU stack: **3 INFs** (qcdx + qciommu + qcsmmu).
`gmu_token_hits_all_infs=0` (tokens `[GMU,gmu]`, decoded-text count):
no INF names a GMU device/firmware — GMU handling is inside the DXKM
driver binary (§3), not a separate INF.

## 3. Firmware/power (GMU/PIL)

Windows side (this tree, live):
- `qcdx7150.inf:262` `ServiceBinary = %13%\qcdxkm7150.sys`; `:60-61`
  CopyFiles payloads `qcvss7150.mbn = 0,,` and `qcdxkmsuc7150.mbn = 0,,`
  (also `:310-311` with `0x00004000` flags). Both files present in
  `Drivers/Graphics/DXKM/`: `qcdxkmsuc7150.mbn` 14272 B,
  `qcvss7150.mbn` 1159200 B, plus `qcdxkm7150.sys` 2875504 B,
  `qcdx7150.cat`, and DX11/DX12 user-mode DLLs (`qcdx11arm64xum7150.dll`,
  `qcdx12arm64xum7150.dll`, …) — full BSP driver package on disk.
- `qcdxkm7150.sys` strings: 20 `Gmu*` hits (`GmuPwrStart`,
  `GmuPwrRequestPowerOn`, `GmuPwrQueryGxPowerState`, `GmuPwrGxBwVote`,
  `GmuDCacheOp`, `GmuGateLock`, …) — DXKM powers/starts the GMU
  itself once resources are assigned; no separate GMU INF/firmware
  INF entry exists (`GMU` token hits = 0 above).
- PIL cross-check (PILWIN §4): `qcpilEXT7150.inf:47,57`
  `SubsystemLoad\GFXSUC` MemoryAlignment `0x1000` / MemoryReservation
  `0x5000` — PIL-side GFXSUC reservation context exists in-tree; no
  GFXSUC ACPI scope or Models line (PILWIN negative stands).
- Linux/hakios tree facts (context only, not Windows load path):
  `hakios-devices/a71/board.dts:188` `model = "Adreno 618"`,
  `:197-198` zap `a615_zap.mdt`/`a630_zap.b02`, `:201` `gmu-legacy`
  (a618_gmu.bin tried, then a630_gmu.bin);
  `proprietary-files.txt:14` `a630_gmu.bin, a630_sqe.fw, a630_zap.mbn
  (Adreno 618 GPU)`. Windows DXKM loads its `.mbn` set instead via
  INF CopyFiles above; equivalence of the two image sets is
  driver-internal and unproven on-device.

SM7150 GPU facts from tree dtsi (`/home/signalss/a71/hakios-devices/a71/soc.dtsi:196-206`,
live-tree values): `gpu = <0x05000000>` (kgsl-3d0), `gmu = <0x0506a000>`,
`gpucc = <0x05090000>`, `cx-misc = <0x0509e000>`, `rscc = <0x0508d000>`,
`smmu = <0x05040000>`, `pdc = <0x0b290000>`, `qfprom = <0x00780000>`;
`board.dts:189` `chip-id = <0x06010800>`. GPUIMM §3 (mainline/stock
dtsi quotes): `gpu@5000000` `qcom,adreno-618.0` reg `0x40000` SPI300,
`gmu@506a000`, `adreno_smmu iommu@5040000`, `mdss 0x0AE00000` SPI83.

## 4. Mu-Silicium GPU DXE / GOP presence

- No Adreno/GPU DXE driver in the A71 UEFI tree: `a71Pkg/Drivers/`
  contains only `A71KeysDxe/` and `DecompressDxe/` (live listing);
  grep of `a71.dsc`/`a71.fdf` for `Adreno|KGSL|GraphicsOutput` = 0
  driver hits (only the DisplayDxe MaxMode comment at `a71.dsc:101,105`).
- Boot GOP/display is the **stock DisplayDxe binary**:
  `USE_CUSTOM_DISPLAY_DRIVER = 1` (`a71.dsc:26`), binary at
  `Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi` (316K,
  DISPDXE §4: GUID `4138022F-06C7-4F79-9C94-7E33B511A4E7`) — XBL
  GOP drives the panel at boot; it does not accelerate Windows.
- FD16BUILD: merged9 AML byte-equal embedded in FD16 (sha
  `801873ca…`), descriptor count 89; no GPU DXE added by the FD stack
  (FD16BUILD-AUDIT grep for DisplayDxe/GraphicsOutput additions: none
  — the stack is timer/heap/xhci/dwc3 only). So Windows GPU
  acceleration depends entirely on the DXKM driver binding to GPU0
  (§2) once `_CRS` resources (§5 G1) are present.

## 5. GAP LIST (ranked) + minimal patch SPEC

- **G1 (top) — GPU0 `_CRS` missing KGSL/GMU windows (merged9 vs
  sister).** Static INF bind succeeds on plain `ACPI\QCOM143A`, but
  DXKM resource start has only the MDSS window: no KGSL
  `0x05000000` window, no GPU IRQ `0x14C`, no GMU/GPUCC/RSCC/PDC
  windows → expect driver start failure / no GPU device usable,
  display stays on stock-GOP/basicfb path. This is a named,
  copy-fixable ACPI gap, not a missing binary (§3 FOUND).
- **G2 — panel path unproven.** `GPU0._DOD {Zero}` stub + `MON0`
  `_ADR`-only; no DSI/MDSS-named ACPI device and no panel INF
  (GPUWIN §5). Windows modeset would come through DXKM over the
  MDSS window already in `_CRS`; on-device behaviour unknown.
- **G3 — staging completeness.** FD16/merged9 staging must include
  the full DXKM package (`.inf/.sys/.cat`, both `.mbn`, ARM64 UM
  DLLs) plus `qciommu7150`/`qcsmmu7150` `.sys` (GPUIMM §6: without
  IMM drivers the restored 10-target `_DEP` can stall GPU0 start).
- **G4 — `_HRV` inert mismatch.** GPU0 `_HRV 0x7C` vs qcdx REV lines
  `0D13`/`0912` (GPUWIN §3): plain/VEN/SUBSYS lines are the live
  matches; no action.
- **G5 — GMU firmware load unproven on-device.** DXKM-internal
  (`GmuPwr*` + 2 copied `.mbn`); PIL `GFXSUC` reservation present.
  No separate GMU INF/image token exists to stage; verify at first
  device test (Device Manager + driver load), not by tree edit.

### Patch SPEC (copy-based, merged10 — does not exist; spec only)

Checker-compatible style = merged9 GPU0 `_CRS` stanza shape
(`Memory32Fixed (ReadWrite, …)` + `Interrupt (ResourceConsumer,
Level, ActiveHigh, Exclusive, ,, )`, cf. merged9:1037-1038, and the
merged9 checker `RESULT PASS` gate). Copy-based: take the sister
surya GPU0 `_CRS` windows that are DT-traced for A71 (soc.dtsi
adreno block §3), insert into `\_SB.GPU0._CRS` `ABUF` **after** the
existing MDSS entry, sister-exact lengths:

```asl
Memory32Fixed (ReadWrite, 0x05000000, 0x0003F010)   // KGSL GPU (soc.dtsi gpu=0x05000000; sister len)
Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x0000014C }  // SPI300+32
Memory32Fixed (ReadWrite, 0x05060000, 0x0003F000)   // GMU window (covers gmu=0x0506a000)
Memory32Fixed (ReadWrite, 0x0B290000, 0x0000FFFF)   // PDC (soc.dtsi pdc=0x0b290000)
Memory32Fixed (ReadWrite, 0x05090000, 0x00009000)   // GPUCC (soc.dtsi gpucc=0x05090000)
Memory32Fixed (ReadWrite, 0x0508D000, 0x00001C00)   // RSCC (soc.dtsi rscc=0x0508d000)
```

Deliberately **omitted** until A71-traced (sister-only, per merged9
:1029-1032 deferral + GPU0 `_CRS ⊆ DT` checker rule): `0x088E0000`,
`0x0B490000`, `0x0C200000`, `0x0AA00000`, IRQ `0xCE`, `GpioIo` pin
`0x21`. No change to `_HID`/`_SUB`/`_HRV`/`_DEP`/`_DOD`, IMM/MMU
scopes, or any INF. Acceptance: merged10 checker rc0 (`RESULT PASS`)
+ harness GPU0 `_CRS` superset assert (§6) + iasl 0/0, then device
test (DXKM driver load / GMU power-up) — spec only here, no build.

## 6. Harness

`scripts/test-gpu1.py` (stdlib, `nice -n 10`): merged9 checker rc0
(`scripts/check-acpi.py` on `a71-merged9.dsl` → `RESULT PASS`) +
live GPU-token asserts matching this audit (GPU0 HID/`_SUB`/`_HRV`/
`_DEP` 10-target set, `_CRS` MDSS-only gap assert `0x05000000`
absent from GPU0 block, IMM0/IMM1 `QCOM149B`, MMU1 `0x05040000`;
vendor census: 110 INFs, Display-class == {qcdx7150.inf} only,
Models lines 143A plain/SEC + 149B + 1409-REV, `GMU` hits==0,
`.mbn` CopyFiles lines, DXKM dir binaries present). `--seed` flips
`QCOM143A→QCOM9999` in a tmp audit copy under `tmp/phase-gpu1/` →
must FAIL rc1 (run pre-cleanup). Post-cleanup default run prints
`PASS` with scratch absent. Logs: `logs/phase-gpu1-census.log`,
`logs/phase-gpu1-merged9-checker.log`,
`logs/phase-gpu1-harness-seed.log`, `logs/phase-gpu1-harness.log`.
