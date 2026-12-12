# RESERVED2HUNT1 audit — locate missing `reserved2` prerequisite of D3

Lane RESERVED2HUNT1. LIGHT, no builds, no device, no QEMU/network.
Python stdlib grep/read + `patch` dry-run/apply on scratch copies only,
`nice -n 10`, <=45s. Scratch only `tmp/phase-reserved2hunt1/` (deleted by
lane, verified absent). Logs `logs/phase-reserved2hunt1-*.log`.
Harness `scripts/test-reserved2hunt1.py`. Repo sources/patches read-only
(sha256 spot before/after). Nothing authored/applied to any repo tree.

## Verdict

`RESERVED2-LOCATED`

- Full path: `/home/signalss/galaxy-a71-win11arm/patches/a71pkg-memmap-reserved2.patch`
- sha256 `9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67`,
  3579 B, 45 lines, 1 file, 1 hunk `@@ -33,14 +33,40 @@`, +28/-2,
  target `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`.
- Basis: EXISTS-ON-DISK in this repo's `patches/` (not MUST-BE-AUTHORED,
  not only in another tree). Re-validated scratch-only: D3 alone rc1 ->
  reserved2 rc0 -> D3 rc0 (see Apply-check). Identical pin in
  PATCHSTACK1-AUDIT.md:70-73 and SILICBUG3-AUDIT.md:36-38.

## What reserved2 is

It splits the pristine single Conventional entries into Reserved
sub-ranges (runtime-DT reserved regions), ends unchanged:

- `{"DRAM Above Kernel", 0xA2B00000, 0x04D500000, ...}` (removed) becomes
  5x `DRAM Above Kernel` segments at `0xA2B00000/0xA4C00000/0xB0400000/
  0xC0000000/0xE7800000` interleaved with Reserv entries `CDSP SEC`,
  `TIMA Region`, `RKP Region`, `Modem Shared`, `Camera Mem`
  (patch added lines 18-27, verbatim in Appendix).
- `{"DRAM Above Payload", 0xF4000000, 0x0108B00000, ...}` (removed)
  becomes `DRAM Above Payload` `0xF4000000+0x0C000000`, `SEC DEBUG RDX`
  `0x100000000+0x05900000` Reserv, `DRAM Above Payload` `0x105900000+
  0xF7200000` (patch added lines 40-42).

D3 then renames segments 2-5 + Payload 2 (bare segment-1 names kept),
per SILICBUG3-AUDIT.md:80-83: segments 2/3/4/5 at
`0xA4C00000/0xB0400000/0xC0000000/0xE7800000` and Payload 2 at
`0x105900000` renamed.

