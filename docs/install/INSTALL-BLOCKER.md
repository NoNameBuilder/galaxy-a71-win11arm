# UFS writes: implemented, still not flashed

Every host-side piece of the Windows 11 install is ready, and the firmware now
has two build variants. What is still missing is the phone-side run, which needs
an explicit go-ahead (the phone is back on stock firmware).

## What the firmware does now

`scripts/build-a71-fd.py` produces two FDs from one description:

- **read** (default): `A71_UFS_WRITE_PATH` is absent. LUN 0 is published
  read-only, `BootWrite` returns `EFI_WRITE_PROTECTED`, and `UfsWrite.c` is not
  linked. This is the image for normal boots.
- **write** (`--write`): `A71_UFS_WRITE_PATH` is defined, `UfsWrite.c` is linked
  and the boot block device advertises writable media. LUN 0 accepts WRITE(10)
  only inside the guard allow-list, under a block budget.

`PartitionRoDxe` no longer hard-refuses writes. It forwards `WriteDisk` /
`WriteDiskEx` to the parent block device and still returns `EFI_WRITE_PROTECTED`
when that parent says `Media.ReadOnly`. So the read variant stays read-only at
both layers, and the write variant forwards.

The write allow-list is four inclusive 4096-byte ranges:

    1 .. 3                          primary GPT header + entry array
    20937474 .. 31218654            guard window (old win data, new win/ESP)
    31218655 .. 31218656            backup GPT entry array
    31218687                        backup GPT header

Writes that straddle a range are refused; every other LBA and LUN 1-3 are
refused. The budget is 10,281,187 blocks, the total of the allowed ranges.

`UfsRead.c` still sends only SET FLAG `fPowerOnWPEn` outside the write path,
which locks boot LUNs 1-3 until the next power cycle. The UFSDxe driver in
`Silicon/Samsung/SamsungPkg/Drivers/UfsDxe` is still **not** in the image, and
H2 asserts its absence.

## What the harnesses prove

- **H25** (85 checks, 16 mutants): WRITE(10) CDB bytes, window arithmetic,
  budget charging, COMMAND UPIU, TRD, PRDT and RESPONSE validation, all against
  the same canonical `UfsWrite.c` the firmware links; caller-supplied
  `First`/`Last` bounds must equal the range re-derived by `A71WriteRange`.
- **H33** (38 checks, 5 mutants): `SendWrite` and `A71UfsWriteBlocks` extracted
  from the real `UfsRead.c` and run against a UFS controller model - one
  doorbell per write, UPIU/TRD/PRDT addresses, tag advance and wrap, refusals
  before any register write, direct out-of-range `SendWrite` refusal and
  stop-for-good on timeout, wrong tag/type and residual with no second
  doorbell.
- **H34** (4 mutants): the write-enabled `WinBootCore.h` path matches a Python
  model over 5,219 requests: block 0 is refused, only the four write ranges
  pass, straddling writes fail before the backend, pieces are at most 8 blocks,
  and failed/closed latches stop further backend calls.
- **H3** (11 mutants): the default `Variant.h` has no write option and the
  default INF does not link `UfsWrite.c`.
- **H32** (8 mutants): both FDs carry the same 48 FFS files in the same order;
  the read FD contains the READ-ONLY publish line and no write-progress line;
  the write FD is the opposite and its FV is larger; only the write FD embeds
  the patched WinPE BCD fixture and the BCD-patch code/refusal strings before
  `bootmgfw.efi`; H37 checks the old and patched BCD fixtures with reged
  readback (element `16000049` = `01` in both loaders, idempotent patch, five
  mutants rejected).
- **H20/H26**: the GPT split and the WinPE scripts agree on the same ranges,
  the generated startnet arms the guard and rewrites the diskpart template
  with the detected UFS disk index before running `diskpart`, and install.cmd
  registers the applied-image guard service/filter. install.cmd first queries
  the applied image's `Select\Current` and aborts unless it is `0x1`
  (`ControlSet001`) before any guard registry add; H24 reads the applied
  `install.esd` SYSTEM hive and confirms `Select\Current` is `0x1` and
  DiskDrive `LowerFilters` is exactly `EhStorClass`, and also checks that the
  WinPE SYSTEM hive carries `Select\Current` `0x1`, the boot-start `A71Guard`
  service and DiskDrive `LowerFilters` (`EhStorClass` + `A71Guard`), that the
  driver shipped at `Windows\System32\drivers\A71Guard.sys` is the built
  binary, and that each staged driver package includes a catalog that
  validates its INF+SYS.
