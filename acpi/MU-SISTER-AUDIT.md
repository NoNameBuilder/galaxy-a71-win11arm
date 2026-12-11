# Mu-Silicium sister-platform audit — Windows boot path + boot-image packing

Host-only diff lane. No device, no flashing, no EDK2 rebuild.
Original tree `/home/signalss/a71/uefi` read-only; all copies under
`tmp/phase-musister/` (cleaned at end). Deliverables:
`patches/a71pkg-mu-sister-sync.patch`, `scripts/test-mu-sister.py`,
this audit, `logs/phase-musister-*.log`.

Citations below are `file:line` in the Mu tree copy
(`/home/signalss/a71/uefi/...`) unless a project path is given.

## 1. Package inventory + status matrix

Tree layout (top level): `Platforms/` (Asus, LG, Lenovo, Motorola,
Nintendo, Nothing, OnePlus, Qualcomm, Realme, Samsung, Xiaomi, ZTE),
`Silicon/Silicium/SiliciumPkg` (+ `SiliciumNullPkg`), `Silicon/Qualcomm`
(`QcomPkg`, `MooreaPkg`, `RennellPkg`, ...), `Silicium-ACPI/`,
`BootShim/`, `Resources/{Configs,DTBs,Scripts,MuPatches}/`,
`build_uefi.py`, `Binaries/<device>/QcomPkg/{Drivers,RawFiles}/`.

Samsung pkgs (27): a10Pkg, a30Pkg, **a52qPkg**, a52sxqPkg, **a71Pkg**,
a7Pkg, b4qPkg, b5qPkg, beyond1ltePkg, c1sPkg, dm2qPkg, dreamltePkg,
e1sPkg, gta3xlltePkg, gta4lPkg, gta9pwifiPkg, gtaxlltePkg, gts8pPkg,
gts9wifiPkg, q2qPkg, r0qPkg, r8qPkg, r8sPkg, r9qb2Pkg, starltePkg,
starqltechnPkg, x1sPkg.
Xiaomi pkgs (36): aliothPkg, annibalePkg, cepheusPkg, citrusPkg,
equuleusPkg, fogPkg, garnetPkg, ginkgoPkg, ingresPkg, lancelotPkg,
laurel_sproutPkg, lavenderPkg, limePkg, lisaPkg, marblePkg, miatollPkg,
muyuPkg, nabuPkg, nitrogenPkg, nuwaPkg, onyxPkg, peridotPkg,
**phoenixPkg**, pipaPkg, polarisPkg, renoirPkg, **suryaPkg**,
sweet_k6aPkg, tapasPkg, vayuPkg, venusPkg, veuxPkg, viliPkg, willowPkg.

Status matrix, quoted from `Status.md` in this tree (UEFI Status tables):

| Device | Codename | State | Windows Boot | Notes (same table) |
|---|---|---|---|---|
| Xiaomi Poco X3 NFC | surya | Active | ✅ | Display/Storage/Buttons/USB-Device/MassStorage/SD ✅; USB Host ❌, USB PD ❌ |
| Xiaomi Poco X2 / Redmi K30 | phoenix | Inactive | ❌ | Display/Storage/Buttons/USB-Device/MassStorage ✅; USB Host/PD/SD ❌; **no OS Status section at all** |
| Samsung Galaxy A52 (4G) | a52q | Active | ✅ | Display/Storage/SD ✅; Windows drivers "not published yet, work in progress" (OS Status note) |

