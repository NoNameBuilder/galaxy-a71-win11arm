# HAKIOSDIFF audit — pristine hakios vs our patch stack (FD2→FD10 delta table)

Host-only static diff. No device ops, no Mu-tree edits (`/home/signalss/a71/uefi`
read-only snapshot tokens only). Scratch only `tmp/phase-hakiosdiff/` (clone
deleted at end). Sources: `FDMEMMAP-AUDIT.md` (FD step map, first-risky FD3
`memmap-fwregions`), `FD10-REPORT.md` (FD10 stack), `FD2-REPORT.md` (FD2 stack
steps 3–6), `patches/` headers+bodies, `acpi/GAP529-AUDIT.md` §4–§5 residuals
(all three Length asserts modelled-dead: `:529` > `Gcd2518` > `CheckSum118`;
residual holes = EnvDxe binary-only driver, arbitrary corruption).
Logs: `logs/phase-hakiosdiff-*.log`.

## Pristine inventory (clone-verified)

Clone: `github.com/NoNameBuilder/hakios`, branch `devices`.
Recorded commit in project records: `7f8ded7158576897706146550454d9d08b5d2837`
(`RESEARCH.md:10`). Shallow clone tip at clone time was
`fbb395bf29b3819b525251cbba961c8f10cc5a28`; fetched and checked out the
recorded commit, so clone `HEAD` = `7f8ded7158576897706146550454d9d08b5d2837`
("a71: ramdisk builder optionally carries DARWIN_JOBS + xpc plists")
(`logs/phase-hakiosdiff-clone.log`). No mismatch after fetch.