- **H35** (21 constant checks, 5 mutants): `windrv/A71Guard/GuardCore.c` matches
  the Python model over 6,282 CDB cases, 27 ABI/IOCTL scenarios and 14
  request/selector validation cases; block 0 and straddles are refused, only
  the exact LUN 0 window can be armed, all unrecognised data-out commands are
  denied.
- **H36** (39 checks, 20 mutants): the built `A71Guard.sys` is an ARM64 WDM
  native PE importing only ntoskrnl, carries its embedded test Authenticode
  signature and test-signed `A71Guard.cat`, embeds the default DENY report,
  and its INF declares the DiskDrive lower filter, boot-start service and
  concrete NTARM64 sections;
  `a71lun0.exe` is ARM64 console, imports only kernel32/advapi32 (no CRT),
  embeds the PhysicalDrive path, PASS/FAIL banner, pinned limits and the SCM
  service entry point.
- **H38** (141 host checks, 14 mutants): the real `A71Guard.c` and `GuardCore.c`
  compile against a mock WDK and run on the host through `DriverEntry`,
  `AddDevice` and the driver dispatch routines. It covers control-device
  CREATE/CLOSE/IOCTL validation, CONFIGURE/WINDOW/DENY and broadcast, selector
  lookup under the extension lock with collision/identity updates, CONFIGURE
  requiring both observed BusType and observed capacity and copying only the
  observed geometry, READ CAPACITY(10)/(16) completion shape/direction and
  PendingReturned propagation, STORAGE_QUERY_PROPERTY BusType capture,
  SRB_FUNCTION_IO_CONTROL denial, CDB denial sense bytes, allowed/refused
  WINDOW writes and straddles, IRP_MN_REMOVE_DEVICE detach/delete and POWER
  dispatch. This is host simulation, not Windows kernel/classpnp/storufs
  execution.
- **H39** (112 host checks, 11 mutants): the real `a71lun0.c` compiles against
  a mock Win32/IOCTL layer and runs its console and service entry points. It
  covers the SCM dispatcher 1063 fallback, `PhysicalDrive0..15` scan and
  QUERY/CONFIGURE/WINDOW sequencing, LUN1-3 offline+read-only attributes,
  `--write-diskpart` template rewriting for one/two-digit indexes, and
  `--write-gpt` pinned-file loading, header-last six-block write order, flush,
  read-back table check and failure cleanup. Every failure after arming
  broadcasts DENY and leaves all guarded disks in DENY. This is host
  simulation, not Windows storage stack or SCM execution.
- **H40** (94 host checks, 17 mutants): the real `A71Touch.c` compiled with
  `Transport.c` and `Report.c` against a mock WDF/HID layer. It drives
  DriverEntry/AddDevice failure paths, the FDO filter, queue/timer setup,
  Prepare/ReleaseHardware mapping, D0Entry/Exit AVDD ownership, the 70 ms
  settle and boot-status drain, 8-event polling, unchanged-report suppression,
  reset/restart, powered-off idle and every HID IOCTL. This is host
  simulation, not Windows kernel/HID class execution.
- **H44** (14 audit checks, static and compiled mutants rejected): the
  adversarial UFS write-safety audit. It reads the real guard, gate and
  transport sources and requires the extension lock around selector matching
  plus an identity recheck under the lock before CONFIGURE/WINDOW/DENY,
  observed BusType+capacity CONFIGURE with canonical geometry, capacity
  completion SRB function/DATA_IN/CDB shape, `A71WriteGate` canonical range
  re-derivation, direct `SendWrite` range refusal before the single doorbell,
  and response/residual/status handling. Compiled mutants that restore old
  permissive behavior or drop the gate are rejected. This is host evidence;
  Windows storage-stack execution and phone hardware remain NOT-EVIDENCED.
- **H45** (13 checks, 10 mutants): compiles the real
  `BootHasTestSigning`/`BootEnableTestSigning` from `WinBoot.h` against a mock
  EFI file system. The old 16 KiB ESP BCD is replaced, flushed and read back
  byte-equal to the pinned fixture; an already-patched hive, a larger file
  naming `16000049`, and the tag at the end of a 16 KiB hive are left
  untouched; `16000048` is not accepted as testsigning; 8192/16383/16385-byte
  files are refused; open/read/write/short-write/SetPosition/Flush/read-back
  failures all return FALSE before boot. Static checks require `A71_BCD_WRITE`
  to depend on `A71_UFS_WRITE_PATH`, absent from the read-only variant, and the
  call to fail closed before `bootmgfw.efi`/`LoadImage`. This is host code
  evidence; real ESP FAT write/flush and `bootmgfw.efi` acceptance remain
  NOT-EVIDENCED.

## Windows-side guard

