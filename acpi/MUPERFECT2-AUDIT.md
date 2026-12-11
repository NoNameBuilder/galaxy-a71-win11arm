# Mu-Silicium perfection audit 2 — FD10 vs pristine hakios a71Pkg + surya (lane MUPERFECT2)
Host-only, no device, no FD build. Mu tree `/home/signalss/a71/uefi` READ-ONLY.
FD10 snapshot copied at lane start from `tmp/phase-fd10/uefi` to
`tmp/phase-muperfect2/` (deleted at lane end; harness rebuilds its mirror
from pristine on demand). Surya = `Platforms/Xiaomi/suryaPkg` in same tree
(no `tmp/reference` present). Live FD parse: `out/SILICIUM_UEFI-windows{9,10}.fd`
(test-fd9 LZMA/FFS method, adapted read-only).

Canonical counts (harness re-parse must match): FD10-present=81 FD9-present=82 FD9-only=1 FD10-only=0 NEW-DEFECTS=0 SURYA-ONLY-NORM=1

## 1. Module delta

### 1a. FD10 vs pristine hakios a71Pkg (DSC/FDF/Inc, source delta)

| Change | Module / line | Reason (our stack) | Verdict |
|---|---|---|---|
| ADD | `a71/AcpiTables.inf` DSC component + FDF `RuleOverride = ACPITABLE` | `a71pkg-windows-acpi` | Required: Windows ACPI (Moorea tables + merged DSDT) |
| ADD | `MdeModulePkg/Universal/Acpi/AcpiTableDxe`, `AcpiPlatformDxe` FDF INF (were commented) | `a71pkg-windows-acpi` | Required: installs ACPI tables |
| ADD | UiApp: `DXE.inc` INF + `SiliciumPkg.dsc.inc` component | `a71pkg-xhci-input` (last Mu patch, FD10 script step 10) | Packaged, present in FD9+FD10 FV; inert-unreachable (no BDS launcher hook, known residual) |
| REMOVE | HakiShim: DSC `[Components]` + FDF INF | `a71pkg-windows-acpi` | Correct: Darwin/XNU loader, not Windows |
| REMOVE-OVERRIDE | `SerialPortLib\|a71Pkg/.../SecLogSerialPortLib.inf` DSC line | `a71pkg-windows-acpi` | Correct: sister default applies; see §2 leftover |
| REMOVE-OVERRIDE | `DeviceBootManagerLib\|a71Pkg/...` DSC line | `a71pkg-windows-acpi` | Correct: chain falls to `QcomPkg/Library/PlatformBootManagerLib` = surya chain (MUPERFECT §2) |
| COMMENT-ONLY | DisplayReEnabler omission comments in `DXE.inc`/`APRIORI.inc` | `a71pkg-fv-trim-fix` (DG) | Zero INF lines; FV unchanged by this patch |
| (no INF delta) | `DXE.inc` 75→76 INF, `APRIORI.inc` 72→72, `RAW.inc` identical | — | Only UiApp added in DXE.inc; no APRIORI change (UiApp is APPLICATION) |

FD10 packaged INF paths (DXE+APRIORI+FDF, unique): 82 (+ AcpiTables RuleOverride = 83 lines).
FD10 FVMAIN-present: 81 GUIDs (82−SimpleFbDxe `!else` branch, USE_CUSTOM=1 at `a71.dsc:26`,+AcpiTables;
Sec GUID is in raw FD ×1 outside FVMAIN_COMPACT blob). All 81 verified by live FD10 FFS scan.

### 1b. FD9 → FD10 (live FD binary delta)

