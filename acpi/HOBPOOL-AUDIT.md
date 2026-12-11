# HOBPOOL-AUDIT — SEC HOB pool capacity vs FD2→FD10 descriptor growth

Host-only static. No device ops, no Mu edits, no git. Scratch only
`tmp/phase-hobpool/` (deleted at end). Logs `logs/phase-hobpool-*.log`.
Sources snapshot-first (`tmp/phase-fd10/uefi/...` preferred; verified
byte-identical to live `/home/signalss/a71/uefi/...` for Sec.c,
MemoryInitPei.c, PrePiHobLib/Hob.c, PiHob.h, PlatformPei.c — only
MemoryMapLib.c differs: snapshot = FD10 89 desc, live = pristine FD2
71 desc). Prior lanes cited: HOBSRC (descriptor-only construction),
SECPHIT (PHIT/fixed-HOB model), GCD (Minimal/topdown model), R08TRACE
(+144 B), R0911TRACE (71→89), R1214TRACE (R12 splits), HANGSYNTH LH-b
(joint shrink/fragmentation unmodelled), SECMAIN (post-heap branches).

## Verdict

**No HOB-pool overflow, shrink, or wrap risk on FD10.** There is no
separate pool PCD/constant: the pool *is* the `DXE Heap` descriptor
segment. FD2→FD10 it shrinks `0x4500000 → 0x12E9000` (−`0x3217000`)
while bottom-up HOB-list demand grows only **+1104 B** (`0x11C8 →
0x1618`, 0.03% of the FD10 pool). FD10 list-only margin
**`0x12E79E8`**; joint meet-in-middle margin (minus modelled top-down
page allocations and their allocation HOBs) **`0x966088`**. Overflow,
if ever reached, is an `ASSERT [Sec] Hob.c(<line>): Hob != NULL`
deadloop in debug (silent HOB skip in release) — never a silent write
past the pool. The binding descriptor cap is not the pool but
`MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT` = 128 (FD10: 89, headroom 39).

## 1. Pool identity — size, location, consumers

Pool construction (`SiliciumPkg/Sec/Sec.c:62-77`):
`LocateMemoryRegionByName ("DXE Heap"/"DXE_Heap")` →
`HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize,
(VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize))`
(`:76`) → `PrePeiSetHobList (HobList)` (`:77`, TPIDRURW). No
`Pcd*HobPool/Pcd*PoolSize` token exists in Sec.c (harness-asserted);
pool size = that descriptor's `Length`, pool location = that
descriptor's `Address` range (bottom-up HOB list; top-down page
allocations share the same `EfiFreeMemoryTop↓` gap, §3).

| Era | Pool descriptor (`DXE Heap`) | Pool bytes |
|---|---|---|
| FD2 (live `MemoryMapLib.c:48`) | `0x97700000 + 0x04500000` | `0x4500000` = 72,351,744 |
| FD10 (snapshot `MemoryMapLib.c:109`) | `0x9A917000 + 0x012E9000` | `0x12E9000` = 19,828,736 |

`HobConstructor` (`Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c:67-99`,
linked via `SiliciumPkg.dsc.inc:345 HobLib|.../PrePiHobLib.inf`, not PEI
HobLib): PHIT at pool base, `EfiMemoryTop/Bottom` = segment,
`EfiFreeMemoryTop` = segment top, `EfiFreeMemoryBottom` = base+56+8
(PHIT `sizeof(EFI_HOB_HANDOFF_INFO_TABLE)`=56 per `PiHob.h:60-97`
field sum 8+4+4+5×8, plus trailing END header 8), `EfiEndOfHobList` =
PHIT+1. Prior lanes SECPHIT/GCD quote list `0x11C0/0x1610` using a
56 B initial offset — 8 B less than the struct-field sum (64 B);
delta immaterial, flagged here, harness uses 64.

Record sizes (64-bit, `Pi/PiHob.h`, all 8-aligned by `CreateHob`):
generic header 8 (`UINT16+UINT16+UINT32`); **ResourceDescriptor 48**
(8 + Owner GUID 16 + Type 4 + Attr 4 + Start 8 + Length 8, `:308-334`);
**MemoryAllocation 48** (8 + GUID 16 + Base 8 + Len 8 + Type 4 +
Reserved[4] 4, `:104-158`); Module 72 (48+GUID 16+Entry 8); Stack-alloc
48; FV 24; FV2 56; FV3 64; CPU 16; GUID-extension 24+data.

