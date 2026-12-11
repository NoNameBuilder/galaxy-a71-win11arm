# PAGEASSERT-AUDIT — `:528` PhysicalStart + Page.c merge asserts reachability (FD10, SM-A715F SM7150)

Host-only static audit. No device ops, no Mu edits, no git. Sources
snapshot-first: Basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
(`MemoryProtectionSupport.c`, `Mem/Page.c`, `Gcd/Gcd.c`, `Image/Image.c`,
`ImagePropertiesRecordLib.c`); FD10 descriptor table (89) from
HOBZERO/GAP529/MEMPROT3 (snapshot `MemoryMapLib.c` asserted == embedded by
harness); FD10 binary `out/SILICIUM_UEFI-windows10.fd` DxeCore/AP1–AP6 PE32
headers + assert strings (FD11 PE verified byte-identical strings/offsets
this lane). Prior lanes read: DXEASSERT (top non-Length candidate `:528`,
Page.c merge paraphrase), GAP529 (`:528/:529` neighbourhood, STEP1 claim),
MEMPROT3 (split sites aligned verdicts), CPUDXE (EFI map construction:
GCD + gap-fill + image splits merged by attribute). Fresh:
`scripts/test-pageassert.py` 122 checks PASS rc=0, `--seed` FAIL rc=1 (§5).

## Verdict

- **`:528` (`*PhysicalStart & 0xFFF`) unreachable on FD10 — NO.** Every
  `*PhysicalStart` operand is an aligned endpoint or an aligned endpoint
  minus the callee's own aligned `RemainingLength` (§1). No modelled FD10
  entry can be the blamed start: GCD[0]=0 and the tail envelope are
  structural, EFI endpoints pass drop/assert/PageAlign gates or the
  earlier Page.c GCD flush, image-split starts are measured page-aligned
  *and* run after this call (STEP 12), RuntimeData HOB starts are aligned.
- **Page.c(2171) (and twins `:2170/:2212/:2245`) unreachable on FD10 — NO.**
  The asserts guard conversion of an accumulated **GCD run** (Reserved /
  runtime-MMIO / Persistent / Unaccepted) to an EFI descriptor by
  truncating `RShiftU64(End-Base+1, 12)`. They are not a parent/child
  length recompute and not inside `MergeMemoryMapDescriptor` (which has
  no ASSERT). Every FD10 GCD boundary comes from the aligned endpoint
  set or page-granular allocator splits (§2), so base and inclusive
  length are page-aligned for any merged run.
- **If a photo shows either, no specific FD10 image/entry can be blamed**
  — none is unaligned in the model. The only evidenced-capable producer
  left is the binary-only AP2 EnvDxe (public `AddMemorySpace` raw-GCD
  path) or arbitrary corruption; neither names an entry (§4). The two
  screens are mutually exclusive by `File(line)` and by STEP order:
  Page.c(217x) fires in STEP 1/9 `CoreGetMemoryMap`, `:528` only later
  in STEP 3/10 `FillInMemoryMap`.

## 1. `:528` exact code, operand sources, FD10 values

Callee `GetOverlappingMemorySpaceRegion`
(`MemoryProtectionSupport.c:507-557`), successor/predecessor lines verbatim:

```c
520:   if ((MemorySpaceMap == NULL) || (Type == NULL) ||
521:       (Length == NULL) || (NumberOfDescriptors == NULL) ||
522:       (PhysicalStart == NULL))
523:   {
524:     return 0;
525:   }
526:
527:   // Ensure the PhysicalStart is page aligned
528:   ASSERT ((*PhysicalStart & EFI_PAGE_MASK) == 0);
529:   ASSERT ((*Length & EFI_PAGE_MASK) == 0);
530:   AlignedPhysicalStart = ALIGN_VALUE (*PhysicalStart, EFI_PAGE_SIZE);
531:   AlignedLength        = ALIGN_VALUE (*Length, EFI_PAGE_SIZE);
532:   PhysicalEnd          = AlignedPhysicalStart + AlignedLength;
539:     MapEntryStart = ALIGN_VALUE (MapEntryStart, EFI_PAGE_SIZE);
540:     MapEntryEnd   = ALIGN_VALUE (MapEntryEnd, EFI_PAGE_SIZE);
550:         return PhysicalEnd - MapEntryEnd;
```

