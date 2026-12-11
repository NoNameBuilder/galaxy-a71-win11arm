# FD10 report — DXE Heap fix build

Date: 2026-12-11 (device test same day)

## Cause (proven, acpi/HANG-AUDIT.md)
`a71pkg-memmap-fwregions` renamed the only remaining Conventional heap
descriptor `DXE Heap` → `DXE Heap Upper` (0x9A917000+0x012E9000).
SEC memory init looks heap up by exact name `DXE Heap` (fallback
`DXE_Heap`), failed → hang after DXE Heap console line on FD9.

## Fix
`patches/memmap-heap-fix.patch` applied in `scripts/fd-build-windows10.sh`
(step 9b, fatal): rename that segment back to exact `DXE Heap`.
Address/size/type/count (89) unchanged.

## Build
Env was wiped by sparse-checkout prune; rebuilt `config/a71.env`:
- `A71_STOCK_XBL=tmp/stockxbl/xbl.elf` extracted from local BL DXB1 tarball
  (`xbl.elf.lz4` → lz4 -d), sha256 abd42e71…
- `MU_EDK2_DIR=/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
  (commit cfb93724, submodules intact + GenFw built; the
  `a71/uefi/Mu_Basecore` copy lost submodules → build2 failed silently)
- `MU_SILICIUM_SRC=/home/signalss/a71/uefi`, `A71_CLANG_BIN=/usr/bin`
- DSDT: `acpi/merged7/a71-merged7.dsl` (16173 B)

Command: `MERGED7_DSDT=$PWD/acpi/merged7/a71-merged7.dsl bash scripts/fd-build-windows10.sh`
Logs: `logs/phase-fd10fix-build{,2,3}.log` (build3 rc=0)

## Artifacts
- `out/SILICIUM_UEFI-windows10.fd` 3145728 B sha256
  `11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd`
- `out/Mu-a71-boot10.img` 1533952 B sha256
  `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032`

## Verification (binary, FD9 vs FD10)
- FD9: `DXE Heap Upper` ×1, `DXE Heap\0` ×1 (SEC lookup string only)
- FD10: `DXE Heap Upper` ×0, `DXE Heap\0` ×2 (lookup + descriptor)
- boot10 unpack: header v1 page 2048, gzip blob → BootShim 464 B match,
  FD inside byte-identical to windows10.fd, DTB magic d00dfeed present.

## Device
Phone found in recovery via adb; `adb reboot download` →
`heimdall flash --BOOT out/Mu-a71-boot10.img` rc=0 (`BOOT upload successful`,
device rebooting). Log: `logs/phase-flash10.log`.
Screen result after reboot: pending user report.