Consumers in this flow (SEC `SecMain` → DxeCore entry; HOBSRC §2):

| # | HOB(s) | Producer | Record | FD2 n | FD10 n |
|---|---|---|---|---|---|
| 1 | PHIT + END (initial) | `HobConstructor` Hob.c:81-96 | 56+8 init | 1 | 1 |
| 2 | ResourceDescriptor | `MemoryInitPei.c:93` per AddMem/AddDev/HobOnly descriptor | 48 | 69 | 87 |
| 3 | MemoryAllocation (descriptor) | `MemoryInitPei.c:98` per SYS_MEM-or-RtData descriptor | 48 | 14 | 19 |
| 4 | Stack alloc | `BuildStackHob` Sec.c:86 | 48 | 1 | 1 |
| 5 | MemoryTypeInformation (GUID) | `MemoryInitPei.c:153-155`, PCD TRUE (`SiliciumPkg.dsc.inc:121`); 6×8 data | 72 | 1 | 1 |
| 6 | CPU | `BuildCpuHob` Sec.c:124 | 16 | 1 | 1 |
| 7 | FV (outer FD) | `BuildFvHob(PcdFvBaseAddress,PcdFvSize)` PlatformPei.c:133 | 24 | 1 | 1 |
| 8 | GUID InfoBlk/Shim/Prodmode | PlatformPei.c:93/97/100 (8 B/8 B/1 B data → 32 ea) | 32×3 | 3 | 3 |
| 9 | GUID EntryArg | Sec.c:142 (8 B) | 32 | 1 | 1 |
| 10 | GUID Scheduler/DTB/FVList | PlatformPei.c:105/114/120 gated `GetXblHobAddresses`; no `FD Reserved` descriptor either era → `XblProtocols.c:117-119` early return | 32 ea | 0 | 0 |
| 11 | FV + FV2 + FV3 (extracted FVMAIN) | FwVol.c:961/970/977 via `DecompressFirstFv` Sec.c:145 | 24+56+64 | 3 | 3 |
| 12 | Module (DxeCore image) | `BuildModuleHob` PrePiLib.c:149 | 72 | 1 | 1 |
| 13 | Top-down page-alloc HOBs | `InternalAllocatePages` MemoryAllocationLib.c:77-81 per `AllocatePages` call: MMU tables (`ArmMmuLibCore.c:362/834 AllocatePages(1)` per table, modelled 41p FD2 / 47p FD10 per GCD lane) + LZMA scratch (FwVol.c:446) + FVMAIN dst (FwVol.c:454) + DxeCore image (PrePiLib.c:35/81) | 48 ea | 44 | 50 |
| 14 | Pool HOBs (`AllocatePool`, MEMORY_POOL) | MemoryAllocationLib.c:347-352 per pool alloc in SEC constructors | 8+size↑8 | symbolic S | symbolic S |

Rows 4–12 fixed sum = 48+72+16+24+32×4+144+72 = **504 B** both eras
(SECPHIT §3/§4b, recomputed). Row 13's page *bytes* are top-down (§2);
row 14 has no static count in this flow — carried as symbolic `S≥0`
and bounded by sensitivity in §2.

## 2. Demand FD2 vs FD10 — formula and totals

Bottom-up HOB-list demand (bytes consumed from pool bottom to
`EfiFreeMemoryBottom`, excluding row-13/14 records):

```
list = 64 (PHIT+END) + 504 (fixed rows 4-12)
     + 48*nResource + 48*nAllocDesc
FD2 : 64 + 504 + 48*69 + 48*14 = 0x11C8   (4,552 B)
FD10: 64 + 504 + 48*87 + 48*19 = 0x1618   (5,656 B)
Δ   = +1104 B = 23 records (18 resource + 5 alloc)   [R08 subset: +144 B = 2 res + 1 alloc]
```

Descriptor counts recomputed from both `MemoryMapLib.c` tables
(harness parse): FD2 71 desc (69 res: 23 AddMem+46 AddDev, 2 NoHob get
none; 14 alloc), FD10 89 desc (87 res: 41+46, 2 NoHob; 19 alloc) —
matches HOBSRC/SECPHIT/GCD. No `FD Reserved` descriptor in either.