Return `RemainingLength` (`:550`, else 0) is a difference of two
`ALIGN_VALUE(..., EFI_PAGE_SIZE)` quantities (`:530-532`, `:539-540`)
⇒ always aligned. Sole caller `FillInMemoryMap` (`:592-754`), three
sites; each `do…while (RemainingLength > 0)` loop re-enters with
`start = endpoint − RemainingLength`:

| Site | `*PhysicalStart` (arg line) | First-iteration value | Later iterations |
|---|---|---|---|
| Leading `:650` | `&StartOfAddressSpace` (`:653`) | `MemorySpaceMap[0].BaseAddress` (`:640`) = GCD[0].Base = **0** (template `Gcd.c:49-56`; bottom pad preserves base `Gcd.c:465-471`) | `MemoryMapCurrent->PhysicalStart − RemainingLength` (`:672`) |
| Middle `:685` | `&LastEntryEnd` (`:688`) | prev EFI `PhysicalStart + (NumberOfPages<<12)` (`:678`) | `NextEntryStart − RemainingLength` (`:706`), `NextEntryStart` = next EFI `PhysicalStart` (`:679`) |
| Tail `:721` | `&LastEntryEnd` (`:724`) | last EFI `PhysicalStart + (NumberOfPages<<12)` (`:714-715`) | `EndOfAddressSpace − RemainingLength` (`:742`); envelope `MemorySpaceMap[count-1].Base+Length` (`:641-642`) = `2^SizeOfMemorySpace` (template end `Gcd.c:2630`, top pad preserves `Gcd.c:474-480`) ⇒ aligned for any bits ≥ 12 |

So `:528` on iteration ≥2 is aligned iff the subtracted endpoint (EFI
start / envelope end) is; on iteration 1 iff the first-iteration start
above is. GAP529 §1's algebra for `:529` extends directly: an unaligned
start fires `:528` before `:529` on the same call, whatever the length.

**FD10 recompute (harness):** all 89 descriptor bases, sizes and
end-exclusives are 4K-aligned; `gcd(bases, sizes, ends) == 0x1000`
exactly (min alignment is 4K, not 8K — e.g. the fourteen `0x1000`-size
entries); every endpoint-pair difference is aligned; max end
`0x1FCB00000`. EFI-map endpoints reaching FillIn come only from
STEP 1/9 `CoreGetMemoryMap` routes, each gated: `gMemoryMap` entries
(created via `CoreAddRange` assert-aligned start `Page.c:179`,
`CoreAddMemoryDescriptor` silent drop of unaligned starts `:580-582`,
`CoreConvertPagesEx` assert+reject `:662/:667`; EFI form
`PhysicalStart=Entry->Start`, pages=`EFI_SIZE_TO_PAGES(End-Start+1)`
`:1954-1956` ⇒ end-exclusive `start+pages<<12` aligned even if the
stored `Entry->End` last-byte were not); bin splits at `BinStart` /
`BinEnd+1` (`Page.c:2057/:2087/:2127`, bins page-granular,
`MemoryBin.c:490-532`); GCD-converted Reserved/MMIO/Persistent/
Unaccepted entries — gated by §2's asserts in the same
`CoreGetMemoryMap` call *before* FillIn. **Unaligned-start sources
adjudicated:**

