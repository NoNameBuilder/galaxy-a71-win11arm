# GAP529-AUDIT — `:529` gap hunt + 3-candidate re-rank (FD10, SM-A715F SM7150)

Host-only static audit. No device ops, no git. Sources: basecore feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c`; FD10 tree
`tmp/phase-fd10/uefi/`. Prior lanes cited, not recomputed: MEMPROT
(`:529` aligned proof), GCD/ASSERTSCAN (line immediates, margin),
CHKSUM (FV `HeaderLength` 0x48×2), HOBSRC (descriptor-only), HOBZERO
(89-descriptor table), DXESEQ (dispatch order). Fresh runs this lane:
`scripts/test-memprot.py`, `test-chksum.py`, `test-gcd.py` all PASS
(rc=0); new `scripts/test-gap529.py` PASS, `--seed` FAIL rc=1 (§6).

## Verdict

**NO GAP. `:529` unreachable on FD10 — MEMPROT proof stands, narrowed.**
Every quantity that can reach the three `OverlapLength` sites is either
page-aligned by construction (coverage invariant, §2) or pre-asserted
aligned earlier in the same call (Page.c gates, §3). The only residual
surface is the class MEMPROT already named: live state diverging from
the modelled HOB state — now narrowed to exactly two evidenced holes
(EnvDxe binary-only driver, §4; arbitrary memory corruption) — neither
with any positive evidence on FD10.

**Re-rank vs both sibling candidates (conditional on CHKSUM2, §5):**
if CHKSUM2 confirms all FD10 FV headers even (expected — only two FV
headers exist, both measured `0x48`: CHKSUM §2, re-PASSed this lane),
then `CheckSum118` is dead and **all three candidates are
modelled-unreachable**, ranked by residual live-input surface:
`:529` > `Gcd2518` > `CheckSum118`. The hang is then **not any Length
assert** — paraphrase wrong or SecMain-type deadloop (HOBSRC §4 #2).

## 1. What `:529` needs to fire (per-site endpoint algebra)

`GetOverlappingMemorySpaceRegion` (:507-557) asserts `:528`
`PhysicalStart` then `:529` `Length`. Sole caller `FillInMemoryMap`,
three sites (§MEMPROT §1, re-verified this lane). Note `EFI_PAGE_MASK`
= 0xFFF in FD10 build (binary string `(*Length & 0xFFF) == 0`).

For `:529` to fire with `:528` passing, the start operand must be
aligned and exactly one endpoint unaligned:

| Site | `*PhysicalStart` | `*Length` | Fires iff |
|---|---|---|---|
| `:650` leading | `StartOfAddressSpace` (init GCD[0].base; then `EFI0.start − Remaining`) | `EFI0.start − StartOfAddressSpace` | first EFI `PhysicalStart` unaligned |
| `:685` middle | `LastEntryEnd` (init `EFI[i].start + pages<<12`; then `EFI[i+1].start − Remaining`) | `EFI[i+1].start − LastEntryEnd` | an EFI endpoint unaligned (prev end or next start) |
| `:721` tail | `LastEntryEnd` (as above; then `EndOfAddressSpace − Remaining`) | `EndOfAddressSpace − LastEntryEnd` | `EndOfAddressSpace` unaligned — **impossible**, §2 |

Iteration invariant (MEMPROT §3, re-verified): `RemainingLength =
PhysicalEnd − MapEntryEnd`, both `ALIGN_VALUE(…, EFI_PAGE_SIZE)` (:530-540)
⇒ aligned; next start = aligned endpoint − aligned ⇒ starts stay
aligned iff endpoints are. 2nd+ iterations add no new surface.

## 2. GCD coverage invariant — leading/tail endpoints unconditional

- Initial map: one `NonExistent` entry, base 0 (= template),
  `EndAddress = (1 << SizeOfMemorySpace) − 1` (`Gcd.c:2630`, FD10
  `BuildCpuHob(ArmGetPhysicalAddressBits(),…)` Sec.c:124).
- Every mutation splits an existing entry in place (`CoreInsertGcdMapEntry`
  pads `:465-484`) or merges adjacent entries — the map always partitions
  `[0, 2^bits)`. Hence GCD[0].base = 0 and last entry end = `2^bits`
  **regardless of interior adds** (any bits ≥ 12 ⇒ page-aligned).
  Tail site `:721` can therefore never fire from the GCD side; leading
  site reduces to first-EFI-start ( §3).
- `CoreGetMemorySpaceMap` copies the list in order (`Gcd.c:1806-1812`);
  list is sorted by construction (single-entry start; splits/merges
  preserve order). The `SortMemorySpaceMap` count-as-byte-size quirk
  (`FillInMemoryMap:634` passes descriptor *count*, window ≈ count/32
  entries) is thus a no-op on FD10 — MEMPROT's note confirmed, and
  `[0]`/`[count−1]` are root/tail whatever the sort does to the prefix.

## 3. EFI-map endpoints — every source enumerated, all gated

`CoreGetMemoryMap` (STEP1 + STEP9 refetch; snapshot GCD STEP2, same
array reused STEP10 — pool allocs between steps split GCD only at page
boundaries and don't touch the snapshot array) emits endpoints from
exactly three sources:

| Source | Endpoint | Gate |
|---|---|---|
| `gMemoryMap` ranges (`CoreAddRange`, Page.c:169) | `Start`, `Start+pages<<12` | `ASSERT(Start aligned)` Page.c:179 at insert; `CoreAddMemoryDescriptor` silently drops unaligned starts (:580); alloc-HOB path feeds `RShiftU64(Length,12)` pages (:2788) ⇒ aligned iff base aligned (FD10 alloc HOBs from aligned descriptors, HOBZERO) |
| GCD Reserved / MMIO-runtime / Persistent / Unaccepted merged entries (Page.c:2145+) | raw GCD `BaseAddress`, `Base+len` | **Pre-asserted inside `CoreGetMemoryMap` itself**: base+length alignment asserts ×3 sets (Page.c:2170-2171, :2212-2213, :2245-2246). Unaligned ⇒ hang at Page.c during STEP1, screen text differs — **cannot present as `:529`** |
| Memory-type bin splits (Page.c:1972+) | `BinStart`, `BinEnd+1` | Both bin paths page-multiple: `AllocateAlignedPages(…, RUNTIME_PAGE_ALLOCATION_GRANULARITY)` + page-count offsets (MemoryBin.c:490-532); inherit-range path `Top=Start+Length` over the GCD-derived DXE range, page-multiple sizes (:373-407). FD10 granularity 0x1000 (GCD-AUDIT) |

FD10 truth under all three: 89 descriptors all-aligned (test-memprot
re-PASS this lane); XBL counterfactual also 0 bad (HOBSRC §3).

## 4. Mutators between priming and notify — complete enumeration

Window: `CoreInitializeGcdServices` priming (DxeMain:297) → CpuDxe
install (dispatch #6, DXESEQ §3) → notify → STEP3 FillIn. Mutators:

| Mutator | GCD/EFI effect | Aligned? |
|---|---|---|
| Resource-HOB priming (raw `CoreInternalAddMemorySpace`, Gcd.c:2724) | splits at descriptor base/length | FD10: all aligned (HOBZERO/test-memprot) |
| Alloc-HOB + FV-HOB allocates (Gcd.c:2772/:2813), DXE-core bin (Gcd.c:2751, `MemoryLength` PageAlignLength'd) | interior splits only | entry *ends* unreachable to asserts (§1); bases asserted at HOB build |
| DxeCore internal: AllocatePages/pool/image loads (DxeMain:530-550 init, dispatcher) | page-granularity splits | yes by construction |
| Pre-CpuDxe APRIORI drivers #1-5: PcdDxe, EnvDxe, ReportStatusCodeRouter, StatusCodeHandler, RuntimeDxe (APRIORI.inc:3-9; CpuDxe :10) | Pcd/RSC/StatusCode/Runtime **source grep: 0× `AddMemorySpace`** (harness §6) | no GCD adds |
| CpuDxe itself pre-install (`CpuDxe.c:412-433`) | exceptions/DMA/`RemapUnusedMemoryNx` attribute walk | no GCD add before install at :433 |
| **EnvDxe** (`Binaries/a71/…/EnvDxe.efi`, binary-only) | unknown; strings scan: no GCD/MemorySpace text (GUIDs are binary — weak evidence) | **sole residual hole** |

## 5. Three-candidate rank (final, conditional on CHKSUM2)

Screen line numbers are **binary immediates** (ASSERTSCAN §1):
`Gcd2518` not 2791 (2791 = FD10-tree source numbering; shipped code
prints 2518, both FDs verified).

| Rank | Candidate | Screen text | Modelled input | Residual surface |
|---|---|---|---|---|
| 1 | `:529` MemoryProtectionSupport.c | `ASSERT [DxeCore] MemoryProtectionSupport.c(529): (*Length & 0xFFF) == 0` | all-aligned (this lane §1-4; MEMPROT) | live GCD/EFI state: EnvDxe binary (§4) or corruption — largest surface of the three |
| 2 | `Gcd2518` | `ASSERT [DxeCore] Gcd.c(2518): Length >= MinimalMemorySizeNeeded` (+2 DEBUG_INFO lines above) | Length `0x966000`–`0x9C5730` vs Minimal `0x1D2000`, margin ≥ `0x794000` (GCD) | live PHIT free-range shrink > margin; self-cancelling fallbacks (GCD §) |
| 3 | `CheckSum118` | `ASSERT [DxeCore] CheckSum.c(118): (Length & 0x1) == 0` | `HeaderLength` = `0x48` both FVs, 8-multiple by construction 56+8k (CHKSUM §2; test-chksum re-PASS) | static FD bytes only: surgical corruption sparing sig+FS-GUID, or non-FD10 FV presented |

Condition: this rank assumes CHKSUM2 confirms even headers (only two
`_FVH` headers exist in FD10 — outer @0, inner @blob 8 — CHKSUM §2;
any third reachable FV with odd `HeaderLength` would put CheckSum118
at #1 per ASSERTSCAN round-2, since `GetFwVolHeader` has no parity
guard). **If CHKSUM2 confirms: all three dead ⇒ hang ≠ any Length
assert**; live explanations are paraphrase error (HOBSRC §4 #1) or
non-assert deadloop/SecMain-type spin (§4 #2). Photo discriminators
unchanged: Page.c:2171 text excludes `:529` surface (§3); GCD pair
above ASSERT ⇒ `Gcd2518`; `Loading driver … ArmCpuDxe` +
`InstallProtocolInterface: <CpuArch GUID>` above ASSERT ⇒ `:529` path
was live (DXESEQ §4 row 9).

## 6. Harness / seed / logs

- `scripts/test-gap529.py` — stdlib only. Live-reads feed: `:528/:529`
  asserts, 3 gap expressions (exact `;`-terminated), iterate tokens,
  sort call site, coverage tokens (Gcd.c:2630/1806-1812/:2724 priming),
  Page.c gates (179, :580 drop, 3×2 merge asserts), MemoryBin bin
  tokens, 0× `AddMemorySpace` in the 4 source pre-CpuDxe drivers,
  APRIORI order (CpuDxe #6). PASS: `logs/phase-gap529-test.log` (rc=0,
  regenerated post-cleanup). Seed `--seed` (tmp copy, middle-gap expr
  `− 1`) FAIL rc=1: `logs/phase-gap529-seed.log`.
- Sibling re-runs this lane: `test-memprot.py` PASS, `test-chksum.py`
  PASS (FV 0x48×2), `test-gcd.py` PASS — logs in `tmp/phase-gap529/`
  (deleted at lane end; scratch per project rule).
- Cleanup: `tmp/phase-gap529/` removed; harness re-run PASS after.
