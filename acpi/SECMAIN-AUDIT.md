# SECMAIN-AUDIT — SecMain silent-deadloop branch trace (FD10)

Host-only static. No device ops, no git. Sources snapshot-first
(`tmp/phase-fd10/uefi/...` preferred; all 8 traced files byte-identical
to live `/home/signalss/a71/uefi/...`, hashes in
`logs/phase-secmain-probe.log`): `SiliciumPkg/Sec/Sec.c`,
`Sec/AArch64/ModuleEntryPoint.S` + `ArchSec.c`,
`MemoryInitPeiLib/MemoryInitPei.c`,
`QcomPkg/Library/PlatformPeiLib/PlatformPei.c`,
`Mu_Basecore/EmbeddedPkg/Library/PrePiLib/{PrePiLib,FwVol}.c`,
`PrePiHobLib/Hob.c`. Prior lanes cited: HOBSRC §4 rank-2/3, VALMEM
(Validate ruled out), SECPHIT (PHIT/alloc model), FD10FV (FV bytes),
DXESEQ §1a (SEC sequence + FD10 DEBUG mask), DEBUGCAP (mask/FB).
MEMPROT2 owns the DxeCore `:529` attack; this lane owns SEC branches only.

## Verdict

**SecMain deadloop does not explain a `[DxeCore]` Length assert, and no
post-heap SecMain branch is reachable on FD10 inputs.** Every stop in
the post-heap window (§2) either prints a visible ERROR line before the
`b .` spin (`Failed to Configure MMU!`, `Failed to Decompress FV!`,
`Failed to Load DXE Core!`), prints `ASSERT [Sec] …` before
`CpuDeadLoop()` (Hob/FwVol/PrePiLib asserts), or is dead/unreachable on
FD10 (§3–4). End-to-end truly silent post-heap branches: **2 latent,
0 reachable** — the dead `PlatformPeim` error return (`Sec.c:131-133`,
`PlatformPeim` only ever returns `EFI_SUCCESS`) and the zero-size-FFS
infinite loop in `FindFileEx` (`FwVol.c:242-243`, all FD10 files ≥24 B).
HOBSRC rank-2 (`SecMain` → `b .`) is therefore downgraded for FD10: a
frozen screen with *no* ERROR/ASSERT line is not a SecMain failure
signature either — it matches the silent success window
`Sec.c:62 → Gcd.c:2512` (DXESEQ §1a/§4) or a DxeCore-side hang.

## 1. SecMain flow map — every failure branch

FD10 DEBUG mask = ERROR+INFO (`0x80000040`, DEBUGCAP §1 / DXESEQ §1):
ERROR lines and `ASSERT` prints are visible; WARN lines are suppressed.
Assert format (snapshot `MdePkg/Library/BaseDebugLibSerialPort/DebugLib.c:222`):
`ASSERT [%a] %a(%d): %a` with caller base name (`Sec` inside the SEC
module), then `CpuDeadLoop()` when the deadloop property bit is set
(`:234-235`). No branch in this lane can print `[DxeCore]`.