`RESEARCH.md:52` calls surya "SM7125" — **wrong against this tree**:
`Platforms/Xiaomi/suryaPkg/surya.dsc:33` `SOC_TYPE = 2` (SM7150-AC,
comment lines 28-33) and `:35` `!include MooreaPkg/MooreaPkg.dsc.inc`;
`MooreaPkg.dsc.inc:69-71` maps SOC_TYPE 2 to "Snapdragon (TM) 732G /
SM7150-AC". Surya is a **Moorea/SM7150** sister, not Rennell/SM7125.
a52q is the SM7125 one: `a52q.dsc:28` `!include
RennellPkg/RennellPkg.dsc.inc` (`RennellPkg.dsc.inc:63-64` SM7125/720G).
a71: `a71.dsc:33` `SOC_TYPE = 0` (SM7150-AA) + MooreaPkg (`:35`);
`MooreaPkg.dsc.inc:63-65` maps 0 to SM7150-AA. Phoenix: `phoenix.dsc:33`
`SOC_TYPE = 1` (SM7150-AB) + MooreaPkg (`:35`).

**Closest Windows-booting sister: surya** (same MooreaPkg base, same
FD base/size, `USE_CUSTOM_DISPLAY_DRIVER = 1` at `surya.dsc:26` =
`a71.dsc:26`, Windows Boot ✅, Active). a52q boots Windows too but on
SM7125/Rennell with a different FD — secondary reference only.

Why phoenix (same SoC family) is Windows Boot ❌ in this tree:
`phoenix.dsc:90` `#phoenix/AcpiTables.inf` (commented out) and
`phoenix.fdf:94-96` AcpiTableDxe/AcpiPlatformDxe/AcpiTables all
commented; there is no `Silicium-ACPI/Platforms/Xiaomi/phoenix/`
directory (surya has one: `AcpiTables.inf`, `DSDT.aml`). No ACPI
tables = no Windows device enumeration. Its DXE list is otherwise
near-identical to a71/surya (see §3), so ❌ is an ACPI absence, not a
boot-path DXE delta. Nothing in phoenix is worth syncing.

## 2. Shared boot-path machinery (no per-device delta)

All four pkgs include the same chain: `<plat>.dsc` →
`MooreaPkg.dsc.inc`/`RennellPkg.dsc.inc` (`:25`) →
`QcomPkg/QcomPkg.dsc.inc` → `SiliciumPkg/SiliciumPkg.dsc.inc`.
Relevant shared defaults: BDS stack (`SiliciumPkg.dsc.inc:471-480`),
`PlatformBootManagerLib|SiliciumPkg/Library/BootManagerLib` (`:238`),
`DeviceBootManagerLib` default overridden by QcomPkg to
`QcomPkg/Library/PlatformBootManagerLib` (`QcomPkg.dsc.inc` Library
section: SD-card init signal in `DeviceBootManagerAfterConsole`,
SCM ExitBootServices + RFS protect in `DeviceBootManagerBdsEntry`,
`PlatformBootManager.c`), `MsBootOptionsLib` (`:236`), WatchdogTimerDxe
(`:431`, also `Include/DXE.inc:10` + `APRIORI.inc` in every sister —
no sister disables the watchdog in DXE; only the MassStorage app calls
`SetWatchdogTimer(0,...)`, `MassStorage.c:198-199`).

Boot order (shared code, `BootManagerLib/BootManager.c` +
`MsBootOptionsLib/MsBootOptionsLib.c:246-249`): BeforeConsole registers
default FV boot options — "Internal Storage" (MsBootPolicy app, arg
`SSD`), "USB Storage" (arg `USB`), hidden "FFU Mode" / "Mass Storage
Mode" — then calls the `DeviceBootManagerLib` hook. There is **no
per-device ESP/UiApp/bootmgfw entry**: ESP enumeration is generic
BdsDxe/BootManagerPolicy work on BootOrder. Volume-Up Boot Manager:
PriorityBoot polls the key-notify flag registered in AfterConsole
(`KeyCallback.c:88-95`, `BootManager.c` PriorityBoot), menu = FV
BootManagerMenuApp (`SiliciumPkg.dsc.inc:508`).

GOP/display: surya and a71 both `USE_CUSTOM_DISPLAY_DRIVER = 1` (stock
`Binaries/<dev>/.../DisplayDxe`), phoenix/a52q `= 0` (SimpleFbDxe).
Shared GraphicsConsoleDxe + BootManagerLib GOP handling. The one
a71-only GOP item is the resolution pin (§3, keep).

