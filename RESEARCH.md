# Research — Windows 11 ARM on Galaxy A71 (SM-A715F)

Host-side only. No device touched. Private calibration data from any
device was never published; nothing here assumes it.

## Exact sources used (commits recorded)

| Repo | Commit | Date | Notes |
|---|---|---|---|
| NoNameBuilder/hakios | `7f8ded7158576897706146550454d9d08b5d2837` | 2026-12-10 | branch `devices`; `a71/` Darwin/XNU port + `a71Pkg` Mu-Silicium platform |
| Project-Silicium/Mu-Silicium | `0ae47b9ee63aacc8bca7122e3572eecc284e92d6` | 2026-12-10 | upstream; submodules NOT initialized locally (~5 GB recursive) |
| Project-Silicium/Silicium-ACPI | `d95abf48088db3ee186d9c218d924fdfecd0673d` | 2026-12-09 | Moorea common tables only; surya/a52q DSDTs exist |
| Project-Aloha/windows_silicon_qcom_moorea | `3a2f39bc612f648c1e12c6dfa38821229b0e95c7` | 2026-05-08 | SM7150 QRD/IDP WOA BSP, 109 INFs |
| LineageOS/android_kernel_samsung_a71 | `1ba7a90fd164cd9e1137d72e63949178e73afc51` | 2026-01-18 | overlay `sm7150-sec-a71-eur-overlay-r07.dts` |
| LineageOS/android_device_samsung_a71(-common) | `db7cbe0…` / `79a66bc…` | 2026 | proprietary-files firmware lists |
| sm7150-mainline/linux | `v7.2` `fd78d17…`; `next` `adb017e…` | 2026-06-27 / 2024-06-20 | `sm7150-samsung-a715f.dts` exists only on `next` |

Logs: `logs/clone.log`, `logs/hakios-a71-uefi-files.txt`,
`logs/mu-silicium-status-excerpts.txt`, `logs/pkg-compare.txt`,
`logs/a71-overlay-r07-compatibles.txt`, `logs/a71-key-nodes.txt`,
`logs/moorea-woa-inventory.txt`.

## What hakios actually is (corrected premise)

The task premise said "hakios uses Mu Silicium" for Windows. Reality:
hakios is a Darwin/XNU kernel project. Its `a71/` package boots the
phone into iPadOS via a Mu-Silicium-derived UEFI platform `a71Pkg`,
itself derived from Samsung `a52qPkg` (SM7125) with SM7150 phoenix
DXE binaries, on the MooreaPkg SM7150 base. Its extra DXEs
(HakiShim, DeviceBootManagerLib, SecLogSerialPortLib, DecompressDxe,
A71KeysDxe) exist to load XNU — they are not Windows components and
should be dropped, not kept, for a Windows build. Status conflicts
preserved: `a71/README.md` says the kernel boots full-screen on the
phone and pid1 checks passed then stopped; `a71/porting.toml` still
marks all areas `planned`. Both recorded; neither proves Windows.

Reuse value for Windows, honestly: the memory map
(`0x80000000` DRAM, FD `0x9FC00000+0x300000`, display reserve),
stock UFS DXE extraction script (`extract-stock-drivers.py` — critical,
phoenix UFSDxe hard-resets this phone), panel GOP quirk, key DXE, and
the offline `verify.py` style. `scripts/fdbuild.sh` hardcodes the
author's `/home/signalss/a71/uefi` path — replicate intent, not path.
(Phase 2 correction: that checkout is Mu-Silicium `6f7443ae…` with
submodules initialized and a prior `Build/`; its `a71Pkg/a71.dsc`
is byte-identical to hakios-devices' source copy. It served as
`MU_SILICIUM_SRC` for the phase-2 FD build.)

## Sister sweep (evidence, not vibes)

Mu-Silicium `Status.md` at the commit above:

- **surya** (Poco X3 NFC, SM7125): Active, Windows Boot ✅. Windows:
  storage/SD/buttons/battery/USB host/WLAN/CPU/touch/BT/GPS/mobile
  data/display ✅; charging/NFC/USB device ⚠️; GPU/camera/speakers/
  mic/vibration/sensors/fingerprint ❌.
- **a52q** (Galaxy A52 4G, SM7125): Active, Windows Boot ✅, drivers
  "not published yet, WIP". WLAN/touch/CPU/display/storage ✅;
  GPU/camera/audio/sensors/BT/GPS/mobile-data ❌.
