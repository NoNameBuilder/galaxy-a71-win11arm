# Windows 11 on the A71: media, partition change, install

Status: plan only. Nothing here has run on the phone. Facts below come from
`tmp/gpt4k.bin`, `tmp/gpt-backup.bin` and `tmp/esp.dump`, which were read from
the phone earlier.

## The disk as it is

Logical block size 4096 B, 31,218,688 blocks (128 GB). GPT, 36 entries,
primary array at LBA 2, backup entries at 31,218,655..31,218,656, backup header
at 31,218,687.

| # | name | first LBA | last LBA | size |
|---|------|-----------|----------|------|
| 32 | linux | 2,475,264 | 11,706,868 | 36,060 MiB |
| 34 | hakios | 11,706,869 | 20,937,473 | 36,057 MiB |
| 35 | win | 20,937,474 | 30,170,078 | 36,064 MiB |
| 33 | winpe | 30,170,079 | 31,218,654 | 4,096 MiB |

`winpe` is the only FAT32 volume and the only one with `\EFI`, so it is the
ESP *and* it carries a 593 MB `\sources\boot.wim`. The other 3.5 GB of it are
free. "Remove WinPE" therefore means: delete the WinPE payload and shrink the
ESP; the ESP itself cannot go, because `bootmgfw.efi` and the BCD live on it.

## Target layout

| # | name | first LBA | last LBA | blocks | size |
|---|------|-----------|----------|--------|------|
| 35 | win | 20,937,474 | 31,087,582 | 10,150,109 | 39,648 MiB |
| 33 | ESP | 31,087,583 | 31,218,654 | 131,072 | 512 MiB |

win grows by 3,584 MiB (3.5 GiB). Exactly +4 GiB is impossible while an ESP
still exists on this disk, because the 4 GiB is the ESP's own extent.

The guard window `win.first .. ESP.last` stays 20,937,474..31,218,654, so the
UEFI's one read window does not move. What does change:

- the GPT primary/backup CRC32s (pinned in `A71Lun0Core.h` as
  `A71L_CRC_ENTRIES`, `A71L_CRC_PRIMARY`, `A71L_CRC_BACKUP`);
