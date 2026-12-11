# UKEFIX audit — UKE SM7150 wiring (INF / BCR-GDSC / TLMM119, host-only)

Lane UKEFIX. Scratch `tmp/phase-ukefix/` only (clone deleted at lane end,
verified absent). No device touched. **No Windows build performed or
claimed: no MSVC/WDK on this Linux host.** Deliverables:
`patches/uke-wiring-fix.patch`, `scripts/test-ukefix.py`, this file,
`logs/phase-ukefix-*.log`. Stacking order (fresh clone
`MuxYang/uke-woa-repository@7051f4a6b0376fd01fc9b2f9d90ec65c7d826060`):
port1 → port2 → wiring, each `git apply --check` + `git apply` rc=0
(`logs/phase-ukefix-apply.log`; combined `git diff --stat` 7 files
+504/−40). Wiring patch alone: 3 files +25/−10.

## Per-item verdicts

| Item | Verdict | Evidence |
|---|---|---|
| INF SUBSYS_SEC07150 | **POSITIVE** | 2 model lines added, plain retained (`uke_ufs.inf:32-35` patched) |
| INF REV_0001 line | **POSITIVE (line added) / match unproven** | format proven; UFS0 has no `_HRV` (see below) |
| BCR 0x77000 / GDSC 0x77004 | **NEGATIVE** (comment-only) | unreachable + wrong-address poke; defines stay unused |
| TLMM119 pulse | **NEGATIVE** (comment-only) | no StorPort-reachable GPIO path; stub stays `return FALSE` |

Items wired: **1 of 3** (INF). BCR/GDSC and TLMM119 deliberately not
fake-wired: both writes would be unproven or wrong-address on this
driver as-is. Details below with the Windows-side test that could
prove each.

## 1. INF — POSITIVE

Patched `drivers/uke-ufs/uke_ufs.inf:32-35` (`[UkeUfsModels...]`):

```
%UkeUfs.DeviceDesc% = UkeUfs_Inst, ACPI\UKE0001
%UkeUfs.DeviceDesc% = UkeUfs_Inst, ACPI\QCOM24A5
%UkeUfs.DeviceDesc% = UkeUfs_Inst, ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150
%UkeUfs.DeviceDesc% = UkeUfs_Inst, ACPI\VEN_QCOM&DEV_24A5&REV_0001
```

Pattern provenance (real Moorea BSP INFs, local clone
`tmp/phase-drivers2/moorea-pristine/`, UTF-16LE; quoted verbatim):

- SUBSYS form: `Drivers/Graphics/DXKM/qcdx7150.inf:106`
  `%QC_Device% = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDP07150`
  (also `Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf:44`
  `ACPI\VEN_QCOM&DEV_1471&SUBSYS_IDP07150`).
- REV form: `qcdx7150.inf:104-105`
  `ACPI\VEN_QCOM&DEV_143A&REV_0D13` / `&REV_0912`; exact `REV_0001` token:
  `Drivers/SOC/SMMU/qcsmmu7150.inf:44,47`
  `%SMMU.DeviceDesc% = SMMU_Device_7150[_TI], ACPI\VEN_QCOM&DEV_1409&REV_0001`.
- Sister rule from `qcdx7150.inf:102-107`: plain `ACPI\QCOM143A`, then
  `VEN_…&REV_…` lines, then `VEN_…&SUBSYS_…` lines — **separate** lines
  per qualifier. Combined `&SUBSYS_…&REV_…` in one hardware ID: **0 hits**
  in the whole Moorea tree (72 SUBSYS lines, 4 REV lines, 0 both), so no
  combined line was invented; plain `ACPI\QCOM24A5` + `ACPI\UKE0001` kept.

Our `_SUB`/`_HRV` facts (`acpi/merged7/a71-merged7.dsl`): PSUB
`Name (PSUB, "SEC07150")` (:35); UFS0 (:429-457) has
`Alias (\_SB.PSUB, _SUB)` (:433) so the SUBSYS hardware ID is sourced,
but **no `_HRV`** in UFS0 — unlike MMU0 (`Name (_HRV, 0x0001)` :304),
whose Moorea INF is REV_0001-only. So the added `&REV_0001` line has a
proven format but an unproven match for UFS0 (inert if Windows does not
generate it); harmless either way. Windows-side proof: on device,
enumerate UFS0 hardware IDs (Device Manager / PnP property) and confirm
which of the 4 model lines rank/match; if `REV_0001` never appears,
drop that line or add `_HRV 0x0001` to UFS0 in the DSDT lane (not here).

## 2. BCR/GDSC (0x77000/0x77004) — NEGATIVE

Call chain that exists today (patched tree): device start
`UkeUfsInitController` callers `uke_ufs_storport.c:482,625,629,638,1232`
→ def `uke_ufs_hwinit.c:880` → pre-V4 `UkeUfsSm7150PhyPowerUp` call
`:935` (guard `HwMajor<4 && MmioLength>=UFS_SM7150_PHY_END_OFF`) → def
`:764`, which already does the HC-side PHY soft-reset assert/deassert
(CFG1 bit1, `:770-783`) around the 63-entry calibrate. The GCC part has
**no caller**: defines only, `uke_ufs_hw.h:136-137` (patched numbering).

Why not wired (proven wrong, not just unproven): one mapping only —
`uke_ufs_storport.c:26-38` maps the first MMIO range ≥0x3000 into the
sole `MmioBase/MmioLength` (`uke_ufs.h:95-96`); UFS0 `_CRS` is
0x1D84000 len 0x14000 (merged7:440). `UkeUfsRegWrite` is unchecked
`MmioBase+Offset` (`uke_ufs.h:141`), so `RegWrite(0x77000)` would hit
physical **0x1DFB000**, not GCC `0x0177000` (GCC base 0x100000 +
0x77000, `uke_ufs_hw.h:130-137` comments say so themselves). No GCC
`_CRS` resource, second mapped base, or BCR/GDSC bit/poll sequence
exists in the tree (header carries offsets only). Writing it would be a
wrong-peripheral poke past the BAR.

