# UFS0/SDC2 Windows driver binding — evidence audit (host-only)

Lane BC. Scratch `tmp/phase-storage/` only (clones removed at lane end;
recreate commands below). No device touched. `acpi/perfect2/a71-perfect2.dsl`,
all other DSL/fragments and `scripts/stage-drivers.py` untouched.
Deliverables: this file, `acpi/extra-storage.dsl` (positive for SDC2 only),
`scripts/test-storage-acpi.py`, `logs/phase-storage-*.log`.

## Verdicts

| Device | HID (perfect2) | Verdict | Binding artifact |
|---|---|---|---|
| UFS0 | `QCOM24A5` (perfect2:407-429) | **INF-FOUND-`uke_ufs.inf`** | `MuxYang/uke-woa-repository@7051f4a`, `drivers/uke-ufs/uke_ufs.inf:33` binds `ACPI\QCOM24A5`; real StorPort miniport source (~3908 lines). **SM7675-targeted** (SYS1CLK_1US=403 SM7675 constant, INF `NumLanes=2`, `ReadOnlyMode=1` default) — SM7150 port unproven |
| SDC2 | `QCOM2466` (perfect2:432-456) | **INBOX-EVIDENCED-`PNP0D40`/sdhc** (via fragment `_CID`) | No INF binds `ACPI\QCOM2466` anywhere found. Microsoft Learn documents the inbox SDA-standard SDHC driver contract requiring `_CID PNP0D40`; sample INF models `ACPI\PNP0D40`. perfect2 lacked `_CID`, so inbox could not match until the fragment adds it. Generic-driver tolerance of MSM SDCC clocks/registers: unproven, needs device test |

Prior state (DRIVERS-AUDIT gap audit): both `BSP-INF-missing-proven`
(0/109 INFs), inbox UNKNOWN. This lane keeps the BSP finding and adds:
a found non-BSP UFS INF, and a doc-proven inbox path for SDC2.

## Search log (repo + commit + query each)

