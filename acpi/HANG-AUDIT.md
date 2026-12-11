# FD9 DXE Heap hang audit (SM-A715F)

## Verdict

**Proven defect, first divergence = `a71pkg-memmap-fwregions`.**

The SEC module looks the UEFI heap up by the exact descriptor name
`DXE Heap` (fallback `DXE_Heap`). Pristine hakios has that exact
descriptor. `memmap-msa` keeps it (shrunk). `memmap-fwregions` replaces
it with `PIL CDSP Heap Tail` / `PIL ADSP` / `WLAN MSA` / `PIL NPU` /
`DXE Heap Upper` — no descriptor named `DXE Heap` or `DXE_Heap` remains.
SEC therefore takes the `Failed to Locate "DXE Heap" Memory Region!`
path and returns before any HOB list, MMU setup, FV decompression, or
DXE core load. That is the hang after the DXE Heap console message.

Fix: `patches/memmap-heap-fix.patch` — rename the only remaining
Conventional heap segment, `DXE Heap Upper` at
`0x9A917000+0x012E9000`, back to the exact name `DXE Heap`. Address,
size, `AddMem/SYS_MEM/Conv` type, the other seven heap segments, and
the descriptor count (89) are unchanged. The patch applies rc0 on top
of the full FD9 memmap stack in a tmp copy (harness log
`logs/phase-hang-test.log`, `PATCH-STEP memmap-heap-fix.patch exit=0`).

## Scope and constraints honoured

- Host-only lane: no device operations, no FD build in this lane.
  The beat-9 image (`out/Mu-a71-boot9.img`, packed from
  `out/SILICIUM_UEFI-windows9.fd`) was flashed by the user with
  Heimdall on SM-A715F and hangs after a "DXE Heap Memory Region"
  console message (`TEST-GUIDE.md:126,243`). Further flashing belongs
  to the other lane.
- Original Mu tree `/home/signalss/a71/uefi` read-only. All stage
  tables were built from tmp copies under `tmp/phase-hang/`
  (removed after the run).
- Final fact from the hakios author (supersedes the earlier
  "hakios WIP may itself hang" neutral stance): **pristine hakios
  a71Pkg does not hang at DXE Heap; it works past memory init on
  device.** Source: user/device evidence chain via hakios author.
  The fault is 100% in our patch stack. This matches the code proof
  below: the pristine table satisfies the SEC lookup exactly.
- Project patches `patches/a71pkg-*.patch` are tracked in git but
  absent from the sparse working tree. Stages were recovered
  read-only with `git show HEAD:patches/<name>` into tmp. The
  harness does the same recovery when a patch file is missing on disk.

## Owner module: SEC (`SiliciumPkg/Sec`)

| Item | Evidence |
|---|---|
| Module | `Silicon/Silicium/SiliciumPkg/Sec/Sec.inf:11-13` — `BASE_NAME = Sec`, `FILE_GUID = 9AFFB503-E643-4141-8B90-17E8588B1D35`, `MODULE_TYPE = SEC` |
| Placement | `Platforms/Samsung/a71Pkg/a71.fdf:128` — `INF SiliciumPkg/Sec/Sec.inf` in `[FV.FVMAIN_COMPACT]`, before the compressed `FVMAIN` image (lines 130-134). SEC therefore lives in the outer, uncompressed FV. |
| FD9 binary | FFS at FD offset `0x48`, type `0x03` (SEC), size 499640. Inside bounded FFS: `Failed to Locate "DXE Heap" Memory Region!` at FD `0xb420`; descriptor copy `DXE Heap Upper` at FD `0xc850`; `DXE Heap\x00` occurs **once** (the lookup literal only, no descriptor). |
| FD2 witness | Pre-memmap FD (`out/SILICIUM_UEFI-windows2.fd`): same SEC FFS at `0x48`, `DXE Heap\x00` occurs **twice** (lookup literal + descriptor at FD `0xc340`), `DXE Heap Upper` count 0. |
| Inner FVMAIN (compressed) | `DXE Heap Upper` descriptor copies appear 44 times in FD9 (MemoryMapLib linked into many DXE modules); the exact `Failed to Locate "DXE Heap"` string appears 0 times there. The owner string exists only in the outer-FV SEC module. |

