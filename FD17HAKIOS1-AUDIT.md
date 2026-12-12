# FD17HAKIOS1-AUDIT — hakios @85f10e2 + canonical FD16 deltas

Verdict: **FD17-READY**

FD17 = original hakios `hakios-devices@85f10e23b8185adf854df78f63a721a0012b6240`
plus canonical Windows/FD16 deltas applied on a scratch copy, built with the
hakios documented command, packed to `out/Mu-hakios-fd17.img`.
No UniXNU feed substitution. No QEMU/emulation. No flash/device.
`scripts/flash-a71-boot.sh` not edited.

## Disk gate

- Gate `logs/phase-fd17hakios1-gate.log`: `disk_free=37402484736`,
  df Available `37398474752`, both >= `7441920000` -> `PASS=True`.
- Caps: `MAKEFLAGS=-j2 nice -n 10` (J2 only). Scratch only
  `tmp/phase-fd17hakios1/`.

## Clone proof (logs/phase-fd17hakios1-clone.log)

- `git ls-remote https://github.com/NoNameBuilder/hakios.git`:
  `85f10e23b8185adf854df78f63a721a0012b6240 HEAD` and `refs/heads/devices`.
- Clone `tmp/phase-fd17hakios1/hakios-devices`: checkout
  `85f10e23b8185adf854df78f63a721a0012b6240`, status clean (0), `173M`.
- UniXNU tool clone HEAD `46e733132a52b16fb92f12802cfbe244814e6f2b` (`68M`).
- Mu-Silicium uefi clone `0ae47b9ee63aacc8bca7122e3572eecc284e92d6`;
  submodules Common/Mu `1dc35b3f9076e37e16a7838fc3da3daa3a7b9ad8`,
  Common/Mu_OEM_Sample `6d85c36cc7f45c69a2d8d9ff625d8062c1b124e0`;
  Silicium-ACPI submodule init manual in tmp copy @
  `84da366b2d797b4605c19d61ebd469309c0dec89` (461 files).

Assembly replicated HAKIOSORIG1 proven sequence in scratch sibling layout
(`hakios-devices/`, `UniXNU/`, `uefi/`): preflight install
(`logs/phase-fd17hakios1-preflight.log` rc0), Binaries order-fix
(Device-Binaries @`f878f9911485d606060a08c098f25e8dd0de1324`, hakios
Binaries/a71 restored over), stock extract
(`logs/phase-fd17hakios1-stock.log`, `logs/phase-fd17hakios1-extract.log`:
`extracted 42 drivers, missing 0`; `logs/phase-fd17hakios1-extract-copy.log`:
`copied 42 efi, missing dirs: []`).

## Mapping (logs/phase-fd17hakios1-mapping.log, mapping2.log)

Canonical order on the installed uefi tmp tree, dry-run then apply per patch.
Pristine quotes (pre-patch): descriptor count 71;
`{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN}`;
`gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0`;
`gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE`;
`#a71/AcpiTables.inf` commented; `a71Pkg/Application/HakiShim/HakiShim.inf` present;
PlatformHelper.S content `// Nothing to do Here.` + `ret`.

