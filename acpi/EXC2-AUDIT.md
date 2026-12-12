# EXC2-AUDIT — CPU exception vector/handler census, pre-DxeCore (FD11)

Host-only static source/FV census. No device ops, no Mu edits, no git.
Scratch only `tmp/phase-exc2/` (snapshots first, deleted at end).
Logs `logs/phase-exc2-*.log`.
Read: `acpi/EXCHANDLER-AUDIT.md` (snapshot; header
`"\n\n%a Exception at 0x%016lx\n"`, no `Length` in dump, weaker conclusion),
`acpi/SECASSERT-AUDIT.md` (75 `[Sec]` sites),
`acpi/FBSERIAL-AUDIT.md` (bounded FB stores, no fault),
`acpi/CNTVCT-AUDIT.md` (SEC links Stall, calls none).
Sources snapshotted verbatim first: Basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
(`UefiCpuPkg/Library/CpuExceptionHandlerLib/AArch64/CpuExceptionHandlerLib.c`,
`ExceptionSupport.S`, `MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c`,
`ArmPkg/Drivers/CpuDxe/CpuDxe.c`+`Exception.c`, `MdePkg/Library/ArmLib/AArch64/AArch64Support.S`,
`UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c`) and live uefi tree
(`SiliciumPkg/Sec/Sec.c`, `Sec/AArch64/ArchSec.c`+`Exception.S`+`Helper.S`+
`ModuleEntryPoint.S`, `MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S`,
`SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`).
All `file:line` below are snapshot = live lines.

**Path correction:** there is no `ArmPkg/Library/CpuExceptionHandlerLib` in
the feed. The DXE handler is `UefiCpuPkg/Library/CpuExceptionHandlerLib`
(DSC mapping `SiliciumPkg.dsc.inc:149` →
`DxeCpuExceptionHandlerLib.inf`), as EXCHANDLER §1 already established.

## Verdict

**Two handlers, three VBAR writes, one pre-install window with no handler
at all.** SEC installs `SecVectorTable` first (`Sec.c:180`, in `SecEntry`,
before `SecMain`); its handler prints one line and deadloops — no ESR/FAR,
no registers, no ASSERT. DxeCore replaces VBAR at `DxeMain.c:258` (before
memory services/GCD); its handler dumps ~47 fixed content lines (ESR/FAR
included, no `Length`) then `ASSERT [DxeCore] …FALSE` + `CpuDeadLoop()`.
ArmCpuDxe (AP6) re-writes VBAR to its own copy (`Exception.c:20`). Before
`Sec.c:180` nothing in the scoped trees writes VBAR: an exception there
goes to whatever stale XBL value VBAR holds — silent freeze, no FB text
(token evidence only; stale value itself is outside this tree). No FD10
trigger in §4 is reachable as built.

## 1. Vector install timing — who writes VBAR, when

| # | Writer | File:line | When | Vector table |
|---|---|---|---|---|
| 0 | *(nobody)* | — (see below) | FD entry (`_ModuleEntryPoint`) → `SecEntry:180` | stale XBL VBAR_ELx |
| 1 | SEC `SecEntry` | `Sec.c:180` `ArmWriteVBar ((UINTN)SecVectorTable);` (assert `:177`) | after cache ops `:164-174`, immediately before `SecMain (EntryArg);` `:183` | `SecVectorTable` (`Exception.S:109` `VECTOR_TABLE (...)`) |
| 2 | DxeCore `DxeMain` | `DxeMain.c:258` `InitializeCpuExceptionHandlers (VectorInfoList);` → `CpuExceptionHandlerLib.c:482` `ArmWriteVBar ((UINTN)VectorBase);` | before `CoreInitializeMemoryServices` `DxeMain.c:275` (pre-GCD) | `ExceptionHandlersStart` (DxeCore copy) |
| 3 | ArmCpuDxe (AP6) | `CpuDxe.c:413` `InitializeExceptions ();` → `Exception.c:20` `InitializeCpuExceptionHandlers (NULL);` | AP6 dispatch | `ExceptionHandlersStart` (ArmCpuDxe copy; comment `Exception.c:19` "take over … from the DXE Core") |