Logs: `logs/phase-hang-outerfv.log`, `logs/phase-hang-secstrings.log`,
`logs/phase-hang-fdid.log`, harness `logs/phase-hang-test.log`.

Ruled out as owners: `MemoryInitPei` (no such string; it owns the
`Overlap!` line), `PlatformPeiLib` (owns `Failed to Locate "Info Blk"`,
present in the same SEC image because `PlatformPeiLib` is linked into
SEC per `Sec.inf:44`, but `Info Blk` still resolves at every stage),
and DXE drivers (not yet loaded; see boot chain).

## Boot chain (code path, file:line)

1. `SecEntry` → `SecMain` (`Sec.c:158-184`, `:91-156`).
2. `PrintFirmwareVersion` → `ClearFrameBuffer` (`Sec.c:40-50`,
   `:24-36`): `Display Reserved` / `Display_Reserved` lookup. This
   succeeds at every stage (descriptor present, `Reserv`); not the hang.
3. `InitializeMemory` (`Sec.c:117-121` call site; `:53-89` body):
   - `:62-63` `LocateMemoryRegionByName("DXE Heap", …)` then
     `("DXE_Heap", …)` into stack local `UefiMemoryRegion` (`:58`).
   - `:66-73` copies `Address`/`Length`; if both are 0, prints
     `Failed to Locate "DXE Heap" Memory Region!` and returns
     `EFI_NOT_FOUND`.
   - `:76` `HobConstructor(UefiMemoryBase, UefiMemorySize, …)` and
     `:80` `MemoryPeim(…)` are never reached on lookup failure.
4. `SecMain:118-121`: on `InitializeMemory` error, `return` — no
   `BuildCpuHob`, no `PlatformPeim`, no `DecompressFirstFv` (`:145`),
   no `LoadDxeCoreFromFv` (`:152`). Execution stops in SEC. That is
   the observed hang: one console line, no UEFI UI, no DXE.

Helper semantics (`Library/MemoryMapHelperLib/MemoryMapHelper.c:21-33`):
exact case-insensitive name match (`AsciiStriCmp`); on miss it returns
`EFI_NOT_FOUND` **without touching the output descriptor**. SEC does
not zero-initialise `UefiMemoryRegion` (contrast
`PlatformPei.c:80`, where `InfoBlkRegion = {0}`). So on a miss the
`:70` test reads uninitialised stack: zero stack gives the clean
`Failed…` + return path (observed on device); garbage stack could
instead fault inside `HobConstructor`. Either way the defect is the
same miss. The harness simulates the zero-stack reading.

Secondary gate, only reachable after a successful lookup:
`MemoryPeim` → `ValidateMemoryMap`
(`SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:43-82`) sorts
by base and, for regions at/above `PcdSystemMemoryBase`
(`0x80000000`, `:65`), prints
`"%a" (0x%llx) and "%a" (0x%llx) Overlap!` (`:71`) and
`CpuDeadLoop()` (`:80`) on any adjacent overlap. No stage produces
such an overlap (see stage table), so this gate passes once the heap
lookup succeeds.

## Descriptor stages (tmp parse, `logs/phase-hang-stages.log`)

Pristine hakios table (`MemoryMapLib.c:48`):
`{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN}`
— one heap entry, exact name. Heap window
`0x97700000..0x9BC00000` (69 MiB), bounded by `Sched Heap`
`0x9BC00000+0x400000` (`:49`).

| Stage | Count | SEC `DXE Heap` lookup | Heap window partition |
|---|---|---|---|
| 0 pristine hakios | 71 | FOUND `0x97700000+0x4500000` Conv | `DXE Heap` (single) |
| 1 +windows-acpi | 71 | FOUND (unchanged) | unchanged — patch touches no `MemoryMapLib.c` |
| 2 +memmap-msa | 73 | FOUND `0x97700000+0x3000000` Conv | `DXE Heap` + `WLAN MSA` + `DXE Heap Upper 0x9A880000+0x1380000` |
| 3 +memmap-fwregions | 75 | **NOT-FOUND — first divergence** | `PIL CDSP Heap Tail`, `PIL ADSP`, `WLAN MSA`, `PIL NPU`, `DXE Heap Upper 0x9A900000+0x1300000` (Conv) |
| 4 +memmap-reserved | 78 | NOT-FOUND | stage 3 with Upper carved: `PIL IPA FW/G
...[truncated 8529 chars]