XBL/ABL handoff: shared `BootShim/` (not per-pkg). Shim copies the FD
appended after it to `FD_BASE` and jumps there (`BootShim.S` copy
loop). a71's copy of `BootShim.S` in this tree is hakios-modified
(Samsung sec_log marker + XNUP payload copy to `0xF0000000`, §4) —
shared-file caveat, out of this patch's a71Pkg scope.

## 3. Diff table: surya (reference) vs a71Pkg (pristine, then Windows build)

"Pristine" = `/home/signalss/a71/uefi` a71Pkg as-is. "Windows build" =
after the existing project stack in `scripts/fd-build-windows7.sh`
(`a71pkg-windows-acpi.patch` etc.; FD7-REPORT.md: build PASS host-side,
no Windows boot proof).

| # | Item | surya (sister) | a71 pristine | Verdict |
|---|---|---|---|---|
| 1 | FD base/size/blocks | `Resources/Configs/surya.toml` uefi_fd base `0x9FC00000`, size `0x300000`; `surya.fdf:22-28` BaseAddress `$(FD_BASE)`, Size `$(FD_SIZE)`, BlockSize `0x1000`, NumBlocks `$(FD_BLOCKS)` | Identical: `a71.toml` same base/size; `a71.fdf:22-28` same. `FD_BLOCKS = FD_SIZE/4096 = 768` (`build_uefi.py:476`); 768 × 4096 = 3145728 = `0x300000` | **Match.** a52q differs (`0x9FD00000`/`0x200000`) — do not sync. Project scripts hardcode the same `-D FD_SIZE=0x300000 -D FD_BLOCKS=768` (`fd-build-windows7.sh:155-157`) |
| 2 | SOC_TYPE | `surya.dsc:33` = 2 (SM7150-AC) | `a71.dsc:33` = 0 (SM7150-AA) | Device-correct both. Keep a71 = 0 (SMBIOS processor string via `MooreaPkg.dsc.inc:63-72`) |
| 3 | USE_CUSTOM_DISPLAY_DRIVER | `surya.dsc:26` = 1 | `a71.dsc:26` = 1 | Match |
| 4 | PcdSystemMemoryBase / stack / FB | `surya.dsc:41,46-47,61-63` `0x80000000` / `0x9FF90000`+`0x40000` / 1080×2400×32 | Identical (`a71.dsc:68,73-74,88-90`) | Match |
| 5 | SMBIOS strings | Xiaomi POCO X3 NFC (`surya.dsc:52-56`) | Samsung Galaxy A71 (`a71.dsc:79-83`) | Device-correct. Keep |
| 6 | **PcdPlatformBootTimeOut** | No override in `surya.dsc` (nor a52q/phoenix); inherits `SiliciumPkg.dsc.inc:89` = **3** | `a71.dsc:52` = **0**, comment (`:46-51`): skip 3 s BdsWait "so HakiShim boots at once" | **CONFIRMED GAP → patch.** Purpose is HakiShim-only; with HakiShim removed, timeout 0 also removes the "[Volume Up] Boot Manager" press window (PriorityBoot check runs before BdsWait). Remove override, inherit 3 |
| 7 | **PcdImageLargeAddressLoad** | No override in any sister; default `MdeModulePkg.dec:1366` = **TRUE** | `a71.dsc:63` = **FALSE**, comment (`:55-62`): HakiOS loader linked at `0xA1000000` in reserved/sec_log range | **CONFIRMED GAP → patch.** Darwin-loader-only rationale. TRUE path tries preferred base then falls back to AllocateAnyPages+relocate (`MdeModulePkg/Core/Dxe/Image/Image.c:724-742`). Remove override |
| 8 | PcdDebugPrintErrorLevel | No override; `SiliciumPkg.dsc.inc:68-76` DEBUG `0x8007EE0F` / RELEASE 0 | `a71.dsc:43` = `0x80000040` (sec_log comment `:38-42`) | **Reject sync.** Logging verbosity only; no boot-path effect traced. After SecLogSerialPortLib removal (row 12) it prints to the framebuffer/null serial. Leave |
| 9 | PcdVideoHorizontal/VerticalResolution | No override; `SiliciumPkg.dsc.inc:108-109` = 0/0 | `a71.dsc:116-117` = **4096/1080**, comment (`:99-114`): stock a71 DisplayDxe MaxMode = `0xFFFFFFFF`, GraphicsConsole "highest resolution" branch loops ~4B QueryMode calls and hangs DXE; QueryMode(0) reports {4096,1080} | **Keep — a71-required.** Syncing to sister 0/0 would reintroduce the hang on this panel/binary. Explicit non-gap |
| 10 | Arch timer Virt/Hyp PPIs | No sister overrides: Moorea/Rennell set only Sec=17/Intr=18 (`MooreaPkg.dsc.inc:52-53`); Virt/Hyp fall back to ArmPkg.dec defaults 27/26 (`ArmPkg.dec:275-276`) — wrong for SM7150 | Same pristine; project `a71pkg-gic-timer-fix.patch` sets Virt=19/Hyp=16 in a71.dsc (already in fd-build-windows7 stack) | **Sister latent bug; a71 ahead of sister.** Do not sync down. Note: surya boots Windows despite bad Virt/Hyp (physical timer path, `USE_PHYSICAL_TIMER=1`) |
| 11 | ACPI component + FDF ACPI block | Active: `surya.dsc:85` `surya/AcpiTables.inf`; `surya.fdf:94-96` AcpiTableDxe+AcpiPlatformDxe+RuleOverride | Commented out: `a71.dsc:149-150`, `a71.fdf:97-99` | **Fixed already** by existing `patches/a71pkg-windows-acpi.patch` (not duplicated in this patch) |
| 12 | SerialPortLib / DeviceBootManagerLib overrides | None; Silicium defaults (SecLog absent; DeviceBootManager = QcomPkg lib via `QcomPkg.dsc.inc`, giving SD-init + SCM EBS callbacks) | `a71.dsc:133` SecLogSerialPortLib (sec_log sink), `:143` a71 DeviceBootManagerLib (registers HakiShim as BootOrder[0], `DeviceBootManagerLib.c` RegisterHakishimBootOption) — bypasses QcomPkg SD/SCM hooks | **Fixed already** by `a71pkg-windows-acpi.patch` (overrides removed). This lane's patch does not repeat it |
| 13 | HakiShim linked | Absent | `a71.dsc:153` [Components] + `a71.fdf:86-87` INF | **Fixed already** by `a71pkg-windows-acpi.patch` |
| 14 | DXE.inc: PILDxe | Commented out (`surya DXE.inc:91`) | Active (`a71 DXE.inc:99`) | **Reject sync.** Other Windows sister a52q has PILDxe **active** (`a52q DXE.inc:90`, Windows Boot ✅) — active PILDxe does not block Windows. a71 `uefipil.cfg` [AUTO] is already emptied (`RAW.inc:7` comment: default auto-loads ABL, PILDxe panics without abl partition). Surya-only comment-out, reason unstated in tree |
| 15 | DXE.inc/APRIORI: DisplayReEnablerDxe | Listed (`surya DXE.inc:61`, `APRIORI.inc:80`) under custom-display; also a QcomPkg.dsc.inc component (`QcomPkg.dsc.inc:54`) for all | Not listed in a71 DXE.inc/APRIORI.inc | **Reject sync.** Entry toggles DisplayPower Off→On (`DisplayReEnablerDxe.c` ReEnableDisplay). Device-binary-specific (Xiaomi panel init); a71 display proven on Darwin without it, and a71's GOP hang is already handled by row 9 pins. No evidence Samsung DisplayDxe needs the toggle; adding a power-cycle DXE blind is speculative |
| 16 | DXE.inc: CPRDxe position | Before ClockDxe guard (`surya DXE.inc:38-41`) | After ClockDxe, stock order + comment (`a71 DXE.inc:47-53`: dead-loops if clock protocol absent; ClockDxe table carries gx_gdsc) | **Keep a71.** Both guard on `USE_CUSTOM_DISPLAY_DRIVER == 1`; a71 order is argued in-tree, not a sister gap |
| 17 | DXE.inc: Vib / A71KeysDxe | Absent (surya keys via ButtonsDxe/Keypad path) | `a71 DXE.inc:64` Vib, `:76` A71KeysDxe (+ comment: stock ButtonsDxe publishes no input protocol) | **Keep both.** A71KeysDxe is hakios-origin (§4) but generic SimpleTextIn producer Samsung needs for ConIn; Vib harmless. Neither blocks Windows boot in any traced evidence |
| 18 | RAW.inc panel XMLs | surya/panel FREEFORM XMLs when custom display (`surya RAW.inc` Panel_huaxing/tianma nt36672c) | No panel XMLs; a71 DisplayDxe carries embedded panel data (a71.dsc comment row 9) | Device binary data. Keep. Common RAW entries (SecParti.cfg, uefipil.cfg, QcomChargerCfg.cfg) match in kind |
| 19 | Watchdog disable | None in DXE (shared WatchdogTimerDxe, §2) | None | Match — nothing to sync |
| 20 | Boot order / ESP / USB entries | Shared MsBootOptionsLib defaults (§2) | After row-12 fix: same shared code | Match after existing patch. No UiApp entry in any sister |
| 21 | UefiDecompressLib/FdtLib explicit lines | Inherited defaults only | `a71.dsc:135-136` restates `SiliciumPkg.dsc.inc:210,322` defaults | Neutral redundancy. Leave |