Pristine memmap source is the device-package copy only:
`a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
(clone carries no `SiliciumPkg/`/`Sec.c`; SEC arrives via include below).

| Item | Verbatim / value |
|---|---|
| Descriptor count | 71 descriptors (`gMemoryDescriptor[]`, lines 22–108) |
| DXE heap descriptor (line 48) | `{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` |
| SEC heap lookup string | `LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);` then fallback `LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);` (`Silicon/Silicium/SiliciumPkg/Sec/Sec.c:62-63` in installed tree; failure DEBUG `"Failed to Locate \"DXE Heap\" Memory Region!\n"` at `:71`). Clone side: `a71.fdf:128` `INF SiliciumPkg/Sec/Sec.inf`, `a71.dsc:35` `!include MooreaPkg/MooreaPkg.dsc.inc`. Pristine install path `a71/scripts/install-uefi-platform.py:44-47` applies `a71/uefi/patches/handoff-and-seclog.patch`; live `Sec.c` carries its post-patch tokens (`EntryArg` at `:94,142,159,183`) and heap lookup lines 61–63 are untouched by that patch. |
| Build entry script | `a71/README.md:35-36,43-44`: build entry is the UniXNU checkout's `unixnu` command — `./unixnu build firmware --uefi ../../uefi -D ../hakios-devices/a71`; helper `scripts/boot-test.sh`. Direct replication script in clone: `a71/scripts/fdbuild.sh:27` `build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b DEBUG -t CLANGPDB` (hardcoded `UEFI=/home/signalss/a71/uefi`). Our FD9–FD11 scripts default the same `-b DEBUG` (`fd-build-windows10.sh:214`), so build type is not a delta row. |

Live-tree snapshot (read-only, this lane recomputed):
`/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/{Library/MemoryMapLib/MemoryMapLib.c,a71.dsc,a71.fdf,Include/DXE.inc,Include/APRIORI.inc}` are byte-identical to the pristine clone (sha256: MemoryMapLib.c `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`, a71.dsc `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`, a71.fdf `1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f`, DXE.inc `80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3`, APRIORI.inc `44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a`). Our patches were applied only to per-build tmp copies (`FD2-REPORT.md` stack step 2 rsync), never persisted in the live tree; live = pristine baseline, not FD10 state. Patch-stack tokens below are therefore patch bodies + FD artifact evidence (`FDMEMMAP-AUDIT.md`), verified this lane by applying the seven memmap patches in FD10 order on a tmp copy of the pristine file: counts 71→73→75→78→89→89→89, final heap `{"DXE Heap", 0x9A917000, 0x012E9000, …}` (`logs/phase-hakiosdiff-applytest.log`).

Pristine PCD/build-config tokens (clone `a71.dsc`): `PcdDebugPrintErrorLevel|0x80000040` (`:43`), `PcdPlatformBootTimeOut|0` (`:52`), `PcdImageLargeAddressLoad|FALSE` (`:63`), `USE_CUSTOM_DISPLAY_DRIVER = 1` (`:26`). Pristine FDF: `!include Include/APRIORI.inc` (`a71.fdf:82`), `!include Include/DXE.inc` (`:83`), HakiShim INF (`:87`), ACPI INFs commented out (`:97-99`), `INF SiliciumPkg/Sec/Sec.inf` (`:128`).

## Delta table (pristine → FD2 → FD10; 20 rows)

Classes: descriptor rename/range, driver dropped/added, PCD change, payload/no-op. "Pre-DxeCore-end" = can run/affect state before DxeCore memory-services init completes (SEC/PEI/PHIT/GCD/Video/DxeCore-placement), per `FDMEMMAP-AUDIT.md` classification + `acpi/GAP529-AUDIT.md` §4.

| # | Step (first FD) | Our patch / step | Pristine file:line | Our token (patch / FD) | Class |
|---|---|---|---|---|---|
| R01 | FD2 | `a71pkg-windows-acpi` DSC SerialPortLib drop | `a71.dsc:133` `SerialPortLib\|a71Pkg/Library/SecLogSerialPortLib/…` | override removed; SiliciumPkg default applies (patch comment) | library override dropped (not an FFS module); early-capable debug lib |
| R02 | FD2 | `a71pkg-windows-acpi` DSC DeviceBootManagerLib drop | `a71.dsc:143` `DeviceBootManagerLib\|a71Pkg/Library/DeviceBootManagerLib/…` | override removed; defaults apply | library override dropped; BDS boot-order, post-DxeCore |
| R03 | FD2 | `a71pkg-windows-acpi` DSC [Components] | `a71.dsc:150` `#a71/AcpiTables.inf`, `:153` `a71Pkg/Application/HakiShim/HakiShim.inf` | HakiShim component removed; `a71/AcpiTables.inf` enabled | driver/application dropped + ACPI component added |
| R04 | FD2 | `a71pkg-windows-acpi` FDF HakiShim | `a71.fdf:87` `INF a71Pkg/Application/HakiShim/HakiShim.inf` | INF line removed (comment only) | driver/application dropped (never packaged) |
| R05 | FD2 | `a71pkg-windows-acpi` FDF ACPI | `a71.fdf:97-99` `#INF …AcpiTableDxe`, `#INF …AcpiPlatformDxe`, `#INF RuleOverride = ACPITABLE` | all three uncommented | DXE drivers added, post-DxeCore-init dispatch |
| R06 | FD2 | `a71pkg-moorea-fixed-acpi` (+ AML copy/delete) | `Silicium-ACPI/…/a71/AcpiTables.inf` created by R03 (patch hunk `@@ -9,11 +9,9 @@`) | `ASL\|Moorea/CSRT.aml` and `ASL\|Moorea/MCFG.aml` lines removed; files deleted in copy (`FD2-REPORT.md:67-68`) | ACPI payloads dropped, NONE pre-DxeCore (read by AcpiTableDxe) |
| R07 | FD2 | merged DSDT copy (no patch file) | pristine `DSDT.aml` via R03 INF | `acpi/merged/a71-merged.dsl`→iasl copy (`FD2-REPORT.md:35-36,59`) | ACPI payload swap, NONE pre-DxeCore |
| R08 | FD3 | `a71pkg-memmap-msa` | `MemoryMapLib.c:48` `DXE Heap 0x97700000+0x04500000` | `DXE Heap 0x97700000+0x03000000` + `WLAN MSA 0x9A700000+0x00180000` Reserv + `DXE Heap Upper 0x9A880000+0x01380000` Conv (71→73) | descriptor split/range; SEC lookup still FOUND |
| R09 | FD3 | `a71pkg-memmap-fwregions` | `MemoryMapLib.c:48` (post-R08 intermediate) | no descriptor named `DXE Heap`/`DXE_Heap` remains; `PIL CDSP Heap Tail 0x97700000+0x00800000`, `PIL ADSP 0x97F00000+0x02800000`, `WLAN MSA`, `PIL NPU 0x9A880000+0x00080000`, `DXE Heap Upper 0x9A900000+0x01300000` (73→75) | descriptor rename/range — **first-risky**, SEC lookup fails (FD9-proven hang mode) |
| R10 | FD3+ | `a71pkg-memmap-modem` | `MemoryMapLib.c:47` `PIL Reserved` context | comment-only negative; zero descriptor bytes (89→89) | no-op |
| R11 | FD5 | `a71pkg-memmap-reserved` | post-R09 `DXE Heap Upper 0x9A900000+0x01300000` | `PIL IPA FW 0x9A900000+0x00010000`, `PIL IPA GSI 0x9A910000+0x00005000`, `PIL GPU 0x9A915000+0x00002000` Reserv + tail `DXE Heap Upper 0x9A917000+0x012E9000` (75→78) | descriptor range/carve; sets FD10 named-segment size |
| R12 | FD5 | `a71pkg-memmap-reserved2` | `MemoryMapLib.c:36` `DRAM Above Kernel 0xA2B00000+0x04D500000`, `:43` `DRAM Above Payload 0xF4000000+0x0108B00000` | both split around 6 Reserv carves (`CDSP SEC`,`TIMA`,`RKP`,`Modem Shared`,`Camera Mem`,`SEC DEBUG RDX`); ranges ends unchanged (78→89) | descriptor split/range; named heap segment itself unchanged, +11 resource HOBs |
| R13 | FD6 tmp / FD7+ | `a71pkg-gic-timer-fix` | `a71.dsc:63` `PcdImageLargeAddressLoad\|FALSE` anchor | adds `PcdArmArchTimerVirtIntrNum\|19`, `PcdArmArchTimerHypIntrNum\|16` | PCD change (timer PPIs); LOW, consumers post-DxeCore |
| R14 | FD9 | `a71pkg-mu-sister-sync` | `a71.dsc:52` `PcdPlatformBootTimeOut\|0`, `:63` `PcdImageLargeAddressLoad\|FALSE` | both overrides removed → defaults `PcdPlatformBootTimeOut\|3` (live `SiliciumPkg.dsc.inc:89`) and `PcdImageLargeAddressLoad\|TRUE` (live `MdeModulePkg.dec:1366`) | PCD change/removal; LargeAddressLoad = only MED DxeCore-placement change in stack |
| R15 | FD9 only | `a71pkg-fv-trim` | pristine `DXE.inc:67` / `APRIORI.inc:82` DisplayDxe under `USE_CUSTOM_DISPLAY_DRIVER==1` (`a71.dsc:26`); `DisplayReEnabler` count 0 in both pristine files | adds `INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf` to DXE.inc + APRIORI.inc (72288 B in FD9) | driver added; **not pristine a71** (surya-packaged; already a DSC component via QcomPkg.dsc.inc, unpackaged by a71) |
| R16 | FD10+ | `a71pkg-fv-trim-fix` | same anchors as R15 | comment-only documented omission, zero INF lines; net vs pristine = no DisplayReEnablerDxe in FD10/FD11 FV | driver-not-added (removal of R15) |
| R17 | FD9+ | `a71pkg-xhci-input` | `DXE.inc` BdsDxe anchor; no UiApp in a71 DSC chain | adds `INF MdeModulePkg/Application/UiApp/UiApp.inf` (DXE.inc) + DSC [Components] entry in `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc` (136288 B) | application added; LOW (+FV-size side effect), inert (no BDS launcher) |
| R18 | FD10+ | `memmap-heap-fix` (FD9 heap-rename fix) | post-R11 `DXE Heap Upper 0x9A917000+0x012E9000` | renamed to `{"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},` address/size/type/count 89 unchanged | descriptor rename (restores SEC lookup; resulting segment is R11 tail, not pristine range) |
| R19 | FD11 slot | `memmap-heap2-fix` | post-R18 `DXE Heap` line context | comment-only NEGATIVE (GCD lane); no descriptor byte changes; absent at FD11 build (`FD11_ALLOW_NO_HEAP2=1`) | no-op / excluded |
| R20 | FD11 | `a71pkg-dwc3-host` | `DXE.inc`/`APRIORI.inc` UsbfnDwc3Dxe anchor | adds `XhciPciEmulationDxe.inf` + `XhciDxe.inf` to DXE.inc + APRIORI.inc | drivers added; **excluded post-hang** (FD11 only, cannot cause FD10) |

