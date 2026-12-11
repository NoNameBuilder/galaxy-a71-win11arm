# HANDLEDB-AUDIT — `CoreInitializeHandleServices` AllocatePool sizing at `DxeMain.c:283` (FD10, SM-A715F SM7150)

Host-only static source. No device ops, no Mu edits, no git. Snapshot-first:
feed sources copied to `tmp/phase-handledb/snap/`, sha-identical to feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`
(`logs/phase-handledb-snapshot.log`, all IDENTICAL). Prior lanes:
EFIERR-AUDIT §3 site 283 (sole `AllocatePool` OOM path, modelled-dead claim),
DXESEQ-AUDIT (DxeMain order), GCD2357-AUDIT/GCD-AUDIT (Minimal `0x1D2000`,
Length `0x966000–0x9C5730`, margin `0x794000`), MMUALLOC/SECPHIT/BINSIZE
(PHIT free, MMU term `0x2F8D0`).

## Verdict

**Reachable on FD10 at `DxeMain.c(283)`: NO (numeric).** The init alloc is a
fixed **24 B** tree struct, charged as a 64 B pool block, backed by at most
**1 page (0x1000)** drawn from the first `EfiConventionalMemory` descriptor.
That descriptor's modelled length is ≥`0x966000` (2406 pages); even the
model-free post-`:2518` guarantee is `Length >= 0x1D2000` (466 pages).
Firing requires `Length < 0x1000` — a shrink of >`0x965000` from the
conservative model, contradicting the `Length >= MinimalMemorySizeNeeded`
assert (`Gcd.c:2518`) that already passed before `:283` runs. Descriptor
count (89/136) does not enter the request formula at all.

## 1. Alloc size exact + pool initial pages

Call order, `DxeMain.c` (feed, quoted):

```c
283:  (282)  Status = CoreInitializeHandleServices ();   // Handle.c:89-100
275:  CoreInitializeMemoryServices (&HobStart, &MemoryBaseAddress, &MemoryLength);
277:  MemoryProfileInit (HobStart);
282:  Status = CoreInitializeHandleServices ();
283:  ASSERT_EFI_ERROR (Status);
297:  Status = CoreInitializeGcdServices (&HobStart, MemoryBaseAddress, MemoryLength);
```

Sole failure path (EFIERR §3, re-verified): `Handle.c:93`
`gOrderedHandleList = OrderedCollectionInit (PointerCompare, PointerCompare);`
→ NULL only → `EFI_OUT_OF_RESOURCES` (`Handle.c:96`). Callee `OrderedCollectionInit`
(`MdePkg/Library/BaseOrderedCollectionRedBlackTreeLib/BaseOrderedCollectionRedBlackTreeLib.c:109-130`):

```c
struct ORDERED_COLLECTION {              // :38-42, AArch64 ptr = 8 B
  RED_BLACK_TREE_NODE            *Root;
  RED_BLACK_TREE_USER_COMPARE    UserStructCompare;
  RED_BLACK_TREE_KEY_COMPARE     KeyCompare;
};
Tree = AllocatePool (sizeof *Tree);      // :116, sole alloc in init path
```

| Quantity | Value | Derivation |
|---|---|---|
| Requested (`AllocatePool`) | **24 B** | 3 pointers × 8 B, fixed struct, once |
| Pool charge (`Head->Size`) | 64 B | `ALIGN_VARIABLE(24)=24` (`Pool.c:409`) + `POOL_OVERHEAD 40` = `SIZE_OF_POOL_HEAD 24` (`OFFSET_OF(POOL_HEAD,Data)` :32) + `POOL_TAIL 16` (`Pool.c:411`, :41) |
| Pool bin | 128 B | bin0, first `mPoolSizeTable` entry ≥64 (`Pool.c:51-53`) |
| Backing drawn | **≤0x1000 (1 page)** | free list empty → `CoreAllocatePoolPagesI(..., EFI_SIZE_TO_PAGES(Granularity), ...)` (`Pool.c:466-471`); `EfiBootServicesData` granularity = `DEFAULT_PAGE_ALLOCATION_GRANULARITY 0x1000` (`Pool.c:380`; AArch64 `ProcessorBind.h:164`). Guarded direct-page path (`Pool.c:424-431`) also computes 1 page for 64 B |

Pool type: `AllocatePool` (`DxeCoreMemoryAllocationLib/MemoryAllocationLib.c:493`)
= `InternalAllocatePool(EfiBootServicesData, ...)` → `CoreAllocatePool` (`:465`)
→ `CoreInternalAllocatePool` → `CoreAllocatePoolI` (`Pool.c:245,351-355`).

**Pool initial pages = 0.** `CoreInitializePool` (`Pool.c:115-130`, called
`Gcd.c:2275` inside `CoreInitializeMemoryServices` :275) only zeroes
signatures/`Used`/free-list heads in BSS `mPoolHead[]` — no page allocation
(no MemoryInit-HOB heap, no DxeCore heap pre-allocation at DxeMain start).
Backing pages are drawn on demand by the first `AllocatePool` after :275.

Between :275 and :282 nothing consumes a pool page on FD10:
`MemoryProfileInit` (`MemoryProfileRecord.c:594-623`) early-returns at
`:600-602` when `IS_UEFI_MEMORY_PROFILE_ENABLED` is false; FD10 AutoGen
(`tmp/phase-fd10/uefi/Build/.../DxeMain/DEBUG/AutoGen.h:181`,
`_PCD_VALUE_PcdMemoryProfilePropertyMask 0x0U`; DEC default also 0x0) ⇒
mask BIT0 = 0, no `AllocateCopyPool` at `:617`, no `:622` INFO line.
(Side discrepancy: DXESEQ §1c D4/EFIERR predecessor tables assume that INFO
line prints — on the FD10 AutoGen value it cannot. Sizing verdict unaffected.)
So the tree alloc is the first pool-page draw after :275 (worst case 1 page;
0 additional if a bin were somehow already carved).

## 2. Growth path + headroom recompute

**Correction to the prompt premise:** at :283 there is no GCD
`AllocateMemorySpace` growth — GCD priming (`CoreInitializeGcdServices`,
`DxeMain.c:297` → `Gcd.c:2576`) has not run yet (its first pool allocs are
`Gcd.c:2624/2639`, after :283). Pool growth at :283 is:

```
CoreAllocatePoolI (Pool.c:446-503 free-list carve, or :424-441 direct pages)
  -> CoreAllocatePoolPagesI (Pool.c:305-337, gMemoryLock)
  -> CoreAllocatePoolPages (Page.c:2355-2389)
  -> FindFreePages (Page.c:1085-1162) -> CoreFindFreePagesI (Page.c:928-1068)
  -> CoreConvertPages to EfiBootServicesData