- **Image-split start (PE BaseOfCode / section VA): not an input to
  this call.** STEP 12 `SplitTable` (`:1513-1519`) runs after STEP 10
  FillIn (`:1473-1483`) in `GetMemoryMapWithPopulatedAccessAttributes`
  (harness STEP-order check 1<3<9<10<12). Measured FD10 PE32 anyway —
  every section VA 4K-aligned, every code-section VA
  SectionAlignment-aligned, `ALIGN(VirtualSize, SA)` page-aligned:
  DxeCore SA `0x1000` BaseOfCode `0x2000` (first code VA = BaseOfCode in
  all seven images); PcdDxe `0x1000/0x2000`; EnvDxe `0x1000/0x1000`;
  ReportStatusCodeRouter / StatusCodeHandler / RuntimeDxe `0x10000`;
  ArmCpuDxe `0x1000/0x2000`. Loader: `ImageBasePage` from
  `CoreAllocatePages` pages (`Image.c:693,716-741`), then
  `ImageAddress = align_up(ImageAddress, SectionAlignment)`
  (`Image.c:777-781`); `CodeSegmentBase = ImageBase + VA`
  (`ImagePropertiesRecordLib.c:1134`), `CodeSegmentSize =
  ALIGN_VALUE(VirtualSize, SectionAlignment)` (`:1137`), `ImageSize`
  page-aligned (`:1161`). A SplitTable record start
  (`ImagePropertiesRecordLib.c:250`) is therefore SA-aligned hence
  page-aligned on FD10 — and STEP 12 output never re-enters `:685`.
- **RuntimeData HOB starts:** allocation HOBs emit for SYS_MEM or
  RtData descriptors only (HOBZERO §2); the three RtData descriptors
  `DBI Dump 0x9FFD0000+0x27000`, `Log Buffer 0x9FFF7000+0x8000`,
  `Info Blk 0x9FFFF000+0x1000` are aligned. Unaligned alloc-HOB bases
  would be dropped at `Page.c:580` and unaligned sizes floored at
  `Gcd.c:2788` (`RShiftU64(Length,12)` pages) — the MEMPROT3 seeded
  DXE Heap variant (`0x9A917800 → end 0x9BC00800`, harness `--seed`
  reproduces) fires **neither** `:528` nor §2.
- Minor concrete correction to MEMPROT3 §1: its leading example
  `0x100000` is the descriptor-table minimum (GCC CLK CTL, AddDev/
  MMAP_IO resource-only — no alloc HOB, GCD MMIO with `Attributes=0`,
  §2), not necessarily EFI[0]. The leading verdict is unaffected:
  StartOfAddressSpace=0 and every EFI endpoint is aligned.

**Verdict `:528`: NO (modelled-unreachable on FD10).**

## 2. Page.c:2170/2171/2212/2245 — GCD-run conversion asserts

Exact block (first of three identical twins), predecessor comment and
condition included:

```c
2152:       if ((MergeGcdMapEntry.Capabilities == GcdMapEntry->Capabilities) &&
2153:           (MergeGcdMapEntry.Attributes == GcdMapEntry->Attributes) &&
2154:           (MergeGcdMapEntry.GcdMemoryType == GcdMapEntry->GcdMemoryType) &&
2155:           (MergeGcdMapEntry.GcdIoType == GcdMapEntry->GcdIoType))
2156:       {
2157:         MergeGcdMapEntry.EndAddress = GcdMapEntry->EndAddress;
2158:         continue;
2159:       }
2162:     if ((MergeGcdMapEntry.GcdMemoryType == EfiGcdMemoryTypeReserved) ||
2163:         ((MergeGcdMapEntry.GcdMemoryType == EfiGcdMemoryTypeMemoryMappedIo) &&
2164:          ((MergeGcdMapEntry.Attributes & EFI_MEMORY_RUNTIME) == EFI_MEMORY_RUNTIME)))
2165:     {
2166:       //
2167:       // Page Align GCD range is required. When it is converted to EFI_MEMORY_DESCRIPTOR,
2168:       // it will be recorded as page PhysicalStart and NumberOfPages.
2169:       //
2170:       ASSERT ((MergeGcdMapEntry.BaseAddress & EFI_PAGE_MASK) == 0);
2171:       ASSERT (((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & EFI_PAGE_MASK) == 0);
2176:       MemoryMap->PhysicalStart = MergeGcdMapEntry.BaseAddress;
2178:       MemoryMap->NumberOfPages = RShiftU64 ((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1), EFI_PAGE_SHIFT);
```