| # | Branch (file:line) | Trigger | Prints before stop | Stop action |
|---|---|---|---|---|
| S0 | `SecEntry` vector ASSERT `Sec.c:177` | `SecVectorTable` misaligned (link-time constant) | `ASSERT [Sec] Sec.c(177): ((UINTN)SecVectorTable & ARM_VECTOR_TABLE_ALIGNMENT) == 0` | deadloop (pre-heap) |
| S1 | `SerialPortInitialize` fail `Sec.c:104-107` | serial init error | **none (silent)** | `return` → spin (pre-heap) |
| S2 | Heap not found `Sec.c:70-72` (in `InitializeMemory`) | `DXE Heap`+`DXE_Heap` both absent/zero (`:62-63`) | ERROR `Failed to Locate "DXE Heap" Memory Region!` (`:71`) | `return EFI_NOT_FOUND` → `SecMain:119-121` return → spin. This is the FD9 mode |
| S3 | `MemoryPeim` fail `Sec.c:80-83` | `MemoryPeim` returns error — only source is MMU configure `MemoryInitPei.c:146-150` | ERROR `Failed to Configure MMU! Status = %r` (`:148`) | `return Status` → `SecMain:119-121` silent return → spin |
| S4 | Validate overlap `MemoryInitPei.c:71,79-81` | sorted-adjacent overlap, current base ≥ `PcdSystemMemoryBase` | ERROR `"%a" (0x%llx) and "%a" (0x%llx) Overlap!` (`:71`) | `CpuDeadLoop()` in place (never returns to SecMain) — **VALMEM: ruled out FD10** |
| S5 | Validate count ASSERT `MemoryInitPei.c:50` | `MemoryDescriptorCount-1 ≥ MAX_…` | `ASSERT [Sec] MemoryInitPei.c(50): …` | deadloop |
| S6 | HOB construction asserts `Hob.c` (see §2) | `CreateHob` overflow (`:125-127` → NULL) or align assert | `ASSERT [Sec] Hob.c(…): Hob != NULL` / `IS_ALIGNED (…Length…)` | deadloop |
| S7 | `PlatformPeim` fail `Sec.c:130-133` | `PlatformPeim()` error return | **none at SecMain** (inner ERRORs exist, §3) | `return` → spin — **dead branch** (§3) |
| S8 | `DecompressFirstFv` fail `Sec.c:145-149` | FV_IMAGE find / LZMA / FV process error (§3) | ERROR `Failed to Decompress FV! Status = %r` (`:147`), plus inner ERROR/ASSERT sub-prints | `return` → spin |
| S9 | `LoadDxeCoreFromFv` fail `Sec.c:152-155` | DXE_CORE find / PE32 find error (§3) | ERROR `Failed to Load DXE Core! Status = %r` (`:154`) | **no `return` — falls through `SecMain` end → `SecEntry` return → spin** |
| S10 | LoadPeCoff asserts `PrePiLib.c:76,82,90,96,141,147` | PE info/load/relocate error, NULL buffer | `ASSERT [Sec] PrePiLib.c(…): !EFI_ERROR (Status)` / `Buffer != 0` | deadloop |
| S11 | DxeCore returned `PrePiLib.c:185-189` | DxeCore entry returns (never by design) | ERROR `DxeCore returned` (`:186`) + `ASSERT [Sec] PrePiLib.c(187): FALSE` | deadloop |
| — | Entry spin `ModuleEntryPoint.S:70-73` | any `SecMain` return (S1,S2,S3,S7,S8,S9) | (whatever printed above) | `blr x1` returns → `b .` (`:73`) forever |
| — | Exception fault `ArchSec.c:43-46` | synchronous/SError fault in SEC before DxeCore vectors | `Synchronous Exception at 0x%llx` / `SError/Abort Exception at 0x%llx` via `SerialPortWrite` (`:22-43`) | `CpuDeadLoop()` (`:46`) — not a branch, prints by construction |

Void calls with no SecMain branch: `PlatformInitialize()` (`Sec.c:100`,
unchecked), `BuildCpuHob` (`:124`), `SetBootMode` (`:127`),
`ProcessLibraryConstructorList` (`:136`), `BuildGuidDataHob` (`:142`),
`BuildStackHob` (`:86`) — failures inside them surface only as their own
ASSERTs (S6) or exception path, never as a SecMain return code.

## 2. The "DXE Heap line" point and post-heap branches

Premise correction (VALMEM §3, DXESEQ §1a S5, agreed): **there is no
success DXE Heap line.** `Sec.c:62-67` locate is silent on success; the
only DXE-Heap DEBUG line is the S2 failure print. "Passes the DXE Heap
line" is therefore read as: S2 passed (no `Failed to Locate…` line),
i.e. execution reached `HobConstructor` (`Sec.c:76`). The post-heap
window is `Sec.c:76 → PrePiLib.c:157` (the DxeCore entry call):

