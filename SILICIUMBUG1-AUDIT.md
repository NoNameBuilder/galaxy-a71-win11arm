# SILICIUMBUG1 audit — Mu-Silicium SEC→DXE static bug hunt (patch SPECs only, nothing applied)

Lane SILICIUMBUG1. LIGHT/static read-only. No builds, no emulation/QEMU, no device,
no source edits anywhere. Scratch only `tmp/phase-silicbug1/` (model copies +
`patch --check` dry-run; deleted at end, verified absent). Logs
`logs/phase-silicbug1-*.log`. Python stdlib harness `scripts/test-silicbug1.py`.

## Verdict

`DEFECTS-NAMED` — 0 CRIT, 0 HIGH, 1 MED (latent), 4 LOW (latent/diagnosability).
No MED/LOW defect is reachable with the FD16/FD17 descriptor set (89 descriptors,
heap-fix + el3-cnt-enable applied). All must-fix boot-hang paths in scope are
either already fixed by the standing stack (quoted below) or CLEAR.

## Read sources (which tree, stated)

- Feed (compiled Mu basecore, read-only): `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`
  — PrePiLib.c, Gcd.c, DxeMain.c, ArmArchTimerLib.c, ArmGenericTimerPhyCounterLib.c,
  AArch64ArchTimerSupport.S, PiHob.h, PrePiHobLib/Hob.c.
- Build tree: `/home/signalss/a71/uefi` (git `6f7443ae9d0b990a0e062c16150332848fdea552`,
  origin UniXNU/uefi-sheng) — Sec.c, MemoryInitPei.c, MemoryMapHelper.c,
  MemoryMapLib.h, PlatformHelper.S, MemoryMapLib.c. FD16 compiled this tree from a
  scratch copy (FD16BUILD-AUDIT.md:56); the live tree was never edited this lane.
- hakios-original: `/home/signalss/a71/hakios-devices` (git HEAD
  `ba29ba795fb51e7b37dd734570b1a0ac1200d5a6`) **is present on disk**, but holds only
  `a71/uefi/{Binaries,patches,Platforms,Resources}` — no Sec.c/PlatformHelper.S.
  Its `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` is byte-identical
  to the uefi-tree file (sha `3f4872e5…de99`, both). So hakios-original MemoryMapLib
  was read directly; hakios-original Sec/PlatformHelper do not exist on disk here —
  uefi-tree files above are the read source (same files FD16 built).

## File sha256 (hunted files, live)

| File | sha256 |
|---|---|
| feed `EmbeddedPkg/Library/PrePiLib/PrePiLib.c` | `ef2941bf0041fd4b01c53067c6c6bf208537e76c9a254fb6c002448268ae2574` |
| feed `MdeModulePkg/Core/Dxe/Gcd/Gcd.c` | `3d82f7ff075dc491c8934979e8153dfb112fcab39148a4559a54c301c7dd034a` |
| feed `MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c` | `3679d1a6fbf77411b6aec6d93ca33f92745a6c0e61c7ddd6192c3e42671332f9` |
| feed `ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c` | `0a5305fb658fdc562e33e09d0e6c80a0b5f44fcf97b71d8ad4a70512254d8035` |
| feed `ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.c` | `76e5faf02f7c5386297a4b81f61f491cea22e3e5c547528863b67e290fc00069` |
| uefi `Silicon/Silicium/SiliciumPkg/Sec/Sec.c` | `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754` |
| uefi `Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` | `dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb` |
| uefi `Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c` | `ec9c5e0f7b9a23fabb8ad7316906742139e0c8f8e49fec74f91a7822b41d5c79` |
| uefi `Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h` | `c60c4b80e81388d40148cc014a25f22a20a89a1722c6dd0f1e784efa3268816b` |
| uefi `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` |
| uefi `Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S` | `a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8` |

