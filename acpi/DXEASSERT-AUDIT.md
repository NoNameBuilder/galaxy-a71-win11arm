# DXEASSERT-AUDIT — DxeCore non-Length assert/deadloop census (FD10, SM-A715F SM7150)

Host-only static+binary. No device, no git. Source feed:
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` (binary
`((void *) 0)`=`NULL`, `0xFFF`=`EFI_PAGE_MASK`). Prior lanes: GAP529
(3 Length asserts modelled-unreachable), CHKSUM2 (FV hdr 0x48×2),
ASSERTSCAN (Length census/line immediates), DXESEQ (notify order,
FD10 DEBUG mask `0x80000040`=ERROR+INFO only), DXEPOST (FD11 order).
Fresh: `scripts/test-dxeassert.py` PASS rc=0, `--seed` FAIL rc=1 (§6).

## Verdict

**Paraphrase "DxeCore + Length" probably wrong/misremembered.**
Only 3 non-boilerplate Length asserts exist in DxeCore PE, all
modelled-unreachable (GAP529/CHKSUM2). If ↓photo screen ≠one of those
3 exact texts, most likely actual text is ranked §5 — top trap:
`ASSERT [DxeCore] …: ((BOOLEAN)(0==1))` = source `ASSERT(FALSE)`
(prints macro-expanded, contains no "Length", no "FALSE" word).
Second trap: `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)`
= `ASSERT_EFI_ERROR` in early `DxeMain` (259/265/283/291/298).
No-photo discriminator: GCD pair (`CoreInitializeMemoryServices:` +
`BaseAddress…Length…MinimalMemorySizeNeeded`) above ASSERT ⇒
pre-2518-passed; `MemoryBaseAddress=0x…` line (INFO, DxeMain:329)
present ⇒ all pre-dispatch GCD/Hob asserts passed, hang ≥CpuDxe
notify stage. `MemoryProfileInit` DEBUG line absent in PE binary
(likely optimised out — do not use as discriminator).

## 1. Census (DxeCore PE32+28 in FFS 216112 B, blob off 1296)

ASCII ≥4 strings: **1074**. Assert-like (no `%`, cmp `==|!=|>=|<=`):
**144 hits / 144 unique**. Length-containing: **10**. Other: **134**
(incl. 3 pure `====` decorative separators @PE+0x20258/0x225c0/
0x22d80 + 1 `Guarded Memory Bitmap` banner — false positives; true
other ≈130). `< >`-only extras (real): `End > Start`,
`Entry->Start < Entry->End`, `*SectionInstance > 0`, `gEfiCurrentTpl < 16`,
`mMapDepth < 6`, `Count < 64`, `Length < _gPcd_…MaximumAsciiStringLength`
(DEBUG-lib boilerplate, not GCD Length), `ExtendedSize > 0x00FFFFFF`×2.
Short asserts missed by cmp filter: `Found`, `FALSE`, `TRUE`.

Length 10 = known 3 + 7 boilerplate (BaseLib mem/str wrappers):
`Length >= MinimalMemorySizeNeeded` @0x1d698 `Gcd.c(2518)`;
`(*Length & 0xFFF) == 0` @0x1dde8 `MemoryProtectionSupport.c(529)`;
`(Length & 0x1) == 0` @0x1de40 `CheckSum.c(118)`; plus
`(Length-1)<=(0xFFFF…-Buffer)`×3, `(((Length)&(sizeof(Value)-1U))==0U)`,
`Length<=(0xFFFF…-Buffer+1)`×2, `AsciiStrnLenS(…MaximumAsciiStringLength…)`.
All ✓ harness. Screen fmt: `ASSERT [%a] %a(%d): %a` @PE+0x200a0,
`DebugAssert` RVA 0x2304 → `CpuDeadLoop()` if mask bit set.

## 2. Early-init reachable non-Length asserts (binary line imm verified)

Order (DXESEQ): exc handlers → `CoreInitializeMemoryServices`
(GCD calc) → Handle/Image/GCD services → `MemoryBaseAddress` INFO →
MemProt register → `CoreDispatcher` → CpuDxe #6 → notify.

| Screen text (expr) | File(line) binary | Fires iff / trigger |
|---|---|---|
| `((UINTN)ExceptionHandlersStart & mExceptionVectorAlignmentMask) == 0` | CpuExceptionHandlerLib.c(474) | vector HOB unaligned; earliest, pre-GCD prints |
| `((*(EFI_HOB_GENERIC_HEADER **)&(Hob))->HobType) == 0x0001` | Gcd.c(2269) | `*HobStart` not HANDOFF HOB (`CoreInitializeMemoryServices` entry) |
| `!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)` | DxeMain.c(259)(265)(283)(291)(298) | `ASSERT_EFI_ERROR`: exc handlers / stacks / HandleSvc / ImageSvc / GcdSvc failed |
| `Found` / `((BOOLEAN)(0==1))` | Gcd.c(2420-ish)/Gcd.c(2357,2475) | PHIT HOB search overflow/no-fit (`ASSERT(FALSE)` sites; `Found` string present, xref via reg-held ptr) |
| `CpuHob != ((void *) 0)` | Gcd.c(2614) | no CPU HOB in priming (`CoreInitializeGcdServices`, silent) |
| `NewHobList != ((void *) 0)` | Gcd.c(2886) | `GrowHobPool` alloc NULL (OOM) |
| `(Start & 0xFFF) == 0` + `End > Start` | Page.c(179,180)(662,663) | `CoreAddRange`/`CoreAddMemoryDescriptor` unaligned/inverted — GCD priming alloc-HOB path |
| `(MergeGcdMapEntry.BaseAddress & 0xFFF) == 0` / `((…EndAddress-…BaseAddress+1) & 0xFFF) == 0` | Page.c(2170,2171)(2212,2213)(2245,2246) | STEP1 `CoreGetMemoryMap` merge — unaligned GCD Reserved/MMIO; fires *before* `:529` notify path can |
| `(*PhysicalStart & 0xFFF) == 0` | MemoryProtectionSupport.c(528) | sibling immediately above `:529` — if photo shows 528, start unaligned, Length irrelevant |
| `(StackBase & 0xFFF) == 0` / `StackBase != 0` | MemoryProtectionSupport.c(1732,1740) | CpuStackGuard HOB missing/unaligned (`InitializePageAttributes…`, post-CpuDxe notify) |
| `gCpu != ((void *) 0)` | HeapGuard.c(1691) (+MemoryProtection.c:1076 src) | notify fires before CpuArch install — ordering bug |
| `VectorInfo != ((void *) 0)` | DxeMain.c(492) | MemProt init, vector HOB NULL |
| `DxeCoreHob.Raw != ((void *) 0)` | Image.c(215) | DxeCore alloc HOB not found (very early, image load) |
| `gHobList != ((void *) 0)` / `HobStart != ((void *) 0)` | HobLib.c(38,68) | HOB list NULL — pre-GCD, Sec/PEI contract broken |
| `gDxeCoreST != …` / `gBS != …` | DxeMain.c(305) / Handle.c(56) | ST/BS not yet installed — internal sequencing |
| `GuidedHeader->CommonHeader.Type == 0x02` | CoreSectionExtraction.c(561) | section type ≠GUID_DEFINED (FV decompress path) |
| `*SectionInstance > 0` | CoreSectionExtraction.c(1004,1063) | section instance out-of-range (FV dispatch) |
| `Decompress != ((void *) 0)` | CoreSectionExtraction.c(772) | GUIDED decompress fn NULL |
| `FwVolHeader != ((void *) 0)` | FwVol.c(634)/Dispatcher.c(725) | FV header fetch NULL (dispatch) |
| `Pages != 0` / `Divisor != 0` / `TimerFreq != 0` | MemoryAllocationLib.c(436)/DivU64x32.c(38)/ArmArchTimerLib.c(34) | zero-arg library calls — would hang anywhere; `TimerFreq` needs broken CNTFRQ read |
| `Entry->Start < Entry->End` | Page.c(787) | inverted map entry (late `CoreTerminateMemoryMap`? no—range add); `Entry->Type != EfiACPI…` Page.c(2442,2443) = ExitBootServices-late, excluded |

Excluded as not-early: `Count==ProtocolInterface->OpenListCount`,
lock asserts (`&gMemoryLock not locked` etc.), pool signature/
`Head->Size==Tail->Size` (Pool.c:751, heap corruption only),
`CR has Bad Signature`×59 (internal corruption), ACPI-type asserts.

## 3. Non-ASSERT deadloops (screen shows DEBUG_ERROR text, or nothing)

| Screen text | Source | Behaviour |
|---|---|---|
| `FATAL ERROR - RaiseTpl with OldTpl(0x%x) > NewTpl(0x%x)` | Tpl.c:65→`ASSERT(FALSE)`(66) | DEBUG_ERROR then screen `((BOOLEAN)(0==1))` Tpl.c(66) |
| `FATAL ERROR - RestoreTpl with NewTpl(0x%x) > OldTpl(0x%x)` | Tpl.c:104→105 | same, Tpl.c(105) |
| `\nASSERT_EFI_ERROR (Status = %r)\n` + above `!(((RETURN_STATUS)…` | DebugLib.h:468 | ERROR line then ASSERT screen text (early DxeMain sites §2) |
| `AllocatePool: failed to allocate %ld bytes` | Pool.c:551 | DEBUG_ERROR, returns NULL — caller may deadloop/ASSERT elsewhere |
| `AllocatePoolPages: failed to allocate %d pages` | Page.c:2379 | DEBUG_ERROR, returns error |
| `ConvertPages: failed to find range %lx - %lx` / `covers multiple entries` | Page.c:688,699 | DEBUG_ERROR, `EFI_NOT_FOUND` |
| HOB-ver `The version number of the DXE Memory Protection Settings HOB is invalid!…` + corrupted-HOB hint | DxeMemoryProtectionHobLib.c:277-285→`ASSERT(FALSE)` | DEBUG_ERROR + `((BOOLEAN)(0==1))`; constructor at ProcessLibraryConstructorList (pre-`MemoryBaseAddress` INFO) — present in PE ✓ |
| `Invalid/Corrupted Memory Type Information HOB data` | MemoryBin.c:175,183 | WARN — **suppressed** FD10 mask; invisible, returns NULL |
| `No Memory Type Information HOB found, S4 resume will likely fail` | Gcd.c:2308 | WARN suppressed; non-fatal |
| `Error: Image at %11p start failed: %r` | Image.c:1902 | driver start fail, dispatch continues |
| HeapGuard both-guards text | HeapGuard.c:1696 | **ABSENT in PE** (string count 0) — dead/optimised, excluded |
| (blank hang) `CpuDeadLoop()` | DxeMain.c:600 post-BDS; DebugAssert w/o mask bit | no text — SecMain-type spin indistinguishable |

`Out of memory` string absent; `%r` renders `Out of Resources` for OOM.

## 4. Reachability vs modelled FD10 inputs

All §2 modelled-*unreachable* on FD10 HOBONE87 table (GAP529 §3,
HOBZERO): Page.c:2170/179 gates pre-assert every unaligned endpoint
before `:528/:529` can see it — so Page asserts are *earlier* screens
for same root cause. `CpuHob(2614)`, `HobType(2269)`, `DxeCoreHob(215)`,
`gHobList/HobStart` all guaranteed by PEI HOB construction
(HOBSRC: descriptor-only, PHIT present). `VectorInfo(492)`/
exception(474) need malformed vector HOB — FD10 vector HOB aligned
(DXESEQ/APRIORI CpuDxe#6, table present). `StackBase` needs
CpuStackGuard PCD+HOB missing/unaligned — not modelled this lane.
Residual live surface (same class as GAP529 §4): EnvDxe binary-only
driver mutating GCD/HOB state, or arbitrary corruption. None evidenced.

## 5. Ranked photo-match (if paraphrase wrong)

1. **`((BOOLEAN)(0==1))`** — `ASSERT(FALSE)` anywhere (Gcd.c:2357/2475
   overflow, Tpl.c:66/105 after FATAL line, MemProtSupport.c:1954/1971
   GCD-malformed, MemProtHob constructor). Photo likely
   misread as "some assert", Length invented. File(line) disambiguates.
2. **`!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)`** —
   `ASSERT_EFI_ERROR` DxeMain.c(259/265/283/291/298). Long text, "Status"
   easily paraphrased. Preceded by `ASSERT_EFI_ERROR (Status = %r)` line.
3. **Page.c(2171) merge-length expr** `((MergeGcdMapEntry.EndAddress -
   MergeGcdMapEntry.BaseAddress + 1) & 0xFFF) == 0` — contains
   "+ 1 … & 0xFFF", closest visual neighbour to `:529`; fires STEP1
   pre-notify. Or its sibling `(*PhysicalStart & 0xFFF) == 0` (528).
4. **`CpuHob != ((void *) 0)`** Gcd.c(2614) — silent priming stage;
   screen jump from GCD prints to assert with no `MemoryBaseAddress`.
5. **Deadloop-no-ASSERT**: FATAL Raise/RestoreTpl lines, or blank
   `CpuDeadLoop` — photo shows hang, no `ASSERT [DxeCore]` line at all.

Discriminator: read photo's `File.c(line):` + expr verbatim — 528 vs 529
vs Page.c(2171) vs `((BOOLEAN)(0==1))` are mutually exclusive verdicts.

## 6. Harness / seed / logs

- `scripts/test-dxeassert.py` stdlib-only: live FD10 sha/size, inner
  FFS=95, DxeCore 216112 B, PE census 1074/144/10/134(+3 decor),
  Length3 @PE offsets, 30 top-other literals @PE offsets, ASSERT/
  ASSERT_EFI_ERROR fmts, deadloop literals, HeapGuard-absent,
  `Out of memory` absent. PASS: `logs/phase-dxeassert-test.log` rc=0
  (re-run post-cleanup).
- Seed `--seed`: flip `>`→`<` in `Length >= MinimalMemorySizeNeeded`
  hit (blob 0x1dbc4) in tmp FD copy, recompress+splice →
  FAIL rc=1: `logs/phase-dxeassert-seed.log`.
- Raw census/disasm logs: `logs/phase-dxeassert-*.log` (census2,
  immediates, immediates2, linecheck, deadloop-* , srcmap-raw).
- Cleanup: `tmp/phase-dxeassert/` removed after (§6 logs kept).