Windows-side test that would prove wiring: (a) DSDT lane adds a GCC
`Memory32Fixed` resource (0x0177000) to UFS0 `_CRS`; (b) driver gains a
second mapped base in `UkeUfsMapRange` + extension field; (c) BCR
assert/deassert + GDSC-on sequence sourced bit-for-bit from
gcc-sm7150/mainline (not in this tree today) inserted at the head of
`UkeUfsSm7150PhyPowerUp` (`hwinit.c:764`); then on a Windows ARM64
build + A71 unit: PCS-ready poll (`hwinit.c:789-796`) passes from a
UFSDxe state with PHY clocks/GDSC initially off. Until (a)+(b) exist,
NEGATIVE stands. Patch adds this as `UKEFIX NEGATIVE` comment at
`uke_ufs_hw.h:132-135`; no code change.

## 3. TLMM119 reset pulse — NEGATIVE

Call chain: `UkeUfsInitController` (`hwinit.c:880`) → pre-V4
`(VOID)UkeUfsSm7150DeviceResetPulse(Ext);` `:1052` → stub def `:875`,
body `:877` `return FALSE;` (result discarded; QUERY DEVICE_INIT path
`UkeUfsWaitNopAndDeviceInit` retained right after). Constants:
`uke_ufs_hw.h:145` pin 119, pulse 10/15 µs (:146-147).

ACPI side is **now present** (port2's "no GpioIo" comment was written
against perfect3): merged7 UFS0 `_CRS` has `GpioIo(…, "\\_SB.GIO0", …)
{ 119 }` (:446-448) and `_DEP {PEP0, GIO0}` (:431). Driver side is what
is missing, proven three ways in-tree:

1. Framework: uke-ufs is a StorPort miniport — `DriverEntry` →
   `StorPortInitialize` (`uke_ufs_storport.c:1273`), no `WDFDEVICE`,
   no GPIO handle field in `UKE_UFS_EXTENSION` (`uke_ufs.h:94-134`),
   and `UkeUfsMapRange` (`storport.c:24-41`) only consumes MMIO ranges.
2. In-repo GPIO clients are KMDF only: `drivers/uke-kbd/src/uke_kbd.c`
   (`WdfIoTargetSendIoctlSynchronously(…, IOCTL_GPIO_WRITE_PINS …)`
   :491, target opened from a WDFDEVICE :3122-3123), uke-hall
   `IOCTL_GPIO_READ_PINS` :535, uke-gpio is the GPIO_CLX *controller*.
   None of that is reachable from a StorPort miniport context.
3. Import invariant: `drivers/uke-ufs/build.py:117`
   `assert imported_dlls == ['storport.sys']` (boot/dump compliance,
   :106) — a KMDF/GPIO-client path would break it by construction.

Delay primitive exists and is quoted: `StorPortStallExecution`
(`uke_ufs_hwinit.c:11` in `UkeUfsDelayMs`; also `:772,783` PHY reset
stalls) — a 10–15 µs pulse delay is trivial (`StorPortStallExecution(15u)`
≤ `UFS_SM7150_DEVICE_RESET_PULSE_MAX_US`), but there is nothing safe
for it to toggle: no pin handle, no TLMM MMIO resource/offsets in tree.

Windows-side test that would prove a pulse: a StorPort-reachable
mechanism demonstrated in a Windows ARM64 build — e.g. TLMM MMIO added
to UFS0 `_CRS` + second mapping + sourced SM7150 pinctrl register
sequence (assert ACTIVE_LOW 10–15 µs via `StorPortStallExecution`,
deassert, then DEVICE_INIT succeeds on a unit that fails without the
pulse), or a KMDF companion with the import invariant re-justified for
boot/dump. Patch updates the stale comments (`uke_ufs_hw.h:141-144`,
stub `hwinit.c:864-873`, callsite :1047-1050); stub body unchanged.

## Harness

`python3 scripts/test-ukefix.py` (stdlib):

- Live (clone present): `logs/phase-ukefix-harness.log` → **PASS 26/26**
  (INF added-line tokens, BCR/GDSC defines + NEGATIVE comments, no
  GCC RegWrite, TLMM stub/callsite, no GPIO send; live call chains
  InitController→PhyPowerUp/DeviceResetPulse, unchecked RegWrite,
  StorPortInitialize-only, build.py import assert, KMDF precedent in
  uke-kbd, merged7 UFS0 block).
- Seed (`--seed`, drops the added `+SUBSYS_SEC07150` INF line in a tmp
  copy = revert-one-hunk): `logs/phase-ukefix-seed.log` → **FAIL 12/13,
  exit 1** (`INF-added-SUBSYS_SEC07150` only).
- Post-cleanup static (clone deleted; patch-text tokens only, mode
  stated in output): `logs/phase-ukefix-static.log` → **PASS 13/13**.

Recreate scratch (deleted at lane end, verified absent):
```sh
mkdir -p tmp/phase-ukefix
git clone --depth 1 https://github.com/MuxYang/uke-woa-repository tmp/phase-ukefix/uke
git -C tmp/phase-ukefix/uke checkout 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
git -C tmp/phase-ukefix/uke apply $PWD/patches/uke-ufs-sm7150-port.patch
git -C tmp/phase-ukefix/uke apply $PWD/patches/uke-ufs-sm7150-port2.patch
git -C tmp/phase-ukefix/uke apply $PWD/patches/uke-wiring-fix.patch
```
