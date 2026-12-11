# ENVDXE-AUDIT — EnvDxe residual suspect trace (AP2, FD10/FD11)

Host-only static + binary audit. No device ops, no git. Scratch was
`tmp/phase-envdxe/` only (deleted at lane end; harness re-PASS post-cleanup).
Sources: vendor binaries `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/EnvDxe/`
(`EnvDxe.inf/.efi/.depex` only — no `.c`); mu_basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` (no EnvDxe source,
harness-asserted); FD10/FD11 inner-FV PE32 extraction (DXEPOST method).
Disassembly: `aarch64` PE, `llvm-objdump` (`logs/phase-envdxe-disasm.log`,
entry/subfunction extracts in `logs/phase-envdxe-entry.log` /
`logs/phase-envdxe-subfuncs.log`). Prior lanes: GAP529 §4 (sole residual
hole), DXEPOST (AP2, 23 strings), ASSERTSCAN (boilerplate classes).

## Verdict

**Ruled out as the `:529` Length-assert cause; ruled IN only as a bounded,
error-tolerant GCD mutator whose own failure signatures are distinct.**
EnvDxe is the sole pre-CpuDxe driver that touches GCD (GAP529 §4), but
every memory operation it makes is page-safe by DxeCore construction:
`AllocatePages(RuntimeServicesData)` splits at page boundaries, and
`SetMemorySpaceAttributes(…|EFI_MEMORY_RUNTIME)` is rejected with
`EFI_INVALID_PARAMETER` before any split if base/length are unaligned
(Gcd.c:864-869), and returns `EFI_NOT_AVAILABLE_YET` pre-CpuArch for
CPU-arch attributes (Gcd.c:936-937) — no hang, no unaligned endpoint.
It never calls `AddMemorySpace`, never waits (`WaitForEvent` count 0 in
PE), and its entry returns 0 even when sub-steps fail. Its genuine hang
signatures are `[EnvDxe]` asserts / an `InfoBlkPtr` deadloop (§4), none
of which present as a DxeCore Length assert. Consistent with GAP529:
hang ≠ Length assert (paraphrase may be wrong; photo pending).

## 1. Identity

| Item | Value |
|---|---|
| `BASE_NAME` / unit | `EnvDxe`, `MODULE_TYPE = DXE_DRIVER`, `VERSION_STRING = 1.0` |
| `FILE_GUID` (vendor `.inf`) | `90A49AFD-422F-08AE-9611-E788D3804845` |
| `ENTRY_POINT` | `EfiEntry` (`.inf`); PE entry RVA `0x1000` → `b 0x1040` (_ModuleEntryPoint) → libctors `0x112c` → `b 0x236c` (user `EfiEntry` body, via `0x1490`) |
| Source | **none in mu_basecore** (0 `*EnvDxe*` paths, 0 `EnvDxe/QcomEnv` in `*.inf/*.dec`, harness-asserted). Vendor tree ships binary only: `EnvDxe.inf` (382 B) + `EnvDxe.efi` (65536 B) + `EnvDxe.depex` (2 B: `06 08` = TRUE END) |
| PE debug path | `…/Build/SDM7150LA_Core/RELEASE_CLANG40LINUX/AARCH64/QcomPkg/Drivers/EnvDxe/EnvDxe/DEBUG/EnvDxe.dll` (Qualcomm SDM7150 BSP clang build) |
| DEPEX | `TRUE END` (FD10/FD11 bytes + `.depex` file) — no designed deps; APRIORI AP2 bypasses DEPEX anyway (DXEPOST) |

Function (from PE's own `EnvDxe.c` strings + entry call graph; line
numbers are the binary's embedded `EnvDxe.c` assert lines — no source
file:line exists): **Qualcomm platform-environment glue**, not a
variable store (that's `VariableRuntimeDxe`, AP31) and not a debug
agent. It (a) consumes a platform `InfoBlk` from a GUID HOB named by
its own FILE_GUID (`GetFirstGuidHob(0xE0B0)` → `[Hob+0x18]`, fn `0x4410`;
ST pointer stored at `InfoBlk+0x70` by `0x17A4`; a
`MemoryType==3` alloc-HOB base stored at `InfoBlk+0x98` by `0x1A20`),
(b) allocates a runtime debug-log table and hooks
`VirtualAddressChange` (`CreateEventEx`, callback `0x17C4`),
(c) marks runtime HOB regions `EFI_MEMORY_RUNTIME` in GCD (§3),
(d) registers async callbacks — serial-flush timer on TimerArch
notify (`0x16D0`), CPU-Vectors check on CpuArch notify (`0x1D3C` →
callback `0x1A70`), BlkIO-refresh / splash event groups
(`0x1CB8`/`0x1C34`), ReadyToBoot event (`0x2468` → callback `0x149C`),
(e) installs RamPartition (`0x1F84`, protocol GUID `5172FFB5-…` @`.data
0xE110`, SMEM table), firmware revision from GUID HOB `F725411A-…`
into `ST+0x20` (`0x1FD4`), 32-bit mode-switch protocol (`0x2548`,
GUID `F57F73ED-…` @`0xE1A0`, SCM call in callback `0x24D8`), and
(f) installs the **QcomEnv protocol** (`DC241E53-…` @`0xE120`) via
`InstallMultipleProtocolInterfaces` (`0x22DC`, BS+0x148).
DDR/LPM/NPA behaviour (`EnvDxeLPMCb`, `DDRInfoNotifyFlag`, DDR-getinfo
locate failures) lives in callbacks / a gated helper (`0x2294`), not
in the entry's mandatory path.

EfiEntry (`0x236C`) spine — every step error-tolerant except the first:

```
0x4410 InfoBlkPtr = GetFirstGuidHob(own GUID)[+0x18] -> global 0xE2B0
       NULL -> ASSERT EnvDxe.c(1272) InfoBlkPtr != NULL; b . (0x24D4)  <- only unconditional entry deadloop
0x1A20 HOB walk (type 2) -> InfoBlk+0x98
0x17A4 *(InfoBlk+0x70) = gST            (trivial, returns 0)
0x1858 runtime debug table init        (§3; AllocatePages fail -> print, continue)
0x195C convert-to-runtime              (§3; fail -> print, continue)
0x16D0 serial-flush timer registration (CreateEvent + RegisterProtocolNotify TimerArch 26BACCB3)
0x1F84 RamPartition install            (fail -> print, continue)
0x1FD4 firmware version -> ST          (fail -> print, continue)
0x1D3C DEP registration                (CreateEvent + RegisterProtocolNotify CpuArch 26BACCB1)
0x1CB8 BlkIO refresh callback reg      (CreateEventEx event-group)
0x1C34 splash callback reg             (CreateEventEx event-group)
0x2548 32-bit mode switch proto install(InstallProtocolInterface BS+0x80)
0x2468 ReadyToBoot callback reg        (CreateEventEx wrapper 0x4C6C, group 7CE88FB3)
0x22DC QcomEnv install                 (InstallMultipleProtocolInterfaces; env-flag gated DDR update first)
return 0                               (0x24B0, unconditional)
```

## 2. Binary–source match: identical module in FD10 = FD11 = vendor

FFS walk (both FDs): EnvDxe @FFS idx 24, type `0x07`, 65590 B, DEPEX
`TRUE END`, PE32 section 65536 B, sha256
`10bb9c6c30444f27c609fd84330a5c46d87fa10f4663b73f618fb116af6f9839` —
**byte-identical in FD10, FD11 and `Binaries/…/EnvDxe.efi`**
(`logs/phase-envdxe-analysis.log`, harness-asserted). Same module
version shipped everywhere; there is no second EnvDxe build to
diverge. (FD11 file sha on disk now differs from the DXEPOST-era
record — file rebuilt since; the EnvDxe PE itself is unchanged.)

The "23 assert-like Length strings" (DXEPOST count, re-verified exact
set in harness): **all BaseLib boilerplate, zero module logic** —
categories (harness-counted): overflow guards
`…0xFFFFFFFFFFFFFFFFULL…` ×4 (Zero/Set/CopyMem wrappers +
MemLibGuid `Length <= …Buffer + 1`); PcdMaximum/SafeString family
×13 (`StrnLenS`/`AsciiStrnLenS` ≤ `PcdMaximum*StringLength`,
`DestMax`/`BufferSize`/`Length <= _gPcd_FixedAtBuild_PcdMaximum*`);
`((Length & 0x1) == 0)` SafeString align ×1; `MemLibGuid` align
`(Length & (sizeof (*GuidPtr) - 1)) == 0` ×1 (mu_basecore
`MemLibGuid.c:125`); DevicePath
`(Length >= sizeof (EFI_DEVICE_PATH_PROTOCOL)) && (Length < 0x10000)` ×1;
String overlap `(UINTN)(Source - Destination) >= Length` ×1;
`(DestinationLength != 0)` / `(MaxBufferSize >= Length / 2)` SafeString ×2.
Full enumerated list: `logs/phase-envdxe-binary.log`. ASSERTSCAN's
boilerplate classification **verified targeted**: every literal's
token exists in mu_basecore `SafeString.c`/`String.c`/`MemLibGuid.c`/
wrappers/`PrintLibInternal.c` (harness source-token checks). No
`Length >= MinimalMemorySizeNeeded`, no `(*Length & 0xFFF) == 0`
(DxeCore literals absent from PE). EnvDxe's *own* asserts are
non-Length: `InfoBlkPtr != NULL` (:1272), `0x9FF8C000 == MemRegion.MemBase`
(:635, DEP callback), library `!EFI_ERROR` checks (`EnvDxe.c:430/759/776/
788/791`, `AutoGen.c:631…661`) — each routes through DebugAssert
(`0x4254`) → CpuDeadLoop (`0x85DC`), i.e. a hang with `[EnvDxe]` text.

## 3. Pre-CpuDxe memory ops (AP2 < ArmCpuDxe AP6)

Globals resolved from libctors: `[0xE310]=gBS` (from `ST+0x60`),
`[0xE308]=gST`, `[0xE338]=gRT` (`ST+0x58`), `[0xE388]=gDS`
(`DXE_SERVICES_TABLE_GUID 05AD34BA-…` config-table locate, fn `0x50D8`).
DS offsets per `PiDxeCis.h:697-735` (Hdr 0x18, then AddMemorySpace
0x18, Allocate/Free/Remove, GetMemorySpaceDescriptor 0x38,
SetMemorySpaceAttributes 0x40, GetMemorySpaceMap 0x48).

**EnvDxe does touch GCD — twice, both safe:**

1. `0x1858`: `gBS->AllocatePages(AllocateAnyPages, EfiRuntimeServicesData(6),
   pages, &InfoBlkPtr+8)` (BS+0x28; page-rounded size from
   `[0xE1E0]`). Page-granularity GCD split only (GAP529 §4 "by
   construction"). Failure → `DEBUG_ERROR` "unable to allocate memory
   for runtime debug table", return status, entry continues.
2. `0x195C` ("Error: Unable to convert memory to runtime"): walks
   `EFI_HOB_TYPE_MEMORY_ALLOCATION` (2) HOBs via HobLib
   (`GetFirstHob(2)`/`GetNextHob`, `0x5038`/`0x4FDC`); for
   `MemoryType==6` (EfiRuntimeServicesData, `UefiMultiPhase.h:72`)
   calls `gDS->GetMemorySpaceDescriptor(Base, &Desc)` (DS+0x38),
   gates on `Desc.GcdMemoryType==3` (field `PiDxeCis.h:151`, at
   descriptor+0x20), then `gDS->SetMemorySpaceAttributes(Base, Length,
   Desc.Attributes | EFI_MEMORY_RUNTIME)` (DS+0x40, `orr x2,x10,#1<<63`
   @`0x19DC`). Error → continue loop; last status only printed by caller.

Why this cannot feed `:529`: `CoreSetMemorySpaceAttributes` →
`CoreConvertSpace` rejects `RUNTIME`-bit calls with unaligned
`BaseAddress`/`Length` (`EFI_INVALID_PARAMETER`, Gcd.c:864-869)
**before** `CoreInsertGcdMapEntry` splits (Gcd.c:961); and if the
passed attributes carry CPU-arch bits while `gCpu==NULL` (pre-AP6),
it returns `EFI_NOT_AVAILABLE_YET` before splitting (Gcd.c:935-951).
Only already-aligned HOB ranges (FD10: all aligned, HOBZERO/GAP529 §3)
can proceed, splitting only at their aligned endpoints. No new
unaligned GCD endpoint can be created here.

**No other GCD ops:** whole-PE `gDS` dereferences are exactly the two
sites above (+ ctor store) — **no `AddMemorySpace` (DS+0x18),
`AllocateMemorySpace`, `RemoveMemorySpace`, `GetMemorySpaceMap`**,
and no `AddIoSpace`. BS census (entry+callbacks): AllocatePages ×4
sites are MemoryAllocationLib (this PE's own lib copies), Install*
protocol ×2, CreateEvent/CreateEventEx/RegisterProtocolNotify
registrations, Connect/DisconnectController only in the BlkIO-refresh
callback (`0x1B20`, event-driven). `LocateProtocol` (BS+0x140) occurs
only in DDR/helper callbacks (e.g. `0x2014` region) and the custom
env getter (`0x35D8`: HOB-sourced config iface, returns
`EFI_NOT_FOUND` when absent @`0x3624`) — all non-blocking returns.

**Blocking / DEPEX-loop analysis:** PE-wide indirect-call census has
**zero `WaitForEvent` (BS+0x60)** and exactly one `Stall` (BS+0xF8,
5000 µs in the serial-flush timer callback `0x1510`, fired by the
TimerArch notify chain post-AP9 — not entry). Entry performs **no**
synchronous protocol wait: CpuArch/TimerArch needs are
`RegisterProtocolNotify` registrations (callbacks run after AP6/AP9),
BlkIO/splash/RTB are `CreateEventEx` group registrations. DEPEX is
`TRUE` and APRIORI-scheduled directly (`Dependent=FALSE`), so no
dependency loop can stall dispatch on EnvDxe; a hang inside its entry
would simply stop the AP sequence at AP2 (no AP3 `Loading driver`
line). Bounded-loop caveat: the HOB walks (`0x1A20`/`0x195C` via
`GetNextHob 0x4FDC`) advance by `HobLength`; a zero-length HOB would
spin silently — that is the live-corruption class (GAP529 §5), with
no positive evidence on FD10 (HOB list modelled well-formed).

## 4. Photo discriminators (exact EnvDxe hang texts, ≠ Length)

```
ASSERT [EnvDxe] EnvDxe.c(1272): InfoBlkPtr != ((void *) 0)        <- GUID HOB (own GUID) absent; entry deadloop 0x24D4
ASSERT [EnvDxe] EnvDxe.c(635): 0x9FF8C000ULL == MemRegion.MemBase <- DEP callback, fires only AFTER CpuArch install (AP6)
ASSERT [EnvDxe] EnvDxe.c(430): !EFI_ERROR (Status)                <- CreateEventEx(VirtualAddressChange) fail in 0x1858
AllocatePages fail / convert fail / install fails                  <- DEBUG_ERROR strings only, entry CONTINUES, returns 0
```

Any of the first three with `[EnvDxe]` token incriminates AP2 (or,
for :635, post-AP6 callback) directly; a silent AP2 stop with none
of them points at the HobLib zero-length walk or corruption. A
`[DxeCore] … Length …` line cannot come from this module (no such
literal, no unaligned GCD write path).

## 5. Harness / seed / logs

- `scripts/test-envdxe.py` — stdlib only. PASS
  (`logs/phase-envdxe-test.log`, rc=0): vendor `.inf`/`.depex` tokens,
  PE size/sha/machine/entry + branch encodings (`b 0x1040`, `b 0x236c`,
  `b .` @0x24D4), `.data` GUID slots (own ×2, DXE_SERVICES, CpuArch,
  TimerArch, QcomEnv), own-string presence, exact 23-string set +
  category counts (overflow 4, PcdMaximum 13), basecore boilerplate
  source tokens, `PiDxeCis.h` DS order, `Gcd.c` RUNTIME guard token,
  FD10+FD11 PE==vendor sha, DEPEX TRUE END, FD11 APRIORI AP2.
- Seed `--seed`: flips first byte of EnvDxe FFS GUID in tmp FD11 copy
  @blob `0x200608`, recompresses, patches sizes → FAIL rc=1 (2 fails:
  FD11/FD10 GUID-present; `logs/phase-envdxe-seed.log`).
- Logs: `logs/phase-envdxe-binary.log` (PE/strings/GUID slots),
  `logs/phase-envdxe-analysis.log` (FD10/FD11==vendor extraction),
  `logs/phase-envdxe-disasm.log` (indirect-call census, loops),
  `logs/phase-envdxe-entry.log` + `logs/phase-envdxe-subfuncs.log`
  (annotated disassembly), `logs/phase-envdxe-loops.log`,
  `logs/phase-envdxe-test.log`, `logs/phase-envdxe-seed.log`,
  `logs/phase-envdxe-test-postclean.log`.
- Cleanup: `tmp/phase-envdxe/` removed; harness re-run PASS after
  (postclean log).