Hunt method for descriptor numbers: scratch model = pristine MemoryMapLib.c copy +
standing memmap stack applied in scratch only (`a71pkg-memmap-msa`, `-fwregions`,
`-reserved`, `-reserved2`, `-modem`, `memmap-heap-fix`, `memmap-heap2-fix`) →
**89 descriptors**, matching FD16BUILD-AUDIT.md:5,46-47 (parsed 89, `DXE Heap
0x9A917000+0x012E9000` count 1) and OUTCOME-AUDIT.md hang row R07 context
(`Failed to Locate "DXE He…`). Full model output: `logs/phase-silicbug1-memmap-model.log`.

## Already fixed — quoted, NOT rediscovered (standing FD16/FD17 stack)

1. `patches/memmap-heap-fix.patch` — fwregions split renamed the only remaining Conv
   heap segment to `"DXE Heap Upper" (0x9A917000, 0x012E9000)`; Sec.c locates the heap
   by exact name `"DXE Heap"/"DXE_Heap"`, lookup failed, SEC returned before HOBs
   (the R07 hang). Fix renames that segment back to `"DXE Heap"`. Modelled result:
   exact-name count 1, Upper 0 (model log) — matches FD16 parse.
2. `patches/el3-cnt-enable.patch` — pristine PlatformHelper.S was `// Nothing to do
   Here. / ret` (10 lines). Patch adds, before any TimerLib CNTPCT poll: at EL2 set
   `CNTHCTL_EL2 |= BIT0|BIT1` (EL1PCTEN|EL1PCEN), and program `CNTFRQ_EL0=19200000`
   when left zero; `CNTCR.EN` noted EL3/XBL-owned, unsettable here.
   **Context fit on CURRENT feed-file equivalent verified**: `patch --dry-run --check`
   on the scratch copy rc0 (`logs/phase-silicbug1-el3check.log`); scratch copy sha
   unchanged `a550e226…`. Applies FD16+FD17.
3. `patches/memmap-heap2-fix.patch` — comment-only NEGATIVE (GCD lane): modelled
   `MinimalMemorySizeNeeded = 0x1D2000`, PHIT-free Length modelled `0x966000`
   (FD10 split model) — every DxeCore Length-word assert enumerated, none reachable;
   explicitly "Do NOT resize DXE Heap for this assert". Reused below, not remodelled.
4. `patches/fd11-defaults.patch` — script-only (not firmware): FD11 DSDT default
   merged6→merged8, and the heap2 gate flipped from "absent, build BLOCKED" to
   "landed (comment-only), gate passes" with runtime-absent fail retained.
   No SEC/GCD/MemMap code change; nothing to hunt here.

## Defect table (open, in FD16/FD17-applied code)

Severity = boot-hang relevance. All applies-to: FD16 and FD17 (same Sec/MemoryInit
code in both stacks). Patch = SPEC only; FD17 lane owns applying.

