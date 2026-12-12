# TRACEPATCH1-AUDIT — SEC→DxeCore checkpoint trace patch (diagnostic, FD14 stack)

Host-only. No EDK2 build, no emulation/QEMU, no device ops, no git. Python stdlib only (`nice -n 10`). Scratch only `tmp/phase-tracepatch1/` (deleted at end, verified absent; `tmp/phase-unmodel1` also verified absent). Originals in `/home/signalss/a71/uefi` never edited — patch file only, tested on scratch copies. Logs `logs/phase-tracepatch1-*.log`.

Deliverable patch: `patches/sec-dxe-trace.patch` — unified diff vs the Mu-Silicium copy (paths relative to `/home/signalss/a71/uefi` root, `a/`/`b/` prefixes, `-p1`). **+7 lines, −0 lines, 7 hunks, 4 files, 2226 B.** Every hunk is a single inserted `DEBUG` line: no logic changes, no new includes (all four files already include `DebugLib`: `Sec.c:7` direct; `PrePiLib.c` via `PrePi.h` `<Library/DebugLib.h>`; `DxeMain.c` via `DxeMain.h`; `Gcd.c` via `DxeMain.h` — evidence `logs/phase-tracepatch1-gen.log`). Content lines are CRLF, matching the sources (all four sources are 100% CRLF; mixed endings made GNU patch reject the first generation — regenerated, see Apply test).

## Checkpoint table (execution order)

| T## | file:line (patched) | inserted at (original) | macro used (style quoted from same file) |
|---|---|---|---|
| T01 | `Silicon/Silicium/SiliciumPkg/Sec/Sec.c:76` | `InitializeMemory`, after heap-found check `Sec.c:70-73`, before `HobConstructor` orig `:76` | `DEBUG ((EFI_D_WARN, "T01 SEC heap-found\n"));` — style `Sec.c:47` `DEBUG ((EFI_D_WARN, "Project Silicium for %a %a\n", ...))` |
| T02 | `Silicon/Silicium/SiliciumPkg/Sec/Sec.c:153` | `SecMain`, before `LoadDxeCoreFromFv (NULL, 0)` orig `:152` | `DEBUG ((EFI_D_WARN, "T02 SEC DxeCore-load start\n"));` — same `EFI_D_WARN` style |
| T03 | `Mu_Basecore/EmbeddedPkg/Library/PrePiLib/PrePiLib.c:153` | `LoadDxeCoreFromFfsFile`, after `Loading DxeCore at ...` orig `:151`, before entry jump orig `:157` | `DEBUG ((DEBUG_INFO \| DEBUG_LOAD, "T03 SEC DxeCore-load end\n"));` — exact style `:151` |
| T04 | `Mu_Basecore/MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c:252` | `DxeMain` entry, first statements, before `VectorInfoList = NULL` orig `:252` | `DEBUG ((DEBUG_INFO, "T04 DxeCore entry\n"));` — style `DxeMain.c:329-331` `DEBUG ((DEBUG_INFO, "%a: MemoryBaseAddress=...` |
| T05 | `Mu_Basecore/MdeModulePkg/Core/Dxe/Gcd/Gcd.c:2880` | `CoreInitializeGcdServices` entry, before PHIT cache orig `:2880` | `DEBUG ((DEBUG_INFO, "T05 GCD init start\n"));` — style `Gcd.c:2785` `DEBUG ((DEBUG_INFO, "CoreInitializeMemoryServices:\n"))` |
| T06 | `Mu_Basecore/MdeModulePkg/Core/Dxe/Gcd/Gcd.c:3020` | immediately after first memory-map add loop `for (Hob.Raw = *HobStart; ...)` orig `:2927-3017` | `DEBUG ((DEBUG_INFO, "T06 GCD add-loop end MemoryLength=0x%lx\n", MemoryLength));` — style `Gcd.c:2786` (`Length - 0x%lx`) |
| T07 | `Mu_Basecore/MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c:325` | after `ProcessLibraryConstructorList` orig `:320`, immediately before the `MemoryBaseAddress=` DEBUG block orig `:329-335` | `DEBUG ((DEBUG_INFO, "T07 pre-MemoryBaseAddress\n"));` — style `DxeMain.c:329-331` |

Notes on choices:

- **T03 is the load-end success checkpoint**, placed in `PrePiLib.c` after the PE load (`LoadPeCoffImage` orig `:139`) and `Loading DxeCore` print, before the entry jump `((DXE_CORE_ENTRY_POINT)(UINTN)EntryPoint)(Hob)` orig `:157`. A Sec.c-side "after LoadDxeCoreFromFv" print would only execute on the failure fall-through (DxeCore never returns on success) — useless as an end-of-load marker.
- **T06 prints the existing `MemoryLength` parameter** (`CoreInitializeGcdServices` orig `:2852`) — no accumulator variable added (that would be a logic change). `MemoryLength` is exactly the photographed assert's `Length` out-value: `CoreInitializeMemoryServices` writes `*MemoryLength = Length` (`Gcd.c:2828` orig) under `ASSERT (Length >= MinimalMemorySizeNeeded)` orig `:2791`, and `DxeMain.c:297` passes it straight in. T06 therefore photographs the same hex word the assert printed at `:2786`, carried across GCD init.
- **Gcd.c checkpoints use `DEBUG_INFO`, not `DEBUG_GCD`** (the file's other style, gated on the GCD print-level bit in `CoreDumpGcdMemorySpaceMap`). FD10 mask is ERROR+INFO (`0x80000040`, GCD-AUDIT), so `DEBUG_GCD` lines may not reach the photo; the `DEBUG_INFO` pair at `Gcd.c:2785-2786` is the visible precedent in the same file.

## Order proof (call chain, original line quotes)

`SecMain` (`Sec.c:93`) → `InitializeMemory()` `Sec.c:118` → heap locate `Sec.c:62-63`, success check `:70-73` → **T01** → `HobConstructor` `:76` / `MemoryPeim` `:80` → return → `BuildCpuHob` `:124`, `PlatformPeim` `:130`, `DecompressFirstFv` `:145` → **T02** before `LoadDxeCoreFromFv` `:152` → `PrePiLib.c` DXE_CORE find → `LoadDxeCoreFromFfsFile` PE load `:139`, `Loading DxeCore at` `:151` → **T03** → entry jump `:157` → `DxeMain` (`DxeMain.c:235`) **T04** → `InitializeCpuExceptionHandlers` `:258` → `CoreInitializeMemoryServices` `:275` (visible pair `Gcd.c:2785-2786`, assert `:2791`) → handle/image services `:282-292` → `CoreInitializeGcdServices` `:297` → **T05** at `Gcd.c` entry → resource-descriptor add loop `Gcd.c:2927-3017` (`CoreInternalAddMemorySpace` `:3002`) → **T06** → `ProcessLibraryConstructorList` `DxeMain.c:320` → **T07** → `DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` `:329-335`.

Photo reading: the last `T##` on screen bounds the hang to the next stage. E.g. `T04` + `CoreInitializeMemoryServices:` pair + `ASSERT [DxeCore] Gcd.c(2791): Length >= MinimalMemorySizeNeeded` with no `T05` = failure inside `CoreInitializeMemoryServices` (already modelled, GCD-AUDIT); `T05` without `T06` = died inside the GCD add loop; `T07` without the `MemoryBaseAddress=` line is impossible (adjacent statements) and would itself indict the FB writer.

## Apply test (scratch copies only)

- Harness python applier (`scripts/test-tracepatch1.py`): applies all 7 hunks to fresh copies of the four uefi originals in `tmp/phase-tracepatch1/apply/`, context-match clean, deletions rejected by construction, additions-only asserted per hunk, originals' sha256 unchanged before/after, execution-order walk T01→T07 with per-file line order asserted. PASS (`logs/phase-tracepatch1-harness.log`: walk lines Sec `:76/:153`, PrePiLib `:153`, DxeMain `:252`, Gcd `:2880/:3020`, DxeMain `:325`).
- GNU `patch -p1` independent check on a second scratch copy set: `--dry-run` rc0, apply rc0, per-file diff vs original = Sec.c +2/−0, PrePiLib.c +1/−0, Gcd.c +2/−0, DxeMain.c +2/−0, patched trees byte-identical to generator work copies (`logs/phase-tracepatch1-apply.log`). First generation (LF insertions into CRLF sources) failed GNU patch rc1 "different line endings" — regenerated with CRLF content lines; final patch is the CRLF version.
- Generation evidence (anchors unique-counted, includes, +7/−0 stats): `logs/phase-tracepatch1-gen.log`.

## FD14 stack position + overlap check

Canonical stack in `scripts/fd-build-windows11.sh`: `... memmap-heap-fix` applied fatal at `:221` (descriptor grep asserted `:222`) → `memmap-heap2-fix` (comment-only) at `:229` → `xhci-input` at `:236`. **FD14 position for `sec-dxe-trace`: immediately after the heap2-gate block (`:229`), before `xhci-input` (`:236`)** — i.e. after heap-fix, as required. Integration into `fd-build-windows11.sh` is an FD14-build-lane edit, not made here (patch-file only this lane).

Overlap vs `patches/memmap-heap-fix.patch`: heap-fix is a single hunk touching only `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` (`@@ -94,7 +94,13 @@`, descriptor rename + comments). This patch touches `Sec.c`, `PrePiLib.c`, `Gcd.c`, `DxeMain.c` — **disjoint file sets, zero shared hunks/lines, cannot conflict** in either order. Heap2 (comment-only, same MemoryMapLib.c) likewise disjoint. (Harness asserts `MemoryMapLib.c` absent from this patch's file list.)

## Harness / seed

- `scripts/test-tracepatch1.py`: patch exists; parses to 4 files; no `MemoryMapLib.c`; checkpoint tokens extracted sequential `1..7`; clean apply to fresh scratch copies; additions-only; execution-order walk; originals untouched. Normal mode removes its `apply/` scratch before exit.
- Seed `--seed`: copies patch to `tmp/phase-tracepatch1/seed/`, flips `T01` → `T99` in the copy only → 2 FAILs (tokens not sequential, T01 missing in patched copy), exit 1 (`logs/phase-tracepatch1-seed.log`); production patch sha256 unchanged, seed copy + dir removed by harness.

## Cleanup

Scratch `tmp/phase-tracepatch1/` deleted before finish, verified absent (`logs/phase-tracepatch1-cleanup.log`); `tmp/phase-unmodel1` verified absent. Harness re-run PASS post-cleanup. No device ops, no builds, no Mu edits, no git. Deliverables only: this audit, `scripts/test-tracepatch1.py`, `logs/phase-tracepatch1-*.log`, `patches/sec-dxe-trace.patch`.
