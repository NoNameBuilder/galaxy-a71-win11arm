# A71 winboot harnesses

Device-side checks for the Galaxy A71 Windows-on-UFS port. Every harness reads
real bytes (GPT dumps, the built FD, the package sources, the boot image) and
every harness has a `--self-test` that corrupts one input at a time and requires
the check to fail. Run all of them:

```bash
python3 scripts/a71-harness/run-all.py
```

| # | File | Proves |
|---|------|--------|
| H1 | `h1_table.py` | the pinned GPT constants are the phone's table (MBR, both headers, CRCs, GUIDs, ranges, allow-list union, boot partition fits) |
| H2 | `h2_image.py` | the FD has no UFSDxe/HALIOMMU/SdccDxe/IORT and carries the winboot path |
| H3 | `h3_source.py` | sources build only read-only commands, arm write protection before publishing, load only AArch64 EFI applications |
| H4 | `h4_payload.py` | winpe FAT32 contains a valid `\EFI\Boot\bootaa64.efi` (needs a full ESP dump) |
| H5 | `h5_readpath.py` | the real `WinBootCore.h` read path equals a Python model over 4,465 fuzzed requests |
| H6 | `h6_acpi.py` | ACPI table set, DSDT == iasl build of the source, UFS0 has no reset GPIO/_DEP |
| H7 | `h7_pin.py` | `A71Lun0CheckTable` rejects all 4,795 asserted-byte corruptions and 800 multi-byte ones |
| H8 | `h8_wp.py` | the only buildable write request is SET FLAG fPowerOnWPEn 0x03 |
| H9 | `h9_paths.py` | device paths match GPT entries 33/35 and plan 3 is refused |
| H10 | `h10_bootimg.py` | `Mu-a71.img` header equals the stock A71 header (v2/4096/addresses/DTB), unpacks to the built FD, header ID and layout correct, fits boot |
| H11 | `h11_ufs_limits.py` | reader and block device agree on 4096-byte blocks, 8-block commands, LUN 0 range |
| H12 | `h12_memmap.py` | UFS table reads bounded by the TTBR0 region (no fixed heap), DXE heap separate, FD window exact |
| H13 | `h13_binaries.py` | EnvDxe/SmemDxe are AArch64 drivers with `TRUE;END` depex |
| H14 | `h14_flash_gate.py` | flash script refuses missing/junk/unknown/oversize, dry-run default, only `flash --BOOT` |
| H15 | `h15_protocol_handle.py` | a `LocateDevicePath()` handle is resolved with `HandleProtocol()`, never called as a protocol (the `0x83916720` crash) |
| H16 | `h16_pe_gate.py` | `BootCheckImage()`'s PE offset bound cannot wrap: the extracted check is compiled and fuzzed |
| H17 | `h17_bootshim.py` | `BootShim.bin` is the current ELF, `_Payload` is the FD boundary, `PAYLOAD_ENABLE` defaults to 0 and the probe is compiled out |
| H18 | `h18_xbl_map.py` | `MemoryMapLib.c` covers every `/proc/iomem` carveout gap, keeps XBL's base/lengths, matches the XBL `UEFI FD` window, and carries the EnvDxe/RamManagerDxe RAM path |
| H19 | `h19_touch.py` | bit-banged I2C and sec_ts events against a bit-level slave model |
| H20 | `h20_repartition.py` | the win/ESP split: both GPT headers, CRCs and the guard window |
| H21 | `h21_report.py` | the 32-byte HID touch report and contact tracking |
| H22 | `h22_driver.py` | the shipped `A71Touch.sys`: ARM64 PE, imports, decoded report descriptor, test-signed catalog |
| H23 | `h23_touch_acpi.py` | the TCH0 `_CRS` windows equal the pages the touch driver maps |
| H24 | `h24_media.py` | `install.esd`/`boot.wim`: ARM64 Professional, WinPE tools, storufs |
| H25 | `h25_ufswrite.py` | the UFS WRITE(10) CDB, window/budget gate, UPIU/TRD/PRDT builders and response check |
| H26 | `h26_install_scripts.py` | the WinPE install scripts equal the checked partition plan |
| H27 | `h27_converter_patch.py` | the space-saving UUP converter patch still applies |
| H30 | `h30_usb_console.py` | the USB shell: gadget match, raw 8N1, exact bytes |
| H31 | `h31_bcd_qemu.py` | the host-built BCD resolves the win partition and loads `winload.efi` in QEMU `-m 256M` |
| H32 | `h32_fd_variants.py` | the read-only and write-enabled FDs carry the same drivers and differ only in the UFS write path |
| H33 | `h33_write_transport.py` | the real `SendWrite`/`A71UfsWriteBlocks` from `UfsRead.c` against a UFS controller model: doorbell, DMA addresses, budget, stop-for-good |
| H34 | `h34_write_path.py` | write-enabled `WinBootCore.h` `A71BootWriteData` differential fuzz: block 0 refused, four ranges, straddle refusal, 8-block pieces, failed/closed latch |
| H35 | `h35_guard_core.py` | `GuardCore.c` differential test: 6,226 CDB cases, 27 ABI scenarios, pinned constants, 5 mutants |
| H36 | `h36_guard_artifacts.py` | built `A71Guard.sys`/`a71lun0.exe`: ARM64 PE, imports, default DENY report, INF filter/service, test-signed catalog, embedded limits |
| H37 | `h37_bcd_winpe.py` | the WinPE BCD patch adds testsigning value `01` to both loader objects, idempotently, and rejects incomplete patches |
| H38 | `h38_guard_dispatch.py` | compiles the real `A71Guard.c` + `GuardCore.c` against a mock WDK and drives DriverEntry/AddDevice/dispatch: control IOCTLs, locked selector matching, observed-identity CONFIGURE, capacity shape/direction, sense bytes, WINDOW writes, remove/power, 14 mutants |
| H39 | `h39_lun0_tool.py` | compiles the real `a71lun0.c` against a mock Win32/IOCTL layer and drives console/service entry, diskpart template rewrite, `--write-gpt` block order/readback, failure DENY cleanup, 11 mutants |
| H40 | `h40_touch_driver.py` | compiles the real `A71Touch.c` + `Transport.c` + `Report.c` against a mock WDF/HID layer and drives DriverEntry/AddDevice/PnP/PrepareHardware/timer/IOCTL: AVDD ownership, boot drain, polling/report suppression/reset/restart and every HID IOCTL, 94 checks, 17 mutants |
| H41 | `h41_gpu_driver_bundle.py` | stages the real SM7150 BSP GPU0 `_DEP` closure (9 packages: PEP, PMIC, SCM, TrEE, IOMMU, SMMU, PIL, RPEN, DXKM), verifies byte-equal vendor files, ARM64 ServiceBinaries, regenerated test-signed multi-file catalogs, merged10 `_DEP` -> INF coverage, and `install.cmd` prerequisite-first `dism /Add-Driver /ForceUnsigned` adds; 38 checks, 10 mutants |
| H42 | `h42_wlan_driver_bundle.py` | stages the real SM7150 BSP WLAN/BT stack (12 packages: GLINK, IPC router, remote FS, TFTP, PDSR, UART, PIL extension, combined subsystem, BT UART + extension + radio registry, WLAN) with byte-equal vendor files/firmware and regenerated catalogs; verifies merged10 UAR4/BTH0/AMSS transitive `_DEP` coverage, QCMS `QCOM142B` child registration, BTH0 SEC07150 binding, WCNSS reservation and `install.cmd` adds; 13 mutants |
| H43 | `h43_system_driver_bundle.py` | stages the remaining 41 complete ACPI-bound peripheral vendor packages (PMIC apps/GPIO, GPIO, I2C, SPI, ADC, ABD, BAM, cache, GPI, shutdown, UCSI, GNSS, cellular, ADSP RPC, audio service, camera + ISP, touch 556A, PEP/MPSS extensions, CDI, FM transport, LED, SoC partition), verifies 63-package completeness/catalogs/ARM64, built-FD DSDT HID coverage including custom `A71T0001`, exact uncovered gaps (`CAMF/CAMS/HWN1/QDSS/QWPP/SDC2/SEN2/SSM/UFS0`, `S2MU A71B0001`), unstaged incomplete packages and `install.cmd` adds; 114 checks, 11 mutants |
| H44 | `h44_ufs_safety.py` | adversarial UFS write safety audit over real sources and compiled models: locked selector matching and recheck, observed BusType+capacity CONFIGURE, capacity completion SRB shape/direction, canonical write-gate bounds, direct `SendWrite` range refusal before the single doorbell, timeout/response/residual latches; static and compiled mutants |
| H45 | `h45_bcd_patch.py` | compiles the real firmware `BootHasTestSigning`/`BootEnableTestSigning` from `WinBoot.h` against a mock EFI file system: old 16 KiB BCD patched/flushed/verified byte-equal to fixture, already-patched and tag-present files untouched, near-miss tag rejected, wrong sizes refused, read/write/flush/read-back failures refused; read-only gating and order; 10 mutants |