| ID | Sev | File:line | Code (≤3 lines) | Trigger | Patch spec |
|---|---|---|---|---|---|
| D1 | MED latent | uefi `Sec/Sec.c:58-73` | `LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);` … `if (UefiMemoryBase == 0 && UefiMemorySize == 0) {` | Both heap lookups fail (name drift — exactly the pre-heap-fix state): helper returns `EFI_NOT_FOUND` **without writing** the out-param (MemoryMapHelper.c:33), `UefiMemoryRegion` is uninitialised stack, and the `&&` guard passes on any garbage → `HobConstructor(garbage,…)` writes PHIT to a wild address: silent hang/crash instead of the intended clean `EFI_NOT_FOUND` return. Unreachable today: FD16 table has exact `"DXE Heap"` count 1 (model log). | Zero-init descriptor, check status, `||` guard (sketch below). |
| D2 | LOW latent | uefi `Sec/Sec.c:26-35` (`#ifndef MDEPKG_NDEBUG`) | `LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);` … `if (FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) ZeroMem(…)` | Debug builds only. Both lookups fail → uninitialised descriptor read, `ZeroMem` to garbage address/length. Unreachable today: `"Display Reserved"` present (pristine + built89, `0x9C000000+0x01800000`). Second call overwriting first is safe (helper writes only on success). | Zero-init + `EFI_SUCCESS` check. |
| D3 | LOW latent | built89 `MemoryMapLib.c` (5×`"DRAM Above Kernel"`, 2×`"DRAM Above Payload"`) + `MemoryMapHelper.c:21-30` | `if (AsciiStriCmp (RegionName, MemoryDescriptor[i].Name)) continue;` … first match returned | Duplicate names: first-match lookup returns only the lowest-address segment (post-sort), silently truncated view. No in-tree lookup of either name exists (grep a71Pkg/Silicium/Moorea PlatformSec: only a HakiShim.c comment) → unreachable today; trap for any future lookup of these names. | Unique names (`DRAM Above Kernel 2/3…`) or assert-uniqueness in ValidateMemoryMap. |
| D4 | LOW | uefi `MemoryInitPeiLib/MemoryInitPei.c:64-75` | `if (CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)) continue;` … overlap check skipped | 4 MMIO overlaps pass silently in pristine71 **and** built89 (model log): `GPU_CC/GPU_CPR`, `MDSS/DISP_CC`, `IMEM Base/IMEM Cookie Base`, `QTIMER(0x17C00000+0x110000)/APSS_WDT_TMR1(0x17C10000)`. Both entries enter the MMU table (lines 126-143); overlapping attributes are order-dependent. Device space only — never reaches GCD. `PcdSystemMemoryBase=0x80000000` (a71.dsc:68). | DEBUG-count/print skipped overlaps; split QTIMER coarse entry. No boot-hang path proven. |
| D5 | LOW diag | uefi `Sec/Sec.c:105-155` | `if (EFI_ERROR (Status)) { return; }` (×4, lines 106/120/132/148); LoadDxeCore fail: DEBUG only, then fall-through return (153-155) | MemoryPeim/PlatformPeim/DecompressFD failure in a release build returns from SecMain→SecEntry→asm caller with no deadloop marker and (release) no serial: hang indistinguishable from a later-stage hang. Root causes are D1-class table errors, not this. Matches OUTCOME R11 pattern (SEC banner only). | `CpuDeadLoop()` after the DEBUG line on each fatal return (release-visible). |

Patch sketch (D1, the only MED):

```diff
--- a/Silicon/Silicium/SiliciumPkg/Sec/Sec.c
+++ b/Silicon/Silicium/SiliciumPkg/Sec/Sec.c
@@ InitializeMemory
-  EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion;
+  EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion = {0};
-  LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);
-  LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);
+  Status = LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);
+  if (EFI_ERROR (Status)) {
+    Status = LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);
+  }
-  if (UefiMemoryBase == 0 && UefiMemorySize == 0) {
+  if (EFI_ERROR (Status) || UefiMemoryBase == 0 || UefiMemorySize == 0) {
```

D2 sketch: same pattern (`= {0}` + check `EFI_SUCCESS` before `ZeroMem`).
D3/D4/D5 sketches: rename duplicates / warn-on-skip / `CpuDeadLoop()` — one-liners,
specified in table; FD17 lane to write exact hunks.

## CLEAR rows (hunted, clean — with counts)

Descriptor bounds/table (scope 1), model = pristine71 + built89
(`logs/phase-silicbug1-memmap-model.log`):

- C1 Count/cap: built89 count 89; `MemoryInitPei.c:50 ASSERT(count-1 < 128)` → 88<128 ✓;
  `MemoryTable[128]` (line 109) Index peaks at 89 (HobOnlyNoCacheSetting count 0) ✓;
  `UINT8` count/loops: 89<255, no wrap ✓. Headroom to cap: 39.
- C2 Names: longest 28 chars (`Removed Region (QTEE/TZApps)`) < 32 incl. NUL
  (MemoryMapLib.h:12,43) ✓ both tables. Zero duplicate names in pristine71
  (built89 duplicates = D3 only).
