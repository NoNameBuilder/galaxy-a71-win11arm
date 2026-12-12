# UNMODEL1-AUDIT — SEC→DXE print-order trace after "DXE Heap" (rank1-narrowed, FD10/FD12 window)

Host-only static source trace. No emulation/QEMU, no builds, no device ops, no git. Python stdlib only (`nice -n 10`, scans ≤10 MB/file). Scratch only `tmp/phase-unmodel1/` (deleted at end, verified absent; `tmp/phase-hangsynth222` also verified absent). Logs `logs/phase-unmodel1-*.log`.

Sources (build-source copies, read-only): `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`, `.../Library/MemoryInitPeiLib/MemoryInitPei.c`, `/home/signalss/a71/uefi/Mu_Basecore/{EmbeddedPkg/Library/PrePiLib,EmbeddedPkg/Library/PrePiHobLib,MdeModulePkg/Core/Dxe/{DxeMain,Gcd,FwVol,Misc,Mem},MdePkg/Library/BaseLib/CheckSum.c}`, `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`. Line numbers below are the uefi-tree (FD10-source) lines unless marked "feed" (pristine `mu_basecore-89034cbb`).

Modelled = quoted/enumerated in a predecessor audit folded by the HANGSYNTH221 registry lineage: HANGSYNTH221 DT-01/DT-04 + §3 photo discriminator, `acpi/GCD-AUDIT.md`, `acpi/ASSERTSCAN-AUDIT.md`, `acpi/EXC2-AUDIT.md`, `acpi/SECMAIN-AUDIT.md`, `acpi/SECASSERT-AUDIT.md`, `acpi/DXEASSERT-AUDIT.md`, `acpi/R1214TRACE-AUDIT.md`.

## Verdict

**VERDICT: WINDOW-CLOSED** — no unmodelled site in the window SEC `"DXE Heap"` locate → `DxeMain: MemoryBaseAddress=` emits a `[DxeCore]` + `Length` assert. Every `Length`-word assert reachable there is already modelled and quoted in §2. Two inner SEC prints are NOT modelled (§3); both are `[Sec]`, neither contains `Length`, neither can produce the photographed paraphrase.

## 1. Ordered site list (execution order, success path)

Pre-window (context, modelled): `Sec.c:46-49` banner `Project Silicium for %a %a` / `Firmware Version %s Build at %a on %a`, called `Sec.c:110` **before** `InitializeMemory` (`Sec.c:118`) — banner precedes the heap locate, not after it.