## Building the two FDs

The platform package is only buildable from a generated state. One script writes
that state and builds it:

```bash
python3 scripts/build-a71-fd.py            # read-only variant (default)
python3 scripts/build-a71-fd.py --write    # write-enabled variant
python3 scripts/build-a71-fd.py --build    # generate, build FD + Mu-a71.img
python3 scripts/build-a71-fd.py --check    # exit 1 if the tree drifted
```

It writes `Include/APRIORI.inc`, `Include/DXE.inc`, `a71.fdf`, the
`[Components]` block of `a71.dsc`, `DeviceBootManagerLib.inf` and `Variant.h`,
then packs `Mu-a71.img` as header v2 with a separate DTB section. The previous
content of every edited file is kept once under `tmp/build-config/orig/`.

## Phone-side evidence (read-only dumps, TWRP root adb)

```bash
adb exec-out 'dd if=/dev/block/sda bs=4096 skip=31218655 count=2' > tmp/gpt-backup-entries.bin
adb exec-out 'dd if=/dev/block/sda33 bs=4M' > tmp/esp.dump
```

Both were taken on 2026-12-14. The backup entry array equals the primary entries
and its CRC matches the header. The ESP is FAT32; `\EFI\Boot\bootaa64.efi` is a
valid AArch64 EFI application stored inside the winpe partition. Without these
files H1 notes NOT-EVIDENCED for the backup array and H4 prints SKIP.

## Mutant rule

A check that cannot fail is not evidence. Each harness appends a violation to a
copy of the input (byte flip, wrong constant, wrong opcode, wrong order, missing
file) and exits non-zero if the violation is not caught.