| delta (patch file) | target file | verdict |
|---|---|---|
| windows-acpi (`patches/a71pkg-windows-acpi.patch`) | `Platforms/Samsung/a71Pkg/a71.dsc`, `a71.fdf`, `Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf` | APPLIES |
| mu-sister-sync (`patches/a71pkg-mu-sister-sync.patch`) | `Platforms/Samsung/a71Pkg/a71.dsc` | APPLIES |
| fv-trim-fix (`patches/a71pkg-fv-trim-fix.patch`) | `Platforms/Samsung/a71Pkg/Include/DXE.inc`, `APRIORI.inc` | APPLIES |
| moorea-fixed-acpi (`patches/a71pkg-moorea-fixed-acpi.patch`) | `Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf` | APPLIES |
| memmap-msa (`patches/a71pkg-memmap-msa.patch`) | `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | APPLIES |
| memmap-fwregions (`patches/a71pkg-memmap-fwregions.patch`) | `MemoryMapLib.c` | APPLIES |
| memmap-reserved (`patches/a71pkg-memmap-reserved.patch`) | `MemoryMapLib.c` | APPLIES |
| memmap-reserved2 (`patches/a71pkg-memmap-reserved2.patch`) | `MemoryMapLib.c` | APPLIES |
| gic-timer-fix (`patches/a71pkg-gic-timer-fix.patch`) | `Platforms/Samsung/a71Pkg/a71.dsc` | APPLIES |
| memmap-modem (`patches/a71pkg-memmap-modem.patch`) | `MemoryMapLib.c` | APPLIES |
| memmap-heap-fix (`patches/memmap-heap-fix.patch`) | `MemoryMapLib.c` | APPLIES (in canonical sequence; alone on pristine it would be NO-OP) |
| memmap-heap2-fix (`patches/memmap-heap2-fix.patch`) | `MemoryMapLib.c` | APPLIES |
| el3-cnt-enable (`patches/el3-cnt-enable.patch`) | `Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S` | APPLIES (`git apply --check` rc0) |
| xhci-input (`patches/a71pkg-xhci-input.patch`) | `DXE.inc`, `Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc` | APPLIES |
| dwc3-host (`patches/a71pkg-dwc3-host.patch`) | `DXE.inc`, `APRIORI.inc` | APPLIES |
| moorea-fixed AML step (`acpi/moorea-fixed/*.aml`) | `Silicium-ACPI/Silicon/Qualcomm/Moorea/*.aml` | APPLIES (copy 7, delete CSRT/MCFG) |
| merged9 DSDT step (`acpi/merged9/a71-merged9.dsl`, `iasl -vw 6035`) | `Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml` | APPLIES (16327 B) |
| DWC3 vendor step (`vendor/dwc3-host/Binaries/`) | `uefi/Binaries/a71/QcomPkg/Drivers/XhciDxe`, `XhciPciEmulationDxe` | APPLIES (5 files byte-equal) |
| fd11-defaults (`patches/fd11-defaults.patch`) | `scripts/fd-build-windows11.sh` (absent in hakios tree) | NOT-APPLICABLE |
| fd14-stack file patch (`patches/fd14-stack.patch`) | `scripts/fd-build-windows11.sh` (absent) | NOT-APPLICABLE as file patch; its uefi deltas mapped individually above |
| sec-dxe-trace | — | EXCLUDED (like FD16) |

Counts: 18 APPLIES (15 patches + 3 script steps), 0 NO-OP in canonical
sequence, 2 NOT-APPLICABLE file patches, 1 EXCLUDED. Mapping >= 1, build ran.

Per-patch size/sha/offsets: `logs/phase-fd17hakios1-mapping.log` (every
`dry_rc=0`, `apply_rc=0`). Sequence result: descriptor source count 71 -> 89;
final line `{"DXE Heap", 0x9A917000, 0x012E9000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN}`;
MemoryMapLib.c sha256 `8e35e293d3a50e4746f997a801fe40dfc182a407b9c83714081d65d84ef68121`
(matches FD16 built source). Canonical grep asserts all OK in
`logs/phase-fd17hakios1-mapping2.log` (`PcdPlatformBootTimeOut|3`,
`PcdImageLargeAddressLoad|TRUE`, DisplayReEnabler intentional-absence notes,
`PcdArmArchTimerVirtIntrNum|19`, `PcdArmArchTimerHypIntrNum|16`,
`UiApp/UiApp.inf`, XhciDxe/XhciPciEmulationDxe in DXE/APRIORI,
el3 tokens `cnthctl_el2`/`cntfrq_el0`/`19200000`).

Moorea-fixed AMLs copied byte-equal: APIC 724 `93bafa3b…`, DBG2 348 `91ec9472…`,
FACP 276 `e5e1cad2…`, FACS 64 `8a2f3c6d…`, GTDT 156 `723f7568…`,
IORT 1921 `23de5c3c…`, PPTT 414 `b9519214…`; CSRT/MCFG deleted.
Merged9: `iasl -vw 6035` rc0, compiled 16327 B sha
`801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc`
(byte-equal provided `.aml`), copied to `Silicium-ACPI/Platforms/Samsung/a71/DSDT.aml`.
DWC3 vendor 5 files byte-equal after copy (XhciDxe.efi sha prefix `63cc92a0…`,
XhciPciEmulationDxe.efi `2b6b7290…`; full in mapping2.log).

Authored minimal patch (exported BEFORE any clone deletion):
`patches/fd17-board-acpi-packages.patch` — adds three PACKAGES_PATH roots to
hakios `a71/board.toml [firmware] packages` in the tmp copy:
`"{uefi}/Silicium-ACPI"`, `"{uefi}/Silicium-ACPI/Platforms/Samsung"`,
`"{uefi}/Silicium-ACPI/Silicon/Qualcomm"`. Without the Silicium-ACPI roots the
hakios tool builds PACKAGES_PATH verbatim and the `a71/AcpiTables.inf`
component would silently not resolve. Patched a71Pkg files were also copied
back into the hakios-devices tmp source (`logs/phase-fd17hakios1-copyback.log`,
5 files) so the preflight re-copy during build is idempotent; those changes
are exactly the canonical patches above, no hand edits. `*.orig`/`*.rej`
from `patch` were deleted in the tmp copy.

## Build (logs/phase-fd17hakios1-build.log)

Quoted documented command, run from `tmp/phase-fd17hakios1/UniXNU`:

```
MAKEFLAGS=-j2 nice -n 10 ./unixnu build -j2 firmware --uefi ../uefi -D ../hakios-devices/a71
```

Observed (verbatim): `make -C …/BaseTools/Source/C -j2`;
`build -p Platforms/Samsung/a71Pkg/a71.dsc -a AARCH64 -b DEBUG -t CLANGPDB -n 2 -D FD_BASE=0x9fc00000 -D FD_SIZE=0x300000 -D FD_BLOCKS=768 -D DEVICE_MODEL=0 -D ENABLE_SECUREBOOT=0`;
`== firmware: …/tmp/phase-fd17hakios1/uefi/Build/a71Pkg/DEBUG_CLANGPDB/FV/SILICIUM_UEFI.fd`;
BUILD_RC=0, WALL_S=126.3.
Note: the first tee target path was wrong relative to the UniXNU cwd, so the
build log file was reconstructed verbatim from session capture; no rebuild
was performed for the log. FD: 3145728 B sha
`1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c`.

## Pack (logs/phase-fd17hakios1-pack.log)

```
python3 scripts/pack-bootimg.py \
  --fd tmp/phase-fd17hakios1/uefi/Build/a71Pkg/DEBUG_CLANGPDB/FV/SILICIUM_UEFI.fd \
  --out out/Mu-hakios-fd17.img \
  --work-dir tmp/phase-fd17hakios1/work-pack \
  --mu-src tmp/phase-fd17hakios1/uefi \
  --dtb tmp/phase-fd17hakios1/device-tree.dtb
```

rc0 (`pack-bootimg: OK`): img `out/Mu-hakios-fd17.img` 1564672 B sha
`f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56`;
kernel 1559184 B (gzip 1171134 mtime=0 + DTB tail 388050); BootShim 464 B sha
`3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd`;
DTB 388050 B sha `451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14`
(copied into scratch from the hakios common checkout, as HAKIOSORIG1).

## Verify (logs/phase-fd17hakios1-verify.log, stopscan/acpi logs)

- Header `ANDROID!` v1, kernel_size 1559184; gzip EOF true, mtime zero;
  plain 3146192 B = BootShim 464 + FD; `embedded_byte_equal_fd= True`
  (embedded sha `1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c`, 3145728 B).
- Raw counts: `DXE Heap` NUL-terminated = 2, `DXE Heap Upper` 0, `WLAN MSA` 1.
- Descriptors parsed (stride 72 from `SEC DEBUG/LOG` @0xc070): count 89,
  source_count 89. Heap token `"DXE Heap"` parsed x1:
  `0x9A917000 + 0x012E9000` (1533952 B). No parsed `DXE Heap Upper`.
- Inner FVMAIN (LZMA FORMAT_ALONE @0x7a030, 9232392 B): merged9 DSDT.aml
  present byte-equal (`801873ca…`), Moorea APIC/DBG2/FACP/FACS/GTDT/IORT/PPTT
  present, Common/SSDT.aml present (`logs/phase-fd17hakios1-acpi.log`).
- Trace: T01-T07 ALL ABSENT raw and inner (`T01 SEC heap-found` … `T07 pre-MemoryBaseAddress`).
- STOP-scan: `STOP_SCAN_CLEAN= True` — the three FD16 STOP tokens
  (ScmDxeLA PE32/DEPEX rule lines) absent from FD, raw img, and all
  `logs/phase-fd17hakios1-*.log` (`logs/phase-fd17hakios1-stopscan.log`).
- `VERIFY17_PASS= True`.

FD17 FD differs from FD16 FD (`1b12a6d27987ad483dff83df5a90605fbdcc35f3ae3d22e5251b506e6e6fe36d`)
as expected (hakios base tree); img size coincidentally equals FD16
(1564672 B) with a different sha.

## Cleanup

See harness section. Scratch `tmp/phase-fd17hakios1/` deleted after build and
after `patches/fd17-board-acpi-packages.patch` export; du/deleted state is
recorded at the end of this file (added post-cleanup, harness tokens above
unchanged). Harness: `scripts/test-fd17hakios1.py` — normal PASS with img
pinned sha/size, embedded FD sha, descriptor 89, heap x1, T01-T07 absent;
`--seed` flips the FD sha in a scratch audit copy and must FAIL rc1;
post-cleanup PASS required.
Caveat: build log tee path error (above). No device/flash test performed;
FD17-READY means pack/verify ready, not hardware-proven.

Cleanup record (`logs/phase-fd17hakios1-cleanup.log`): scratch du before
delete `1924598027` B (2.0G incl. build outputs); `tmp/phase-fd17hakios1/`
deleted, `exists_after=False`; df after: Available `37248811008` B.
Authored patch `patches/fd17-board-acpi-packages.patch` was exported before
deletion. Post-cleanup harness: PASS rc0
(`logs/phase-fd17hakios1-harness-postcleanup.log`, `RESULT PASS`);
`--seed` post-cleanup: rc1 expected FAIL
(`logs/phase-fd17hakios1-seed-postcleanup.log`). Pre-cleanup harness also
PASS rc0, seed rc1. Scratch seed dir self-removed by harness.