`windrv/A71Guard` is a WDM disk lower filter on `DiskDrive` and
`windrv/a71lun0` is the ARM64 arming tool. The guard begins every disk in
DENY; `a71lun0.exe` verifies the pinned GPT table with `A71Lun0Core.c`,
configures the guard identity, arms WINDOW only on UFS path 0 target 0 LUN 0
with `20937474..31218654`, puts LUN 1-3 offline/read-only and re-checks the
system. Its four allowed write ranges equal the UEFI allow-list above.

The UFS safety audit found and hardened five permissive edges while preserving
the canonical four-range policy and 10,281,187-block budget: guard selector
reads now hold the extension lock and control actions recheck identity under
the lock; CONFIGURE requires observed BusType and capacity and uses only
observed geometry; capacity completion validates SRB function, DATA_IN/DATA_OUT
direction, CDB length and service action; `A71WriteGate` re-derives canonical
`A71WriteRange` bounds instead of trusting caller `First`/`Last`; and
`SendWrite` checks the allow-list before building descriptors or ringing the
doorbell. H44 and the updated H25/H33/H35/H38 host harnesses cover these paths
with mutants. That is complete host-side review evidence, not a guarantee of
runtime safety: Windows storage-stack execution, test-signed guard loading and
the phone's actual UFS behavior remain NOT-EVIDENCED until hardware testing is
explicitly authorised.

The WinPE image already carries the guard: `scripts/patch-winpe.py` adds the
boot-start service and DiskDrive lower-filter class entry to the offline
WinPE SYSTEM hive and puts `A71Guard.sys` in `Windows\System32\drivers`;
startnet only checks the driver and runs the tool before `diskpart` (no
`pnputil`/`drvload` function-driver install). Both drivers carry embedded
SHA-256 test signatures (`windrv/test-sign`), so testsigning must be enabled.
The installed Windows BCD is patched with `bcdedit /store ... /set {default} testsigning on`.
The old ESP BCD that loads WinPE has no testsigning element, so the
write-enabled firmware overwrites it with the patched 16 KiB
`firmware/BCD-winpe-test.bin` (both loader objects get element `16000049`)
before starting `bootmgfw.efi`, reads it back and refuses to boot if that
fails; the read-only firmware contains no patch code. install.cmd copies `A71Guard.sys` and `a71lun0.exe` into the applied Windows
image and writes the `A71Guard` boot-start lower-filter service (`SCSI Class`,
`LowerFilters=EhStorClass\0A71Guard`) and the `A71Lun0` LocalSystem auto-start
service into the applied SYSTEM hive. It also copies the host-built EFI boot
files and BCD (no `bcdboot` on the device) and calls
`a71lun0.exe --write-gpt` to restore the exact six pinned GPT blocks that
diskpart's create/format replaced, verified with `A71Lun0CheckTable` before
and after the write. This is built and host-tested only; no Windows runtime
has loaded it yet, so it stays NOT-EVIDENCED until device testing is
authorised. Open runtime risks that the host harnesses cannot settle:

- GPU/display: the ten-package SM7150 BSP closure (PEP, SPMI, PMIC, SCM,
  TrEE, IOMMU, SMMU, PIL, RPEN, DXKM), including PMIC's SPMI dependency, is
  staged under `/a71/drivers/vendor` with regenerated test-signed catalogs
  and added by `install.cmd` with `dism /Add-Driver /ForceUnsigned` before
  guard/boot setup (H41, H24 host checks). No Windows runtime has bound these
  devices; GPU0 binding, firmware loading and panel/display output remain
  NOT-EVIDENCED, and the panel/companion display driver path is still
  unimplemented.
- Wi-Fi/Bluetooth: twelve packages for UAR4/BTH0/AMSS and their transitive
  dependencies (GLINK, IPC router, remote FS, TFTP, PDSR, UART, PIL
  extension, combined subsystem, BT UART + extension + radio registry, WLAN)
  are staged and added the same way (H42, H24 host checks), including
  `bdwlan.bin`, `WLANMDSP.MBN`, `Data.msc` and the Bluetooth firmware TLVs/
  BINs. Windows has not started the QCMS child, loaded WLAN/Bluetooth
  firmware or brought up Wi-Fi/BT; the 12 legacy `.bin` names in the driver
  strings are absent from the vendor tree and the PIL load path is unproven.
- The installed-Windows guard starts in DENY. Any write Windows issues before
  the `A71Lun0` auto-start service runs (for example pagefile or NTFS/registry
  updates) will fail until the service arms the window; the phone test must
  show whether Windows boots through that interval.
