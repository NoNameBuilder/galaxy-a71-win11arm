# EXCHANDLER-AUDIT — CPU exception hang hypothesis (FD10)

Host-only static + binary strings. No device ops, no git. Handler source:
`UefiCpuPkg/Library/CpuExceptionHandlerLib/AArch64/CpuExceptionHandlerLib.c`
(FD10-tree copy byte-identical to basecore feed, md5 in
`logs/phase-exchandler-probe.log`; DSC mapping
`SiliciumPkg.dsc.inc:149` → `DxeCpuExceptionHandlerLib.inf`). No
`ArmPkg/ArmExceptionLib` exists in this tree — that name is superseded by
`CpuExceptionHandlerLib`. Binary ground truth: FD10 build-tree
`DxeCore.efi` (216,064 B) + `ArmCpuDxe.efi` (97,280 B), strings asserted by
`scripts/test-exchandler.py`. Prior lanes: SECMAIN (SEC handler + branches),
DXESEQ (install order, FB 90×100 no scrollback), DEBUGCAP (FB prints).

## Verdict

**Exception hypothesis is weaker than the assert paraphrase.** A DXE-era
CPU exception does not print a bare assert: it prints a ~50-row register
dump headed `\n\nSynchronous Exception at 0x…`, then dies on
`ASSERT […] CpuExceptionHandlerLib.c(438): FALSE` + `CpuDeadLoop()`.
The word `Length` appears **nowhere** in the handler source or any dump
format literal (harness-asserted) — ESR/FAR/EC/ISS/DFSC fields carry no
`Length`. If the paraphrase "assert DxeCore + Length" faithfully remembers
the word *Length* on screen, an exception dump cannot be its source; the
GCD INFO line (`… Length - 0x…`) and Length asserts are. Exception stays
possible only if the paraphrase conflated the dump's trailing
`ASSERT [DxeCore] … FALSE` (or the preceding GCD Length line) with the hang.

## 1. Handler print formats (exact literals, file:line)

`DumpCpuContext()` (`CpuExceptionHandlerLib.c:289-440`), all `DEBUG_ERROR`
(= visible on FD10 mask `0x80000040`, DEBUGCAP §1) except the header and
recursive line, which go via raw `SerialPortWrite` (→ framebuffer):

| Order | Literal (source) | Line |
|---|---|---|
| Header | `"\n\n%a Exception at 0x%016lx\n"` — `%a`∈{`Synchronous`,`IRQ`,`FIQ`,`SError`} (`:38-43`), addr = ELR | `:307-308` |
| Fault PC + image | `"PC 0x%012lx (0x%012lx+0x%08x) [ 0] %a\n"` or bare `"PC 0x%012lx\n"` (DEBUG_CODE, enabled: property `0x2F` bit `0x04`) | `:326/:333` |
| FP-walk PC lines | `"PC 0x%012lx (0x%012lx+0x%08x) [% 2d] %a\n"` / `"PC 0x%012lx\n"`, then image list `"[% 2d] %a\n"` | `:356/:364/:377` |
| GP regs | `"\n  X0 0x%016lx   X1 …   X3 …\n"` … X4-X28, `" X28 …   FP …   LR …  \n"` (8 lines) | `:385-392` |
| FP/SIMD regs | `"\n  V0 0x%016lx %016lx   V1 …\n"` … V31 (16 lines) | `:396-411` |
| SP/ELR/ESR/FAR | `"\n  SP 0x%016lx  ELR 0x%016lx  SPSR 0x%08lx  FPSR 0x%08lx\n ESR 0x%08lx          FAR 0x%016lx\n"` | `:413` |
| ESR decode | `"\n ESR : EC 0x%02x  IL 0x%x  ISS 0x%08x\n"` | `:415` |
| Cause | `"\n%a: %a\n"` → `Data abort: Translation fault, zeroth level` etc. (`DescribeInstructionOrDataAbort:136`); `"\n %a \n"` → `SVC executed in AArch64` / `PC alignment fault` / `SP alignment fault` (`:179`) | `:136/:179` |
| Stack dump | `"\nStack dump:\n"` + 16 lines `"%c %013lx: %016lx …\n"` (SP−256…SP+240) | `:419-431` |
| Death | `ASSERT (FALSE)` (:438) → `ASSERT [<base>] CpuExceptionHandlerLib.c(438): FALSE`, then `CpuDeadLoop()` (:439). **No reset.** | `:438-439` |