`ArmWriteVBar` itself: `AArch64Support.S:249-255` (`msr vbar_el1, x0` /
`msr vbar_el2, x0` by current EL, then `isb`). Harness asserts writes
#1–#3 tokens and ordering #2 (`DxeMain.c:258` < `:275`).

**Pre-install window (write #0).** Entry chain
`ModuleEntryPoint.S`: `PlatformAssemblyInitialize` `:23` (Moorea
`PlatformHelper.S`: `ret` only), SPAN set `:26-30`, `ArmEnableVFP` `:33`,
`SetupExceptionLevel1/2` `:37/:39` — `Helper.S:17-20` writes CPACR only;
`Helper.S:22-48` zeroes `SCTRL_EL2` and sets HCR redirect bits. **No VBAR
write anywhere on this path** (harness-asserted over
`ModuleEntryPoint.S`/`Helper.S`/`PlatformHelper.S`), then stack setup
`:44-57`, `blr x1` → `SecEntry` `:70`, whose first VBAR-relevant act is
`:180`. Scoped grep (`logs/phase-exc2-inventory.log`): the only
`ArmWriteVBar` call sites in Silicium SEC + Moorea PlatformSecLib + the
DXE lib are `Sec.c:180` and `CpuExceptionHandlerLib.c:482`.

Termination in the window: an exception vectors to `stale_VBAR + offset`
(0x000/0x200/0x400/0x600 per `ARM_VECTOR_*` slots, `Exception.S:26-104`).
*Inference (no local token):* the stale value is whatever XBL/ABL left in
VBAR_EL1/EL2 — possibly 0, possibly an XBL handler that prints/resets/
hangs. No scoped source establishes it; the only provable statements are
(a) FD10 code writes nothing before `Sec.c:180`, and (b) the FB serial
lib is not yet initialised (`SerialPortInitialize` is in `SecMain:104`,
after the write), so no FD10 handler text can appear. CNTVCT-AUDIT's
"SEC links Stall, calls none" is consistent: the window has no timer
dependency either. Window contents are short and straight-line (asm entry
+ 3 cache ops + 2 cache-range invalidations), which is why §4 rates it
dead on FD10 inputs.

## 2. Default handler behavior per exception class

### 2a. SEC handler (writes #1 window: `SecEntry:180` → `DxeMain:258`)

All 16 vectors (`Exception.S:26-104`, 4 classes × 4 EL/SP slots) funnel to
one C function: `TO_HANDLER` (`Exception.S:15-20`) loads type in `x0`,
`ELR_EL1/EL2` in `x1`, `bl SecCommonExceptionEntry`. Synchronous covers
data-abort, instruction-abort (prefetch), undefined instruction, SVC,
alignment — indistinguishable here: `ArchSec.c` never reads ESR/FAR
(harness-asserted). Per type (`ArchSec.c:20-46`), exact formats:

| Type | Format (verbatim) | Line |
|---|---|---|
| Synchronous (incl. data/instr abort) | `"Synchronous Exception at 0x%llx\n"` | `:22` |
| IRQ | `"IRQ Exception at 0x%llx\n"` | `:26` |
| FIQ | `"FIQ Exception at 0x%llx\n"` | `:30` |
| SError | `"SError/Abort Exception at 0x%llx\n"` | `:34` |
| default | `"Unknown Exception at 0x%llx\n"` | `:38` |

End action: `SerialPortWrite (Buffer, CharCount);` `:43` →
`CpuDeadLoop ();` `:46`. **1 line, no registers, no ESR/FAR, no ASSERT, no
recovery.** Both formats are present in the FD10 SEC TE (harness:
`Synchronous Exception at 0x%llx` ×≥1, `SError/Abort Exception at 0x%llx`
×≥1 in `out/SILICIUM_UEFI-windows10.fd`; SEC is uncompressed in the FD).

### 2b. DXE handler (writes #2/#3 windows)

All 16 vectors (`ExceptionSupport.S:166-235`) → `CommonExceptionEntry`
(captures `ELR/SPSR/ESR/FAR/FPSR_ELx` `:239-256`) →
`CommonCExceptionHandler` (`CpuExceptionHandlerLib.c:254-272`): registered
handler if `mExceptionHandlers[]` non-NULL (zero-initialised `:32`; nobody
registers one in FD10 per EXCHANDLER), else `DumpCpuContext`. IRQ/FIQ/
SError/Sync differ only in the header word; data- vs instruction-abort
differ only in the cause line from ESR decode
(`DescribeExceptionSyndrome:163-180`: EC `0x20/0x21` → `Instruction abort`,
`0x24/0x25` → `Data abort`, `0x15` SVC, `0x22/0x23` alignment; every other
EC incl. `0x00` undefined prints **no cause line**, dump still complete).

Header verbatim (`CpuExceptionHandlerLib.c:307`, types `:38-43`):

```c
"\n\n%a Exception at 0x%016lx\n"   /* %a ∈ {Synchronous, IRQ, FIQ, SError}, addr = ELR */
```

Fixed dump content lines (harness-counted from source): header 1 + fault
PC 1 (`:326/:333`) + GP X0–X28/FP/LR **8** (`:385-392`) + SIMD V0–V31
**16** (`:396-411`) + SP/ELR/SPSR/FPSR/ESR/FAR block 2 (`:413`, verbatim
`"\n  SP 0x%016lx  ELR 0x%016lx  SPSR 0x%08lx  FPSR 0x%08lx\n ESR 0x%08lx          FAR 0x%016lx\n"`)
+ ESR decode 1 (`:415`) + cause 0–1 (`:136/:179`) + stack header 1 (`:419`)
+ stack 16 (`:420-431`, SP−256…SP+240, 4 regs/line) = **47 content lines**
(+blank separators ≈ 52 rows; +variable DEBUG_CODE FP-walk/image lines
`:346-380`). End action: `LogToConsole` header `:436` → `ASSERT (FALSE);`
`:438` → `CpuDeadLoop ();` `:439` — screen last line
`ASSERT [DxeCore|ArmCpuDxe] CpuExceptionHandlerLib.c(438): FALSE`, never
returns, never resets. Recursive fault: single line
`"\nRecursive exception occurred while dumping the CPU state\n"` `:300`
+ deadloop, no assert. **`Length` appears nowhere in the handler**
(harness-asserted) — unchanged from EXCHANDLER.

## 3. Photo discriminators (3 rows)

| Kind | First line on screen (exact) | What follows / last line |
|---|---|---|
| SEC exception (post-`Sec.c:180`, pre-`DxeMain:258`) | `Synchronous Exception at 0x%llx` (variants `IRQ/FIQ Exception at …`, `SError/Abort Exception at …`) — **no** leading blank lines, **no** `0x%016lx` padding | Nothing. One line, then `CpuDeadLoop` freeze. No registers, no ASSERT. |
| DXE exception (post-`DxeMain:258`) | *(blank)(blank)*`Synchronous Exception at 0x%016lx` (016 = zero-padded 16 hex) | `PC 0x…`, X/V/SP-ESR-FAR dump (` ESR 0x…  FAR 0x…`), cause line, `Stack dump:`; last line `ASSERT [DxeCore] CpuExceptionHandlerLib.c(438): FALSE` (or `[ArmCpuDxe]` post-AP6). Recursive variant ends `Recursive exception occurred while dumping the CPU state`. |
| Plain ASSERT (no exception) | `ASSERT [Sec] Hob.c(169): Hob != ((void *) 0)` / `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded` — starts `ASSERT [`, no `Exception at` | Single line, then DebugAssert deadloop. No header, no register dump. Word `Length` exists **only** in this row (assert exprs/GCD INFO line). |

Rule: `Exception at 0x…` ⇒ handler; `[Sec]`/`[DxeCore]` + `Length` ⇒
plain assert (EXCHANDLER verdict stands, now with the SEC row separated:
a bare `Synchronous Exception at 0x…` with nothing after is SEC-era,
**not** the DXE dump truncated — the DXE header carries `\n\n` + padding
and is followed by ≥46 more lines).

## 4. FD10 reachable triggers — verdict each

| Trigger | Verdict FD10 | Evidence |
|---|---|---|
| Corrupt instruction (bit-flipped/corrupt FD bytes executed) | **Dead as built.** Host-built FD integrity is proven; device-side corruption has no host evidence. | Harness: live `out/SILICIUM_UEFI-windows10.fd` 3145728 B sha256 `11e99730…ed1dd` == SECASSERT-recorded; `windows11.fd` 3145728 B sha256 `b6444567…2a82` == FD11BUILD2-recorded. FLASHREADY2-style gate (full-sha + embedded==live `cmp`) was proven for the FD2 bisect image (`FLASHREADY2-AUDIT.md`: img `c4ff708b…c5c82`, embedded==live byte-equal) — that proves the *method*, not FD10/FD11 flash contents; no FD10/FD11 img-level gate exists in-tree. FV/FFS checksums valid as built (SECASSERT §3 FwVol rows dead). If it fired anyway: pre-`Sec.c:180` silent (§1 window); post-:180 SEC Sync line; post-`DxeMain:258` DXE dump with EC `0x00` → no cause line (`:176`). |
| Data-abort on FB stores | **Dead FD10.** | FBSERIAL §2 geometry (harness-recomputed): frame `1080×2400×4 = 10368000` B inside 24 MiB (`0x1800000`) region at `0x9C000000`, margin 14797824 B; worst glyph end = frame−8 = 10367992; X-wrap at 90 / Y-wrap clear at 100 rows (9000 chars) re-bounds before any OOB store; cursor tail slot zeroed by SEC `ClearFrameBuffer` (`Sec.c:33-35`, whole region) before first write. Only escape is a corrupted cursor — no FD10 writer to the tail slot exists (FBSERIAL §2). |
| MMU-off fetch (SEC MMU enable window) | **Dead FD10.** MMU-off is the *entry state*, not a fault. | Before `ArmConfigureMmu` the CPU is already executing at the FD/entry addresses under XBL's map (§1 window) — fetch works by construction. `MemoryPeim` builds identity tables (`MemoryInitPei.c`: `VirtualBase = Address`, then `ArmConfigureMmu` `:146`) and `ArmEnableMmu ();` is the last step (`ArmMmuLibCore.c:898`, inside `if (!ArmMmuEnabled ())`); demand 47 pages top-down (`0x2F000`, PAGETBL §2: L0 1/L1 1/L2 6/L3 39, `[0x9BBD1000,0x9BC00000)`) with margin ≥`0x794000`. Alloc failure there returns `EFI_OUT_OF_RESOURCES` → single `Failed to Configure MMU!` line (PAGETBL §4), **not** an instruction abort. Post-enable fetch is identity-mapped over the union span `0x176EBE000` (PAGETBL §2) incl. FD/heap/stack — no unmapped fetch on the modelled path. |

## 5. Harness / seed / logs

- `scripts/test-exc2.py` — stdlib only, snapshot-first
  (`tmp/phase-exc2/snap/`), then live feed/uefi trees (post-cleanup PASS
  reads live): VBAR timing tokens (SEC/DxeMain/ArmCpuDxe order, no-VBAR
  pre-window, `ArmWriteVBar` asm), SEC 16-entry/`ArchSec.c` 5-format +
  deadloop-no-ESR tokens, DXE 16-entry/header-verbatim/GP 8 + SIMD 16 +
  47-line count/stack-16/end-action/`Length`-free tokens, MMU identity +
  `AllocatePages (1)`×2 + enable-last tokens, FB geometry math, FD10/FD11
  size+sha256 recorded checks, FD10 SEC format presence. PASS rc0
  (`logs/phase-exc2-harness.log`).
- Seed `--seed`: copies `Sec.c` to `tmp/phase-exc2/seed/Sec.c`, flips the
  vector-symbol token `ArmWriteVBar` → `ArmWriteVBax` → FAIL rc1
  (2 checks), production sha256 unchanged, seed copy removed
  (`logs/phase-exc2-seed.log`).
- Evidence: `logs/phase-exc2-inventory.log` (snapshot list, scoped
  `ArmWriteVBar` grep = 2 call sites, FD10/FD11 sha256+size).

## Cleanup

Scratch only `tmp/phase-exc2/`; deleted before finish, verified absent
(`logs/phase-exc2-cleanup.log`), harness re-run PASS post-cleanup. No
device ops, no Mu edits, no git. Deliverables only this audit,
`scripts/test-exc2.py`, and `logs/phase-exc2-*.log`.