## Bisect mapping (photo outcome → named suspects)

Per `BISECT-PROTOCOL.md` Stage 1 classes. Caveat from `acpi/GAP529-AUDIT.md` §5:
all three Length asserts are modelled-dead on FD10, so even a same-text FD2
photo does not prove a Length value fired — paraphrase-error/non-assert
deadloop and the GAP529 §4 residuals (EnvDxe binary-only driver, arbitrary
corruption) stay live outside this patch table. Rows below are the patch-stack
suspects only.

### FD2-passes (class B: `DxeMain: MemoryBaseAddress=…` line present) ⇒ suspects = R08–R18, FD3+ window

Ranked (from `FDMEMMAP-AUDIT.md`):
1. **R09 `memmap-fwregions` + R11 `memmap-reserved` residual shrink** — FD10 named
   segment is the carved tail `DXE Heap 0x9A917000+0x12E9000` (R18 rename) vs
   pristine `0x97700000+0x04500000`; R09 alone is the proven SEC-lookup killer (FD9 mode).
2. **R12 `memmap-reserved2` HOB growth** — +11 descriptors, HOB list +1104 B vs pristine (HIGH, tiny magnitude).
3. **R14 `mu-sister-sync` `PcdImageLargeAddressLoad` TRUE** — only MED DxeCore image-placement change (FD9+).
4. **FV-size side effects R15/R16/R17** — FD10 net: DisplayReEnabler absent (R16), UiApp present (R17); DxeCore.efi size identical FD9→FD10 argues against placement shift alone.
Exonerated in this branch: R13 (LOW), R10/R19 (no-op), R20 (FD11-only, post-hang, excluded).