Confirmed gaps remaining in the Windows build (after existing patches):
**2** — rows 6 and 7, both in `a71Pkg/a71.dsc`, both Darwin-only
overrides whose in-code rationale names the HakiOS loader, both
inherited-default values on every sister (surya/a52q/phoenix + shared
incs cited per row). These are the only hunks in
`patches/a71pkg-mu-sister-sync.patch` (one unified hunk covering both
adjacent comment blocks + PCD lines).

Patch is **real but small**; it is not rebuilt into an FD in this lane
and not yet folded into `fd-build-windows7.sh`. Stacking note: the
patch is verified against pristine `a71.dsc`. `a71pkg-gic-timer-fix.patch`
anchors on the `PcdImageLargeAddressLoad` line this patch removes, so
when folding both into one build stack, refresh that anchor (apply
order/fuzz) rather than stacking blind.

## 4. a71Pkg hakios/Darwin-origin modules (Q3)

Linked in **pristine** a71Pkg:

- `Application/HakiShim/HakiShim.inf` — starts the HakiOS/XNU loader
  (`HakiShim.c`: payload at `0xF0000000`, loader mapped by hand).
  **Darwin-only. Removed for Windows** by existing patch (row 13).
- `Library/DeviceBootManagerLib` — registers HakiShim first in
  BootOrder. **Darwin-only. Override removed** by existing patch
  (row 12); file stays in tree, unlinked.