| Module | GUID | FD9 FFS | FD10 FFS | Note |
|---|---|---|---|---|
| DisplayReEnablerDxe | `BB137A47-96F3-4A7B-BFA3-BDBFF9678076` | 1 @0x4541c8, 72288 B, raw blob ×2 | **0, raw blob ×0** | fv-trim (FD9) → fv-trim-fix (FD10), DG INERT-BLOAT |
| UiApp | `462CAA21-7614-4503-836E-8AB6F4662331` | 1 @0x6083f0, 136288 B | 1 @0x5f6980, 136288 B | identical size |
| HakiShim | `64478724-56DA-44F8-A2D8-0ADCE48D4F4D` | 0, raw ×0 | 0, raw ×0 | absent both |
| XhciDxe (stock GUID) | `B7F50E91-A759-412C-ADE4-DCD03E7F7C28` | 0 | 0 | pair absent both |
| XhciPciEmulationDxe | `BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1` | 0 | 0 | pair absent both |
| AcpiTables / AcpiTableDxe / AcpiPlatformDxe | `7E374E25…` / `9622E42C…` / `CB933912…` | 1 each | 1 each | unchanged set |
| A71KeysDxe / BdsDxe | `6F2A4C11…` / `6D33944A…` | 1 each | 1 each | unchanged |

FD10-present=81, FD9-present=82, FD9-only=1 (DisplayReEnablerDxe), FD10-only=0.
Other FD10 change vs FD9 is non-module: `memmap-heap-fix` (`DXE Heap Upper`→`DXE Heap`, FD10-REPORT).

**DisplayReEnablerDxe absent in FD10 binary: CONFIRMED** (FFS-filtered 0, raw GUID bytes in blob 0, raw FD scan 0 in harness; DSC still builds it via `QcomPkg.dsc.inc` but FDF does not package it — build-tree `.efi` ≠ FV).

### 1c. FD10 vs surya (normalized `Binaries/<board>/`→`Binaries/X/`, DXE+APRIORI sets)

Counts: FD10 norm=76, pristine a71 norm=75, surya norm=73.
Surya-norm not in FD10: **1** — `QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf` (intentional DG drop, §1b).
FD10-norm not in surya: 4 — `PILDxe` (surya comments it out, `surya DXE.inc:91`), `Vib`, `UiApp` (our xhci-input add), `A71KeysDxe` (a71 phone-keys, no surya equivalent).
No other surya module is missing from a71.

### 1d. Darwin leftovers remaining in FD10 tree — verdicts

| Leftover | Evidence in FD10 copy | In FD binary? | Verdict |
|---|---|---|---|
| HakiShim source (`Application/HakiShim/`) | 0 active refs in `a71.dsc`/`a71.fdf` (comments only); removed DSC+FDF | No (GUID raw ×0) | **Inert source residue.** Not built/packaged. |
| `SecLogSerialPortLib` source | DSC override removed (comment only); source dir unreferenced | No (not packaged) | **Inert**, except PcdDebugPrintErrorLevel value remains — §2, logging only. |
| a71 `DeviceBootManagerLib` source | DSC override removed; effective = QcomPkg lib (surya chain) | n/a (library, would be in BdsDxe) | **Inert source.** Sister behavior restored (MUPERFECT §2: 0 diffs post-windows-acpi). |
| `BootShim.S` XNUP payload copy to 0xF0000000 + sec_log marker (`BootShim.S:34-66,71-101`) | Shared file both boards; size guard (==8 or >0x04000000 → `_NoPayload`); sec_log write guarded by magic check | n/a (pre-FD stub) | **Inert for Windows.** `pack-bootimg` appends FD+DTB, no XNUP container, so guard skips copy. Pre-existing shared residue (MUPERFECT §3), not a71-vs-surya diff. |
| `RawFiles/uefipil.cfg` comment re HakiShim | `[AUTO]` empty; comment only; `RAW.inc` identical pristine↔FD10 | cfg packaged as RAW, no load | **Inert comment.** |
| `.orig` files in FD10 tree copy (`a71.dsc.orig`, `DXE.inc.orig`, `MemoryMapLib.c.orig`) | patch residue in build copy only | No (not INF-packaged) | **Inert build-tree residue.** Harness mirror from pristine has none. |
| A71KeysDxe UniXNU comments/copyright | Code adapted (VolUp/Dn/Power→SCAN_UP/DOWN/CR) | Yes, present §1b | **Not leftover functionally** — provides BDS input; keep. |