| # | Source @ commit | Query / method | Result |
|---|---|---|---|
| 1 | `Project-Aloha/windows_silicon_qcom_moorea@3a2f39bc612f648c1e12c6dfa38821229b0e95c7` (clone `tmp/phase-storage/moorea`) | Decoded-UTF16 grep of all 109 INFs: `QCOM24A5, 24A5, QCOM2466, 2466, ufshc, UFSHCI, sdhci, SDHC, storahci, stornvme, UASP, usbstor, storufs, UfsD, inbox, DEV_24A5, DEV_2466`; all-766-files grep; INF `Class=` census; filename scan | **All zero in INFs.** `ufshc`/`sdhci` only in `docs/DTs/*.dts.filled.txt` (22/12 files); `docs/NTDBG.md:8` "Windows installed on the UFS" names no driver; `docs/SMMU.md:7` UFS0 SMMU row only. No storage-class INF (Class census: System/Extension/Net/USB/... no SCSIAdapter/storage). Only `ACPI\QCOM2*` hits are cellular comments (`QCOM24F1`, `QCOM2072`) |
| 2 | `gh search code "QCOM24A5"` | GitHub code search, limit 20 | Linux/BSD/ASL only (`ufs-qcom.c`, FreeBSD `ufshci_acpi.c` "Snapdragon X Elite UFS HC", edk2 `ufs.asl`). No Windows INF |
| 3 | `gh search code "QCOM24A5" --extension inf` | GitHub code search | **1 hit:** `MuxYang/uke-woa-repository:drivers/uke-ufs/uke_ufs.inf:33` `ACPI\QCOM24A5` → cloned (row 4) |
| 4 | `MuxYang/uke-woa-repository@7051f4a6b0376fd01fc9b2f9d90ec65c7d826060` | Shallow clone; all 28 INFs scanned for `ACPI\` binds; `uke-ufs/src` sized | `uke_ufs.inf` (Class SCSIAdapter, boot-start, `drivers/uke-ufs/uke_ufs.inf:31-33`) binds `ACPI\UKE0001` + `ACPI\QCOM24A5`. Source: `uke_ufs_storport.c` 1274 + `uke_ufs_hwinit.c` 1211 + codec/hw headers ≈3908 lines — real miniport, README claims Pad 7 (SM7675) live-verified. SM7675 constants: `UFS_SM7675_SYS1CLK_1US_VAL 403` (`uke_ufs_hw.h:47`), hwinit `:684-685`. **No SDC2/sdhci driver in repo** (0 hits) |
| 5 | `gh search code "QCOM2466"` + `--extension inf` | GitHub code search | ASL only (`sdc.asl` edk2 ports). `extension:inf` = **0 hits** — no Windows INF binds SDC2 HID |
| 6 | `gh search code` combined: `QCOM24A5 windows`, `2466 ufshc`, `sdhci-msm windows`, `ufshc windows arm`, `UFSHCI inf`, `sdhci windows arm64`, `QCOM24A5 inf`, `QCOM2466 inf` | GitHub code search | All empty (extension:inf re-run for `sdhci`/`ufshc`: only UEFI DXE INFs + LiberNT, row 9) |
| 7 | `WOA-Project/windows_silicon_qcom_rennell@b9b9f48a86544389a3711c7ebd45b400b131203a` | Shallow clone (Renegade sister-SoC BSP, SM720G/surya) | Shell repo only (README/docs, 228K): **0 INFs**. No evidence either way |
| 8 | `Cristiano1103/sm7150-sweet@7d53df4a0797d14274b2176092bea2d718b4d04b` (SM7150, boots Win11 ARM64 desktop, "Internal storage — UFS" works) | Clone; DSDT + driver-pack docs inspect | DSDT `F11/AcpiTables/DSDT.dsl:52-84`: UFS0 `QCOM24A5` + `_CID "ACPIQCOM24A5"` + `_STA 0x0F`; **SDC2 absent**. README: Windows drivers = companion pack `sm7150-sweet-drivers` injected via DISM (clone → **404**, not public); docs list pack contents (PMIC/SPMI/Type-C/WLAN/buttons/BT/USB/sensors, 82 INFs) with no storage INF named. Circumstantial only — no inbox driver named, verdict not upgraded on this |
| 9 | `LiberNT/LiberNT` (via `gh search code "sdhci" --extension inf`) | `gh api` contents fetch | `drivers/storage/miniport/sdhc/sdhc_reg.inf` = registry fragment only, no Models; `sdbus.inf` binds FDT IDs (`brcm_bcm2835-sdhci`...). No ACPI QCOM2466/PNP0D40 bind |
| 10 | Microsoft Learn (webfetch, 2025-07-18) | "Features Supported by StorUFS" + "Other ACPI Namespace Objects" + "Device Management Namespace Objects" | **StorUFS:** "`storufs.sys` is the system-supplied storage miniport driver... available starting in Windows 10"; features include "Boot from UFS". **No statement that its INF binds `ACPI\QCOM24A5`** — inbox-for-this-HID unproven. **SD:** "Windows includes an inbox driver for SDA-standard host controller hardware"; required objects: vendor `_HID`, `_UID`, **`_CID PNP0D40`**, `_CRS` (mem + wake-capable IRQ + GpioInt card-detect ...). PNP table: `PNP0D40 = SDA standard-compliant SD host controller`. No UFS `_CID` exists in the MS table |
| 11 | `microsoft/Windows-driver-samples` `sd/miniport/sdhc/sdhc.inx` (via `gh api`) | Models section fetch | `:33 %ACPI\PNP0D40.DeviceDesc%=SDHost, ACPI\PNP0D40` (Class=SDHost) — inbox/sample SDHC INF binds the `_CID`, confirming the match path |
| 12 | Web search | `Windows 11 ARM64 Snapdragon UFS inbox QCOM24A5`; `QCOM2466 sdhci-msm Windows INF`; `storufs.sys INF hardware ID`; `sdhci.sys inbox ACPI` | No additional INF repo. MS Q&A: Snapdragon X boots stock ISO, older Snapdragon needs OEM drivers injected — consistent with vendor-INF expectation for QCOM24A5-class HIDs |

## Sister HID comparison (Silicium-ACPI @d95abf48088db3ee186d9c218d924fdfecd0673d)

| Device | perfect2 | surya `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` | a52q `Platforms/Samsung/a52q/Decompiled/DSDT.dsl` | sweet (SM7150) |
|---|---|---|---|---|
| UFS0 `_HID` | `QCOM24A5` :410 | `QCOM24A5` :110 | `QCOM24A5` :150 | `QCOM24A5` :59 |
| UFS0 `_CID`/`_DSM`/`_DMA` | none | none | none | `_CID ACPIQCOM24A5`; no `_DSM` |
| SDC2 `_HID` | `QCOM2466` :435 | `QCOM2466` :206 | `QCOM2466` :242 | absent |
| SDC2 `_CID`/`_DSM`/`_DMA` | none | none | none | — |

Sister `_CRS` notes: surya/a52q UFS0 identical to perfect2 (mem `0x1D84000+0x14000`, IRQ `0x129`=297). SDC2 sisters carry only IRQ `0xEC` (236) + their own GpioInt/GpioIo pins; perfect2 keeps A71-traced 236+254+TLMM88 (USB-SDC-AUDIT). No sister `_DSM`, `_DMA` or GRT/storage-method on UFS0/SDC2 to transfer (full-block scan, harness `sister-hids`). Sweet's UFS0 `_CID ACPIQCOM24A5` has no known INF match (uke binds the HID directly) — not copied.

## Fragment (`acpi/extra-storage.dsl`) — positive, SDC2 only

`Scope (\_SB.SDC2) { Name (_CID, "PNP0D40") }` — the one doc-proven
inbox requirement missing from perfect2 (row 10/11 evidence). UFS0 gets
nothing: no sister `_DSM`, no documented UFS `_CID`, and the found INF
binds the existing `_HID`. MS-doc `_CRS` deviations deliberately **not**
changed here (SDC2 IRQs `Exclusive` vs doc's wake-capable wording;
sister-identical) — recorded, needs device-test judgment, not invention.

## Boot consequence (severity)

- **UFS0 — gating/blocker.** Windows is installed on UFS (GPT on the
  boot device; Moorea `docs/NTDBG.md:8`, project GPT plan). With no
  driver binding `QCOM24A5` at boot-start, the boot manager cannot open
  the boot disk → no Windows load (`INACCESSIBLE_BOOT_DEVICE` class
  failure). UEFI UFSDxe alone does not boot Windows. Severity: **critical**.
- **SDC2 — none for boot.** microSD is removable secondary storage.
  No SDC2 driver = no card access only. Severity: **low (boot-irrelevant)**.

## Exact missing artifacts (if negative paths bite)

- UFS0: an SM7150-applicable UFS miniport. `uke_ufs.inf` binds but its
  driver bakes SM7675 hwinit (`SYS1CLK_1US=403`) and INF params
  (`NumLanes=2` vs A71 UFS 2.1 ×1-lane HS-G3, `ReadOnlyMode=1` blocks
  writes). Either port/retune that source for SM7150, or prove from a
  Win11-ARM64 ISO driver store that `storufs.inf` models `QCOM24A5`
  (ISO absent in this lane — not claimed).
- SDC2: device test that inbox `sdhc.sys` (via `_CID PNP0D40`) drives
  MSM SDCC (v5 core/HC register split, RPMH clocks). No vendor INF
  fallback exists in any searched corpus.

## Harness

`python3 scripts/test-storage-acpi.py` (stdlib; PON-harness pattern):
LIVE mode rescans clones under `tmp/phase-storage/` (Moorea 109 INFs
decoded, uke binds, sister/sweet DSDT HIDs); post-cleanup mode prints
`RECORDED-FALLBACK` and asserts recorded counts. Asserts perfect2 HIDs,
Moorea zero-binds, uke `QCOM24A5`-only bind, sister HID/`_DSM` state,
fragment positive-mode (`PNP0D40` doc-proven set, no invented ID),
merged-temp iasl 0 errors + duplicates 0 (namespace-wide incl. Scope).

- Live: `logs/phase-storage-harness.log` → **RESULT PASS** (11/11, exit 0; iasl base/merged 0 errors 0 warnings).
- Seed: `logs/phase-storage-seed.log` → invented `QCOM9999` → `FAIL frag-bind` + duplicate `_HID` + iasl error → **RESULT FAIL** (exit 1), as required.
- Post-cleanup: `logs/phase-storage-harness-postcleanup.log` (RECORDED-FALLBACK mode).

Recreate scratch:

```sh
mkdir -p tmp/phase-storage
git clone --depth 1 https://github.com/Project-Aloha/windows_silicon_qcom_moorea tmp/phase-storage/moorea
git -C tmp/phase-storage/moorea checkout 3a2f39bc612f648c1e12c6dfa38821229b0e95c7
git clone --depth 1 https://github.com/Project-Silicium/Silicium-ACPI tmp/phase-storage/Silicium-ACPI
git -C tmp/phase-storage/Silicium-ACPI checkout d95abf48088db3ee186d9c218d924fdfecd0673d
git clone --depth 1 https://github.com/MuxYang/uke-woa-repository tmp/phase-storage/uke-woa   # @7051f4a
git clone --depth 1 https://github.com/Cristiano1103/sm7150-sweet tmp/phase-storage/sm7150-sweet  # @7d53df4
```