| # | file:line | site (exact format where printed) | modelled? |
|---|---|---|---|
| 1 | `SiliciumPkg/Sec/Sec.c:62-63` | `LocateMemoryRegionByName ("DXE Heap", ...)` then `("DXE_Heap", ...)` — **no success print** | YES — anchor; failure text DT-04 |
| 1a | `SiliciumPkg/Sec/Sec.c:70-72` | fail-only `DEBUG ((EFI_D_ERROR, "Failed to Locate \"DXE Heap\" Memory Region!\n"))` → return | YES — HANGSYNTH221 DT-04 verbatim |
| 2 | `SiliciumPkg/Sec/Sec.c:76` → `EmbeddedPkg/Library/PrePiHobLib/Hob.c:170,210,...` | `HobConstructor(...)`; HOB builders assert `ASSERT (Hob != NULL)` etc | YES — DT-04 `[Sec] Hob.c`; `[Sec]` token, no `Length` |
| 3 | `SiliciumPkg/Sec/Sec.c:80` → `MemoryInitPeiLib/MemoryInitPei.c:117` | `DEBUG ((EFI_D_WARN, "MMU In\r"))` at `MemoryPeim` entry | YES — R1214TRACE (`MMU In` WARN) |
| 3a | `MemoryInitPei.c:50` | `ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT)` | YES — DT-04 `[Sec] MemoryInitPei.c(50)` |
| 3b | `MemoryInitPei.c:71,80` | overlap fail: `DEBUG ((EFI_D_ERROR, "\"%a\" (0x%llx) and \"%a\" (0x%llx) Overlap!\n", ...))` then `CpuDeadLoop()` | YES — SECMAIN S4 / VALMEM |
| 3c | `MemoryInitPei.c:146-148` | `DEBUG ((EFI_D_ERROR, "Failed to Configure MMU! Status = %r\n", Status))` | YES — DT-04 verbatim |
| 4 | `SiliciumPkg/Sec/Sec.c:86,124,130,142` | `BuildStackHob`, `BuildCpuHob`, `PlatformPeim`, `BuildGuidDataHob` — no prints in `Sec.c` | YES — SECMAIN S-sequence |
| 5 | `SiliciumPkg/Sec/Sec.c:145` → `EmbeddedPkg/Library/PrePiLib/FwVol.c:439` | fail-only inner `DEBUG ((DEBUG_ERROR, "Decompress GetInfo Failed - %r\n", Status))` | **NO** — see §3 (SEC, no `Length`) |
| 5a | `EmbeddedPkg/Library/PrePiLib/FwVol.c:495` | fail-only inner `DEBUG ((DEBUG_ERROR, "Decompress Failed - %r\n", Status))` | **NO** — see §3 (SEC, no `Length`) |
| 5b | `EmbeddedPkg/Library/PrePiLib/FwVol.c:517` | `ASSERT (SectionLength != 0)` | YES — SECMAIN S8 (`FwVol.c:517`); `[Sec]` token excludes DxeCore paraphrase |
| 5c | `SiliciumPkg/Sec/Sec.c:147` | `DEBUG ((EFI_D_ERROR, "Failed to Decompress FV! Status = %r\n", Status))` | YES — DT-04 verbatim |
| 6 | `SiliciumPkg/Sec/Sec.c:152` → `EmbeddedPkg/Library/PrePiLib/PrePiLib.c:151` | `DEBUG ((DEBUG_INFO \| DEBUG_LOAD, "Loading DxeCore at 0x%10p EntryPoint=0x%10p\n", ...))`, jump at `:157` | YES — SECMAIN (`Loading DxeCore at ... :151`, visible INFO) |
| 6a | `PrePiLib.c:141,147,163` | `ASSERT_EFI_ERROR (Status)` ×2, `ASSERT (BaseOfStack != NULL)` (StackSize=0 path skips) | YES — SECASSERT `[Sec]` pool |
| 6b | `PrePiLib.c:186-187` | unreachable `DxeCore returned` + `ASSERT (FALSE)` (DxeCore never returns) | YES — SECMAIN/SECASSERT |
| 6c | `SiliciumPkg/Sec/Sec.c:154` | fail-only `DEBUG ((EFI_D_ERROR, "Failed to Load DXE Core! Status = %r\n", Status))` | YES — DT-04 verbatim |
| 7 | `MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c:235,258-259` | DxeCore entry `DxeMain`; `InitializeCpuExceptionHandlers (VectorInfoList)`; `ASSERT_EFI_ERROR (Status)` | YES — EXC2 §1 writer #2 (`DxeMain.c:258` < `:275`) |
| 8 | `DxeMain.c:264-265,270` | `InitializeSeparateExceptionStacks` + `ASSERT_EFI_ERROR`; `InitializeDebugAgent` — no prints | YES — DXEASSERT |
| 9 | `DxeMain.c:275` → `MdeModulePkg/Core/Dxe/Gcd/Gcd.c:2547` | `CoreInitializeMemoryServices (&HobStart, &MemoryBaseAddress, &MemoryLength)`; `ASSERT (GET_HOB_TYPE (Hob) == EFI_HOB_TYPE_HANDOFF)` | YES — GCD-AUDIT call chain |
| 9a | `Gcd.c:2585` (feed `:2308`) | conditional `DEBUG ((DEBUG_WARN, "No Memory Type Information HOB found, S4 resume will likely fail\n"))` | YES — DXEASSERT verbatim |
| 9b | `Gcd.c:2632,2748` | overflow-guard `ASSERT (FALSE)` ×2 (ResourceLength wrap) | YES — GCD function walk; no `Length` word |
| 9c | `Gcd.c:2695` | `ASSERT (Found)` (no region ≥ Minimal from any candidate) | YES — GCD-AUDIT logic proof (fires before #10 else-branch) |
| 9d | `Gcd.c:2785-2786` (feed `:2512-2513`) | `DEBUG ((DEBUG_INFO, "CoreInitializeMemoryServices:\n"))` + `DEBUG ((DEBUG_INFO, "  BaseAddress - 0x%lx Length - 0x%lx MinimalMemorySizeNeeded - 0x%lx\n", ...))` | YES — DT-01 / ASSERTSCAN #2 screen pair |
| 9e | `Gcd.c:2791` (feed `:2518`) | **`ASSERT (Length >= MinimalMemorySizeNeeded);`** — only in-window size assert | YES — GCD-AUDIT #1 / ASSERTSCAN #2 (§2) |
| 10 | `Gcd.c:463,633 (inside #11)` | `ASSERT (Length != 0)` in `CoreInsertGcdMapEntry` / `CoreSearchGcdMapEntry` | YES — GCD-AUDIT #2/#3, dead (§2) |
| 11 | `DxeMain.c:277,282-292` | `MemoryProfileInit`; `CoreInitializeHandleServices` + `ASSERT_EFI_ERROR`; `CoreInitializeImageServices` + `ASSERT_EFI_ERROR` (NOT_READY exempt) | YES — DXEASSERT; no `Length` |
| 12 | `DxeMain.c:297` → `Gcd.c:2887,2899,2914,3024,3106,3163` | `CoreInitializeGcdServices (&HobStart, MemoryBaseAddress, MemoryLength)`; asserts `CpuHob != NULL`, `Entry != NULL` ×2, `ASSERT (Status == EFI_SUCCESS)`, `NewHobList != NULL` — none is a `Length` expression | YES — DXEASSERT/EFIERR; GCD-AUDIT §non-Length list |
| 13 | `DxeMain.c:304-308,320` | `ASSERT (gDxeCoreST != NULL)`, `ASSERT (gDxeCoreRT != NULL)`; `ProcessLibraryConstructorList` — no `Length` assert in constructors (Core/Dxe enum §2 is exhaustive for the module) | YES — DXEASSERT |
| 14 | `DxeMain.c:329-335` | **window end** `DEBUG ((DEBUG_INFO, "%a: MemoryBaseAddress=0x%Lx MemoryLength=0x%Lx\n", __func__, ...))` → screen `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` | YES — HANGSYNTH221 §3: visible ⇒ both GCD stages passed |

Exhaustive DEBUG/ASSERT dumps for rows 2/5/6 functions: `logs/phase-unmodel1-window.log`, `logs/phase-unmodel1-intermediate.log`. Every row-2/5/6 assert is in the SEC (PrePi) module — screen token `[Sec]`, never `[DxeCore]` (EXC2 §3 discriminator table).

## 2. `Length`-assert candidates (quoted) — all modelled

Live grep over `Mu_Basecore/MdeModulePkg/Core/Dxe/**/*.c` (`ASSERT` + `Length`, GoogleTest excluded; full log `logs/phase-unmodel1-lengthenum.log`) returns **exactly 4 hits**:

| file:line (uefi / feed) | exact expression | in window? | modelled verdict (quoted source) |
|---|---|---|---|
| `Gcd/Gcd.c:2791` / `:2518` | `ASSERT (Length >= MinimalMemorySizeNeeded);` | **YES** (#9e) | GCD-AUDIT #1 "Cannot fire modelled" — Length `0x966000` vs Minimal `0x1D2000`, margin `0x794000`; ASSERTSCAN #2 (binary immediate 2518). Screen: `ASSERT [DxeCore] Gcd.c(2518): Length >= MinimalMemorySizeNeeded`, preceded by rows 9d pair |
| `Gcd/Gcd.c:463` / `:463` | `ASSERT (Length != 0);` | YES (#12 internal) | GCD-AUDIT #2 Dead — callers guard `Length == 0` first; string absent (`Length != 0` count 0) from FD10 `DxeCore.efi` |
| `Gcd/Gcd.c:633` / `:633` | `ASSERT (Length != 0);` | YES (#12 internal) | GCD-AUDIT #3 Dead — same guard + absent-from-binary |
| `Misc/MemoryProtectionSupport.c:529` / `:529` | `ASSERT ((*Length & EFI_PAGE_MASK) == 0);` | **NO — post-window** (called from `DxeMain.c:475` `CoreInitializeMemoryProtection`, after row 14) | GCD-AUDIT #4; ASSERTSCAN #3 demoted per MEMPROT (policy OFF, all page-aligned diffs) |

Adjacent, outside Core/Dxe grep scope but in the DxeCore module image:

| file:line | exact expression | timing/token | modelled verdict |
|---|---|---|---|
| `MdePkg/Library/BaseLib/CheckSum.c:118` via `Core/Dxe/FwVol/Ffs.c:98` `CalculateSum16 ((UINT16 *)FvHeader, FvHeader->HeaderLength)`, callers `FwVol.c:636` / `Dispatcher.c:726` | `ASSERT ((Length & 0x1) == 0);` | post-window early dispatch, `[DxeCore]` | ASSERTSCAN #1 (top candidate overall; modelled `HeaderLength` `0x48` even FD10+FD11; unguarded flash field) |
| `EmbeddedPkg/Library/PrePiLib/FwVol.c:517` | `ASSERT (SectionLength != 0);` | in-window row 5b, **`[Sec]`** | SECMAIN S8 — already modelled `[Sec]` pool; cannot match a `[DxeCore]` photo line |

MemoryMapLib path: `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` contains **zero** `ASSERT`/`DEBUG` statements (only data descriptors; the one `DEBUG` substring is the region name `"SEC DEBUG/LOG"` at `:22`). Its consumer prints are rows 3/3a/3b above. `Core/Dxe/Mem/**` has no `Length`-word assert (GCD-AUDIT non-Length page asserts in `Page.c` are modelled-aligned, §Lane split).

EXC2 cross-check: if the photo were the DXE exception dump instead of a plain assert, `Length` appears nowhere in `CpuExceptionHandlerLib.c` (EXC2 §2b, harness-asserted) and the dump cannot be the source of a "Length" line; a 1-line `Synchronous Exception at 0x...` = SEC era. Only the plain-assert row (EXC2 §3) carries the word `Length`.

## 3. NOT-modelled sites (none emits DxeCore+Length)

| site | trigger condition | exact output | why excluded |
|---|---|---|---|
| `EmbeddedPkg/Library/PrePiLib/FwVol.c:439` | `DecompressFirstFv` → `UefiDecompressGetInfo` returns error | `Decompress GetInfo Failed - %r\n` (DEBUG_ERROR, `[Sec]`) | no `Length` word in format or call; SEC module token |
| `EmbeddedPkg/Library/PrePiLib/FwVol.c:495` | `DecompressFirstFv` → `UefiDecompress` returns error | `Decompress Failed - %r\n` (DEBUG_ERROR, `[Sec]`) | no `Length` word; SEC module token |

Exact-text search over `acpi/*-AUDIT.md`: `Decompress GetInfo Failed` count 0, `Decompress Failed` count 0 (SECMAIN paraphrases them as "inner ERROR sub-prints" — hence NOT-modelled-exact, flagged here). Both are error returns toward row 5c (`Failed to Decompress FV!`), already modelled. Neither is compiled into DxeCore; neither can print `[DxeCore] ... Length ...`.

## 4. Heap-fix patch check (print/assert delta)

`patches/memmap-heap-fix.patch` (17 lines): renames descriptor `"DXE Heap Upper"` → `"DXE Heap"` at `MemoryMapLib.c:97` (same address `0x9A917000`, size `0x012E9000`) + 6 comment lines explaining the `Sec.c:62-63` exact-name lookup. Added DEBUG/ASSERT/Print tokens: **0**. Removed DEBUG/ASSERT/Print tokens: **0** (evidence `logs/phase-unmodel1-heapfix.log`). `patches/memmap-heap2-fix.patch` is likewise comment-only (6 comment lines, 0 code tokens). The patch itself therefore cannot emit, remove, or reword any assert/print — it only makes row 1 succeed so execution reaches `HobConstructor` (`Sec.c:76`) instead of returning `EFI_NOT_FOUND` at `Sec.c:72`.

## 5. Harness / seed / logs

- `scripts/test-unmodel1.py` — stdlib only, writes nothing in normal mode: asserts `VERDICT: WINDOW-CLOSED` in this audit, the four quoted `Length` expressions, heap-fix zero-token delta (parsed live from the patch), and re-greps 3 anchor sites live in the build-source tree (`Sec.c` `"DXE Heap"` locate, `DxeMain.c` `MemoryBaseAddress=0x%Lx`, `Gcd.c` `ASSERT (Length >= MinimalMemorySizeNeeded);`). PASS rc0 (`logs/phase-unmodel1-harness.log`).
- Seed `--seed`: copies this audit to `tmp/phase-unmodel1/seed/UNMODEL1-AUDIT.md`, flips `WINDOW-CLOSED` → `WINDOW-OPENED` in the copy only → verify FAILs, harness exits 1 (`logs/phase-unmodel1-seed.log`); production sha256 unchanged, seed copy removed by the harness.
- Evidence: `logs/phase-unmodel1-probe.log` (tree roots), `logs/phase-unmodel1-trace.log` (anchor grep), `logs/phase-unmodel1-window.log` (SEC/PrePi/Gcd/DxeMain DEBUG+ASSERT census), `logs/phase-unmodel1-intermediate.log` (Hob/FwVol/CheckSum census), `logs/phase-unmodel1-lengthenum.log` (Core/Dxe Length enum = 4 hits), `logs/phase-unmodel1-heapfix.log` (patch token delta).

## Cleanup

Scratch only `tmp/phase-unmodel1/`; deleted before finish, verified absent (`logs/phase-unmodel1-cleanup.log`), harness re-run PASS post-cleanup. `tmp/phase-hangsynth222` verified absent. No device ops, no builds, no Mu edits, no git. Deliverables only this audit, `scripts/test-unmodel1.py`, and `logs/phase-unmodel1-*.log`.