- `Library/SecLogSerialPortLib` — EDK2 log → Samsung sec_log.
  **Darwin-debug only. Override removed** by existing patch (row 12).
- `Drivers/A71KeysDxe` — SimpleTextIn from PMIC keys. Hakios-origin
  but generic UEFI input; **still linked in Windows FD** (DXE.inc:76).
  Verdict: keep (§3 row 17).
- `Drivers/DecompressDxe` — EFI Decompress protocol for
  UniXNURamDiskDxe (`DecompressDxe.c:4` comment). **Never linked**:
  no reference in a71.dsc/a71.fdf/DXE.inc (grep: only its own
  .inf/.c). Orphan in tree, not in FD. Nothing to remove.

Still in the Windows FD7 build after existing patches (Darwin residue):
A71KeysDxe (kept, above); `PcdDebugPrintErrorLevel|0x80000040`
(logging only, row 8); the two PCD overrides this patch removes
(rows 6-7); `BootShim.S` hakios additions — sec_log marker and the
XNUP-payload copy to `0xF0000000` — compiled into every BootShim.bin
the project scripts build (`fd-build-windows7.sh:144`). With no
HakiShim reading it, the payload copy is dead weight in a Windows
image (see packing note in §5); the sec_log marker is a debug aid.
`BootShim.S` is a shared tree file, not an a71Pkg file — flagged here,
not patched in this lane. `MemoryMapLib`/`ConfigurationMapLib` are
hakios-authored a71 platform libs, but they are the device memory/map
config the Windows build depends on — not Darwin-only modules.