- C3 Overlaps ≥0x80000000 (ValidateMemoryMap-checked range): **0** in pristine71
  and built89. Length-0 entries: 0. Unaligned (0x1000) addr/len: 0. Addr+len
  64-bit overflow: 0. (The 4 sub-0x80000000 overlaps = D4.)
- C4 Heap-name exactness post-stack: `"DXE Heap"` ×1 at `0x9A917000+0x012E9000`
  (end `0x9BC00000`), `"DXE Heap Upper"` ×0, `"DXE_Heap"` ×0 — Sec.c:62-63 finds it
  on the first call. Lookup is case-insensitive exact (`AsciiStriCmp`, helper:23),
  no prefix/substring matching ✓.
- C5 Sorting: `PerformQuickSort` by Address only (MemoryInitPei.c:20-39,53);
  no equal-address pairs in either table → comparator tie case unused.
  No coalescing anywhere — one ResourceDescriptor HOB per AddMem/AddDev entry
  (AddHob:92-94); GCD handles adjacency natively. Sort mutates the global table
  order permanently (harmless: all consumers go through GetMemoryMap/first-match).

Timer counters (scope 2):

- C6 Raw counter reads: **0 hits** for `CNTVCT|CNTPCT|cntvct|cntpct` across all
  scope files (Sec, MemoryInitPei, MemoryMapHelper, PrePiLib.c, Gcd.c, DxeMain.c,
  PlatformHelper.S, MemoryMapLib.c) — `logs/phase-silicbug1-counters.log` (grep rc=1).
  Sec.c includes TimerLib (Sec.inf:47) but never calls Stall/Delay/GetPerformanceCounter.