Twins: Persistent `:2207-2223` (asserts `:2212/:2213`, conversion
`:2218-2220`), Unaccepted `:2240-2257` (asserts `:2245/:2246`,
conversion `:2251-2253`). Semantics, correcting the "merge asserts"
paraphrase:

- **Accumulator, not parent/child.** `MergeGcdMapEntry` starts zeroed
  (`:2143`, type NonExistent ⇒ first flush is a no-op). Each GCD list
  entry either extends the run (`EndAddress = entry.EndAddress`,
  `:2157`) when Capabilities/Attributes/GcdMemoryType/GcdIoType all
  match, or flushes the accumulated run through the type branches
  above, then `CopyMem(&MergeGcdMapEntry, GcdMapEntry, …)` (`:2285`)
  seeds the next run; sentinel head flushes and breaks (`:2274-2278`).
  `(EndAddress − BaseAddress + 1)` is the run's inclusive byte length:
  for a single entry exactly its GCD `Length` (`End = Base+Length−1`);
  for a run, the sum of the (contiguous — the GCD list always
  partitions `[0, 2^bits)`, splits pad in place `Gcd.c:465-480`)
  entry lengths. The asserts exist because conversion *truncates*
  (`RShiftU64(...,12)` `:2178`): without them an unaligned base/length
  would silently lose the tail bytes-to-page-boundary.
- **Not the EFI merge.** `MergeMemoryMapDescriptor` (`Page.c:1626-1690`,
  called at `:1959/:2196/:2229/:2263`) merges the converted descriptor
  into the EFI array by adjacency (`+pages<<12`, `:1653/:1668`) and
  `NumberOfPages +=` (`:1657/:1674`) — harness-verified ASSERT-free.
  Likewise CPUDXE's later `MergeMemoryMapByAttribute`
  (`MemoryProtectionSupport.c:1711`, after STEP 12) has no alignment
  assert; its apply loop even skips unaligned starts silently (`:1758`).
- **Caller/STEP1 path (GAP529 claim verified, refined).** CpuDxe install
  (`CpuDxe.c:433`, CPUDXE §4) synchronously notifies →
  `InitializePageAttributesForMemoryProtectionPolicy` (`:1700`) →
  STEP 1 `CoreGetMemoryMap` size query (`:1263`; returns
  `EFI_BUFFER_TOO_SMALL` at `Page.c:1935` *before* any assert — the
  asserts can only fire on the filled call `:1281`, and again at
  STEP 9 `:1457`) → STEP 2 GCD snapshot (`:1307`) → STEP 3 FillIn.
  So Page.c(217x) *precedes* `:528/:529` in the same notify, but it is
  inside the notify (STEP 1), not pre-notify (DXEASSERT §2 wording).