List-only margin (task-literal pool − demand):
FD2 `0x4500000 − 0x11C8 = 0x44FEE38`; FD10 `0x12E9000 − 0x1618 =
0x12E79E8` (19,823,080 B; list = 0.03% of pool).

Joint margin (real `CreateHob` check `EfiFreeMemoryTop −
EfiFreeMemoryBottom`; top-down constants modelled per GCD/SECPHIT,
labelled): top bytes = FVMAIN dst `0x8AE000` + LZMA scratch `0x10000`
+ DxeCore image `0x94000` + MMU pages (FD2 41p / FD10 47p × `0x1000`);
top HOBs = (MMU+3)×48.

```
FD2 : 0x4500000 − 0x11C8 − 0x840 − 0x97B000  = 0x3B835F8
FD10: 0x12E9000 − 0x1618 − 0x960 − 0x981000  = 0x966088   (− S pool-HOB bytes)
```

Cross-check: FD10 joint `0x966088` ≈ GCD modelled PHIT-free
`0x966000` (constant-level agreement, not identity). Sensitivity:
even `S = 0x10000` of `AllocatePool` HOB bytes leaves FD10
`> 0x950000`. Pool shrink `0x3217000` is capacity-side (FD3+
descriptor splits/rename, R08/R09/R11/R12 lanes); demand growth
(+1104 B) is three orders below the shrink and ~3.5 orders below the
remaining FD10 pool.

GCD segments (not pool consumers): elementary-segment model —
split `[0, 2^40)` at resource-interval boundaries — reproduces the
cited FD10 baseline exactly and gives FD2:

| Era | Covered | NonExistent gaps | Total GCD segs | SEC-pool bytes |
|---|---|---|---|---|
| FD2 (69 resource ranges) | 72 | 46 | **118** | **0** |
| FD10 (87 resource ranges) | 90 | 46 | **136** | **0** |

GCD entries are built by DxeCore *after* entry from the resource
HOBs; they consume no PHIT-free bytes (their storage is DxeCore's,
post-GCD-priming). Pool coefficient is exactly 0 — charging them as
48 B HOBs would be a category error; even that hypothetical bound
(136×48 = 6528 B) is <0.04% of the FD10 list-only margin. LH-b
fragmentation raises GCD *count* (live >136 after AP1–AP5 splits,
CPUDXE §2) but cannot touch pool capacity by construction.

## 3. Overflow behavior if demand > pool

`CreateHob` (`PrePiHobLib/Hob.c:101-144`) is the only append path:

- Guards *before any write*: `HobLength > MAX_UINT16 − 0x7 → NULL`
  (`:117-119`, pre-align wrap guard); `(HobLength+7)&~7` align
  (`:121`); `FreeMemory = EfiFreeMemoryTop − EfiFreeMemoryBottom;
  if (FreeMemory < HobLength) return NULL;` (`:123-127`). Only then
  header/record/END writes (`:129-141`). **No write ever crosses the
  (top-down-lowered) free top** — there is no adjacent-buffer
  corruption path; the byte above the FD10 pool
  (`0x9BC00000`, `Sched Heap` descriptor) is unreachable by HOB
  writes. `HobConstructor`'s unconditional PHIT+END write (64 B) is
  the sole exception and needs pool ≥64 B (actual ≥ `0x12E9000`).
- Debug build (this firmware): every builder then asserts —
  `ASSERT (Hob != NULL); if (Hob == NULL) return;` (resource
  Hob.c:170, module :484, GUID :536, FV :607, FV2 :642, FV3 :687,
  CPU :746, stack :787, alloc :867). Screen text (format
  `DebugLib.c:222` `ASSERT [%a] %a(%d): %a`, SEC module token):
  **`ASSERT [Sec] Hob.c(170): Hob != NULL`** (first descriptor
  resource HOB; other builders substitute their line) followed by
  `CpuDeadLoop()` (`DebugLib.c:235`). Exact, `[Sec]`-tokened — cannot
  present as a `[DxeCore]` Length assert (SECMAIN §2 S6).
