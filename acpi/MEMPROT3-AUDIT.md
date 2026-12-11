# MEMPROT3-AUDIT — `FillInMemoryMap` gap sites `:650/:685/:721` concrete trace (FD10, SM-A715F SM7150)

Host-only static audit. No device ops, no git ops. Basecore snapshot
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c` (cited as
snapshot); FD10 descriptor table from `acpi/HOBZERO-AUDIT.md` /
`scripts/test-memprot.py` embedded 89 (snapshot `MemoryMapLib.c` asserted
== embedded by harness). Prior lane: `acpi/MEMPROT-AUDIT.md` §6 (MEMPROT2:
gap ranking 1 middle `:685`, 2 tail `:721`, 3 leading `:650`).
`acpi/CPUDXE-AUDIT.md` is **absent at snapshot** (verified not present;
harness prints NOTE) — ArmCpuDxe side below is direct source read-only,
CPUDXE sibling owns that audit. `acpi/DXEPOST-AUDIT.md` cited for AP6
dispatch identity only.

## Verdict

**ALL THREE SITES REFUTED for FD10 — no confirmed gap.** Every
first-iteration `*Length` is a difference of two page-aligned endpoints,
and the EFI/GCD endpoints are not merely modelled aligned (MEMPROT §3):
four independent DxeCore constructions enforce page alignment in code
before `FillInMemoryMap` runs (§2), interior GCD splits are absorbed by
the callee's `ALIGN_VALUE` (`:539-540`) and can never reach `*Length`
on iteration ≥2 (§3), and ArmCpuDxe attribute boundaries are not
`FillInMemoryMap` inputs in this call at all (§4). §6 ranking order is
retained as a hypothetical-exposure ranking only; no fix spec is
triggered (standing contingency sketch in §5).

## 1. Per-site formulas (`MemoryProtectionSupport.c` exact)

Callee `GetOverlappingMemorySpaceRegion` (`:507-557`): asserts
`*PhysicalStart` (`:528`) and `*Length` (`:529`) page-aligned **before**
rounding both up (`:530-532`) and aligning each GCD entry (`:539-540`);
returns `PhysicalEnd - MapEntryEnd` (`:550`) or 0. Only caller is
`FillInMemoryMap` (`:592-754`), called twice (STEP 3 `:1320-1330`
DetermineSize, STEP 10 `:1473-1483`) with identical expressions — `:529`
fires on STEP 3 first. Envelope unclamped (`:640-642`):
`StartOfAddressSpace = MemorySpaceMap[0].BaseAddress`;
`EndOfAddressSpace = MemorySpaceMap[count-1].BaseAddress + .Length`.
Maps sorted at `:633-634` (GCD sort passes descriptor *count* as byte
size — window ~1 entry; harmless, GCD list order is base-sorted,
`Gcd.c:454` insert + `:1806-1811` list-order copy).

| Site | `*PhysicalStart` arg | `*Length` formula (exact, line) | Advance |
|---|---|---|---|
| Leading `:650` (expr `:649`) | `&StartOfAddressSpace` (`:653`) = GCD[0].Base | `MemoryMapCurrent->PhysicalStart - StartOfAddressSpace` | `Start = firstEFIStart - Remaining` (`:672`) |
| Middle `:685` (expr `:684`) | `&LastEntryEnd` (`:688`) | `NextEntryStart - LastEntryEnd`; first iter `LastEntryEnd = prev.PhysicalStart + (prev.NumberOfPages<<12)` (`:678`), `NextEntryStart = next->PhysicalStart` (`:679`) | `LastEntryEnd = NextEntryStart - Remaining` (`:706`) |
| Tail `:721` (expr `:720`) | `&LastEntryEnd` (`:724`); set at `:714-715` = lastEFI.PhysicalStart + pages<<12 | `EndOfAddressSpace - LastEntryEnd` | `LastEntryEnd = EndOfAddressSpace - Remaining` (`:742`) |

FD10-concrete aligned values (harness recompute): GCD[0].Base = **0**
(template `Gcd.c:49-56` Base 0; splits preserve bottom entry base,
`Gcd.c:465-471`; FD10 lowest HOB base `0x100000` GCC CLK CTL, so
GCD[0]=NonExistent `[0,0x100000)`); first-EFI start modelled
`0x100000` (leading Length `0x100000`); middle example GCC CLK CTL end
`0x1B0000` → SECURITY CONTROL `0x780000`, gap `0x5D0000`; tail
`EndOfAddressSpace = 1<<SizeOfMemorySpace` (initial entry end
`(1<<bits)-1`, `Gcd.c:2630`; top entry end preserved through splits,
`Gcd.c:474-480`), minus max EFI end `0x1FCB00000` — aligned for any
bits ≥12 (FD10 bits from `ArmGetPhysicalAddressBits()` runtime CPU id,
`Sec/Sec.c:124`; exact value irrelevant). All 89 descriptor bases/sizes
4K-aligned, min size `0x1000` (HOBZERO §1).

## 2. Why EFI endpoints are aligned in FD10 (code guards, not just model)

`CoreGetMemoryMap` (`Mem/Page.c:1844`, STEP 1/9) builds every EFI
descriptor by one of four routes; each route forces aligned
`PhysicalStart` and `PhysicalStart + pages<<12`:

| Route | Construction | Guard |
|---|---|---|
| `gMemoryMap` → EFI (`Page.c:1954-1956`) | `PhysicalStart=Entry->Start`, `pages=ceil((End-Start+1)/0x1000)` | Entries created only via `CoreAddMemoryDescriptor` (silently **drops** unaligned Start, `:580-582`; End=`Start+pages<<12-1` `:589`), `CoreConvertRange` clips (`CoreConvertPagesEx` asserts aligned Start `:662`, rejects unaligned `:667`), or `CoreAddRange` (asserts aligned `:179`) |
| Reserved / runtime-MMIO / Persistent / Unaccepted GCD → EFI (`Page.c:2170-2178`, twins `:2212`, `:2245`) | `PhysicalStart=GCD.Base`, `pages=(End-Base+1)>>12` | **ASSERT base+size page-aligned** in STEP 1 — an unaligned GCD Reserved entry fires here, *before* FillIn, not at `:529` |
| Special memory-type bins (`Page.c:2035,2057-58,2065,2087`) | splits Conventional at `BinStart` / `BinEnd+1` | Bins carved from `AllocateAlignedPages` (`Mem/MemoryBin.c:490`, bases `:528`) — page-granular by construction |
| SystemMemory Conventional (`Gcd.c:2837-2838,2898-2899`; alloc-HOB `Gcd.c:2785-2789`) | `PageAlignAddress`/`PageAlignLength`; alloc-HOB pages=`Length>>12` | FD10 descriptors all aligned; hypothetical unaligned alloc length is **floored** (numeric demo §3) |

Allocations between the descriptor model and notify time (DxeCore init
+ AP1–AP5 per DXEPOST) go through `AllocatePages`/loader paging
(`Image.c:693` `SIZE_TO_PAGES` + `CoreAllocatePages`) — page-granular
by the same guards. A vendor AP driver can only reach unaligned GCD
via `AddMemorySpace(Reserved/MMIO, raw)` (`Gcd.c:2724-2729` priming is
raw), which then trips the STEP-1 `:2170` assert — a different photo.

## 3. Middle `:685` deep-dive: interior split boundaries

**Iteration ≥2 cannot fire `:529`.** `Length₂ = NextEntryStart −
LastEntryEnd₂` where `LastEntryEnd₂ = NextEntryStart − Remaining₁`, so
`Length₂ = Remaining₁`; `Remaining₁ = PhysicalEnd − MapEntryEnd` with
`PhysicalEnd = align_up(start)+align_up(len)` (`:530-532`) and
`MapEntryEnd = align_up(GCD Base+Length)` (`:540`) — aligned by
construction even if the interior GCD entry end is unaligned. Next
`*PhysicalStart` is aligned iff `NextEntryStart` (EFI endpoint, §2) is.
Interior GCD boundaries in FD10: descriptor/HOB splits (all aligned),
DxeCore bin (`PageAlignLength` floored, `Gcd.c:2391`), alloc-HOB GCD
splits (raw length, `Gcd.c:2772` — FD10 aligned; EFI side floored per
§2), FV HOB (`Gcd.c:2817` raw length, interior MMIO, callee-only).
None reaches first-iteration `*Length`.

Candidate boundary sources named in the task, adjudicated:

- **XP image ranges** — STEP 12 `SplitTable` (`:1513`) runs *after*
  STEP 10 FillIn (`:1473`); its output never re-enters `:685` in this
  call. Alignment secondary: PE code-segment size is
  `ALIGN_VALUE(VirtualSize, SectionAlignment)`
  (`ImagePropertiesRecordLib.c:1137`), ImageSize page-rounded
  (`:1161`), split points page-rounded (`:239-259`).
- **DxeCore image end from PE sections** — raw `DxeCoreImageLength`
  (`Image.c:229-232`) never becomes an EFI endpoint: allocation is
  `SIZE_TO_PAGES(length)` pages at a GCD-allocated aligned base
  (`Gcd.c:2751`); EFI end = base+pages<<12. AP1–AP5 loaders identical
  (`Image.c:693,779-780`).
- **Stack / HOB ranges** — stack-guard HOB search (`:1715-1741`) runs
  after `GetMemoryMapWithPopulatedAccessAttributes` returns (`:1700`),
  own assert `:1732`; FD10 `UEFI Stack` `0x9FF90000+0x40000` aligned.
  HOB-list relocation is a pool allocation inside page-aligned
  Conventional pages (`Gcd.c:2881,2898-2903`) — pool-internal splits
  are not EFI endpoints.
- **Seeded numeric (would-be gap, blocked twice in firmware):** DXE
  Heap base `0x9A917800` → end `0x9BC00800`; gap to Display Reserved
  `0x9C000000` = `0x3FF800` (`&0xFFF=0x800`, fires `:529` *if* raw).
  Firmware barriers: unaligned alloc-HOB base dropped at
  `Page.c:580`; unaligned alloc-HOB *size* `0x12E9800` floored to end
  `0x9BC00000` at `Gcd.c:2788` (harness demo check).

## 4. ArmCpuDxe side (CPUDXE-AUDIT.md absent — direct source)

`CpuDxeInitialize` (`ArmPkg/Drivers/CpuDxe/CpuDxe.c:403`):
`InitializeExceptions` (`:413`), `InitializeDma` (`:415`),
policy-gated `RemapUnusedMemoryNx` (`:427-429`, early-return on zero
policy `:319-322`), then CpuArch install (`:433-440`) which
synchronously signals the MemProt notify → STEP 3/10 FillIn consumes
the STEP 2 GCD snapshot (`:1307`) + STEP 1/9 EFI map. `SyncCacheConfig`
(`:467`) and the `CpuMmuCommon.c` GCD-attribute path (sub-page reject
`:105`, `SetGcdMemorySpaceAttributes:80`) run *after* the `:529`
window; STEP 18 attribute application (`:1599`) is downstream of both
FillIns. **No ArmCpuDxe-produced attribute boundary is a FillIn input
in this call.** Deeper ArmCpuDxe audit remains CPUDXE-lane scope.

## 5. Adjudication of MEMPROT2 §6 + ranking update

| §6 rank/site | Claim | Verdict | Saving assumption/guard |
|---|---|---|---|
| 1 — Middle `:685` | Live EFI map incl. AP1–AP5 allocations outside descriptor model; largest surface | **Refuted** (exposure ranking retained) | AP allocations/descriptors all pass §2 guards (drop/assert/reject/page-align/floor); no FD10 producer bypasses them |
| 2 — Tail `:721` | Single unclamped envelope; rests on tail=NonExistent + list order (sort quirk) | **Refuted, stronger than §6** | Structural: template end `(1<<bits)-1` preserved (`Gcd.c:2630,474-480`), list-order copy (`:1806-1811`); sort quirk harmless. Iter-2 would trip `:528` sibling, as §6 noted |
| 3 — Leading `:650` | GCD[0] modelled 0; skipped if first EFI start 0 | **Refuted** | Structural base 0 (template + bottom-preserve); FD10 min base `0x100000`; skip at `:647` |

**Ranking update: order unchanged (1 middle, 2 tail, 3 leading) as
hypothetical exposure only; confidence changed** — all three require
live GCD/EFI state diverging from both the FD10 model *and* the §2
code guards. Photo discriminators if `:529` ever appears live:
`Page.c:2170` (STEP 1, earlier — unaligned GCD Reserved) vs
`:529` first-iteration (unaligned EFI endpoint/envelope) vs `:528` on
iteration 2 (unaligned gapEnd with aligned Remaining).

**Fix spec: NOT triggered** (no confirmed gap). Standing contingency
for the GCD lane only, if a device photo contradicts the FD10 model
(spec only, no patch here): floor the envelope after `:640-642` —
`StartOfAddressSpace` align-up, `EndOfAddressSpace &= ~EFI_PAGE_MASK`
with `End<Start ⇒ End=Start` guard — covering leading+tail; optionally
floor middle endpoints at `:678-679`. MEMPROT §3 fix #1, unchanged.

## 6. Harness / seeds / logs

- `scripts/test-memprot3.py` — stdlib, writes nothing. Live-source
  tokens + exact line checks (`:528/:529`, gaps `:649/:684/:720`, calls
  `:650/:685/:721`, envelope/advance/callee lines, STEP-ordering,
  Page/Gcd/Image/IPRLib/MemoryBin/CpuDxe/CpuMmuCommon guards; embedded
  fallback labelled per file) + numeric recompute from the embedded
  89-entry FD10 table (snapshot asserted == embedded when present):
  per-site aligned examples, all endpoint diffs, iter2+ invariant,
  alloc-HOB floor demo. CPUDXE absence = NOTE, not failure.
- PASS post-cleanup: `logs/phase-memprot3-test.log` (rc=0) and
  `logs/phase-memprot3-harness-postclean.log` (rc=0 after scratch removal).
- Seed FAIL rc=1: tmp copy `MemoryMapLib.c` with DXE Heap base
  `0x9A917000→0x9A917800` via `--memmap-c`
  (`logs/phase-memprot3-seed.log`: base alignment + endpoint-diff
  failures incl. `0x9BC00800`); in-memory equivalent
  `--unalign-boundary "DXE Heap"`.
- Cleanup: `logs/phase-memprot3-cleanup.log` (scratch removed, harness
  re-run PASS).