No boot-relevant Darwin leftover found. No patch hunk justified for any row above.

## 2. PCD check (FD10 `a71.dsc` vs surya/Mu defaults)

Plat-level active overrides: FD10=17 entries, pristine=17, surya=12. FD10−pristine: −2 synced, +2 GIC.
Effective resolution = `.dec`/shared `.dsc.inc` defaults overridden by plat (MUPERFECT chain).

| PCD | FD10 effective | Source | Surya effective | Verdict |
|---|---|---|---|---|
| `gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut` | **3** | no plat override (comment cites `\|3`); `SiliciumPkg.dsc.inc:89` `\|3` | 3 (same inc) | **Synced** by `a71pkg-mu-sister-sync`. Was pristine `\|0` (HakiShim instant boot). |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad` | **TRUE** | no plat override (comment cites `\|TRUE`); `MdeModulePkg.dec:1366` `\|TRUE` | TRUE (dec default) | **Synced** by mu-sister-sync. Was pristine `\|FALSE` (HakiOS loader @0xA1000000). |
| `gArmTokenSpaceGuid.PcdArmArchTimerVirtIntrNum` | **19** | `a71.dsc:73` (gic-timer-fix) | unset (generic dec 27) | A71-correct (SM7150 DT/GIC, GIC-AUDIT). Not a sister-sync target. |
| `gArmTokenSpaceGuid.PcdArmArchTimerHypIntrNum` | **16** | `a71.dsc:74` (gic-timer-fix) | unset (generic dec 26) | A71-correct, same. Sec=17/Intr=18 shared Moorea inc both boards. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution` | 4096 | `a71.dsc:127` | 0 (Silicium inc) | A71-REQUIRED (MUPERFECT): stock DisplayDxe QueryMode pin; syncing to 0 reintroduces hang loop. Keep. |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution` | 1080 | `a71.dsc:128` | 0 | A71-REQUIRED, companion pin. Keep. |
| `gEfiMdePkgTokenSpaceGuid.PcdDebugPrintErrorLevel` | `0x80000040` | `a71.dsc:43` (pristine hakios) | `0x8007EE0F` (Silicium inc) | **DARWIN-LEFTOVER, logging only** (MUPERFECT §1, CO row 8 rejects sync). No boot-path case proven. **Not patched** in perfect2. |
| SMBIOS ×5 (`Manufacturer/Model/BoardModel/RetailModel/RetailSku`) | Samsung / Galaxy A71 / SM-A715F / a71 / SM-A715F (`a71.dsc:90-94`) | plat | Xiaomi / POCO X3 NFC / J20CG / surya / M2007J20CG | A71-REQUIRED board identity. Keep. |
| SOC processor strings (`PcdSmbiosProcessorModel/PartNumber`) | SM7150-AA strings (shared `MooreaPkg.dsc.inc`, SOC_TYPE=0) | shared inc | SM7150-AC (SOC_TYPE=2) | A71-REQUIRED. Keep. |

All other plat PCDs identical to surya (MUPERFECT 69-PCD table: 57 BENIGN + 9 A71-REQUIRED incl. above + 2 SURYA-SYNC now synced + 1 DARWIN-LEFTOVER above = accounting closed).
**No other wrong-vs-sister PCD in FD10 copy.** Net post-FD10 differing set = A71-REQUIRED (9) + GIC (2, board-correct) + DebugPrint leftover (1, logging-only).

## 3. DWC3-host patch dry-run against FD10 tree

Target correction: `patches/a71pkg-dwc3-host.patch` hunks touch
`Platforms/Samsung/a71Pkg/Include/DXE.inc` + `APRIORI.inc` (FDF-included files), **not** `a71.dsc`/`a71.fdf` directly.

- Command: `patch --dry-run -p1 -d <FD10-copy-tree> -i <abs>/patches/a71pkg-dwc3-host.patch`
- **rc=0.** DXE.inc Hunk #1 succeeded at 84 (offset 2 lines — UiApp block added above BdsDxe region shifts lines, anchor intact); APRIORI.inc Hunk #1 clean at 67. 2 hunks, +4 INF lines after `UsbfnDwc3Dxe`, before `UsbBusDxe`.
- Real apply on same copy also rc0; resulting lines: DXE.inc:87-88, APRIORI.inc:70-71 (XhciPciEmulationDxe + XhciDxe, `Binaries/a71/…` paths).
- Same patch also rc0 on pristine copy (no offset) — anchors disjoint from fv-trim-fix and xhci-input.
- **FD11 stacking position: immediately after `a71pkg-xhci-input.patch`** (last Mu patch in FD10 script), per DWC3-AUDIT §Patch. FD11 must first vendor the 5 files listed in dwc3 patch header (Rennell `.efi` pair + Kona INF/depex) into `Binaries/a71/QcomPkg/Drivers/{XhciDxe,XhciPciEmulationDxe}/`, else build fails loud at INF resolution. Device test is arbiter (host-mode toggle vs UsbfnDwc3Dxe contention).

## 4. Other proven Mu defects?

- Surya-only normalized module: only DisplayReEnablerDxe (§1c), adjudicated INERT-BLOAT drop (DG). Not a defect to restore.
- XHCI host pair (`XhciPciEmulationDxe`+`XhciDxe`): **absent in both surya and a71** (grep surya DXE/APRIORI = 0; `Binaries/` = a71 only). 49 other platforms' `DXE.inc` reference the pair (recounted: 49). This is the known DWC3 gap, already covered by the POSITIVE `a71pkg-dwc3-host.patch` (§3) with external binaries — **not new, not surya-has-it**. No perfect2 hunk can vendor binaries (text patch lane); FD11 vendoring step stands.
- No other missing module proven. UiApp-unreachable (no BDS launcher) is a known residual from xhci-input lane, not a missing-module sister diff; fixing it needs a BDS hook design, out of evidence-only scope.

**New defects found: 0.** Therefore `patches/a71pkg-mu-perfect2.patch` is NEGATIVE (comment-only, zero hunks, do not apply), mirroring `a71pkg-fv-reclaim.patch` precedent.

## 5. Harness: scripts/test-muperfect2.py

Stdlib. (a) Live FD9/FD10 LZMA/FFS parse vs embedded present-GUID lists (FD10=81, FD9=81+DisplayReEnabler), DisplayReEnabler/HakiShim/Xhci-pair absence, Sec/SimpleFb exceptions.
(b) Mirror rebuild from pristine Mu tree in `tmp/phase-muperfect2/harness/`: apply windows-acpi → mu-sister-sync → fv-trim-fix → gic-timer-fix → xhci-input (FD10-relevant subset, FD10 order), assert INF delta (§1a), PCD tokens/effective (§2), leftover inert tokens, dwc3 dry-run rc0 + apply rc0 on mirrored FD10 copy.
(c) Deliverable asserts: audit canonical line, perfect2 patch zero hunks.
Scratch self-cleans (unless `--keep-workdir`) so post-cleanup re-run PASSes and leaves nothing.
Seed (`--seed`): in tmp mirror, flip `PcdArmArchTimerVirtIntrNum|19`→`|27` and UiApp INF→DisplayReEnabler INF in DXE.inc → must FAIL exit 1.
Logs: `logs/phase-muperfect2-harness.log` (PASS), `logs/phase-muperfect2-seed.log` (FAIL), `logs/phase-muperfect2-postclean.log` (PASS post-cleanup).

## 6. Residuals / NOT proven
- No device proof: DisplayReEnabler absence, UiApp inertness, DWC3 host binding, BootTimeOut=3/Large=TRUE effect all host-evidence only.
- Full FV walk not used: FFS GUID scan (8-aligned, type≤0x0D, test-fd9 filter) + INF-GUID resolution is the evidence basis; spurious GUID bytes filtered as in FD9 harness.
- `acpi/MU-SISTER-AUDIT.md` referenced by stack patches was absent from project tree at lane start (cited via MUPERFECT-AUDIT/DISPDXE quotations); surya evidence taken directly from Mu tree `suryaPkg`.