- **phoenix** (Poco X2, **SM7150** — the actual sister SoC): Inactive,
  UEFI display/storage/buttons/USB-device/mass-storage ✅, Windows
  Boot ❌, no ACPI DSDT.

Renegade Project matrix, SD730G/SM7150: USB W, Type-C PD P,
DisplayPort N, Storage Y, CPU U, GPU N, I2C N, Audio N, Video N,
WiFi N, Bluetooth N, Cellular N/N, Camera N, Sensors N, Suspend U.
For SM7125 it claims GPU Y — conflicts with Mu-Silicium GPU ❌;
preserved, unresolved, and irrelevant to SM7150 until proven.

Silicium-ACPI: Moorea dir holds only minimal common tables
(APIC/CSRT/FACP/IORT/PPTT…), no device DSDT. surya DSDT uses
`PSUB "IDP07150"`; a52q DSDT uses `PSUB "IDP07180"`. An A71 DSDT must
be authored (new `PSUB`, e.g. SM7150 Samsung), not copied.

Moorea WOA BSP (Project Aloha): full SM7150 driver set for Qualcomm
QRD/IDP boards — Audio, Battery, Bluetooth, Camera, Cellular, GPS,
Graphics (`ACPI\QCOM143A`), HALs, SAR, Sensors, SOC (UART `QCOM1418`,
I2C `QCOM1411`), USB/USBFn/USBHost, WLAN (`QCOM&DEV_142B`). Device
INFs carry `SUBSYS_IDP07150` / `SUBSYS_QRD07150` (+ `IDPA7150`/
`QRDA7150` spellings in some INFs). **No A71/Samsung SUBSYS exists.**
Match strategy: new DSDT emits an A71 `SUBSYS`; add it to the Moorea
INFs (the BSP ships as source + INFs, so this is an edit, not a
binary hack). Whether each driver binds to real A71 silicon is
unproven — QRD uses different PMIC/codec/camera wiring than Samsung.

edk2-porting issue #430 ("Add support for SM7150 (Galaxy A71 4G,
WoA)", opened 2025-10-01) is an unimplemented request. No Windows
boot claim for SM7150-A71 was found anywhere in this pass.

## Boot model classification

Retail-unlock: unlocked bootloader (user's own, however obtained — no
instructions here, none needed for host work), UEFI from Mu-Silicium
`a71Pkg` lineage loaded as the boot image, GPT disk on UFS with ESP +
Windows partitions. Firmware-boot path gate: **blocked** until a
demonstrated UEFI→Windows boot on the exact variant exists. Circuit
foundations (UEFI display/storage/buttons) are demonstrated on
phoenix and, for Darwin, on A71 itself; Windows specifically is not.

## ACPI vs Device Tree decision

Windows on Snapdragon uses ACPI. Decision: **author an ACPI DSDT for
A71 from Moorea common tables + surya/a52q DSDT patterns + mainline
`sm7150-samsung-a715f.dts` wiring**, with `PSUB` set to a new A71
value. Do not attempt DT→Windows. Keep the a71 DT (hakios `a71.dts`,
mainline a715f) as the wiring reference only.

## Ranked risks

1. **No Windows ACPI DSDT for A71** — must be written; wrong clocks/
   regulators brick boot silently. Highest effort, gating.
2. **UFS DXE mismatch** — phoenix UFSDxe resets the phone
   (`TZBSP_ERR_FATAL_SMMU_FAULT`). Stock A71 UFSDxe extraction is
   mandatory before any FD attempt. (Already solved by hakios script.)
3. **Panel/GOP quirks** — stock DisplayDxe QueryMode `{4096,1080}`
   pin already known; Windows display driver (`QCOM143A`) may not
   accept the Samsung panel init sequence.
4. **SUBSYS binding** — Moorea INFs won't install/bind until A71
   SUBSYS added per-INF; some drivers may still reject real hardware.
5. **Touch controller population split** — SEC Y771 vs ST FTS vs
   Synaptics by revision; needs per-unit board-ID check (host-side
   impossible; document both).
6. **Charging/fuel-gauge** — s2mu106/pca9468/smb1390 stack is Samsung
   custom; Moorea Battery drivers target QRD PMICs. Safety-relevant:
   wrong charger config can damage the cell. Conservative: no charge
   control until understood.