- `A71L_ESP_FIRST/LAST`, `A71L_WIN_LAST`;
- the entry-index checks in `A71Lun0Core.c` ("entry 33 is not winpe at
  30170079..31218654", "entry 35 is not win at ...");
- `scripts/check-a71-winboot-geometry.py` expectations;
- the ESP volume itself: reformat FAT32, `bcdboot` for the new Windows.

## Windows media

Windows 11 25H2 arm64, build 26200.5074, Professional, en-us, from UUP dump
(uuid `8bc0f607-1758-44bd-b192-b9f8214438e3`). `scripts/uup-fetch.py` fetches
and sha256-verifies the 67 files (6.67 GiB) into `tmp/uup/files`. The UUP
converter then builds `install.wim`/`boot.wim`; only those two are needed,
because the install is done by applying the image from WinPE, not by running
Windows Setup.

## Install flow

1. Build the firmware with touch power-on before Windows (option `touchon`,
   already in `TouchProbe.c`) so the new touch driver only has to bit-bang.
2. Build the write-enabled boot image: `scripts/build-a71-fd.py --write --build`.
   The default read-only variant is correct for normal boots; the install needs
   the write variant, whose WRITE(10) path is limited to the guard allow-list
   and a block budget.
3. Boot WinPE (from the ESP's `\sources\boot.wim` via `bootmgfw.efi`).
4. In WinPE: `A71Guard` is already installed in the WinPE image (boot-start
   service + DiskDrive class `LowerFilters` in its offline SYSTEM hive), so
   `startnet.cmd` runs `a71lun0.exe` to verify LUN 0's GPT and arm the guard
   window, regenerates the diskpart script with the UFS disk's actual index,
   deletes partitions 33 and 35, recreates ESP (512 MiB, FAT32) and win (rest
   of the region), formats win NTFS, `dism /Apply-Image` the Windows 11 image,
   copies
   the drivers and registers `A71Guard` as a boot-start DiskDrive lower filter
   with `a71lun0.exe` as a LocalSystem auto-start service, copies the host-built
   EFI boot files and BCD, enables testsigning, and calls
   `a71lun0.exe --write-gpt` to restore the six pinned GPT blocks that
   diskpart's create/format replaced, then shuts down. Before loading
   `bootmgfw.efi`, the write firmware also replaces the old ESP BCD (16 KiB,
   no testsigning element) with the patched WinPE hive so the test-signed
   boot-start guard can load in WinPE; the installed Windows BCD is separate
   and already carries testsigning.
5. Rebuild the firmware with the new pinned CRCs and geometry, flash `boot`
   only, and boot Windows 11 with the disk read-only again. The Windows-side
   guard keeps the same four-range write allow-list at runtime; H35/H36/H38
   check its policy core, artifacts and host-side dispatch, but it has not
   been run on Windows yet.

Steps 4 and 5 both change state that cannot be undone without a full
repartition, and step 4 erases the Windows 10 install and its drivers. Do not
start it without an explicit go-ahead and a saved copy of the GPT dumps and
the ESP.

## Touch after Windows 11

`windrv/A71Touch` is written and built: `Transport.c` (bit-banged I2C, sec_ts
y771 command set and event parser), `Report.c` (five-finger contact tracking
and the 32-byte HID report), and the KMDF HID miniport `A71Touch.c` with
`A71Touch.inf`. Host tests are H19 (transport against a bit-level I2C slave),
H21 (report state), H22 (the built `A71Touch.sys` PE), H23 (TCH0 `_CRS`
windows equal the pages the driver maps), and H40 (the real `A71Touch.c`
WDF/HID driver compiled against a mock WDF layer: 94 checks, 17 mutants).
It is not yet loaded on the phone;
`docs/touch/TOUCH-PLAN.md` records the build and test steps. The bundle in
`boot.wim` carries `A71Touch.sys` and `A71Touch.inf`; `install.cmd` adds them
to the applied image, copies the `.sys` to `System32\drivers` and turns on
testsigning because the drivers carry an embedded test-only Authenticode
signature rather than a production signature.

## Driver closure (`drivers/vendor`)

`acpi/GPUWIN-AUDIT.md` and `acpi/GPUIMM-AUDIT.md` show GPU0 (`QCOM143A`)
binds `qcdx7150.inf`; its `_DEP` requires MMU0, MMU1, IMM0, IMM1, PEP0,
PMIC, PILC, RPEN, TREE and SCM0, and PMIC itself depends on SPMI. The
`acpi/WLANWIN-AUDIT.md` path binds UAR4 (`QCOM1418`), BTH0 (`QCOM1471`) and
AMSS (`QCOM141E`), with AMSS/SSDD/RFS0/IPC0/PDSR/TFTP/GLINK transitive
prerequisites and a QCMS `QCOM142B` WLAN child created by `qcsubsys7150`.
`scripts/a71-stage-hwdrivers.py` stages 63 packages from `vendor/drivers`:
10 for the GPU closure (`qcpep.wd7150`, `qcspmi7150`, `qcpmic7150`,
`qcscm7150`, `QcTrEE7150`, `qciommu7150`, `qcsmmu7150`, `qcpil7150`,
`qcrpen7150`, `qcdx7150`), 12 for WLAN/BT (`qcglink7150`,
`qcuart7150`, `qcipcrouter7150`, `qcremotefs7150`, `QcTftpKmdf`,
`qcpdsr`, `qcpilEXT7150`, `qcsubsys7150`, `qcbtfmuart7150`,
`qcbtfmuart_ext7150`, `qcbtaddvscregistry7150`, `qcwlan7150`) and 41
remaining complete ACPI-bound peripheral packages (PMIC GPIO/apps, TLMM GPIO,
I2C, SPI, ADC, ACPI button, BAM, cache, GPI, shutdown, UCSI, GNSS, cellular,
ADSP RPC, audio service, camera + ISP, touch 556A, PEP/MPSS extensions, crash
dump injector, FM transport + extension, hardware LED, SoC partition). It copies
only the files each INF references (SourceDisksFiles, CopyFiles sections,
ServiceBinary and the INF) byte-equal from the vendor tree, checks every
ServiceBinary is an ARM64 PE, and regenerates a deterministic v2 SHA-256
catalog per package with the A71 test certificate, because the vendor
catalogs do not cover the staged files (some vendor catalogs name the wrong
SoC generation). `scripts/a71-install-stage.py` places the closure under
`/a71/drivers/vendor/<package>/`; `install.cmd` checks each INF and catalog
and runs `dism /Image:W:\ /Add-Driver /Driver:<inf> /ForceUnsigned` in
prerequisite-first order after Apply-Image and before guard registration,
EFI/BCD, testsigning and GPT restore. H41 checks the GPU closure, H42 the
WLAN/BT closure, H43 the system peripheral closure against the decompiled
built-FD DSDT and exact uncovered-device gaps (114 checks, 11 mutants), and
H24 the staged tree inside `boot.wim`. TCH0 `A71T0001` is covered by the
project `A71Touch.inf`; uncovered devices stay explicit: CAMF/CAMS/HWN1/QDSS/
QWPP/SDC2/SEN2/SSM have no vendor INF, UFS0's vendor `uke_ufs.inf` references
a missing `uke_ufs.sys`, S2MU `A71B0001` has no vendor INF, SPK1 `TAS256X`
lacks its external audio-amp package, and five extension packages
(`qcaudminiport_Base7150`, `qcauddev7150`, `qcsubsys_ext_adsp7150`,
`qcsubsys_ext_cdsp7150`, `mcfg_subsys_ext7150`) reference absent firmware/DLL
files and are not staged. On-device binding/start/runtime for all staged
drivers remains NOT-EVIDENCED; the panel/display companion driver path is not
implemented, and WLAN firmware loading (including the vendor strings naming
12 other .bin files and the PIL load path) is unproven.

## Windows write guard (`A71Guard` + `a71lun0.exe`)

`windrv/A71Guard` is a WDM disk lower filter on `DiskDrive` (below disk.sys /
classpnp, `LowerFilters` with `EhStorClass` preserved). It starts in DENY mode
for every disk and parses SCSI CDBs in `IRP_MJ_SCSI`; only the same four
inclusive LBA ranges as the UEFI write path are ever allowed in WINDOW mode.
Denied CDBs complete with CHECK CONDITION, DATA PROTECT (or ILLEGAL REQUEST
for malformed CDBs) sense data and `STATUS_MEDIA_WRITE_PROTECTED`.
`windrv/a71lun0` is the ARM64 arming tool: it verifies the pinned GPT table
with `A71Lun0Core.c`, configures the guard identity, arms the exact
`20937474..31218654` window on UFS path 0 target 0 LUN 0, marks boot LUNs 1-3
offline and read-only, and re-checks the whole system. It can run both as a
console command (WinPE startnet) and as a LocalSystem service (Windows boot).
Because a disk lower filter cannot receive custom IOCTLs through
`\\.\PhysicalDriveN` (the function driver above it rejects unknown requests),
the driver creates its own `\Device\A71Guard` control device
(`\\.\A71Guard`). The guard learns each disk's capacity from the
`READ CAPACITY(10)/(16)` replies it passes down, and its bus type from the
`IOCTL_STORAGE_QUERY_PROPERTY` descriptor. The completion hook records capacity
only for an `EXECUTE_SCSI` SRB with DATA_IN and no DATA_OUT, the full CDB
length and matching service action. The tool selects a disk instance under the
extension lock by PathId/TargetId/Lun plus every observed BusType/capacity
field; an instance with no observed identity is refused, and a selector that
matches more than one instance fails with a collision instead of choosing the
first. CONFIGURE additionally requires both observed BusType and capacity and
replaces caller geometry with observed geometry before the policy core sees
it.

`scripts/patch-winpe.py` installs `A71Guard.sys` into `boot.wim` at
`Windows\System32\drivers` and adds the boot-start service and DiskDrive
class `LowerFilters` (`EhStorClass\0A71Guard`) to the offline WinPE SYSTEM hive.
Both drivers are signed with the test-only certificate in `windrv/test-sign`
using Mono `signcode` (embedded SHA-256 Authenticode signature). Each package
also ships a deterministic v2 SHA-256 catalog (`A71Touch.cat`, `A71Guard.cat`)
generated and signed by `scripts/a71-catalog.py`; both INFs name the catalog
and pass WDK `Inf2Cat /nocat` signability under Wine (Wine cannot run
makecat's msasn1 encoder, so the catalog CMS is written directly). Testsigned
boot drivers also need testsigning enabled in the WinPE loader's BCD. The old ESP BCD has no testsigning element
(`16000049`), so the write-enabled firmware embeds the patched 16 KiB hive
`firmware/BCD-winpe-test.bin` (generated with `scripts/a71-bcd-winpe.py`),
writes it to `\EFI\Microsoft\Boot\BCD` through its bounded write path before
loading `bootmgfw.efi`, verifies the readback and refuses to start Windows if
the write fails. A BCD that already names the element (the installed Windows
BCD) is left unchanged; the read-only firmware has no patch code. H37 checks
the old and patched fixtures and the element value in both loader objects.
The WinPE startnet order is guard presence check, arm (`a71lun0.exe`),
runtime diskpart template rewrite (`a71lun0.exe --write-diskpart`), `diskpart`,
`install.cmd`; it never runs `pnputil`/`drvload` on the guard (a
filter INF installed that way would rank as a disk function driver), and every
step stops the install on error. `install.cmd` copies `A71Guard.sys` and `a71lun0.exe`, writes the
`A71Guard` boot-start driver service in the checked `SCSI Class` group, sets
DiskDrive class `LowerFilters` to `EhStorClass\0A71Guard` (the base image
ships `EhStorClass`), registers the `A71Lun0` LocalSystem auto-start service
in the applied SYSTEM hive, copies the host-built EFI tree and BCD (no
`bcdboot` on the device), enables testsigning with `bcdedit /store` for the
test-signed drivers, and calls
`a71lun0.exe --write-gpt` to put back the exact six pinned GPT blocks (the tool
verifies the blocks and the read-back with `A71Lun0CheckTable`). Host evidence is
H35 (6,282 CDB cases, 27 ABI scenarios, 14 selector cases against
`GuardCore.c`), H36 (ARM64 PE, imports, embedded test signature, INF and
embedded constants of the shipped artifacts), H38 (real `A71Guard.c` dispatch,
completion, sense, locked selector and observed-identity CONFIGURE behavior
compiled against a mock WDK: 141 host checks, 14 mutants), H39 (real
`a71lun0.c` console/service entry, diskpart rewrite and `--write-gpt`
order/read-back/failure cleanup compiled against a mock Win32 layer: 112 host
checks, 11 mutants), H40 (real `A71Touch.c` WDF/HID driver against a mock WDF
layer: 94 host checks, 17 mutants), H44 (adversarial UFS guard/gate/transport
safety audit with static and compiled mutants: 14 checks), H22 (the signed
touch driver PE), H24 (WinPE media, signed guard, and the applied image's
`Select\Current`/DiskDrive `LowerFilters`), H26 (bundle scripts, signed
staged drivers, `Select\Current` fail-closed check and registration) and H45
(compiled firmware `BootEnableTestSigning`/`BootHasTestSigning` against a mock
EFI file system: 13 checks, 10 mutants). Running the guard and tool under
Windows remains NOT-EVIDENCED.

## The exact table change, generated and checked

`scripts/repartition-a71.py` turns the phone's dumps into the six blocks a
writer has to put down; `scripts/a71-harness/h20_repartition.py` re-checks the
bytes (both headers, both entry arrays, CRCs, geometry, window, overlaps) and
runs four mutants that must fail.

| where | block | content |
|---|---|---|
| LBA 1 | 1 | new primary header |
| LBA 2 | 1 | new entry array |
| LBA 31,218,655 | 2 | new backup entry array |
| LBA 31,218,687 | 1 | new backup header |

New values:

    win      20,937,474 .. 31,087,582   (10,150,109 blocks, 39,648 MiB)
    winpe    31,087,583 .. 31,218,654   (131,072 blocks, 512 MiB)
    entries CRC32 0x88438915
    primary CRC32 0x6d5eb58b
    backup  CRC32 0x09bbef77

The partition name stays `winpe`: the firmware compares it, so renaming it
would cost a firmware change for no gain. The WinPE payload (`\sources\boot.wim`,
`\boot`) is what goes away.

## Firmware edits that follow the change

- `A71Lun0Core.h`: `A71L_WIN_LAST` 31087582, `A71L_ESP_FIRST` 31087583,
  `A71L_CRC_ENTRIES` 0x88438915, `A71L_CRC_PRIMARY` 0x6d5eb58b,
  `A71L_CRC_BACKUP` 0x09bbef77.
- `A71Lun0Core.c`: the two reason strings ("entry 33 is not winpe at ...",
  "entry 35 is not win at ...").
- `scripts/check-a71-winboot-geometry.py`: the same two ranges.
- `Variant.h`: `A71_EXPECTED_CRC` 0x020a9803.
- `WinBootCore.h` window: unchanged (20,937,474 .. 31,218,654).

Without this rebuild the firmware refuses the new table and Windows will not
start, so the rebuild and the `boot` flash belong to the same step as the
repartition.

The firmware side is a patch file, not an edit: `docs/install/plan3.patch`
applies cleanly to `a71/uefi` with `patch -p1` (checked with `--dry-run`).
Apply, rebuild, flash `boot`, and the firmware accepts the new table.

## Building the install image on this host

The host has ~14 GiB free, so the upstream Linux converter's ISO path does not
fit. `scripts/uup-to-esd.sh` runs a patched copy of it that stops after the
`install.esd` export:

- each package `.cab` is deleted right after it is captured into a temp `.esd`
  (the temp `.esd` is what the export references);
- the applied ISO payload tree (`\Windows`, `\Program Files`) is dropped once
  `boot.wim` exists;
- no ISO is made; the result is `tmp/uup/work/ISODIR/sources/install.esd`
  (~3.5 GiB, solid) and `boot.wim`.

The two `.msu` files in the UUP set (the 3.1 GiB cumulative update
`Windows11.0-KB5064081` and `Windows11.0-KB5043080`) are deleted: the Linux
converter cannot integrate cumulative updates, and they are not referenced by
any path it runs. The image is therefore the build in the metadata ESD; Windows
Update applies the cumulative update after the install.

`scripts/uup-one.py` fetches a single UUP file with a freshly issued URL per
attempt and resumes with `curl -C -`; the CDN returns 403 for a range request
against a stale or zero-length part, which is what broke the first attempts.

## The phone-side scripts, generated from this plan

`scripts/a71-install-stage.py --out DIR` writes the WinPE bundle: `diskpart.txt`
(a template that deletes partitions 33 and 35 only, and recreates `win` then
the 512 MiB FAT32 ESP at the pinned offsets 20,937,474..31,087,582 and
31,087,583..31,218,654 using explicit KB offsets and `align=4`, so diskpart can
neither put the ESP first nor round to a 1 MiB boundary),
`install.cmd` (`dism /Apply-Image /Index:1` to `W:\`, copies drivers and
registers `A71Guard`/`A71Lun0`, copies host-built EFI boot files + BCD,
testsigning, restores the pinned GPT blocks) and `startnet.cmd` (checks the
guard driver shipped in the WinPE image, arms the guard, asks
`a71lun0.exe --write-diskpart` for `diskpart-run.txt` with the detected UFS
disk index rather than hard-coded disk 0, then runs diskpart and install). It never emits `clean` and never runs
`bcdboot` on the device. The bundle also carries `gpt/` (the six blocks
`repartition-a71.py` produces), `BCD` (from `make-bcd.py`) and `efi/` (the
ESP boot files). H26 reads the generated files back, checks every number
against the table H20 verified, checks the guard load/arm order, the
applied-image registry entries and the GPT restore, checks that partitions
1-32 and 34 are never selected, and checks the staged files are byte-equal to
the built/generated artifacts.

The bundle cannot run on the read-only firmware: LUN 0 refuses every write. The
write-enabled variant (`scripts/build-a71-fd.py --write`) links `UfsWrite.c` and
publishes LUN 0 as writable inside the guard window; `docs/install/INSTALL-BLOCKER.md`
records the two variants and the order to flash them in. `firmware/UfsWrite.c`
plus H25 (85 checks: the WRITE(10) CDB byte for byte, the window arithmetic, the
budget, canonical caller-bound checks, the UPIU/TRD/PRDT descriptors and the
response check) are host-tested;
H32 reads both built FDs and proves the read one has no write path and the write
one does.

## Firmware image with the new TCH0 windows

`python3 build_uefi.py -d a71 -r DEBUG` after recompiling the AML gives
`Mu-a71.img` `1cbd535c5222b0ec641168bb34ec0eca70c5494db3ef9ed2c5f0138bcd1a3509`
(868 KiB). H6 and H23 pass on that FD. It is not flashed: the same flash would
carry the new GPT pins only after the repartition, and the repartition needs
the write path above.

## The media: what the UUP set is, and what it is not

The fetched set is `updateName "Windows 11, version 25H2 (26200.5074)"` with
`hasUpdates: true`. Its `professional_en-us.esd` (470 MB) is the *metadata*
image: three images (Setup Media, WinRE, Windows 11 Pro) whose file lists are
complete but whose payload is split out into the set's separate package images.
Those carry an upper-case extension - `Microsoft-Windows-Client-Desktop-
Required-Package.ESD`, `Client-Features-Package.ESD`,
`Client-Desktop-Required-WOW64-Package.ESD`, `Win4-Feature.ESD` - about 1.5 GiB
of payload in total.

That case is the whole trap. The upstream converter's `--ref` glob is
`*.[eE][sS][dD]`, so it picks them up; a plain `"$FILES"/*.esd` does **not**,
and the export then stops on the first blob it cannot find
(`arm64_windows-ui-shellcommon-core ... WiFiNetworkManagerWarningToast`). Both
scripts here use the case-insensitive pattern, and the export then completes.

WinPE is taken from the metadata image 2 (WinRE): it is the image that carries
`diskpart.exe`, `Dism.exe`, `bcdboot.exe` and `storufs.sys`. The Setup Media
image has none of those tools. `winpeshl.ini` is replaced with one line that
runs `X:\Windows\System32\startnet.cmd`, and `\a71` holds the generated
diskpart/install scripts.

`\a71\drivers` carries the built `A71Touch.sys`/INF/`.cat` and
`A71Guard.sys`/INF/`.cat`, and `\a71\a71lun0.exe` is the arming tool.
`\Windows\System32\drivers\A71Guard.sys`
is the driver the patched WinPE SYSTEM hive loads at boot. install.cmd adds the touch driver
with `dism /Add-Driver /ForceUnsigned`, copies the `.sys` files to
`System32\drivers`, registers `A71Guard` as the boot-start DiskDrive lower
filter and `A71Lun0` as a LocalSystem auto-start service in the applied SYSTEM
hive, copies the host-built EFI boot files and BCD, turns testsigning on in
that BCD (`bcdedit /store ... /set {default} testsigning on`, so the installed
Windows default loader is the target even when run from WinPE) because the
drivers carry embedded test-only signatures, and restores the pinned GPT
blocks. H26 pins the order (apply, drivers, guard
registration, EFI/BCD, testsigning, GPT restore), the exact registry values
and the embedded signatures on the staged drivers. H32 also checks that only
the write firmware embeds the patched WinPE BCD and its write path.

## Built media (verified)

    install.esd   2,482,605,958 bytes
                  install.esd sha256 `93b4351128efcaf45816a240becb6597dbcf08b071d79c76cb9cd15f12e83fe7`
                  one image, Windows 11 Pro, ARM64, 16,019,017,042 bytes unpacked,
                  LZMS solid; `wimlib-imagex verify` passes
    boot.wim        554,741,526 bytes
                  boot.wim sha256 `966ef92e5ebed16868b05f0d6594f333b869eb094cc7a6d2df82216c501b3b1c`
                  one image, WinRE-based WinPE, LZX; verify passes

Shipped host artifacts built for the media:

    A71Guard.sys    13,768 bytes (test-signed)
                    sha256 `9faf739c95b55b175597b79915a7cf9a2b32ce352c028d42a5bb70df1b921a62`
    A71Touch.sys    23,496 bytes (test-signed)
                    sha256 `bd76fe6bfb174009ae0a3c3d6d32b57ad811388b3ea1013f0908b1f8000e61ac`
    A71Guard.cat     1,761 bytes (v2 SHA-256, test-signed INF+SYS)
                    sha256 `60771b3ff2494903c09bab28ecea245028b3028c0d3d852c4b0d2cff482df928`
    A71Touch.cat     1,761 bytes (v2 SHA-256, test-signed INF+SYS)
                    sha256 `445d878c2ddd09123e56f8770703c8d1bd1404fc3ada2f160054bb15d210d41b`
    BCD-winpe-test.bin 16,384 bytes (old ESP BCD + testsigning in both loaders)
                    sha256 `7c24b3b6eb261395412af61ae51c9d69a7ea7c4af19ba9a102656a5730d039fa`
    SILICIUM_UEFI-write.fd
                    sha256 `42f885e2ebeb1900fcbc9faeda726fe3dfceadc1492f36c4b77f7dc02e8dd41e`
    SILICIUM_UEFI-read.fd
                    sha256 `a5b68e1a1bb52a1d1f3c2907f55117ce7f0b4648b18cdb667e098e054ac211ef`

Build them with `scripts/uup-to-media.sh`. The install.esd export needs about
3 GiB of free space and roughly 25 minutes; it writes straight from the
metadata ESD, no ISO and no applied image tree.