| Order | Step (file:line) | Failure branches in window |
|---|---|---|
| 1 | `HobConstructor` + `PrePeiSetHobList(HobList)` `Sec.c:76-77` (`Hob.c:67-99`) | none — unconditional PHIT stores (`Hob.c:92-96`), TPIDRURW write. No return, no check |
| 2 | `MemoryPeim` `Sec.c:80` → `MemoryInitPei.c:120-146`: `GetMemoryMap` → `ValidateMemoryMap` → AddHob loop (`:128`, resource `Hob.c:170` / alloc `Hob.c:861-867` asserts per descriptor) → `ArmConfigureMmu` | S3, S4, S5, S6 (per-descriptor `ASSERT Hob != NULL` + align asserts fire here first) |
| 3 | `BuildStackHob` `Sec.c:86` (`Hob.c:781-787` align+Hob ASSERTs); `InitializeMemory` returns SUCCESS (`:88`) | S6 |
| 4 | `BuildCpuHob` `Sec.c:124` (`Hob.c:745-746`); `SetBootMode` `:127` | S6 (CPU HOB) |
| 5 | `PlatformPeim` `Sec.c:130` → `PlatformPei.c:133-141`: `BuildFvHob` (`Hob.c:606-607`), `GetXblHobAddresses`, `BuildXblHobs` (InfoBlk ERROR `:90` non-fatal; Scheduler-gated `CreateFvList` ERRORs `:41/:56` unreachable FD10, HOBSRC §2 row 10) | S7 (dead), S6 (FV/GUID HOBs) |
| 6 | Constructors `Sec.c:136`; EntryArg GUID HOB `:142` (`Hob.c:533-536,575` ASSERTs) | S6 |
| 7 | `DecompressFirstFv` `Sec.c:145` → `PrePiLib.c:224-238` → `FwVol.c` (§3) | S8 + FwVol ASSERTs (checksum `:222`, signature `:932/:964`, section `:517`) |
| 8 | `LoadDxeCoreFromFv(NULL,0)` `Sec.c:152` → `PrePiLib.c:194-220` → find DXE_CORE, `LoadDxeCoreFromFfsFile:119-190`, PE load, success print `Loading DxeCore at 0x… EntryPoint=0x…` (`:151`, INFO\|LOAD — overlaps FD10 INFO mask, **visible**), jump `((DXE_CORE_ENTRY_POINT)EntryPoint)(Hob)` (`:157`, StackSize==0 branch) | S9, S10, S11 |

**Counts.** SecMain-level post-heap error branches: **4** (S3 via
`:119-121`, S7 `:131-133`, S8 `:146-149`, S9 `:153-155`). Silent at
SecMain level: **2** (S3, S7 — no DEBUG in the Sec.c branch itself).
End-to-end silent (no ERROR/ASSERT/exception line anywhere before the
spin): **2 latent** — S7 (dead, §3) and the zero-size-FFS loop
(`FwVol.c:242-243`, §3); **0 reachable on FD10**. Every other post-heap
stop announces itself in ERROR or `ASSERT [Sec]` text first.

## 3. FV / DxeCore-load deep dive (FD10FV relevance)

How SEC finds DxeCore: FV HOBs are the only FV registry
(`FwVol.c:4` "only knows about a FV if it has an EFI_HOB_TYPE_FV entry").
`PlatformPei.c:133` registers the outer FD FV (PCD base/size =
FVMAIN_COMPACT at `FD_BASE`). `DecompressFirstFv` (`PrePiLib.c:232`)
finds the `EFI_FV_FILETYPE_FIRMWARE_VOLUME_IMAGE` file there, and
`FfsProcessFvFile` (`FwVol.c:881-987`) extracts its GUIDED LZMA section
(`EE4E5898-3914-4259-9D6E-DC7BD79403CF`, FORMAT_ALONE) via
`FfsProcessSection` (`:366-523`: `ExtractGuidedSectionGetInfo:427` →
scratch/dst `AllocatePages:446/454` → `ExtractGuidedSectionDecode:479`),
checks the inner FV header in `FfsGetVolumeInfo` (`:808` signature →
`EFI_INVALID_PARAMETER`, caller `ASSERT_EFI_ERROR` at `:932`), then
registers FV/FV2/FV3 HOBs (`:961/:970/:977`). `LoadDxeCoreFromFv(NULL,0)`
(`PrePiLib.c:212`) then walks FV HOBs (`FfsAnyFvFindFirstFile:839-867`,
`while(1)` at `:854` terminated by `FfsFindNextVolume` exhausting the
list → `EFI_NOT_FOUND` break `:856-858`) to the first
`EFI_FV_FILETYPE_DXE_CORE` file, takes its PE32 section (§1 S9/S10),
relocates it, prints `Loading DxeCore at …` (`:151`), and calls the
entry point on the current stack (`:154-157`).

Failure-mode split the brief asks about — **silent loop vs ASSERT**:

- **FV header signature bad** → *not* silent: `FfsGetVolumeInfo` returns
  `EFI_INVALID_PARAMETER` (`FwVol.c:808-810`), caller asserts
  (`:932`, parent at `:964`) → `ASSERT [Sec] FwVol.c(932): …` + deadloop.
  This is the HOBSRC rank-3 sibling form, but module token is `[Sec]`,
  file is `FwVol.c`, and there is no Length word.
- **FFS header checksum bad** → `ASSERT [Sec] FwVol.c(222): FALSE`
  (`FindFileEx:221-224`), deadloop; the `return EFI_NOT_FOUND` (`:224`)
  is unreachable in a debug build past the assert.
- **FFS/FV not found (clean walk-off)** → silent inside FwVol
  (`default:253-255`, end-of-FV `:259-260`, no-volume `:642-658`), but
  SecMain prints `Failed to Decompress FV!` (S8) or
  `Failed to Load DXE Core!` (S9) before spinning. Not end-to-end silent.
- **LZMA alloc/decode fail** → alloc NULL is silent-inside
  (`OUT_OF_RESOURCES`, `:447-448/:455-456/:947-949`) but again surfaces
  as the S8 ERROR line; decode/GetInfo failures print their own
  `DEBUG_ERROR` lines (`:439/:495`) first. Zero-length section →
  `ASSERT [Sec] FwVol.c(517): SectionLength != 0`.
- **Latent silent loop (the one true silent FV branch):** a valid-state
  FFS file with `FFS_FILE_SIZE == 0` and non-matching type advances
  `FileOffset += GET_OCCUPIED_SIZE(0,8) == 0` (`:228,242-243`) forever —
  no print, no assert. FD10FV §2: every FD10 FFS (95 inner + 2 outer)
  is ≥24 B with exact taken/free arithmetic, so unreachable as built.

FD10FV numbers relevance: FVMAIN_COMPACT free 1,534,496 B and FVMAIN
free 2,352 B are **build-time** capacities (fixed 3 MiB FD / auto-size
inner FV); they do not gate SEC runtime. Runtime needs are the
decompressed FVMAIN destination (`0x8AC000`+1 page, top-down in DXE
Heap, SECPHIT §4c) and LZMA scratch (64 KiB). `FvAlignment=8`
(SECPHIT §4c) + page-aligned dst makes the align-copy branch
(`FwVol.c:945`) false, so its alloc-NULL sub-branch is unreachable.
FD10FV's own parser walked outer `_FVH` → LZMA blob (1,107,375 B →
9,093,128 B) → 95 inner FFS incl. DxeCore (216,112 B) with exact
arithmetic: header-signature, checksum-bearing-header, and
DxeCore-presence failure branches are all contradicted by the built
blob (checksum bytes themselves were not independently recomputed by
FD10FV; GenFv-built headers + exact size walk leave no modelled defect).

## 4. Verdict table (FD10 reachability)