- The control selector learns each guard instance's capacity by completing
  `READ CAPACITY(10)/(16)` replies and its BusType by completing
  `IOCTL_STORAGE_QUERY_PROPERTY` requests. Selector lookup holds the extension
  lock; matching requires PathId/TargetId/Lun plus every field that has been
  observed (BusType and/or 4096-byte geometry) and refuses an instance with no
  observed identity. Control actions recheck identity under the lock after
  lookup. CONFIGURE requires both BusType and capacity to have been observed
  and copies only the observed geometry into the canonical report; more than
  one matching instance returns a collision. Those completion paths, the lock
  sequence and the collision check have not run on Windows, so install media
  testing with the real USB device attached remains required.
- The SRB denial path now fills standard CHECK CONDITION sense data (DATA
  PROTECT/ILLEGAL REQUEST) and sets `SRB_STATUS_ERROR | AUTOSENSE_VALID`; it
  has not been exercised by Windows classpnp/disk.sys.
- `A71Guard` creates `\Device\A71Guard` and its symbolic link with the
  default device security (no explicit SDDL/DACL), so the effective local-user
  access rights for QUERY/CONFIGURE/WINDOW/DENY have not been independently
  verified. CONFIGURE/WINDOW remain pinned to observed UFS geometry and the
  exact LUN 0 window, but DENY is a bounded denial-of-writes action if an
  untrusted local caller can open the control device.
- `A71Guard` has no `IO_REMOVE_LOCK` synchronization between in-flight
  dispatch/completion routines and `IRP_MN_REMOVE_DEVICE`; the soldered UFS
  disk is not expected to be surprise-removed during install, but the remove
  race is not hardened or host-tested.
- `diskpart` offset/alignment handling, the runtime `--write-diskpart` index
  rewrite and `a71lun0.exe` re-querying LUN 1-3 after setting them offline are
  checked only as generated script bytes and model code, not on Windows.
- The firmware's WinPE BCD replacement path runs through the real ESP file
  system only on the phone. H45 compiles the real patch functions against a
  mock EFI file protocol and rejects static/compiled mutants, but real ESP FAT
  write/flush behavior and `bootmgfw.efi` accepting the test-signed guard
  under testsigning remain NOT-EVIDENCED. The test-only certificate is not
  installed into the Windows Root/TrustedPublisher stores, which is valid only
  while testsigning is on (Windows kernel test-signing policy accepts an
  embedded signature without trusting its root). If WinPE rejects the
  test-signed boot driver, `storufs.sys` will own UFS without the guard, so the
  phone-side test must confirm the guard is loaded before running diskpart.

- System peripherals: 41 further complete ACPI-bound vendor packages
  (PMIC GPIO/apps, GPIO, I2C, SPI, ADC, ABD, BAM, cache, GPI, shutdown, UCSI,
  GNSS, cellular bridges/diag/IPA/GSI, ADSP RPC, audio service, camera + ISP,
  touch 556A, PEP/MPSS extensions, crash dump injector, FM transport, hardware
  LED, SoC partition) are staged the same way (H43, H24 host checks). H43
  audits the decompiled built-FD DSDT: TCH0 `A71T0001` is covered by
  `A71Touch.inf`. Explicit gaps remain: CAMF/CAMS/HWN1/QDSS/QWPP/SDC2/SEN2/SSM
  and S2MU `A71B0001` have no vendor INF, UFS0's package is missing
  `uke_ufs.sys`, SPK1 `TAS256X` lacks its external amp package, and
  audio/subsystem/MCFG extension packages reference missing firmware/DLL
  files; none of these drivers has run under Windows.
## What that means for the plan

`dism /Apply-Image`, `diskpart`, `format`, the BCD edit and the pinned GPT
restore all need writes to LUN 0.
With the write variant they get them, but only inside the window; anything a
buggy installer aims outside it is refused, and the boot LUNs stay protected.

The destructive part - flashing the write build, deleting partitions 33/35,
applying the image - has not been run. The phone is on stock firmware and the
boot partition is not to be touched without an explicit instruction.

## Order, when it is authorised

1. Flash `Mu-a71.img` from the write build (`flash-a71 --BOOT` only).
2. Boot WinPE; `A71Guard` is loaded from the patched WinPE image,
   `startnet.cmd` arms it with `a71lun0.exe`, generates `diskpart-run.txt`
   with `a71lun0.exe --write-diskpart`, then runs diskpart and `install.cmd`.
3. Rebuild the read-only variant, flash it, and boot Windows 11.
4. Keep the GPT dumps and the ESP copy from before step 2.

Step 2 erases the current Windows 10 install and its drivers. A failure inside
the window is recoverable by reinstalling; nothing outside the window is
writable from the firmware.