PATCHSTACK1 scratch definition/method, quoted verbatim
(PATCHSTACK1-AUDIT.md:70-73,80,101-105,174-176): prerequisite patch
"45 lines, 1 file, 1 hunk, +28/-2: `@@ -33,14 +33,40 @@`"; method
"`patch --batch --fuzz=0 -p1`"; "C. Recommended `reserved2 -> D1 -> D2 ->
D3 -> D4 -> D5`: reserved2 rc0 clean; D1 rc0 clean; D2 rc0 clean; D3 rc0
clean"; harness used "fresh scratch stack in named order (reserved2 ->
D1 -> D2 -> D3 -> D4 -> D5) with `patch --batch --fuzz=0 -p1` asserting
all rc0 and no .rej". D3-alone reject quoted there (:87-89,94-99):
"`Hunk #1 FAILED at 45.`", "`Hunk #2 FAILED at 66.`", cause "D3 context
is the post-reserved2 split table (5x "DRAM Above Kernel", 2x "DRAM
Above Payload"); pristine has x1 each".

## Task 1 — prerequisite census (`reserved2` substring)

Scanner (harness): text files <3MB, no NUL in first 4096 B, symlink
files skipped, `.git/` and `Build/` (generated) skipped. `raw` = lines
containing substring `reserved2`; `rel` = lines also containing
`memmap-reserved2` or `post-reserved2`. All raw hits outside project
`patches/` are unrelated struct fields.

| scope | path | files | raw | rel |
|---|---|---|---|---|
| patches | `/home/signalss/galaxy-a71-win11arm/patches` | files=66 raw=4 | 4 | 2 |
| hakios clone | `/home/signalss/a71/hakios-devices` | files=1676 raw=12 | 12 | 0 ABSENT relevant |
| hakios (2nd copy) | `/home/signalss/a71/hakios` | files=1687 raw=12 | 12 | 0 ABSENT relevant |
| Mu-Silicium original | `/home/signalss/a71/uefi` | files=18123 raw=11 | 11 | 0 ABSENT relevant |
| feed mu_basecore | `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` (= `mu_basecore-89034cbb`) | files=10495 raw=34 | 34 | 0 ABSENT relevant |

Occurrences (path:line, excerpt; <=20 quoted per scope, rest grouped):

- patches (all 4): `memmap-heap2-fix.patch:2` `# Stack order: fwregions
  -> reserved -> reserved2 -> modem -> heap-fix -> this note.`;
  `silicbug1-d3-dram-unique.patch:2` `# Defect: post-reserved2 table has
  5x "DRAM Above Kernel" + 2x "DRAM Above Payload"
  (patches/a71pkg-memmap-reserved2.patch:18-27,40-42); ...`;
  `:4` `# Fix per SILICIUMBUG1-AUDIT.md D3 rename branch: ... (reserved2
  added addrs ascending; ...)`; `:5` `# APPLY ORDER: after
  patches/a71pkg-memmap-reserved2.patch (post-reserved2 MemoryMapLib.c;
  ...)`. Note: token inside `a71pkg-memmap-reserved2.patch` itself = 0
  (name only in filename).
- hakios-devices (12): `fs/apfs/apfs_format.h:205` `uint64_t
  sm_reserved2;`; `kernel/patches/0007-vfs.patch:335,359` `.vfc_reserved2
  = 0,`; `kernel/deps/hostinc/mach-o/loader.h:446,460,491,499,839,856`
  `uint32_t reserved2;` / `reserved2 field`; `drivers/board/ipa.c:216`
  `uint16_t reserved2;`; `drivers/iokit/MiniIOSurface.cpp:1705`
  `uint32_t reserved2;`; `arch/arm64/boot/src/xnu.h:50` `..., reserved1,
  reserved2, reserved3;`. `/home/signalss/a71/hakios`: same 12 lines
  under that prefix, 0 relevant.
- uefi original (11): `Mu_Basecore/MdeModulePkg/Bus/Usb/UsbNetwork/
  NetworkCommon/PxeFunction.c:1665,1666,1667` `PxeSw->reserved2[i] = 0;`;
  `Mu_Basecore/MdePkg/Include/Uefi/UefiPxe.h:818` `PXE_UINT8
  reserved2[3];`; `Mu_Basecore/MdePkg/Include/IndustryStandard/
  Tpm20.h:1714` `UINT32 reserved20_24 : 5;` (substring);
  `Mu_Basecore/SecurityPkg/Library/TcgStorageCoreLib/TcgStorageUtil.c:297`
  `"Method status reserved2 = ..."`; `Silicon/Samsung/SamsungPkg/
  Drivers/SpeedyDxe/Speedy.h:123` + `HsI2cDxe/HsI2c.h:163` `UINT32
  reserved2[2];`; `Common/Mu/AdvLoggerPkg/Application/DecodeUefiLog/
  DecodeUefiLog.py:440,458,532` `# skip reserved2 field`.
- feed (34, grouped): `MdeModulePkg/.../PxeFunction.c:1665-1667`,
  `MdePkg/Include/Uefi/UefiPxe.h:818`, `.../Tpm20.h:1714`,
  `SecurityPkg/Library/TcgStorageCoreLib/TcgStorageUtil.c:297` (same
  texts as uefi); libspdm struct fields `uint8_t/uint16_t reserved2`:
  `spdm_requester_lib/libspdm_req_negotiate_algorithms.c:17,34`,
  `spdm_responder_lib/libspdm_rsp_algorithms.c:21`,
  `cxl_idekm.h:80,118,133,144,155,166`, `spdm_storage_binding.h:26`,
  `cxl_tsp.h:94,194,249,341,367,407,428`, `pci_idekm.h:65,108,120,132`,
  `spdm.h:160,175,323,445`, unit tests `algorithms.c:45`,
  `negotiate_algorithms.c:19`, `negotiate_algorithms_err.c:19`. First 20
  quoted in `logs/phase-reserved2hunt1-harness.log`, rest same pattern.

## Task 2 — D3 context requirement vs pristine

Pristine target: `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/
Library/MemoryMapLib/MemoryMapLib.c` sha256
`3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`
(123 lines). D3 patch sha256
`8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f`,
hunks `@@ -45,14 +45,14 @@`, `@@ -66,7 +66,7 @@`. Preimage =
context+removed lines, verbatim in Appendix. Match vs pristine:
preimage=21 present=6 missing=15.

Present in pristine (6): payload-shim comment lines x3 (`// The boot
shim copies...`, `// (mkboot.py boot image; ...)`, `// Reserved, not
Conventional: ...`) and `AOP CMD DB`/`SMEM`/`Removed Region` entries.

Missing in pristine (15) — exactly the reserved2-added lines D3 needs
(segment order as in D3 preimage):

```
  // +0x6000000+0x2000000+0x25800000+0x8800000.
  {"DRAM Above Kernel", 0xA2B00000, 0x01500000, ...}   (pristine len 0x04D500000)
  {"CDSP SEC", 0xA4000000, 0x00C00000, ...}
  {"DRAM Above Kernel", 0xA4C00000, 0x0B500000, ...}
  {"TIMA Region", 0xB0100000, 0x00100000, ...}
  {"RKP Region", 0xB0200000, 0x00200000, ...}
  {"DRAM Above Kernel", 0xB0400000, 0x09C00000, ...}
  {"Modem Shared", 0xBA000000, 0x06000000, ...}
  {"DRAM Above Kernel", 0xC0000000, 0x02000000, ...}
  {"Camera Mem", 0xC2000000, 0x25800000, ...}
  {"DRAM Above Kernel", 0xE7800000, 0x08800000, ...}
  // 0xC000000+0x5900000+0xF7200000.
  {"DRAM Above Payload", 0xF4000000, 0x0C000000, ...}  (pristine len 0x0108B00000)
  {"SEC DEBUG RDX", 0x100000000, 0x05900000, ...}
  {"DRAM Above Payload", 0x105900000, 0xF7200000, ...}
```

Full exact lines printed as `MISSING` in harness log; harness asserts
missing list == pinned 15.

## Task 3 — origin candidates

- `ls patches/*reserved*` (quoted): `a71pkg-memmap-reserved.patch`,
  `a71pkg-memmap-reserved2.patch`. Predecessor reserved.patch sha256
  `8c76122e3894f82930642e41c1e4389038ede05fef61deac47ef8c1381308dfd`
  (22 lines, splits DXE Heap Upper tail; not the D3 prerequisite).
- FD16-era stack (FD16BUILD-AUDIT.md:31): "Full canonical stack applied
  (windows-acpi, mu-sister-sync, fv-trim-fix, moorea-fixed,
  msa/fwregions/reserved/reserved2, gic-timer-fix, heap-fix literal
  `{"DXE Heap", 0x9A917000`, heap2 present+applied)".
- Canonical script `scripts/fd-build-windows11.sh`: `:5` `memmap-
  reserved2 -> gic-timer-fix -> ...`; `:89`
  `PATCH_RES2="$ROOT/patches/a71pkg-memmap-reserved2.patch"`; `:175`
  planned stack `... -> memmap-reserved -> memmap-reserved2 ->
  gic-timer-fix -> ...`; `:232` `# msa -> fwregions (FD4, 75
  descriptors) -> reserved (78) -> reserved2 (89).`; `:236`
  `apply_patch memmap-reserved2 "$PATCH_RES2" "$MEMMAP_C_REL" fatal`.
  Script substring count `reserved2` = 5.

Verdict basis: EXISTS-ON-DISK (`/home/signalss/galaxy-a71-win11arm/
patches/a71pkg-memmap-reserved2.patch`, sha256 above). No authoring
needed; D3 header already names it ("APPLY ORDER: after
patches/a71pkg-memmap-reserved2.patch ... Does NOT apply to pristine").

## Apply-check (scratch only, re-validating PATCHSTACK1)

Method identical to PATCHSTACK1: fresh pristine copy under
`tmp/phase-reserved2hunt1/`, `nice -n 10 patch --batch --fuzz=0 -p1`.
Results (harness log): D3 alone rc=1 (`Hunk #1 FAILED at 45.`,
`Hunk #2 FAILED at 66.`, 2/2 hunks FAILED); after restoring pristine
copy, reserved2 rc0 clean, D3 rc0 clean, no `.rej`, final file 149
lines, braces 84/84, tokens `"DRAM Above Kernel 2".."5"` +
`"DRAM Above Payload 2"` x1 each, bare segment-1 names x1 each at
`0xA2B00000`/`0xF4000000`. Repo/pristine sha unchanged before/after.

## Harness

`scripts/test-reserved2hunt1.py` (stdlib, <=45s): pins reserved2/
reserved/D3/pristine sha256 before/after, `*reserved*` listing + fd
tokens, census actuals per scope (files/raw/rel pinned above), D3
preimage present/missing vs pristine, scratch apply-check as above,
audit tokens. `--seed` flips D3 added `"DRAM Above Kernel 2"` ->
`"DRAM Above Kernel 9"` in a patch copy under
`tmp/phase-reserved2hunt1/seed/` -> FAIL rc1 (final-token assert).
Default run removes its own scratch; post-cleanup run -> PASS rc0.

Evidence: `logs/phase-reserved2hunt1-harness.log` (PASS),
`logs/phase-reserved2hunt1-seed.log` (seed FAIL rc1),
`logs/phase-reserved2hunt1-cleanup.log` (scratch deleted, verified
absent, sha after == before),
`logs/phase-reserved2hunt1-harness-postcleanup.log` (PASS rc0).

Deliverables only: this audit, `scripts/test-reserved2hunt1.py`,
`logs/phase-reserved2hunt1-*.log`. No new patches. Scratch
`tmp/phase-reserved2hunt1/` deleted, verified absent. Sources untouched.

## Appendix — verbatim lines

Reserved2 added segment lines (patch lines 18-27,40-42, `+` stripped):

```
  {"DRAM Above Kernel", 0xA2B00000, 0x01500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
  {"CDSP SEC", 0xA4000000, 0x00C00000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
  {"DRAM Above Kernel", 0xA4C00000, 0x0B500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
  {"TIMA Region", 0xB0100000, 0x00100000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
  {"RKP Region", 0xB0200000, 0x00200000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
  {"DRAM Above Kernel", 0xB0400000, 0x09C00000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
  {"Modem Shared", 0xBA000000, 0x06000000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
  {"DRAM Above Kernel", 0xC0000000, 0x02000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
  {"Camera Mem", 0xC2000000, 0x25800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
  {"DRAM Above Kernel", 0xE7800000, 0x08800000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
  {"DRAM Above Payload", 0xF4000000, 0x0C000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
  {"SEC DEBUG RDX", 0x100000000, 0x05900000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
  {"DRAM Above Payload", 0x105900000, 0xF7200000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
```

D3 patch body hunks (verbatim, `patches/silicbug1-d3-dram-unique.patch`
lines 9-36):

```
@@ -45,14 +45,14 @@
   // +0x6000000+0x2000000+0x25800000+0x8800000.
   {"DRAM Above Kernel", 0xA2B00000, 0x01500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
   {"CDSP SEC", 0xA4000000, 0x00C00000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
-  {"DRAM Above Kernel", 0xA4C00000, 0x0B500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
+  {"DRAM Above Kernel 2", 0xA4C00000, 0x0B500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
   {"TIMA Region", 0xB0100000, 0x00100000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
   {"RKP Region", 0xB0200000, 0x00200000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
-  {"DRAM Above Kernel", 0xB0400000, 0x09C00000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
+  {"DRAM Above Kernel 3", 0xB0400000, 0x09C00000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
   {"Modem Shared", 0xBA000000, 0x06000000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
-  {"DRAM Above Kernel", 0xC0000000, 0x02000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
+  {"DRAM Above Kernel 4", 0xC0000000, 0x02000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
   {"Camera Mem", 0xC2000000, 0x25800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
-  {"DRAM Above Kernel", 0xE7800000, 0x08800000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
+  {"DRAM Above Kernel 5", 0xE7800000, 0x08800000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
   // The boot shim copies the XNUP payload here before the firmware starts
   // (mkboot.py boot image; PAYLOAD_BASE/PAYLOAD_MAX_SIZE in the loader).
   // Reserved, not Conventional: DXE must not allocate over the copy before
@@ -66,7 +66,7 @@
   // 0xC000000+0x5900000+0xF7200000.
   {"DRAM Above Payload", 0xF4000000, 0x0C000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
   {"SEC DEBUG RDX", 0x100000000, 0x05900000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},
-  {"DRAM Above Payload", 0x105900000, 0xF7200000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
+  {"DRAM Above Payload 2", 0x105900000, 0xF7200000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},
   {"AOP CMD DB", 0x85F20000, 0x00020000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN},
   {"SMEM", 0x86000000, 0x00200000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN},
   {"Removed Region (QTEE/TZApps)", 0x86200000, 0x02D00000, AddMem, MEM_RES, UNCACHEABLE, Reserv, UNCACHED_UNBUFFERED_XN},
```