- C7 Indirect path is the single covered one: TimerLib→ArmArchTimerLib
  (`ArmGenericTimerGetSystemCount` ArmArchTimerLib.c:114,118,179)→
  ArmGenericTimerPhyCounterLib.c:89 `ArmReadCntPct()`→
  AArch64ArchTimerSupport.S:58 `mrs cntpct_el0`. Phy selected: `USE_PHYSICAL_TIMER=1`
  (MooreaPkg.dsc.inc:15; SiliciumPkg.dsc.inc:139-142). Covered by el3-cnt-enable
  (already-fixed #2). No CNTVCT (virtual) path is linked. CNTFRQ=19200000 matches
  SM7150 QTIMER. CLEAR for FD16/FD17.

Sec/PrePi asserts & deadloops (scope 2):

- C8 SecEntry `ASSERT(((UINTN)SecVectorTable & ALIGNMENT)==0)` Sec.c:177 —
  link-time constant, satisfied by construction; release no-op. No CpuDeadLoop
  in Sec.c at all (silent returns = D5, diagnosability only).
- C9 PrePiLib.c asserts: `AllocateCodePages ASSERT(FALSE)` (:51, HOB-list corruption
  only — unreachable with a valid PHIT heap), `LoadPeCoffImage` ASSERT_EFI_ERRORs
  (:76,90,96) + `ASSERT(Buffer!=0)` (:82), `LoadDxeCoreFromFv` ASSERT_EFI_ERRORs
  (:141,147) + `ASSERT(FALSE)` after DxeCore return (:187, correct — DxeCore never
  returns). None descriptor-reachable beyond the D1 heap path. HobConstructor
  (PrePiHobLib/Hob.c:67-98): PHIT at heap base, `EfiMemoryTop=base+len=0x9BC00000`,
  FreeBottom=HobEnd+1 — all inside the heap HOB ✓.

GCD/DxeMain (scope 3), with our descriptor numbers (FD16 reuse, no remodel):

- C10 Attribute mask: `SYS_MEM_CAP` (MemoryMapLib.h:17-25) sets
  PRESENT|INITIALIZED|TESTED plus UNCacheable/WC/WT/WB and `*_PROTECTABLE` bits —
  none of the `MEMORY_ATTRIBUTE_MASK` protected bits (READ/WRITE/EXECUTION_PROTECTED
  0x80/0x100/0x200, PiHob.h:251-260; Gcd.c:19-30). Masked value == `TESTED_MEMORY_ATTRIBUTES`
  (0x7) exactly → DXE Heap ResourceHob passes Gcd.c:2342/2467 ✓. EXECUTION_PROTECTED
  (SYS_MEM_CAP_XN, :72) is used by no heap entry.
- C11 PHIT containment → `ASSERT(Found)` Gcd.c:2420 **cannot fire**: ResourceHob
  `0x9A917000+0x12E9000`, PHIT FreeBottom≈base+0x60, FreeTop=`0x9BC00000` ==
  ResourceHobMemoryTop (skip test is `>`, Gcd.c:2360) ✓. Overflow ASSERT(FALSE)
  (:2357): PhysicalStart+Length `0x9BC00000` ≪ MAX_UINT64 ✓ unreachable.
- C12 Length asserts (`ASSERT(Length!=0)` Gcd.c:463,633) are internal-only, called
  with checked lengths; public entry `CoreConvertSpace` Length==0 returns
  `EFI_INVALID_PARAMETER` — printed only as DEBUG_GCD (:765-768), silent in release
  but returns an error, never hangs. MinimalMemorySizeNeeded path: `Length=0` above
  heap top falls back to FreeBottom..FreeTop ≈ heap size ≫ Minimal (heap2-fix model:
  0x966000 vs 0x1D2000; FD16 heap `0x12E9000` larger) — quoted, not remodelled ✓.
- C13 DxeMain ASSERT_EFI_ERRORs (19 sites, :259-581 incl. `CoreAllEfiServicesAvailable`
  :581): none descriptor-reachable except via C11. `ASSERT(FALSE); CpuDeadLoop()` at
  :599-600 fires only if Bds->Entry returns (by design). Release builds continue
  silently past ASSERT_EFI_ERROR — diagnosability note only, same class as D5,
  not counted separately.

Upstream spot-recheck (scope 5), ≤10 API calls, these files only:
4 calls used (`logs/phase-silicbug1-upstream.log`):

- Mu-Silicium HEAD = `08427148f2f344615b0106922aefdfaea6f1269c` (2026-12-11,
  "nabu: Increase Initial Memory Size") = the base itself; compare base...HEAD →
  `{"ahead_by":0,"status":"identical","total_commits":0,"files":[]}`.
- hakios HEAD = `85f10e23b8185adf854df78f63a721a0012b6240` (2026-12-12); compare
  85f10e23...HEAD → identical, ahead 0, 0 files.
- Consistent with WEBHAKIOS6-AUDIT.md (no SEC/GCD/MemMap fixes past base to
  85f10e23). No upstream fix exists to port for D1-D5. CLEAR.

## Counts

Defects: CRIT 0, HIGH 0, MED 1 (D1 latent), LOW 4 (D2-D5). CLEAR rows: 13 (C1-C13).
Already-fixed quoted, not counted: 4 (heap-fix, heap2 NEGATIVE, el3-cnt, fd11-defaults).

## Harness

`scripts/test-silicbug1.py` (stdlib): pins the 11 file sha256 above + live defect-token
asserts (Sec.c `&&` guard, Validate skip line, helper `AsciiStriCmp`, Gcd
`ASSERT (Found);`, pristine PlatformHelper.S token, patch-file tokens) + audit tokens
(verdict, D1-D5, C1-C13). `--seed` writes a flipped audit copy under
`tmp/phase-silicbug1/` and checks it → must FAIL rc1. Default run after scratch
cleanup → PASS. Evidence: `logs/phase-silicbug1-harness.log`,
`logs/phase-silicbug1-seed.log`, `logs/phase-silicbug1-cleanup.log`.

Cleanup: scratch `tmp/phase-silicbug1/` deleted at end of lane, verified absent
(logged). Deliverables only: this audit, `scripts/test-silicbug1.py`,
`logs/phase-silicbug1-*.log`. No patch applied anywhere; feed/uefi/hakios trees
untouched (read-only + scratch copies only).