7. **GPU/camera/audio/sensors** — absent on every sister in Windows;
   plan for basicfb-class display and no camera/audio initially.
8. **PIL firmware regions** — ADSP/CDSP/modem loading unhandled for
   Windows (hakios leaves `[AUTO]`/`[RETAIL]` empty); WLAN/BT/modem
   may fail to start.

## Cheapest host falsifiers (run before any device claim)

1. `make validate` — config/partition/GPT self-check (this scaffold).
2. Build a71 FD host-side: init Mu-Silicium submodules, replicate
   hakios `fdbuild.sh` intent with stock UFSDxe, compile `a71Pkg`.
   Failure here kills the project cheaply. **Not yet attempted** —
   submodules (~5 GB) not initialized in this pass; recorded as the
   next step, not claimed done.
3. INF SUBSYS audit: grep Moorea INFs for `SUBSYS_`, confirm each
   needed controller's INF exists and would bind given A71 `PSUB`.
   (Partially done — see `logs/moorea-woa-inventory.txt`.)
4. ACPI compile: build the new DSDT with `iasl`, cross-check every
   `_CRS`/IRQ/GPIO against mainline a715f dts + overlay r07.
5. GPT image assembly from user ISO + `validate.py` hash/size checks
   (scaffold below; needs user ISO, absent here → fails cleanly).

## Subagent-2 recommendation

Do not write drivers first. Order: (1) host-build a71 FD with stock
UFSDxe and prove it compiles; (2) author minimal ACPI DSDT +
`PSUB`, compile with iasl, audit against dts wiring; (3) add A71
SUBSYS to Moorea BSP INFs for storage/USB/UART/I2C/display/WLAN/BT
only; (4) assemble GPT image from user ISO. GPU, camera, audio,
sensors, fingerprint, charging control: explicitly out of scope
until Windows boots to desktop on basicfb + touch. If step 1 or 2
fails irrecoverably, stop — the honest verdict stays "not yet".

## Scaffold shipped here

`Makefile`, `build.sh`, `config/a71.env.example`, `scripts/make-gpt.py`
(GPT: 512 MiB ESP + Windows partition, CRC-correct headers),
`scripts/validate.py` (config existence, partition sizes, GPT
header/entry CRCs, file hashes), `scripts/build-check.sh` (host
tool/submodule presence check; currently reports the uninitialized-
submodule blocker instead of pretending to build).

## Phase 2 (executed host-side; exact commands and results)

References cloned shallow into `tmp/reference/` at the exact commits:
`windows_silicon_qcom_moorea@3a2f39b`, `Silicium-ACPI@d95abf4`
(both verified by `git rev-parse`). Disk: 47 GiB free at start.
`iasl` (ACPI CA 20251212) present on host.

### Step 1 — validate / build-check: PASS with expected absences

`make validate` → config/partition/doc checks PASS; `iso-present`
and `drivers-present` FAIL (expected: no user ISO/drivers yet —
by design, not scaffold bugs). GPT self-test: 4 GiB test image,
header CRC + entries CRC PASS (`logs/phase2-gpt-selftest.log`).
`scripts/build-check.sh` paths updated to phase-2 locations
(`MU_SILICIUM_SRC` env, `tmp/fdbuild/uefi`, FD presence, `iasl`).

### Step 2 — FD build: PASS (with stated caveat)

