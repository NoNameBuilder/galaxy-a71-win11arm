# BDSWIN audit — Mu BDS Windows boot-manager discovery trace (FD11)

Lane BDSWIN. Host-only static source + binary-string audit, no device ops,
no git ops. Scratch only `tmp/phase-bdswin/` (harness snapshots, self-cleaned).

Sources (read-only snapshot-first into scratch by the harness):
live tree `/home/signalss/a71/uefi` (below `UEFI=`), FD11 binary
`out/SILICIUM_UEFI-windows11.fd` 3,145,728 B sha256
`b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82`
(rebuilt 2026-12-11 22:15; differs from `FD11IASL-AUDIT.md` 21:03
`5989059b…`, same 97-FFS structure — harness pins the live hash).
Prior lanes read: `ESPDEST-AUDIT.md` §5.4, `WINPEDEPLOY-AUDIT.md`,
`acpi/DXEPOST-AUDIT.md`, `FD11IASL-AUDIT.md` (UiApp present, FFS#75 below).

## Verdict

- **Auto-discovery of the deployed `pe` tree: YES — via MsBootPolicy,
  not via generic BDS enumeration.** Normal boot order entry
  `Internal Storage` (FV app `MsBootPolicy`, param `SSD`) iterates every
  non-USB SimpleFileSystem handle and boots each with the media-default
  file appended, i.e. `\EFI\BOOT\BOOTAA64.EFI` on that volume
  (§1.3). A `pe` FAT volume carrying `EFI\BOOT\BOOTAA64.EFI` is found
  without any manual Boot#### entry, provided UFS enumeration produces
  its FS handle (§2) and no earlier FS handle returns success (§4).
- **`\EFI\Microsoft\Boot\bootmgfw.efi` is never a boot option.**
  No platform/BDS code registers or expands that path as a load option.
  Its only FD11 occurrence is the SecureBootHandler SiPolicy probe
  (§1.4). Windows PE boots because the identical binary sits at
  `EFI\BOOT\BOOTAA64.EFI` (ESPDEST §2 hashes), then BCD → winload.
- **Needed drivers: all present** (UFSDxe, PartitionDxe, DiskIoDxe, Fat,
  BdsDxe, VariableRuntimeDxe, MsBootPolicy, BootManagerMenuApp, UiApp).
  **HakiShim: ABSENT** from FD11 FV (would-be BootOrder[0] no-ops, §1.2).
- **BootOrder verdict: emulated RAM only, rebuilt every temp boot.**
  No RPMB/partition/flash persistence; nothing survives the
  `fastboot boot` session (§3). This resolves ESPDEST §5.4 UNKNOWNs (1)(2)
  and the BootOrder-persistence UNKNOWN.
- **Failure fallback is NOT UiApp.** All options failing →
  `PlatformBootManagerUnableToBoot` → NoBootOS logo, 10 s stall, shutdown
  (§1.5/§4). UiApp is reachable only manually (Volume-Up →
  BootManagerMenuApp, which refresh-enumerates first, §1.6).

## 1. Flow trace (normal temp boot)

### 1.0 BdsEntry skeleton

`UEFI=Mu_Basecore/MdeModulePkg/Universal/BdsDxe/BdsEntry.c`
`BdsEntry()`:

- `:719` `DEBUG ((DEBUG_INFO, "[Bds] Entry...\n"));`
- `:720` `PlatformBootManagerBdsEntry ();` (Silicium: `SetupSecureBoot`
  + `UpdateAcpiTables`, `BootManager.c:232-245`)
- `:927` `PlatformBootManagerBeforeConsole ();` (§1.1 registrations)
- `:972` `PlatformBootManagerAfterConsole ();` (§1.1, no enumeration)
- `:1004-1027` DEBUG dump of all load-option types (§4 lines)
- `:1033` `EfiBootManagerGetBootManagerMenu (&BootManagerMenu);`
- `:1085-1091` `BdsWait` + hotkeys; `:1095`
  `PlatformBootManagerPriorityBoot (&BootNext);` (§1.6)
- `:1141-1146` `EfiBootManagerGetLoadOptions (…, LoadOptionTypeBoot)`
  → `BootBootOptions(...)` loop (**no `EfiBootManagerRefreshAllBootOption`
  anywhere in BdsEntry.c** — asserted by harness). `GetLoadOptions`
  (`BmLoadOption.c:1137`) only reads the BootOrder NV variable and
  dangling-number cleanup; `OptionOrder == NULL` → `NULL` (no implicit
  enumeration).
- `:1154-1167` failure tail: `PcdPlatformRecoverySupport|FALSE`
  (`SiliciumPkg.dsc.inc:92`) skips PlatformRecovery options, and the
  default removable-media option branch is **commented out**
  (`// MU_CHANGE TCBZ2523 - Bds should NEVER boot anything…`,
  `:1161-1167`; the `:839` `FileDevicePath (NULL,
  EFI_REMOVABLE_MEDIA_FILE_NAME)` default is only written as a
  PlatformRecovery#### when recovery support is on, `:862`).
- `:1174` `DEBUG ((DEBUG_ERROR, "[Bds] Unable to boot!\n"));` →
  `PlatformBootManagerUnableToBoot ();` (§1.5)

`BootBootOptions` (`:378-444`): skips inactive (`:403`) and
non-`LOAD_OPTION_CATEGORY_BOOT` (`:411`, i.e. the hidden FV APP options)
entries; on `EFI_SUCCESS` from an option it boots the BootManagerMenu
and breaks (`:431-436`, infinite-retries PCD is `FALSE`,
`MdeModulePkg.dec:1391`, not overridden in a71/Silicium).

### 1.1 PlatformBootManagerLib (Silicium `BootManager.c`)

`UEFI=Silicon/Silicium/SiliciumPkg/Library/BootManagerLib/BootManager.c`
(mapped at `SiliciumPkg.dsc.inc:238`):

- `PlatformBootManagerBeforeConsole()` `:39-61`:
  `:48` `MsBootOptionsLibRegisterDefaultBootOptions ();` then consoles,
  then `:57` `DeviceBootManagerBeforeConsole (NULL, NULL);` (§1.2),
  then `:60` `gUsbControllerInitGuid` signal. This is the **only**
  pre-BDS option-registration point on the normal path.
- `PlatformBootManagerAfterConsole()` `:103-131`: GOP post-setup, boot
  logo (`DisplayBootGraphic (BG_SYSTEM_LOGO)`, `:112`), key callback
  registration (`:118`), `DeviceBootManagerAfterConsole ();` (`:130`).
  **No boot-option creation, no enumeration, no BOOTAA64/bootmgfw
  token** (harness asserts on the function slice).
- `MsBootOptionsLibRegisterDefaultBootOptions()`
  (`…/MsBootOptionsLib/MsBootOptionsLib.c:240-263`) registers FV-file
  options only (each via `CreateFvBootOption`, FV PE32 `ReadSection`
  `:133`, find-or-`EfiBootManagerAddLoadOptionVariable` at
  position `(UINTN)-1` = append `:216`; numbers = lowest free,
  `BmLoadOption.c:409ff`):
  1. `:246` `L"Internal Storage"` → `gMsBootPolicyFileGuid`, param `"SSD"`, ACTIVE
  2. `:247` `L"USB Storage"` → same GUID, param `"USB"`, ACTIVE
  3. `:248` `L"FFU Mode"` → `PcdUfpLoaderFile`, HIDDEN|APP
  4. `:249` `L"Mass Storage Mode"` → `PcdMassStorageFile`, HIDDEN|APP
  5. `:252-257` `GetPlatformBootOptions()` loop — the linked lib is the
     Null one (`SiliciumPkg.dsc.inc:239`,
     `PlatformBootOptionsNull.c`: `*BootOption = NULL;
     *BootOptionCount = 0;`) → **zero** extra options.
  `MsBootOptionsLibGetDefaultBootApp()` (`:75-80`) returns
  `EFI_UNSUPPORTED` — no default-app file path exists anywhere in this
  registration path. The file contains **no** `BOOTAA64`/`bootmgfw`
  token (harness negative assert).

### 1.2 DeviceBootManagerLib (a71Pkg): HakiShim prepend — no-op on FD11

`UEFI=Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.c`
(mapping `a71.dsc:143`, overriding the Null default
`SiliciumPkg.dsc.inc:237`): `FindApplication()` searches FVs for
`mHakiShimFile = 64478724-56DA-44F8-A2D8-0ADCE48D4F4D` (`:38`); on miss
`:159` `DEBUG ((DEBUG_ERROR, "DeviceBootManager: HakiShim %g not found
in any FV\n", …))` and `DeviceBootManagerBeforeConsole` returns without
touching BootOrder (`:240-253`). On hit it would write `Boot####`
(`L"HakiOS"`, `:39`, NV attrs `:33/:199`) and prepend it
(`NewOrder[0] = Number;` `:219`, `SetVariable (BootOrder…)` `:227`).

**FD11 verdict: HakiShim is ABSENT** (GUID/name/UTF-16 strings all 0,
§2) despite `a71.fdf:87` listing its INF — so the prepend never happens
and `Internal Storage` is BootOrder[0]. (Even if present, HakiShim
loads `\EFI\HakiOS\haki.payload`, `HakiShim.c:55` — a different loader,
not Windows.) Its other hooks are stubs (`…AfterConsole/UnableToBoot/
BdsEntry` return immediately, `:255-307`).

### 1.3 The actual Windows discovery: MsBootPolicy "SSD"

`MsBootPolicy` FV app `50670071-478F-4BE7-AD13-8754F379C62F`
(`Common/Mu/PcBdsPkg/MsBootPolicy/MsBootPolicy.inf:13`, present FFS#90):

- Entry (`MsBootPolicy.c:584ff`): param from load option; `'S'` (SSD)
  → `mSddBootSequence = { MsBootHDD, MsBootDone }` (`:28-31`;
  `MsBootHDD=3`, `MsBootPolicyLib.h:21-25`). The Silicium stub lib's
  `MsBootPolicyLibGetBootSequence` → `EFI_UNSUPPORTED`
  (`SiliciumPkg/Library/MsBootPolicyLib/MsBootPolicy.c`) is **not**
  consulted on the SSD path (only the `'M'` default branch calls it).
- First `EfiBootManagerConnectAll ()` (`:636`), `CleanLoadOptions`
  (`:638`, deletes Boot#### not referenced by BootOrder — harmless here,
  fresh emu store §3).
- `MsBootHDD` (`:667-673`): `SelectAndBootDevice
  (&gEfiSimpleFileSystemProtocolGuid, FilterNoUSB)` — **all** non-USB
  SimpleFileSystem handles (every FAT partition PartitionDxe creates),
  `SortHandles` order (`:264`, device-path binary compare), per handle
  (`:340-404`): `"Found %d handles"` / `"%d handles survived filtering"`,
  `MsBootPolicyLibIsDeviceBootable` (Silicium stub: TRUE for any valid
  device path), `"Selecting device %s"` (`:365`), then
  `EfiBootManagerBoot` on a **device-path-only** load option (handle
  path, no file node) → `BmGetNextLoadOptionDevicePath`
  (`BmBoot.c:1752`) → `BmExpandMediaDevicePath` →
  `FileDevicePath (Handle, EFI_REMOVABLE_MEDIA_FILE_NAME)` (`:1139`
  FS-direct, `:1215` under BlockIo). AARCH64 macro:
  `UefiSpec.h:2270` `L"\\EFI\\BOOT\\BOOTAA64.EFI"`.
  So each volume is tried as `<volume>\EFI\BOOT\BOOTAA64.EFI`,
  sequentially, **break on first `EFI_SUCCESS`**, failures fall through
  to the next handle. `bootmgfw.efi` appears nowhere in MsBootPolicy
  (harness: source + PE32 utf16 count 0).
- `USB Storage` option (param `"USB"`): same app, `MsBootUSB` →
  `FilterOnlyUSB` FS handles, 6 s second-chance pause (`:677-695`).

Generic enumeration (`BmEnumerateBootOptions`, `BmBoot.c:2334`, used
only by `EfiBootManagerRefreshAllBootOption` `:2555`) would create one
option per **physical** BlockIo (`LogicalPartition` children skipped,
`:2377-2379`; fixed before removable `:2384`), expanded the same
BOOTAA64 way at boot time — but on the normal path **nothing calls
Refresh** (§1.6 for the manual callers). Either way the expanded file
is BOOTAA64 only; there is no bootmgfw/BCD-path option construction in
Mu BDS, Silicium BootManagerLib, or MsBootPolicy.

### 1.4 bootmgfw path: SecureBootHandler probe only

`SecureBootHandler.h:7` `#define EFI_BOOTMGFW_FILE_PATH
L"\\EFI\\Microsoft\\Boot\\bootmgfw.efi"`, linked into BdsDxe via
PlatformBootManagerLib. `PlatformBootManagerBdsEntry` →
`SetupSecureBoot()` (`SecureBootHandler.c:302`) → per-FS
`ProcessFileSystem` → `FsVolume->Open (…, EFI_BOOTMGFW_FILE_PATH, …)`
(`:201`): **existence check for SiPolicy.p7b management only** (create/
delete `SiPolicy.p7b` next to it); early-returns silently when the
file is absent. It never creates a boot option. This is the blob's
single bootmgfw utf16 hit (BdsDxe PE32, §2).

### 1.5 Unable-to-boot path (no UiApp)

`PlatformBootManagerUnableToBoot()` (`BootManager.c:206-228`):
`DeviceBootManagerUnableToBoot()` (a71 stub no-op), display
`BG_NO_BOOT_OS` logo (FD11 `NoBootOS.bmp` FFS#95 present; on display
failure `Print (L"No Operating System Found! …")` `:217`), `Stall
(10000000)` (`:221`), `gRT->ResetSystem (EfiResetShutdown, …)` (`:224`),
`CpuDeadLoop ()` (`:227`). No BootManagerMenu/UiApp launch on this path.

### 1.6 Manual paths (Volume-Up / UiApp)

- `PlatformBootManagerPriorityBoot` (`BootManager.c:150-175`, called
  `BdsEntry.c:1095` before BootNext/BootOrder): keypad callback flag
  (`KeyCallback.c:20,135` `EnterBootManager()`, set on the Volume-Up
  notify `:27`) → `MsBootOptionsLibGetBootManagerMenu` (`:166`, FV file
  `PcdBootManagerMenuFile` = `EEC25BDC-67F2-4D95-B1D5-F81B2039D11D`
  = BootManagerMenuApp, `SiliciumPkg.dsc.inc:90`;
  `PcdBootManagerInBootOrder|FALSE` `:91` → menu app is **not** written
  into BootOrder, but BdsEntry still obtains it at `:1033` and boots it
  after any successful option, §1.0).
- `BootManagerMenuApp` entry (`BootManagerMenu.c:1055`):
  `EfiBootManagerConnectAll (); EfiBootManagerRefreshAllBootOption ();`
  then the BootOrder menu. **This** is where generic enumeration
  (BOOTAA64 device options → NV Boot####) happens — manually, after
  Volume-Up, mid-session only (§3).
- `UiApp` (`462CAA21…`, FFS#75): its `UiEntry` also Refreshes
  (`FrontPage.c:1030`), but no source references its GUID to launch it
  (harness grep: only its own `.inf`); BDS never auto-launches it. The
  "BootToFwUi" fast path (`BdsEntry.c:1058`) boots BootManager**Menu**
  (the menu app), not UiApp, and requires OsIndications set by a booted
  OS — absent on temp boot (emu store starts empty, §3).

## 2. Driver presence table (FD11 FV, live parse)

Inner FVMAIN: 97 FFS (82 DXE_DRIVER `0x07`, 8 RAW, 6 APPLICATION,
1 DXE_CORE), `FvLength` 9,232,384 (harness). Necessary chain for
`pe` discovery: UFSDxe (UFS BlockIo) → DiskIoDxe → PartitionDxe
(GPT children) → Fat (SimpleFileSystem) → MsBootPolicy/BdsDxe.

| Module | GUID | FFS# | Type | Size | APRIORI | Verdict |
|---|---|---:|---|---:|---|---|
| UFSDxe | `0D35CD8E-97EA-4F9A-96AF-0F0D89F76567` | 47 | DXE | 114758 | AP28 | PRESENT |
| PartitionDxe | `1FA1F39E-FEFF-4AAE-BD7B-38A070A3B609` | 35 | DXE | 90170 | AP25 | PRESENT |
| DiskIoDxe | `6B38F7B4-AD98-40E9-9093-ACA2B5A253C4` | 34 | DXE | 83508 | AP24 | PRESENT |
| Fat | `961578FE-B6B7-44C3-AF35-6BC705CD2B1F` | 36 | DXE | 107048 | AP29 | PRESENT |
| BdsDxe | `6D33944A-EC75-4855-A54D-809C75241F6C` | 74 | DXE | 437902 | AP44 | PRESENT |
| VariableRuntimeDxe | `CBD2E4D5-7068-4FF5-B462-9822B4AD8D60` | 12 | DXE | 117342 | AP31 | PRESENT |
| MsBootPolicy | `50670071-478F-4BE7-AD13-8754F379C62F` | 90 | APP | 408124 | — | PRESENT (SSD discovery, §1.3) |
| BootManagerMenuApp | `EEC25BDC-67F2-4D95-B1D5-F81B2039D11D` | 89 | APP | 148580 | — | PRESENT (= PcdBootManagerMenuFile) |
| UiApp | `462CAA21-7614-4503-836E-8AB6F4662331` | 75 | APP | 136288 | — | PRESENT (manual only) |
| UFPLoader / MassStorage | `CC680C97…` / `FB14ECD8…` | 91/93 | APP | 75316/349752 | — | PRESENT (hidden options) |
| HakiShim | `64478724-56DA-44F8-A2D8-0ADCE48D4F4D` | — | — | — | — | **ABSENT** (GUID, name, `HakiOS`/`HakiShim` utf16 all 0) |
| SdccDxe | `F10F76DB-42C1-533F-34A8-69BE24653110` | 46 | DXE | 110680 | AP27 | PRESENT (not needed for UFS `pe`) |

APRIORI/AP numbers per `acpi/DXEPOST-AUDIT.md` (73-GUID payload
re-asserted live by harness: DiskIo/Partition/UFS/Fat/Variable/Bds all
in APRIORI, Partition before BdsDxe). `UefiBootManagerLib` is a library,
not an FFS: linked into BdsDxe/MsBootPolicy/BootManagerMenuApp — proven
by PE32 utf16 `\EFI\BOOT\BOOTAA64.EFI` count = 1 in each (UiApp 0;
BdsDxe additionally 1× bootmgfw from §1.4 — harness asserts all counts).
VariableRuntimeDxe PE32 contains `emulated non-volatile` (§3).

Caveat: presence ≠ device success. UFSDxe/PartitionDxe bind on the UFS
LUNs is a device-test property (stock Qualcomm drivers); host-side this
lane proves only FV presence + dispatch order.

## 3. NVRAM persistence + compiled defaults

- **Store: emulated RAM.** `SiliciumPkg.dsc.inc:83`
  `PcdEmuVariableNvModeEnable|TRUE` (dec default FALSE,
  `MdeModulePkg.dec:2092`; no a71.dsc override;
  `PcdEmuVariableNvStoreReserved` unset anywhere in a71/Silicium, grep 0).
  `VariableNonVolatile.c:304-312`: emu branch →
  `InitEmuNonVolatileVariableStore` (`:45`): `AllocateRuntimePool
  (PcdVariableStoreSize)` (`:56-63`, size `0x10000`,
  `MdeModulePkg.dec:1495`), formats in RAM when invalid
  (`SetMem (…, 0xff)` + header, `:92-101`), prints
  `"Variable driver will work at emulated non-volatile variable mode!"`
  (`:311`). `VariableDxe.c:670-696`: emu mode never registers the FTW
  notify ("does not depend on FVB and FTW"). Flash-NV PCDs
  (`PcdFlashNvStorageVariableBase/Size` etc.) are 0/unset in this build.
  **No RPMB, no partition, no FD-relative flash backing.**
- Consequence: every `fastboot boot out/Mu-a71-boot.img` (temp RAM FD)
  starts from an empty store. BootOrder/Boot#### written during the
  session (registrations below, Refresh at the menu, any OS runtime
  writes) die at reset/power-off. Within one boot session they persist
  (runtime pool), so a warm reset that keeps runtime memory would keep
  them — not relied on by any flow here.
- **Compiled defaults: none as variables.** No Boot0000/UiApp default
  is compiled into the FV. Each boot, BeforeConsole **recreates** the
  FV options in the store in order (§1.1): `Internal Storage` (expected
  Boot0000), `USB Storage` (Boot0001), `FFU Mode`/`Mass Storage Mode`
  (hidden APP) — exact numbers are lowest-free at registration; the
  §4 dump lines are ground truth. HakiShim prepend is a no-op (absent).
  BootManagerMenuApp gets **no** BootOrder entry
  (`PcdBootManagerInBootOrder|FALSE`, `dsc.inc:91`;
  `BmBoot.c:2770-2772` only adds it when TRUE) — BdsEntry uses the
  in-memory menu option instead.
- **Windows entry auto-created on first enumeration?** Only in the
  Refresh sense: running the menu (Vol-Up) or UiApp creates NV
  device-path Boot#### options (description per physical device,
  file appended at boot time, BOOTAA64). They are emu-store writes —
  gone next temp boot — and there is **no** bootmgfw-path entry type.
  Normal boot creates no Windows entry at all; MsBootPolicy's per-volume
  attempts are transient in-memory options (`MsBootPolicy.c:377-395`).

## 4. Photo/boot expectation after PE deploy

Setup: `pe` FAT volume on UFS with `EFI\BOOT\BOOTAA64.EFI` (+ BCD tree).
Serial/screen in order (DEBUG strings verbatim; DXE dispatch stages per
`DXEPOST-AUDIT.md` §Photo-match):

1. … `Loading driver …` lines through `BdsDxe` (S14 tail included).
2. `[Bds] Entry...`
3. SecureBoot scan + ACPI update (silent on success).
4. `DeviceBootManager: HakiShim 64478724-… not found in any FV` —
   **expected DEBUG_ERROR line** on FD11 (absent HakiShim, §1.2).
   (FV-option registration failures would instead print
   `…Failed to Create a New FV Boot Option!…`.)
5. Variable emu line (VariableRuntimeDxe, earlier DXE):
   `Variable driver will work at emulated non-volatile variable mode!`
6. Screen: Silicium boot logo (`BG_SYSTEM_LOGO`). **No**
   `[Volume Up] Boot Manager` wait text: `a71.dsc:52`
   `PcdPlatformBootTimeOut|0` overrides `dsc.inc:89` `|3`, so
   `BdsWait` (`BdsEntry.c:318-364`) prints only
   `[Bds]BdsWait ...Zzzzzzzzzzzz...` then immediately
   `[Bds]Exit the waiting!` (loop body never runs).
7. Dump block:
   `[Bds]OsIndication: 0000000000000000`,
   `[Bds]=============Begin Load Options Dumping ...=============`,
   `    Boot0000: Internal Storage \t\t 0x0001` (expected numbers per
   §3), `Boot0001: USB Storage …`, hidden FFU/Mass lines,
   `[Bds]=============End Load Options Dumping=============`.
8. MsBootPolicy (BootOrder[0]): `MsBootPolicyEntry parameter = SSD`,
   `MsBootPolicyEntry starting with parm S`,
   `Attempting boot type 3` (MsBootHDD), `Found N handles`,
   `N handles survived filtering`, then per non-USB FS handle
   `Selecting device <device-path text>`:
   - non-`pe` volumes: `\EFI\BOOT\BOOTAA64.EFI` load fails → next handle
   - `pe` handle: BOOTAA64.EFI loads → **Windows Boot Manager screen**
     (bootmgfw binary) → BCD → WinPE. BDS does not resume/print more.
     (If BOOTAA64 ever *returned* success, BdsEntry would then boot the
     BootManagerMenuApp — `BdsEntry.c:431-434` — the only post-success
     menu sighting.)
9. Volume-Up held instead → step 8 replaced by BootManagerMenuApp menu
   (after ConnectAll+RefreshAll): enumerated device entries selectable;
   choosing the `pe` entry boots the same BOOTAA64 path.

Failure branch (no BOOTAA64 on any FS / UFS FS handles absent):
`USB Storage` option retries USB enumeration (6 s pause,
`MsBootPolicy.c:688-695`), hidden options skipped, then
`[Bds] Unable to boot!` (DEBUG_ERROR), NoBootOS logo screen
(`No Operating System Found!…` text only if logo display fails),
10 s stall, shutdown/reset. **No UiApp shell, no menu** automatically.

Open at device test (unchanged): FS-handle sort position of `pe`
among other UFS FAT volumes, UFSDxe bind success, BCD device path.

## 5. Harness / logs / cleanup

`scripts/test-bdswin.py` (stdlib only): snapshot-first source-token
asserts (§1 quotes/negatives, incl. AfterConsole slice, BdsEntry no-
Refresh, MsBootPolicy SSD chain, emu-variable tokens) + FD11 FV asserts
(size/sha, 97 FFS, §2 presence table, HakiShim absent, PE32 utf16
counts, APRIORI). Snapshot lives in `tmp/phase-bdswin/src/` and is
deleted by the harness in `finally` (parent rmdir if empty).

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-bdswin.py` | **PASS rc0** (95 PASS) | `logs/phase-bdswin-harness.log` |
| `python3 scripts/test-bdswin.py --seed` | **FAIL rc1**, 1 assert (BOOTAA64→BOOTXX64 flip in tmp UefiSpec.h snapshot) `SEED-DETECTED` | `logs/phase-bdswin-seed.log` |
| post-cleanup rerun | **PASS rc0** | `logs/phase-bdswin-harness-postclean.log` |

Logs: `logs/phase-bdswin-{probe1,…,probe9,fvprobe,strprobe,harness,seed,harness-postclean,cleanup}.log`.
Scratch `tmp/phase-bdswin/` deleted; verified absent in cleanup log.
Deliverables only: this audit, `scripts/test-bdswin.py`, `logs/phase-bdswin-*.log`.