**Boundary sources for flushed GCD runs, FD10:** GCD boundaries are
born only at (a) the template `[0, 2^bits)`; (b) resource-HOB priming
raw `CoreInternalAddMemorySpace(type, PhysicalStart, ResourceLength)`
(`Gcd.c:2724-2729`) — 87 resource HOBs = 89 descriptors minus the two
NoHob MMIO entries, all endpoints aligned (§1 recompute; the four
stock MMIO overlap pairs, HOBZERO §1, are aligned on both sides);
(c) allocation-HOB GCD splits at raw `MemoryBaseAddress/MemoryLength`
(`Gcd.c:2772-2776`, 19 alloc HOBs, descriptor subset — inside SYS_MEM
ranges, aligned); (d) DxeCore bin (`PageAlignAddress/Length`
`Gcd.c:2386/2391`, allocated `:2751-2755` from the PageAlign'd bin —
raw PE `DxeCoreImageLength` (`Image.c:229`) never becomes a GCD
boundary); (e) FV-HOB MMIO allocate (`Gcd.c:2813-2817`, FV
`0x9FC00000`, length `0x300000` in both FDs — aligned; and MMIO,
see below); (f) pre-notify `AllocatePages`/pool/loader splits
(page-granular, SystemMemory entries only — never flushed by these
branches) and `SetMemorySpaceAttributes` splits at page-aligned
overlap endpoints (RuntimeDxe AP5; CpuDxe's own `SyncCacheConfig`
TT-run attribute writes happen *after* install returns, CPUDXE §4,
47 aligned runs §2 — after this STEP 1 instance regardless).
By induction every GCD entry base/end+1 is in the aligned set ∪
page-granular splits, hence aligned; any merged run's base and
inclusive length are aligned. Branch populations on FD10:
**Reserved** — the 22 MEM_RES resource descriptors (lowest run:
`AOP CMD DB 0x85F20000+0x20000`, aligned); **runtime-MMIO** — primed
MMIO entries carry `Attributes=0` (ADD op sets type+Capabilities only,
`Gcd.c:966-972`; the resource→capability table `Gcd.c:81-99` has no
Runtime row) and no AP1–AP5 source driver sets RUNTIME on MMIO, so no
modelled run flushes here; **Persistent** — needs a PERSISTABLE
resource attribute (`Gcd.c:2686-2688`), none in FD10 descriptor attrs
(HOBZERO §4); **Unaccepted** — no UNACCEPTED resource descriptors.
Gap-fill ends are *not* a Page.c input: FillIn output lives only in
the local populated array, never inserted into the GCD list; the
STEP 9 refetch re-reads the live GCD list whose only new boundaries
since STEP 1 are STEP 3–9 pool allocations (page splits). Public
`AddMemorySpace` (`Gcd.c:1508-1519`, installed `DxeMain.c:103`) is
the one raw-GCD producer that bypasses PageAlign on the GCD side for
Reserved/MMIO/System (EFI side PageAligned only for System,
`:1521-1541`) — the four source AP1–AP5 drivers contain no
`AddMemorySpace` (GAP529 §4 grep); EnvDxe is binary-only (§4).

**Verdict Page.c:2171 (2170/2212/2245 twins): NO
(modelled-unreachable on FD10). No FD10 entry end is unaligned, so no
merge-length mismatch can be produced.**

## 3. Screen texts exact + predecessor lines

Format `ASSERT [DxeCore] %a(%d): %a`; built expressions substitute
`EFI_PAGE_MASK`→`0xFFF`. Both FD10 and FD11 DxeCore PE32 contain each
string exactly once (harness offsets, FD10 file):

| Screen | Source | PE offset | Predecessor source lines |
|---|---|---|---|
| `ASSERT [DxeCore] MemoryProtectionSupport.c(528): (*PhysicalStart & 0xFFF) == 0` | `MemoryProtectionSupport.c:528` (above) | `0x1dd80` | `:527` `// Ensure the PhysicalStart is page aligned`; NULL-guard return `:520-525` (no output) |
| `ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0` (sibling discriminator) | `:529` | `0x1dde8` | `:528` itself |
| `ASSERT [DxeCore] Page.c(2170): (MergeGcdMapEntry.BaseAddress & 0xFFF) == 0` | `Page.c:2170` (§2) | `0x1ddb8` | comment `:2166-2169` + condition `:2162-2165` |
| `ASSERT [DxeCore] Page.c(2171): ((MergeGcdMapEntry.EndAddress - MergeGcdMapEntry.BaseAddress + 1) & 0xFFF) == 0` | `Page.c:2171` | `0x21260` | `:2170` |
| same expressions at `(2212)/(2213)`, `(2245)/(2246)` | Persistent / Unaccepted twins | strings shared (dedup) | `:2209-2211` / `:2242-2244` comments |