- Release (`NDEBUG`, ASSERT compiled out): builder's `if (Hob ==
  NULL) return;` silently skips the record — truncated HOB list
  (missing descriptor), still no out-of-bounds write.
- Two non-ASSERT paths, neither a pool overflow: `AllocatePool`
  (MemoryAllocationLib.c:347-352) has *no* Hob ASSERT — on guard-fail
  it returns `(NULL+1)` = address 8 (8-byte `EFI_HOB_MEMORY_POOL`
  header offset), so a caller dereference faults near-null
  (exception path), not pool-adjacent corruption.
  `InternalAllocatePages` pre-checks `NewTop < Bottom +
  sizeof(EFI_HOB_MEMORY_ALLOCATION) → NULL` (`:65-67`) before
  lowering `EfiFreeMemoryTop` or building its alloc HOB; callers
  surface `EFI_OUT_OF_RESOURCES`/LoadPeCoff ASSERTs (SECMAIN S3/S10).

## 4. Verdict — margin, shrink/wrap risk

| Quantity | FD2 | FD10 |
|---|---|---|
| Pool (`DXE Heap` segment) | `0x4500000` | `0x12E9000` |
| HOB-list demand (bottom-up) | `0x11C8` | `0x1618` |
| List-only margin | `0x44FEE38` | **`0x12E79E8`** |
| Joint margin (modelled top-down −S) | `0x3B835F8` | **`0x966088`** |
| GCD segs (pool coeff. 0) | 118 | 136 |

- **Shrink risk: NO.** Demand Δ+1104 B vs pool shrink −`0x3217000`:
  capacity fell, but FD10 demand is 0.03% of pool and joint margin
  still `0x966088` (+64 KiB pool-HOB sensitivity ⇒ `>0x950000`).
  Descriptor growth would need ~200k more records (at ~96 B/desc
  avg) to exhaust the pool — unreachable, see cap below.
- **Wrap risk: NO.** `HobLength` UINT16 wrap is pre-guarded
  (Hob.c:117); all real records ≤72 B. Descriptor count is UINT8 but
  capped far earlier: `ASSERT (Count−1 < 128)` (MemoryInitPei.c:50)
  and stack `MemoryTable[128]` (`:109`, index++ per non-HobOnly
  descriptor = all 89 FD10) — **FD10 headroom 39 descriptors is the
  real growth ceiling**, ~3 orders of magnitude before the pool
  binds. Any future descriptor-split patch hits the 128 cap (debug:
  `[Sec] MemoryInitPei.c(50)` ASSERT; also `MemoryTable` overrun in
  release) long before HOB-pool exhaustion.
- LH-b (HANGSYNTH) joint-shrink/fragmentation interaction does not
  extend to the pool: modelled per-consumer margins already share
  the one gap checked by `CreateHob`, and the recomputed joint
  margin (`0x966088`) matches the GCD lane's independent PHIT-free
  model (`0x966000`) — no unmodelled consumer class found in this
  flow beyond symbolic pool-HOB bytes `S`, bounded above.

## 5. Harness / seed / logs

- `scripts/test-hobpool.py` (stdlib): snapshot-first source tokens
  (Sec/MemoryInitPei/Hob.c incl. guard+ASSERT lines, PiHob.h record
  fields, PlatformPei/XblProtocols/PrePiLib/FwVol/MemoryAllocationLib/
  ArmMmuLibCore/DebugLib, dsc.inc MemTypeInfo TRUE, MAX=128), live
  FD2 + snapshot FD10 descriptor parses (counts, DXE Heap rows, GCD
  elementary-segment model 118/136), arithmetic recompute (48 B
  records, fixed 504, list `0x11C8/0x1618`, Δ1104, list-only and
  joint margins, hypothetical GCD charge, 128-cap headroom).
  FD10-snapshot absent → labelled FALLBACK aggregates, still PASS.
- Seed `--seed`: copies FD10 MemoryMapLib.c (snapshot, else live) to
  `tmp/phase-hobpool/seed/`, flips the `DXE Heap` pool-size length
  token (`0x012E9000 → 0x00001000`), seeded pool assert must FAIL
  rc1; production source untouched (copy removed by harness).
- Logs: `logs/phase-hobpool-inventory.log` (snapshot==live hashes +
  descriptor counts), `-harness.log`, `-seed.log`,
  `-harness-postclean.log`, `-cleanup.log`.

## Cleanup

Scratch only `tmp/phase-hobpool/`; deleted before finish, verified
absent (`logs/phase-hobpool-cleanup.log`), harness re-run PASS
post-cleanup. No other paths written besides this audit,
`scripts/test-hobpool.py`, and `logs/phase-hobpool-*.log`.