Entry dispatch (`CommonCExceptionHandler:256-272`): registered handler if
any (`mExceptionHandlers[]` all NULL by default — nobody registers one in
FD10), else `DumpCpuContext`. Unknown type first prints
`"Unknown exception type %d\n"` (`:267`) + `ASSERT (FALSE)` (`:268`).

Syndrome decode (`DescribeExceptionSyndrome:163-180`): EC `0x20/0x21` →
`Instruction abort`, `0x24/0x25` → `Data abort`, `0x15` SVC, `0x22/0x23`
alignments; **every other EC (incl. undefined-instruction `0x00`) prints
no cause line at all** — dump still prints registers/ESR/FAR/stack.

**`Length` search:** `grep Length` on handler source = 0 hits. No dump
format contains it (`:307,326,385-431` all asserted Length-free in
harness). Binary discriminator: DxeCore.efi *does* carry
`Length >= MinimalMemorySizeNeeded`, `(*Length & 0xFFF) == 0`, and the
GCD `Length - 0x%lx` INFO format — none inside the dump path.

## 2. Who registers the handler in FD10, and post-abort behavior

Two installs, same library code, separate copies in two binaries:

1. **DxeCore first** — `DxeMain.c:258` `InitializeCpuExceptionHandlers
   (VectorInfoList)` (vector HOB lookup `:253-256`), *before*
   `CoreInitializeMemoryServices` (:275) and GCD. `InitializeCpuExceptionHandlers`
   (`:460-485`) asserts vector alignment, `ArchVectorConfig`, `ArmWriteVBar`.
   From this point any synchronous abort in DxeCore-era code dumps via the
   **DxeCore copy**; trailing assert reads `ASSERT [DxeCore] …`.