### FD2-fails-same (class A: same Length assert text as FD10) ⇒ suspects = R01–R07, steps ≤FD2

Named rows: **R01** SerialPortLib override drop (only ≤FD2 row touching a library linked into early SEC/PEI/DXE modules; debug channel only), **R07** merged DSDT + **R06** CSRT/MCFG drop + **R05** AcpiTableDxe/AcpiPlatformDxe add (all read/dispatch only after DxeCore init — timing-exonerated for a DxeCore-init hang, listed for completeness), **R02** DeviceBootManagerLib drop (BDS, post-DxeCore), **R03+R04** HakiShim drop (see §Task 4 — `UEFI_APPLICATION`, BDS-launched, post-DxeCore-end). If none of these explains the photo timing, the remaining named suspects are outside the patch stack: pristine-base/build-environment delta (stage-0 pristine build unavailable per `BISECT-AUDIT.md`) or GAP529 §4 residuals.

### Class C (different hang text)

Map by last line per `BISECT-PROTOCOL.md` Stage 3; this table discriminates:
`Failed to Locate "DXE Heap"` ⇒ R09 mode (unexpected on FD2 — report verbatim);
`Loading driver …` ⇒ driver owning that GUID (Caveat: R17 UiApp is APPLICATION, dispatched on demand, not APRIORI).

## Task 4 — pristine-only modules dropped ≤FD2, timings

- **HakiShim** — the only true pristine-only FFS module dropped at/before FD2: pristine `a71.dsc:153` + `a71.fdf:87`, GUID `64478724-56DA-44F8-A2D8-0ADCE48D4F4D`, `MODULE_TYPE = UEFI_APPLICATION` (`HakiShim.inf:12`, clone+live identical sha `b1762e86379cf32e289bc0e2c947aeb62ce8df5c48545d3e0724eaf2b83d0c15`). Dropped by R03/R04 (FD2). UEFI_APPLICATIONs are launched by BDS after DxeCore memory-services init → **cannot run before DxeCore-end**, exonerated for the Length hang on timing.
- **DisplayReEnablerDxe** — **not** a pristine a71 module and **not** dropped before FD2: `DisplayReEnabler` count 0 in pristine `DXE.inc`/`APRIORI.inc`; `a71pkg-fv-trim.patch` header states a71 omits its INF while surya packages it (module already a DSC [Components] entry via `QcomPkg.dsc.inc`, built but not packaged). R15 adds it at FD9 only; R16 (`fv-trim-fix`, FD10) removes that addition (comment-only, zero INF). As a DXE driver listed after DisplayDxe in APRIORI it dispatches after DxeCore init/CpuDxe in any case. So: fv-trim-fix is FD10-era, not pre-FD2; no pre-FD2 drop.
- CSRT/MCFG `.aml` (R06) and old DSDT (R07) are payloads, not modules; installed by AcpiTableDxe (R05) after DxeCore init.
- R01/R02 are library-class overrides, not FFS modules; of the two, only SerialPortLib (R01) is linked into early modules.

## Harness

`scripts/test-hakiosdiff.py` (stdlib): clone-mode asserts (when
`tmp/phase-hakiosdiff/hakios/` exists: descriptor count 71, heap descriptor
name/range parsed verbatim from the clone at runtime, DSC/FDF tokens, build
entry `fdbuild.sh`) + post-cleanup static asserts (this audit's tokens,
patch bodies, pristine==live sha256 for the five files above, SEC lookup
tokens in live `Sec.c`). `--seed`: copies the pristine/live
`MemoryMapLib.c` source to `tmp/phase-hakiosdiff/seed-MemoryMapLib.c`, flips
the heap descriptor name token `DXE Heap`→`DXE Heaq`, verifies the seed copy
→ FAIL rc1, production sources untouched, seed copy removed.
Logs: `logs/phase-hakiosdiff-*.log`.