## 5. Boot-image packing (Q2) — exact sister workflow

Found, in-tree, complete. Entry point is **`build_uefi.py`** (docs:
`Building.md:73` — `python3 build_uefi.py -d [DEVICE_CODENAME]`).
Per-device parameters come from `Resources/Configs/<device>.toml`;
the packer is **`Resources/Scripts/mkbootimg.py`** (AOSP mkbootimg).
No flashing step exists in-tree (`DeviceBuild.py` `FlashRomImage`
returns 0; `Building.md` documents build only).

Sister configs surya/phoenix/a52q/a71 are identical except a52q's FD
base/size and the `status.model_count` stanza. Traced constants
(harness `scripts/test-mu-sister.py` embeds this table and asserts
each token below appears in this audit):

| Param | Value | Source |
|---|---|---|
| `--header_version 1` | from `[boot_image] header_version = 1` | `Resources/Configs/{surya,phoenix,a52q,a71}.toml`; `build_uefi.py:336-358` argument_map passes only keys present in toml |
| `pagesize = 2048` | **not passed** by build_uefi.py (no `pagesize` key in toml/argument_map) → mkbootimg default 2048 (**not 4096**) | `mkbootimg.py:529-531`; header field written `mkbootimg.py:213` |
| `--base 0x10000000` | default (not in toml) | `mkbootimg.py:510` |
| `--kernel_offset 0x00008000` | default; kernel_addr = base+offset = `0x10008000` | `mkbootimg.py:512,201` |
| `--ramdisk_offset 0x01000000` | default | `mkbootimg.py:514` |
| `--tags_offset 0x00000100` | default | `mkbootimg.py:525` |
| `--dtb_offset 0x01f00000` | default; **unused** at header v1 (DTB field exists only v2+, `mkbootimg.py:254-261`) | `mkbootimg.py:518` |
| `os_version = 0` | default (not in toml) → header os field 0 | `mkbootimg.py:521,217` |
| `os_patch_level = 0` | default (not in toml) | `mkbootimg.py:523` |
| `--cmdline` | empty (default `''`) | `mkbootimg.py:504` |
| `--board` | empty (default `''`) | `mkbootimg.py:527` |
| ramdisk file | `Resources/ramdisk`, content `dummy` (5 bytes, no newline) — always passed, not empty | `build_uefi.py:331`; file in tree |
| `kernel_compression = "gzip"` | `[boot_image_kernel]` in all four tomls | `build_uefi.py:279-287` |
| `append_dtb = true` | `[boot_image_kernel]` in all four tomls; DTB = `Resources/DTBs/<device>.dtb`, appended **after** the gzip blob | `build_uefi.py:301-316` |
| concat order | `BootShim.bin` **+** `SILICIUM_UEFI.fd`, then gzip the whole, then `+ DTB` → kernel file | `build_uefi.py:249-268,282-309` |
| shim build | `make -C BootShim REQUIRES_KERNEL_HEADER=1 FD_BASE=0x9FC00000 FD_SIZE=0x300000` (from toml `uefi_fd.base/size`, `boot_shim.requires_kernel_header = true`) | `build_uefi.py:183-200` |
| `FD_BASE = 0x9FC00000` / `FD_SIZE = 0x300000` / `FD_BLOCKS = 768` | toml `uefi_fd`; blocks = size//4096 | `build_uefi.py:476,223-232` |
| header magic/size | `ANDROID!` (`BOOT_MAGIC`); v1 header size `1648` (`BOOT_IMAGE_HEADER_V1_SIZE`), header padded to pagesize | `mkbootimg.py:34,39,197,250,263` |
| output name | `Mu-a71-<DEVICE_MODEL>.img` (suffix because a71 toml has `status.model_count`; surya → `Mu-surya.img`) | `build_uefi.py:324-325,402` |