Inputs turned out to already exist on this host from the hakios
work (user's own tree, copied — never modified in place):
Mu-Silicium checkout `/home/signalss/a71/uefi@6f7443ae` (submodules
initialized), Mu_Basecore feed with built `GenFw`, CLANGPDB clang
toolchain, and the stock A71 `xbl.elf`. No 5 GB submodule init was
needed. Exact env used is recorded in `logs/phase2-fdbuild.log`
head; the reusable form is `scripts/fd-build.sh` driven by
`config/a71.env` vars (`A71_STOCK_XBL`, `MU_SILICIUM_SRC`,
`MU_EDK2_DIR`, `A71_CLANG_BIN`, optional `UNIXNU_PACKAGES`).
Without env it fails cleanly naming the missing input
(`logs/phase2-fdbuild-noenv.log`).

Extraction first: `extract-stock-drivers.py <stock xbl.elf>` →
42 drivers, 0 missing; UFSDxe PE sha256
`064d4a6b9c5c28cba54082533be379049261a2a3e3812febd55802c46a038778`
(FFS GUID `0D35CD8E-97EA-4F9A-96AF-0F0D89F76567`), identical to
hakios' known-good value. Extracted `.efi`/`.depex` are gitignored
(`.gitignore`); only hashes in logs.

Build (hakios `fdbuild.sh` intent): BootShim
(`FD_BASE=0x9FC00000 FD_SIZE=0x300000`), then
`build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b DEBUG
-t CLANGPDB -D FD_BASE=0x9fc00000 -D FD_SIZE=0x300000
-D FD_BLOCKS=768 -D DEVICE_MODEL=0 -D ENABLE_SECUREBOOT=0` →
`- Done -`, total 74 s. Artifact:
`Build/a71Pkg/DEBUG_CLANGPDB/FV/SILICIUM_UEFI.fd`, 3,145,728 bytes,
sha256 `f4fbe70420f67b521b97a21201bd2ecab1e6c36dcb8c99947cf2b83a637a26cf`.
Two trivial scaffold bugs were found and fixed en route (build-type
argument splitting; `CLANG_BIN` trailing slash). Log:
`logs/phase2-fdbuild.log`.

Caveat (load-bearing): this FD is hakios `a71Pkg` unmodified —
ACPI component still commented out in `a71.dsc:147-150`
("a71 ACPI tables are not extracted yet") and the Darwin loader
DXEs (HakiShim etc.) are still included. The build proves the
UEFI platform compiles host-side with the phone's own DXEs; it is
NOT yet a Windows FD. Exact missing input for the Windows variant:
nothing — the DSDT AML now exists (`acpi/DSDT.aml`) and must be
wired as an `AcpiTables` component with the Moorea common tables
(APIC/CSRT/DBG2/FACP/FACS/GTDT/IORT/MCFG/PPTT from
Silicium-ACPI `Silicon/Qualcomm/Moorea/`), then rebuilt. That is
phase 3, first item.

### Step 3 — ACPI DSDT: compiles

New `acpi/a71.dsl` + `acpi/AUDIT.md`. PSUB = `SEC07150` (choice
recorded in AUDIT.md). Patterns from surya/a52q DSDTs
(Silicium-ACPI@d95abf4); every address/IRQ/GPIO from sm7150.dtsi /
sm7150-samsung-a71.dts in the local mainline checkout (phase-1
cited the upstream `sm7150-samsung-a715f.dts` on `next`; AUDIT.md
records the files actually read and line numbers). Devices:
PEP0/SPMI/SCM0/PMIC/PM01/PMAP stubs, GIO0, MMU0 (81 stock-DTB
IRQs), UFS0, SDC2 (cd TLMM88), UCS0+URS0/USB0 DWC3, UARD debug
UART, I2C SE0/SE7/SE9 controllers (no children), GPU0 placeholder
(no accel claimed), BTNS volume-up only, CPU0–7 presence.
`iasl -p acpi/DSDT acpi/a71.dsl` → successful, 0 errors, 1 warning
(SDC2 `_DIS` without `_SRS`, mirrored from surya), 2831-byte AML
(`make acpi`, log `logs/phase2-iasl.log`).

Conflicts preserved, not silently resolved: no touch child on
IC07 (SEC Y771 vs ST FTS vs Synaptics), no charger/fuel-gauge
nodes (s2mu106 vs s2mu107 populations). Volume-down (PON resin)
omitted from BTNS with reason in AUDIT.md.

### Step 4 — Moorea INF SUBSYS patch: PASS

Finding: Moorea INFs are UTF-16LE; only BT (DEV_1471), WLAN
(DEV_142B) and Graphics (DEV_143A) carry `&SUBSYS_` Models lines.
USB (QCOM1426/QCOM1497/QCOM147D/QCOM14A9), UART (QCOM1418), I2C
(QCOM1411), GPIO (QCOM140D) bind by plain HID — no edit needed.
Storage: no UFS/SDHCI INF ships in the BSP at all. Patch scope
honored: no GPU-camera-audio-sensor-fingerprint-charging INFs
touched except the single display line the task listed (DXKM).
`scripts/patch-moorea-infs.py` duplicates each IDP07150/IDPA7150
Models line as `SUBSYS_SEC07150` (deduped per install section;
WLAN keeps both `ndi` and NMODEM variants) →
`patches/moorea-a71-subsys.patch` (5 added lines, 4 INFs).
`scripts/audit-infs.py`: before = FAIL (4 NEEDS PATCH),
after = PASS (`logs/phase2-audit-infs-before.log`,
`logs/phase2-audit-infs-after.log`). Caveat: WLAN/BT ACPI
subsystem nodes do not exist in the phase-2 DSDT yet, so those
INF lines are ahead of the tables; bind remains unproven.

### Step 5/6 — wiring + verification

`Makefile`: `fd-build`, `acpi`, `inf-patch`, `inf-audit` targets,
all failing cleanly with the missing input named.
`config/a71.env.example` documents the five phase-2 env vars.
Verification logs in `logs/phase2-*.log`: validate (expected
ISO/drivers FAILs only), iasl success, INF audit PASS, GPT CRCs
PASS, fd-build no-env clean failure, build-check PASS with env.

### Remaining blockers (ordered)

1. Wire `DSDT.aml` + Moorea common tables into an `AcpiTables`
   component in `a71Pkg`, drop Darwin DXEs, rebuild FD (phase 3).
2. No demonstrated UEFI→Windows boot for SM7150-A71 exists
   anywhere; phoenix (same SoC) is Windows Boot ❌ upstream.
3. PEP0/PMIC/CPU method bodies (thermal, PMCF, _LPI), WLAN/BT
   subsystem ACPI, touch per-population driver, Samsung charger
   stack — all open. GPU/camera/audio/sensors stay out of scope.
4. GPT image assembly needs the user's Win11 ARM ISO + drivers.

## Phase 3 (executed host-side; exact commands and results)

### Step 1 — BL package: MATCH, usable stock source

`unzip` → one `BL_...tar.md5` (64,655,472 B) + Samfw info txt.
Samsung trailer verify: last line `a8415df5c746315b00d94f8e5c12f719
BL_...tar` after tar EOF padding; md5 of prefix = declared → MATCH
(`logs/phase3-bl-md5verify.log`). `tar -xf` works despite trailer.
21 partitions, all `.lz4`: abl, xbl, xbl_config, tz, hyp, devcfg, aop,
bksecapp, cmnlib, cmnlib64, keymaster64, qupv3fw, sec, apdp, msadp,
storsec, vaultkeeper, NON-HLOS, dspso, uefi_sec, vbmeta — sizes +
sha256 in `logs/phase3-bl-inventory.log`.
`lz4 -dc xbl.elf.lz4` → 4,194,304 B ELF, sha256
`abd42e71ecc2f73148ded6aa9f17c860f3dd1d3cded9bcd660653510dc8f3500`,
byte-identical (`cmp`) to phase-2 stock xbl.
`extract-stock-drivers.py` on BL xbl → 42 drivers, 0 missing;
UFSDxe PE sha256
`064d4a6b9c5c28cba54082533be379049261a2a3e3812febd55802c46a038778`
→ MATCH known-good. BL package proven as stock source; build still
points `A71_STOCK_XBL` at the identical phase-2 file (paths recorded
in gitignored `config/a71.env`, recovered from phase-2 log).

### Step 2 — ACPI wiring + Darwin removal (minimal patch)

Sister pattern (surya/a52q in Mu-Silicium tree): `DeviceBuild.py`
PackagesPath includes `Silicium-ACPI`, `Silicium-ACPI/Platforms/<vendor>`,
`Silicium-ACPI/Silicon/Qualcomm`; DSC `[Components]` lists
`<plat>/AcpiTables.inf` (resolves to Silicium-ACPI platform dir,
GUID `7E374E25-8E01-4FEE-87F2-390C23C606CD`, USER_DEFINED, binaries
`DSDT.aml` + `Common/SSDT.aml` + `<Silicon>/APIC..PPTT.aml`); FDF adds
`AcpiTableDxe` + `AcpiPlatformDxe` + `RuleOverride = ACPITABLE`.
Silicium-ACPI submodule already in tree at d95abf4 lineage (checked
in copied tree; no clone needed). Moorea common = SM7150-native:
FACP FACS/DSDT addresses 0 (filled by AcpiPlatformDxe), APIC GIC
redistributor `0x17A60000`, IORT SMMU `0x15000000` match INVENTORY;
no FD `0x9FC00000`/DRAM `0x80000000` conflict. Recorded conflict:
Moorea IORT second SMMU node `0x05040000` has no A71 DSDT device;
reused as-is, not rebuilt.

Change set = `patches/a71pkg-windows-acpi.patch` (diff pristine vs
edited copy; applies to copied Mu-Silicium tree root):
`a71Pkg/a71.dsc` — ACPI component on (`a71/AcpiTables.inf`), HakiShim
component off, SecLogSerialPortLib + DeviceBootManagerLib overrides
removed (SiliciumPkg.dsc.inc defaults, as sisters);
`a71Pkg/a71.fdf` — HakiShim INF off, ACPI block on;
new `Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf` (surya binary
list verbatim, Moorea set). DSDT AML itself is not in the patch:
`scripts/fd-build-windows.sh` builds `acpi/DSDT.aml` via iasl (DSDT
reused as-is; no AUDIT.md change needed — no compile/boot-critical fix
was required) and copies it into the tree.

Darwin inventory + decisions: `logs/phase3-darwin-dxes.log`.
Removed: HakiShim, DeviceBootManagerLib, SecLogSerialPortLib
(overrides only; files stay in tree). Kept: A71KeysDxe (generic UEFI
SimpleTextInput). DecompressDxe: never in build lists (serves absent
UniXNURamDiskDxe), nothing to remove.

### Step 3 — reproducible build wiring

`scripts/fd-build-windows.sh`: sources `config/a71.env` (exported vars
win), copies Mu-Silicium tree if absent (same rsync excludes as
fd-build.sh), applies patch (reverse dry-run = already applied),
builds+copies DSDT.aml, runs `scripts/fd-build.sh`, copies FD to
`out/SILICIUM_UEFI-windows.fd` + sha256/size. `scripts/fd-build.sh`
gained only the three Silicium-ACPI PACKAGES_PATH entries (sister
DeviceBuild.py parity; harmless for plain build). Makefile:
`fd-build-windows` added; `fd-build` unchanged.

### Step 4 — Windows FD build: PASS, ACPI verified in FD

`make fd-build-windows` → `- Done -` (25 s), `FVMAIN_COMPACT` 50% full.
Artifact `out/SILICIUM_UEFI-windows.fd`, 3,145,728 B, sha256
`55e9b2b4601cd430961cef0f73c8f49e1bb77a1f0d37f32d8c45540a1ea2e99a`
(`logs/phase3-fdbuild-windows.log`). No UNIXNU_PACKAGES needed.
Verification (`logs/phase3-fd-verify.log`): raw FD strings = 0 (FVMAIN
LZMA-compressed); pre-compression FFS GUID `7E374E25…` holds 11 RAW
sections — SSDT 61, DSDT 2831 (byte-identical to `acpi/DSDT.aml`,
contains `SEC07150`), APIC 724, CSRT 27457, DBG2 348, FACP 276,
FACS 64, GTDT 156, IORT 3627, MCFG 108, PPTT 414 (payload = source AML
size each); AcpiTableDxe (`9622E42C…`) + AcpiPlatformDxe (`CB933912…`)
FFS present in FVMAIN map. Darwin survivors: `HakiShim` ×1 = comment
in `RawFiles/uefipil.cfg`; `UniXNU` = host build-path strings in DEBUG
messages; A71Keys ×2 = kept driver.

### Step 5 — sanity

`make acpi` PASS (2831 B, 0 errors — `logs/phase3-iasl.log`).
`make validate` — only expected iso-present/drivers-present FAILs
(`logs/phase3-validate.log`). Plain `make fd-build` with env sourced
→ `- Done -` (`logs/phase3-fdbuild-plain-regression.log`); without env
fails cleanly naming A71_STOCK_XBL (phase-2 behavior preserved).

### Remaining blockers (ordered)

1. No demonstrated UEFI→Windows boot for SM7150-A71 exists anywhere;
   this FD is host-built only, never flashed or device-tested.
2. PEP0/PMIC/CPU method bodies stub-only; WLAN/BT ACPI subsystem
   nodes absent (SEC07150 INF lines ahead of tables); touch
   per-population driver and Samsung charger stack open.
3. Moorea IORT extra SMMU `0x05040000` node vs A71 single-SMMU DSDT —
   resolve when boot tested (rebuild IORT without it, if needed).
4. GPT image assembly needs the user's Win11 ARM ISO + drivers.