| Branch | Prints before stop | FD10 reachable? | Screen text if fired |
|---|---|---|---|
| S0 vector ASSERT `Sec.c:177` | — | No (link constant; pre-heap) | `ASSERT [Sec] Sec.c(177): …` |
| S1 SerialPort fail `Sec.c:105-107` | none | No (contradicted by post-heap observation) | frozen banner only |
| S2 heap not found `Sec.c:70-72` | ERROR `:71` | **No** — FD10 `DXE Heap` descriptor present `0x9A917000+0x12E9000` (FD10FV §3, SECPHIT §3) | `Failed to Locate "DXE Heap" Memory Region!` |
| S3/S4/S5 MemoryPeim `MemoryInitPei.c:50,71-80,148-149` | ERRORs / ASSERT | **No** — VALMEM in-filter overlaps `[]`; count 89 passes; MMU fits SECPHIT headroom | `… Overlap!` / `Failed to Configure MMU!…` / `ASSERT [Sec] MemoryInitPei.c(50): …` |
| S6 Hob asserts `Hob.c:170,478-484,533-536,606-607,641-642,686-687,745-746,781-787,861-867` | ASSERT | **No** — HOB list 0x1610 vs heap 0x12E9000 (SECPHIT §3); descriptors 89/89 4K-aligned (HOBSRC/MEMPROT); PrePi allocs page-multiples | `ASSERT [Sec] Hob.c(…): Hob != NULL` / `IS_ALIGNED (Length, EFI_PAGE_SIZE)` — macro expands to the `& 0xFFF` form (Base.h:930) but token is `[Sec]`, never `[DxeCore]` |
| S7 PlatformPeim fail `Sec.c:131-133` | none | **No — dead code**: `PlatformPeim` body has only `return EFI_SUCCESS` (`PlatformPei.c:141`) | frozen (would be silent) |
| S8 DecompressFirstFv `Sec.c:146-149` + `FwVol.c:222,439,495,517,932,964` | ERRORs + ASSERTs | **No** — FD10 FV/LZMA blob valid per FD10FV walk; dst/scratch fit (SECPHIT §4c) | `Failed to Decompress FV! Status = …` (inner `Decompress … Failed` or `ASSERT [Sec] FwVol.c(…): …`) |
| S9 Load find fail `Sec.c:153-155` | ERROR `:154` | **No** — DxeCore FFS present inner FV (FD10FV §2 / DXESEQ §3 #1); decompress success (S8 passed) registers its FV HOB (`FwVol.c:961`) | `Failed to Load DXE Core! Status = …` then spin |
| S10 LoadPeCoff asserts `PrePiLib.c:76,82,90,96,141,147` | ASSERT | No evidence — DxeCore.efi 216,064 B as built (SECPHIT §4c) | `ASSERT [Sec] PrePiLib.c(…): …` (no `Length & 0xFFF` text; nearest is `Buffer != 0`) |
| S11 DxeCore returned `PrePiLib.c:186-187` | ERROR + ASSERT | No — DxeMain never returns | `DxeCore returned` + `ASSERT [Sec] PrePiLib.c(187): FALSE` |
| Zero-size FFS loop `FwVol.c:242-243` | none ever | **No** — all FD10 FFS ≥24 B (FD10FV §2) | frozen, no text (latent only) |
| Exception fault `ArchSec.c:46` | exception line | Not a branch; no FD10 evidence | `SError/Abort Exception at 0x…` / `Synchronous Exception at 0x…` |

**Vs the assert hypothesis:** if the FD10 screen genuinely shows
`ASSERT [DxeCore] … Length …` text, no SecMain branch above can have
produced it (wrong module token, wrong file, wrong expression in every
row) — the DxeCore-side lanes (MEMPROT2 `:529`, GCD) keep ownership. If
the screen instead shows *no* assert text, SecMain is still excluded as
a *failure* explanation: its reachable failure branches all print
visible ERROR/ASSERT lines first, and its two silent branches are dead
on FD10 inputs. The photograph discriminator is the last SEC line:
`Loading DxeCore at 0x… EntryPoint=0x…` (`PrePiLib.c:151`) means the
jump at `:157` already happened and any hang is DxeCore-side; any
`Failed to …!` line names its branch directly; absence of all three
places the hang in the silent success window, not in a SecMain branch.

## 5. Harness / seed / logs

- `scripts/test-secmain.py` — stdlib, writes nothing (seed aside).
  Live-reads snapshot-first (else live tree, else `--fallback` embedded
  excerpts, labelled): all branch tokens above — SecMain call order,
  silent-vs-printed return windows (400-char local windows, no DEBUG
  token ⇒ silent), Load fall-through (no `return` in branch), vector
  ASSERT, entrypoint `blr`→`b .`, ArchSec exception print, MemoryPeim
  order + MMU/Validate prints, PlatformPei SUCCESS-only body, Hob
  overflow/align/`Hob != NULL` asserts, PrePiLib FV-seek/PE32/LoadPeCoff/
  jump/`DxeCore returned` tokens, FwVol checksum/signature/while(1)/
  LZMA tokens, FD10 embedded arithmetic (heap top, FV free, GCD lengths).
  PASS live: `logs/phase-secmain-test.log`; PASS embedded:
  `logs/phase-secmain-fallback.log` (both rc=0).
- Seed: `--seed` copies `ModuleEntryPoint.S` to
  `tmp/phase-secmain/seed/`, flips the deadloop token
  (`b     .` → `b     MainEntryPoint`) → entrypoint checks FAIL exit 1
  (`logs/phase-secmain-seed.log`, expected).
- `logs/phase-secmain-probe.log` — snapshot==live hashes + full
  DEBUG/ASSERT/return/loop inventory per traced file (§1 source data).
- Cleanup: `logs/phase-secmain-cleanup.log` (scratch
  `tmp/phase-secmain/` removed, harness re-run PASS post-cleanup).