Neither callee emits a DEBUG line before its assert (NULL guard
returns silently; `CoreGetMemoryMap` prints nothing on this path at
FD10's ERROR+INFO mask), so a photo jumps straight to the ASSERT line
— the file/line/expr triple is the whole discriminator.

## 4. Verdicts + blamed entry (if photo shows either)

- **`:528` — NO.** Blamed value per site: leading ⇒ GCD[0].Base (0,
  structural) or EFI[0].start; middle ⇒ an EFI end-exclusive/next
  start; tail ⇒ last EFI end-exclusive or the `2^bits` envelope
  (structural). **No FD10 entry qualifies**: all endpoints aligned
  (§1), RtData trio aligned, AP1–AP5/DxeCore image splits measured
  aligned and STEP 12 (after), seeded DXE Heap floors/drops. A `:528`
  photo therefore cannot be blamed on a named FD10 descriptor/image;
  it would require live GCD/EFI state outside every §1 gate.
- **Page.c(2171) — NO.** Blamed value: the first flushed GCD run in
  ascending list order whose inclusive length is unaligned (for
  `:2170`, whose base is). Modelled first Reserved flush
  `AOP CMD DB 0x85F20000+0x20000` is aligned and exonerated;
  Persistent/Unaccepted/runtime-MMIO runs are absent on FD10 (§2).
  **No FD10 entry qualifies.**
- **Sole residual hole (both):** AP2 EnvDxe is binary-only (GAP529 §4:
  no GCD/MemorySpace strings — weak negative). Via the boot-service
  `AddMemorySpace` raw path (`Gcd.c:1519`) it is the only evidenced-
  capable producer of an unaligned Reserved GCD run (→ Page.c(2170/
  2171) at STEP 1, which would mask any later `:528`), or of direct
  gMemoryMap corruption (→ `:528`). No positive evidence; no specific
  entry/image can be named from static FD10 inputs. DXEASSERT's
  "DxeCore + Length" paraphrase is thus wrong in both readings: a
  `:528` photo has no Length in it, and a Page.c(2171) photo is a
  GCD-run conversion assert in STEP 1, not a FillIn Length assert.

## 5. Harness / seed / logs / cleanup

- `scripts/test-pageassert.py` — stdlib only. Live-feed exact-line
  tokens (§1/§2 sites, STEP order, ASSERT-free EFI merge, gates,
  loader/IPRLib tokens) + embedded 89-descriptor recompute (alignment,
  gcd == `0x1000`, endpoint-pair algebra, RtData trio, first Reserved
  run, max end) + FD10 binary checks (4 assert strings @PE offsets;
  7 PE headers live-computed: SA/BaseOfCode/SizeOfImage/nsec/ncode,
  all section/code VAs and aligned code sizes). **122 PASS rc=0:**
  `logs/phase-pageassert-test.log`.
- Seed `--seed`: literal tmp table
  `tmp/phase-pageassert/seed/MemoryMapLib.c` with DXE Heap base
  `+0x800`, re-parsed → FAIL rc=1 (`logs/phase-pageassert-seed.log`:
  bases/endpoints/min-alignment `0x800`/pair algebra). Equivalent
  `--unalign-boundary "DXE Heap"` → FAIL rc=1
  (`logs/phase-pageassert-seed2.log`).
- PE extraction summary: `logs/phase-pageassert-pe-summary.log`.
- Cleanup: `tmp/phase-pageassert/` removed at lane end; harness
  re-run PASS post-cleanup (`logs/phase-pageassert-harness-postclean.log`,
  `logs/phase-pageassert-cleanup.log`).