Exact sister command sequence (surya-shaped, a71 values):

```bash
make -C BootShim REQUIRES_KERNEL_HEADER=1 FD_BASE=0x9FC00000 FD_SIZE=0x300000
# EDK2 build (DeviceBuild.py/stuart or build -p .../a71.dsc) with
#   FD_BASE=0x9FC00000 FD_SIZE=0x300000 FD_BLOCKS=768 DEVICE_MODEL=0 ENABLE_SECUREBOOT=0
#   -> Build/a71Pkg/<MODE>_CLANGPDB/FV/SILICIUM_UEFI.fd
cat BootShim/BootShim.bin Build/a71Pkg/<MODE>_CLANGPDB/FV/SILICIUM_UEFI.fd \
  | gzip > Build/a71Pkg/<MODE>_CLANGPDB/FV/SILICIUM_UEFI.fd-bootshim.gz
cat Build/a71Pkg/<MODE>_CLANGPDB/FV/SILICIUM_UEFI.fd-bootshim.gz \
  Resources/DTBs/a71.dtb > Build/a71Pkg/a71-kernel
python3 Resources/Scripts/mkbootimg.py \
  --kernel Build/a71Pkg/a71-kernel \
  --ramdisk Resources/ramdisk \
  -o Mu-a71-0.img \
  --header_version 1
# nothing else: no --pagesize, --base, --cmdline, --os_version,
# --os_patch_level, --kernel_offset, --ramdisk_offset, --tags_offset,
# --dtb_offset, --board, --dtb, --second (all mkbootimg defaults above)
```

Notes that matter: (a) ABL gunzips the kernel blob and jumps to the
BootShim at its start; BootShim then copies the following `FD_SIZE`
bytes to `FD_BASE` — so concat must be shim+FD **before** gzip, DTB
after. (b) Header v1 carries no DTB field; the appended DTB is inert
for UEFI boot, kept for sister parity. (c) The hakios BootShim payload
scan reads the bytes after the FD (here: DTB header) as a possible
XNUP size; a DTB totalsize < `0x4000000` passes its plausibility check
and gets copied to the reserved `0xF0000000` — harmless for Windows
(nothing reads it once HakiShim is out), noted as waste/risk in §7.
(d) Sister gzip uses Python `gzip.open` defaults (current mtime →
non-reproducible bytes); a future packer should pin mtime 0.

**Project gap — confirmed.** `scripts/fd-build-windows7.sh:141-165`
(and v2-v6, v8 identically at their tails) builds BootShim and the FD,
then stops: copies only `SILICIUM_UEFI-windows<N>.fd` to `out/`.
Missing exactly the three steps above: concat BootShim.bin+FD, gzip,
append `a71.dtb`, and the `mkbootimg.py --header_version 1` invocation
with the `Resources/ramdisk` dummy. There is no pack step anywhere in
project scripts (grep: no `mkbootimg`, `Mu-a71`, `boot.img` hits).

### Proposed `scripts/pack-bootimg.py` spec (outline only — not written)