2. **ArmCpuDxe second** — dispatch #6 (DXESEQ §3 AP6). `CpuDxeInitialize`
   (`CpuDxe.c:413`) → `InitializeExceptions()` (`Exception.c:20`)
   re-inits with `NULL` ("take over the exception vector table from the DXE
   Core"), then CPU-arch protocol install (`CpuDxe.c:433-440`) fires the
   MemProt notify. From here the **ArmCpuDxe copy** is live; trailing assert
   reads `ASSERT [ArmCpuDxe] …`.

Behavior on abort (both copies): full dump to FB serial → `LogToConsole`
(header only, `:436`, no-op pre-ConOut) → `ASSERT(FALSE)` prints → 
`CpuDeadLoop()` spin. **Deadloop after dump, never reset, never return.**

Hang *inside* the handler: `mRecursiveException` guard (`:299-303`) — a
fault during dumping prints only
`"\nRecursive exception occurred while dumping the CPU state\n"` via
`SerialPortWrite`, then `CpuDeadLoop()`. Reachable fault points in dump:
`GetImageName` DebugImageInfoTable deref (`DxeCpuExceptionHelpers.c:44-65`,
NULL-safe before `CoreInitializeDebugImageInfoTable` DxeMain:394), the
unbounded FP-chain walk (`:346/:374`, corrupt FP loops/faults), and the
unconditional stack deref SP±256 (`:426-429`).

Pre-DxeCore (SEC) faults never reach this handler: `ArchSec.c:22-46`
prints a single line — `"Synchronous Exception at 0x%llx\n"` /
`"SError/Abort Exception at 0x%llx\n"` — then `CpuDeadLoop()`. No registers,
no ESR/FAR, no assert line.

## 3. Early-DXE trigger candidates (1-line evidence, ranked vs paraphrase)

| # | Candidate | Evidence (one line) | vs "Length" paraphrase |
|---|---|---|---|
| T1 | Fault in silent window Sec.c:62 → DxeMain:258 (SEC MMU config / FV decompress / DxeCore load) | SEC handler prints 1 line only (`ArchSec.c:25/:43`), no dump, no Length | Cannot supply *Length*; rank low |
| T2 | Fault between DxeMain:258 handler install and GCD prints (:275/:2512) | Handler live before GCD (DXESEQ order proof); dump header + registers would show, still no Length word | Length-free; rank low |
| T3 | GCD/pool-not-ready access pre-`CoreInitializePool` (Gcd.c:2275) | No modelled bad access exists in lanes (GCD ruled out size); no evidence line | Speculative; rank lowest |
| T4 | CpuDxe entry faults (`RemapUnusedMemoryNx`/`InitializeExceptions`, CpuDxe.c:413-429) | ArmCpuDxe-copy dump, trailing `ASSERT [ArmCpuDxe] CpuExceptionHandlerLib.c(438): FALSE` | Wrong base name; rank low |
| T5 | Recursive fault inside dump (FP walk / stack deref, `:346/:426`) | Truncated dump ends `Recursive exception occurred while dumping the CPU state` + deadloop, no assert line at all | No Length, no complete assert; rank low |
| T6 | Undefined instruction (bad MMU-off/on transition fetch) | EC default = silent cause (`:176` return); dump prints ESR/FAR/regs only | No Length; rank low |

All six are Length-free by construction (§1). None outranks an actual
`ASSERT [DxeCore] … Length …` line, which only Gcd.c:2791 / `:529`
(MEMPROT2's lane) can produce (DXESEQ §2–3).

## 4. Verdict + photo discriminators

**Weaker.** The exception hypothesis requires the paraphrase to have
invented/misplaced the word *Length* (or borrowed it from the GCD INFO
line printed just before the silent window). The literal-assert hypothesis
requires no invention. Downgrade exception to fallback,
pending photo evidence below.

Photo lines that discriminate (bottom-of-frame first; FB clears at 100
rows, DEBUGCAP §2 — a full dump is ~50 rows, so its header may already be
cleared if >100 rows total printed):

- **Exception (DXE-era):** header `\n\nSynchronous Exception at 0x%016lx`
  (renders as blank line + `Synchronous Exception at 0x…`), then
  `PC 0x… (0x…+0x…) [ 0] …`, `X0 0x…`, ` ESR 0x…  FAR 0x…`,
  ` ESR : EC 0x..  IL 0x.  ISS 0x........`, `Data abort: Translation fault, …`,
  `Stack dump:`, last line `ASSERT [DxeCore|ArmCpuDxe] CpuExceptionHandlerLib.c(438): FALSE`.
- **Exception (SEC-era):** single line `Synchronous Exception at 0x…` or
  `SError/Abort Exception at 0x…`, nothing after.
- **Recursive-in-handler:** last line `Recursive exception occurred while dumping the CPU state`.
- **Not exception:** `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded`
  or `MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0`, preceded by
  the GCD `Length - 0x…` INFO line — that word *Length* only exists there.

## 5. Harness / seed / logs

- `scripts/test-exchandler.py` — stdlib, writes nothing (seed aside).
  Asserts 20 handler format/type strings in **both** DxeCore.efi and
  ArmCpuDxe.efi, 3 Length discriminator strings in DxeCore.efi, and
  Length-absence in handler source when present. PASS:
  `logs/phase-exchandler-harness.log` (rc=0).
- Seed: `--seed` flips one byte of `"%a Exception at 0x%016lx"` in a tmp
  copy (`tmp/phase-exchandler/seed/DxeCore.efi`, offset 126402) → FAIL
  rc=1 (`logs/phase-exchandler-seed.log`, expected).
- Probe: `logs/phase-exchandler-probe.log` (source md5 feed==FD10 tree).
- Cleanup: `logs/phase-exchandler-cleanup.log` (scratch removed, harness
  re-run PASS post-cleanup).