```

`CoreFindFreePagesI` scans `gMemoryMap` for `EfiConventionalMemory` entries
only (`Page.c:975-985`), skipping `EFI_MEMORY_SP` (`:988-990`). At :283 the
map holds exactly one such entry: the first region declared by
`CoreInitializeMemoryServices` (`Gcd.c:2548-2553`,
`CoreAddMemoryDescriptor(EfiConventionalMemory, BaseAddress, Length>>12, ...)`),
returning `*MemoryBaseAddress/*MemoryLength` (`Gcd.c:2555-2556`).
Failure (`Start==0`, `Page.c:1154-1155` after `PromoteMemoryResource` fails)
⇔ no Conventional entry (alignment-clipped) ≥ the request — for this alloc,
`Length < 0x1000`. Other `CoreInternalAllocatePool` gates are fixed-value
here: valid pool type, non-NULL buffer, 24 B ≤ `MAX_POOL_SIZE`
(`Pool.c:215-233`), and the uncontended `mPoolMemoryLock` (`:240-243`,
single-threaded at :283). HeapGuard is off on FD10 at this point
(`gDxeMps` zero BSS — MemProt HOB absent, HobLib ctor not run until
`DxeMain.c:320` — ⇒ `UefiPoolGuard/UefiPageGuard` 0, `HeapGuard.c:648-654,711-717`;
`NeedGuard/PageAsPool` false, `Pool.c:402,424`) — and either guard path
still backs 64 B with 1 page (§1).

Headroom recompute (SECPHIT/MMUALLOC arithmetic, no double-count):

```
segment                       0x12E9000
- low-end excl MMU (56 + 106*48 + 504)   0x1610
- top-down excl MMU (FVMAIN 0x8AD000 + scratch 0x10000 + DxeCore 0x35000) 0x8F2000
= PHIT free excl MMU          0x9F59F0   (~ prompt/SECPHIT 0x9F5000)
- MMU term (0x2F000 pages + 47*48 B alloc HOBs)  0x2F8D0
= Length (exact route)        0x9C6120
  rounded route 0x9F5000-0x2F8D0 = 0x9C5730 ; GCD-harness route = 0x966000 (floor)
```

The HOB list (incl. the 47 MMU alloc HOBs, low-end incl. = `0x1EE0`) is
already inside the low-end terms — subtracting it again would double-count.

| Length basis | Length | − 1-page backing | Pages vs 1 needed |
|---|---|---|---|
| Conservative (GCD harness) | `0x966000` | **`0x965000`** free after | 2406 |
| Rounded (BINSIZE) | `0x9C5730` | `0x9C4730` | 2501 (floor) |
| Exact (MMUALLOC) | `0x9C6120` | `0x9C5120` | 2502 (floor) |
| Post-`:2518` guarantee only | `0x1D2000` | `0x1D1000` (465 spare) | 466 |

GCD margin
`0x966000-0x1D2000 = 0x794000` is the margin to Minimal; against this alloc
the binding headroom is the full shaded column above.

## 3. Handle count at that moment

**Zero handles.** `mProtocolDatabase`/`gHandleList` are empty BSS list heads
(`Handle.c:18-19`) and `gOrderedHandleList = NULL` (`Handle.c:22`) before
init; `OrderedCollectionInit` creates an empty tree (`Root = NULL`,
lib `:121`). `gDxeCoreImageHandle` is a NULL static (`DxeMain.c:202`), not a
DB handle — its protocol install happens in `CoreInitializeImageServices`
(`DxeMain.c:288`), after :283.

Request formula: `AllocatePool(sizeof *Tree) = 24 B`, once, with **no
descriptor-count term** — no loop over HOBs/descriptors exists in
`CoreInitializeHandleServices` or `OrderedCollectionInit` (harness asserts
no `for` in the init body). Identical for 0, 89, or 136 descriptors.
Per-handle growth is a later, separate path (`CoreInstallProtocolInterface`):
`AllocateZeroPool(sizeof (IHANDLE))` (`Handle.c:501`; IHANDLE = 8+16+16+8+8
= 56 B, `Handle.h:16-25`) + `OrderedCollectionInsert` node
`AllocatePool(sizeof *Tmp)` (lib `:626`; node = 4 ptrs + enum = 40 B) +
PROTOCOL_INTERFACE/ENTRY per protocol. None of that runs at init.

## 4. Verdict

**Reachable FD10: NO.** `DxeMain.c(283)` fires only if the 24 B tree alloc
returns NULL ⇔ pool-page draw fails ⇔ conventional `Length < 0x1000`
(§2, modulo non-size divergences: SP-attribute descriptor or lock
contention, neither modelled/possible here). Modelled `Length >= 0x966000`
and already-proven `Length >= 0x1D2000` at `Gcd.c:2518` — headroom
≥`0x965000` (modelled) / ≥`0x1D1000` (guaranteed). A live :283 photo would
falsify the heap/conventional-descriptor model (shrink >`0x965000`), not
indicate a sizing bug in HandleServices. No size patch justified.

## 5. Harness / seed / logs

- `scripts/test-handledb.py` (stdlib only): DxeMain :275/:277/:282/:283/:297
  line tokens + order, Handle init/empty-DB tokens, OrderedCollection
  3-field struct + exact `AllocatePool (sizeof *Tree)` token, Pool.c
  init/carve/growth tokens, Page.c `FindFreePages`/Conventional tokens,
  Gcd.c `CoreInitializePool`/`:2518` assert/first-Conventional-descriptor
  tokens, granularity/pool-type/HeapGuard/MemoryProfile tokens; arithmetic
  24→64→128 B→1 page, PHIT/MMU recompute, headroom table, descriptor-count
  independence (0/89/136), verdict check. PASS:
  `logs/phase-handledb-test.log` rc=0 (re-run post-cleanup).
- Seed `--seed`: copies the OrderedCollectionLib source to
  `tmp/phase-handledb/seed/`, flips the alloc-size token
  (`sizeof *Tree` → `sizeof *Tree + 0x10000`, request 65560 B): focused
  verify FAIL rc=1, `logs/phase-handledb-seed.log`; feed sha asserted
  unchanged.
- Logs: `logs/phase-handledb-snapshot.log`, `-test.log`, `-seed.log`,
  `-harness-postclean.log`, `-cleanup.log`.
- Cleanup: `tmp/phase-handledb/` removed after (§5 logs kept).