Inputs: `--fd out/SILICIUM_UEFI-windows<N>.fd`, `--bootshim-bin`,
`--dtb Resources/DTBs/a71.dtb`, `--ramdisk Resources/ramdisk`
(or create the 5-byte `dummy` file), `--model 0`, `--out Mu-a71-0.img`.
Steps: (1) assert FD size == 3145728 and shim was built with
`FD_BASE=0x9FC00000 FD_SIZE=0x300000`; (2) write
`BootShim.bin + FD` to a temp kernel-pre file; (3) gzip it with
`mtime=0` (deliberate deviation from sister nondeterminism); (4)
append DTB bytes; (5) invoke the tree's `Resources/Scripts/mkbootimg.py`
with exactly `--kernel <tmp> --ramdisk <ramdisk> -o <out>
--header_version 1` and **no other optional args** (so pagesize stays
2048 and all other defaults match §5 table); (6) self-check output:
`ANDROID!` magic, header_version field == 1, pagesize field == 2048,
kernel_size == temp kernel size, ramdisk_size == 5; print sha256 +
size. No flashing, no fastboot calls. A future lane writes it.

## 6. Proposed patch summary

`patches/a71pkg-mu-sister-sync.patch` (1 hunk, `a71Pkg/a71.dsc` only):
removes the `PcdPlatformBootTimeOut|0` override block (inherit
SiliciumPkg 3) and the `PcdImageLargeAddressLoad|FALSE` override block
(inherit dec TRUE), each replaced by a comment citing the sister
default and this audit. Verified: clean apply on pristine tmp copies,
effective values = sister values, protected a71 items untouched
(video pins 4096/1080, SOC_TYPE 0, FD FDF lines, GIC stack). Harness:
`scripts/test-mu-sister.py`. **Not** applied to the real tree, not
rebuilt, not device-tested.

## 7. Risks

- **Wrong boot image = soft-brick risk.** A boot.img packed with the
  wrong FD base/size, wrong kernel load address, wrong pagesize, or a
  raw `.fd` flashed as-is can leave ABL jumping into garbage: black
  screen / bootloop at the bootloader stage. Recovery is only via
  Samsung **Download Mode flashing the exact-variant stock firmware**
  (same model SM-A715F, same region/CSC and binary revision family as
  the device) — a mismatched stock package may refuse or re-lock.
  This is a recovery path, not a guarantee: if the bootloader itself
  is damaged or the exact firmware is unavailable, the device may be
  unrecoverable without service tools. Host-only until proven.
- **AVB/vbmeta not traced.** Sister workflow flashes on Xiaomi-class
  fastboot flows; this tree contains no Samsung flashing script.
  Whether a custom boot.img passes Samsung AVB on an unlocked A71
  (vbmeta state) is unproven — do not assume fastboot acceptance.
- **BootShim payload scan** (§5c): with DTB appended, shim copies DTB
  bytes to reserved `0xF0000000`. Believed inert for Windows; if a
  future MemoryMapLib change un-reserves that range, re-check.
- **Timeout change** adds the sister 3 s BdsWait before BootOrder[0].
  Cosmetic delay; also the window that makes Volume-Up menu entry
  reachable. No watchdog interaction traced (shared WatchdogTimerDxe).
- **ImageLargeAddressLoad=TRUE** makes DxeCore try preferred bases
  first (with documented fallback). On a71 this is the sister/universal
  default; untested on device — first Windows boot attempt must be
  treated as experimental regardless of this patch.

## 8. Residuals / NOT proven

- No Windows boot proof for SM7150-A71 exists anywhere traced;
  phoenix (SM7150-AB) is ❌ upstream for lack of ACPI (§1). This lane
  proves host-side diffs + packing method only.
- Surya's PILDxe comment-out and DisplayReEnabler inclusion are
  recorded as sister facts but **rejected** as sync targets (§3
  rows 14-15) — device-binary-specific, a52q counter-evidence for
  PILDxe. If an on-device Windows boot later implicates either, this
  audit is the place to re-open them with evidence.
- BootShim.S hakios payload/sec_log code untouched (§4).
- Patch not integrated into `fd-build-windows7.sh` stack; GIC anchor
  refresh needed on integration (§6).
- Packer not written (spec §5 only), per lane scope.
