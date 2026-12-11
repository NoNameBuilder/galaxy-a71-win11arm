# GCD2357-AUDIT — `Gcd.c:2357` overflow `ASSERT(FALSE)` numeric adjudication (FD10, SM-A715F SM7150)

Host-only static source + audit numbers. No device ops, no Mu edits, no
git. Snapshot-first: feed
`/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdeModulePkg/Core/Dxe/Gcd/Gcd.c`
copied to `tmp/phase-gcd2357/snap/Gcd.c`, sha-identical
(`logs/phase-gcd2357-snapshot.log`, sha256 `3d82f7ff…034a`).

Prior lanes read verbatim: `acpi/FALSEASSERT-AUDIT.md` row 9 (below),
`acpi/GCD-AUDIT.md` (§Minimal, margin `0x794000`), `acpi/HOBZERO-AUDIT.md`
(§Overflow/§2/§4), `acpi/MEMPROT3-AUDIT.md` §1 (FillIn forms).

## Verdict

**NOT reachable on FD10 — LH-a top FALSE-family candidate CLOSED.**
`Gcd.c(2357)` fires only if a tested SysMem resource HOB has
`PhysicalStart + ResourceLength >= 2^64`. FD10 max end (any of 89
descriptors, and the SysMem-filtered subset alike) is `0x1FCB00000`;
margin to `MAX_UINT64` is `0xFFFFFFFE034FFFFF`. No entry is within
`0xFFFFFFFE03500000` of wrapping. A photo showing this line would
falsify the modelled HOB set (live divergence), not match an FD10 path.

FALSEASSERT row 9 verbatim:

> | 9 | `Gcd/Gcd.c:2357` | `CoreInitializeMemoryServices` | tested SysMem resource HOB: `PhysicalStart > MAX_UINT64−ResourceLength` (PHIT search) | **dead-input, top candidate**: FD10 descriptors start+len ≪ MAX (HOBZERO/GAP529 §3, all ≤4G-scale) |

(Row's "≤4G-scale" is loose — max end is above 4G, below §2 — conclusion
unchanged. Census context: 24 literal / 23 compiled `ASSERT(FALSE)`,
22 early modelled-dead, earliest = this site.)

## 1. Exact expression, enclosing function, callers (W0)

Feed `Gcd.c:2354-2361` verbatim:

```c
    // Check for potential overflow before addition
    if (ResourceHob->PhysicalStart > MAX_UINT64 - ResourceHob->ResourceLength) {
      ASSERT (FALSE);
      ResourceHobMemoryTop = MAX_UINT64;
    } else {
      ResourceHobMemoryTop = ResourceHob->PhysicalStart + ResourceHob->ResourceLength;
    }
```

| Item | Exact (feed) |
|---|---|
| `ResourceHob->PhysicalStart` | `EFI_PHYSICAL_ADDRESS` (`PiHob.h:329`); `typedef UINT64 EFI_PHYSICAL_ADDRESS` (`UefiBaseType.h:52`) |
| `ResourceHob->ResourceLength` | `UINT64` (`PiHob.h:333`) |
| `MAX_UINT64` | `((UINT64)0xFFFFFFFFFFFFFFFFULL)` (`Base.h:336`) |
| `ResourceHobMemoryTop` | `EFI_PHYSICAL_ADDRESS` (`Gcd.c:2262`) — 64-bit, no truncation |
| Condition | `PhysicalStart > MAX_UINT64 − ResourceLength` ⇔ `PhysicalStart+ResourceLength > MAX_UINT64` ⇔ sum `≥ 2^64` (wraps) |

Edge semantics: `ResourceLength==0` ⇒ RHS=`MAX_UINT64`, never `>`;
sum exactly `MAX_UINT64` ⇒ false (no wrap, top=max). Only sum `≥2^64`
fires.

Enclosing function is **not** a GCD add/merge: `CoreInitializeMemoryServices`
(`Gcd.c:2241-2246`, PHIT search loop `:2325`), before GCD priming exists.
Filters evaluated before `:2356`: HOB is ResourceDescriptor{,2} (`:2329`),
`ResourceType == EFI_RESOURCE_SYSTEM_MEMORY` (`:2338`), masked attrs `==
TESTED_MEMORY_ATTRIBUTES` (`:2342`), skip if `EfiFreeMemoryBottom <
PhysicalStart` (`:2349`). Overflow check precedes the PHIT-top skip
(`:2363`), so it runs for every HOB passing those four filters — §2 bound
covers all 87 resource HOBs anyway, filters or not.

Sole caller: `DxeMain.c:275`
`CoreInitializeMemoryServices (&HobStart, &MemoryBaseAddress, &MemoryLength);`
(grep-verified single call site). Per FALSEASSERT §2 this is **W0**
(entry → `MemoryBaseAddress` print `DxeMain:329`), i.e. before
`CoreInitializeGcdServices` (`DxeMain:297`) and before ArmCpuDxe (AP6,
W1). Inputs are SEC-emitted resource HOBs, verbatim copies of the FD10
descriptor `Address/Length` (HOBZERO §2 `AddHob`/`BuildResourceDescriptorHob`).

Sibling (same file, same form): `Gcd.c:2472-2479` `:2475 ASSERT(FALSE)` in
the fallback other-HOB search (`:2428`, only if `Length < Minimal`).
Modelled FD10 `Length` clears Minimal by ≥`0x794000` (GCD-AUDIT) ⇒ branch
unentered; numerically dead by the same §2 bound even if entered.
`grep Overflow` (case-insens.) in `Gcd.c`: hits only these two sites
(`2354/2356`, `2472/2474`).

## 2. FD10 numeric bound + prompt-token discrepancy

Prompt token adjudication (load-bearing discrepancy): **`0x13A000000`
appears nowhere in `GCD-AUDIT.md`** (verified by grep; GCD-AUDIT carries
no DRAM-top token). `HOBZERO-AUDIT.md` §Overflow explicitly refutes it:
stock comment `MemoryMapLib.c:32-35,60-69` gives DRAM
`0xA2B00000..0x1FCB00000`; `0x13A000000` is exceeded by exactly one entry
(by `0xC2B00000`), which lies inside documented DRAM. Verified max end
used below: **`0x1FCB00000`**. Verdict is insensitive to the dispute —
even the prompt token is `0xFFFFFFFEC5FFFFFF` below `MAX_UINT64`.

Recompute over all 89 FD10 descriptors (harness, `test-hobzero` table):

```
max entry:  DRAM Above Payload  0x105900000 + 0xF7200000 = 0x1FCB00000
ANY entry:  max Base+Length = 0x1FCB00000   (SysMem-filtered subset: same entry)
margin to MAX_UINT64        = 0xFFFFFFFE034FFFFF
wrap needs sum >= 2^64, shortfall = 2^64 - 0x1FCB00000 = 0xFFFFFFFE03500000
overflow predicates true:   0 of 89
```

Intermediate `FillInMemoryMap` sums (MEMPROT3 §1 forms,
`MemoryProtectionSupport.c`) — same bound, overflow-safe:

| Form (line) | Kind | Bound on FD10 |
|---|---|---|
| `:532 PhysicalEnd = AlignedPhysicalStart + AlignedLength` | add | gap start+len ≤ envelope end; align slack <`0x1000` each (`:530-531`, asserted aligned `:528-529`) ⇒ ≤ envelope+`0x2000` |
| `:537 MapEntryEnd = BaseAddress + Length` | add | GCD entry end: descriptor-derived ≤`0x1FCB00000`; template top = `2^bits` (`Gcd.c:2630` `(1<<SizeOfMemorySpace)-1` inclusive) |
| `:678/:714 PhysicalStart + (pages<<12)` | add | EFI entry exclusive end ≤`0x1FCB00000` (MEMPROT3 §2 routes) |
| `:641-642 EndOfAddressSpace = last.Base+last.Length` | add | = `2^bits`; platform `MAX_ALLOC_ADDRESS = 0xFFFFFFFFFFFF` (`ProcessorBind.h:141`, 48-bit) ⇒ ≤`2^48` |
| `:672 Start = PhysicalStart − Remaining`, `:706`, `:742` | sub (Remaining+Start forms are subtractions in source) | `Remaining ≤ OverlapLength` gap (`:649/:684/:720`) ⇒ result ∈ [old start, gap end] ⊆ [0, envelope]; no upward overflow, no underflow |

Smallest margin of any form: entry-end bound `0xFFFFFFFE034FFFFF`;
architectural envelope margin `2^64−2^48 = 0xFFFF000000000000`. Both ≫ 0.
(Note window: FillIn runs at MemProt notify after AP6 — bound check only,
not a W0 reachability path for `:2357`.)

## 3. Screen text + predecessor

Exact screen line (FALSEASSERT §4 chain: `Base.h:306`
`#define FALSE ((BOOLEAN)(0==1))`, format `DebugLib.c:222`
`"ASSERT [%a] %a(%d): %a\n"`):

```
ASSERT [DxeCore] Gcd.c(2357): ((BOOLEAN)(0==1))
```

No "FALSE", no "Length" on screen. Predecessor: **none — silent window**
(FALSEASSERT §4): WARN at `Gcd.c:2308` is `DEBUG_WARN`, suppressed under
FD10 mask `0x80000040` (ERROR+INFO); the `CoreInitializeMemoryServices:`
pair `Gcd.c:2512-2513` and the `DxeMain:331 MemoryBaseAddress` print both
come *after* this loop returns. A `:2357` photo therefore shows no GCD
pair above it; a photo with `Length` text or a GCD pair above refutes
`:2357` and points back to the Length/MemProt families.

## 4. Verdict

**Reachable on FD10: NO.** No entry to name — the would-be entry would
need end `≥2^64`, i.e. `0xFFFFFFFE03500000` beyond the actual FD10 max
(`DRAM Above Payload` → `0x1FCB00000`). Sibling `:2475` closed by the
same bound + unentered branch. **LH-a top candidate (`Gcd.c:2357`)
closed** under the modelled FD10 HOB set; firing live ⇒ HOB input
diverged from model (LH-c), specifically a SysMem TESTED resource HOB
with `PhysicalStart > MAX_UINT64 − ResourceLength`.

## 5. Harness / seed / logs

- `scripts/test-gcd2357.py` (stdlib only): FD10 table from
  `scripts/test-hobzero.py` EMBEDDED_FD10 (ast; minimal fallback
  labelled), numeric recompute (max end/margin/prompt-token/SysMem
  subset/FillIn bounds), live-source tokens (`Gcd.c:2356/2357/2360/2474/
  2475`, filters `:2338/:2342/:2349`, `DxeMain:275/:331`, type/MAX tokens,
  `MemoryProtectionSupport.c:532/:537/:672/:706/:742`), audit tokens
  (FALSEASSERT screen text, HOBZERO refutation, GCD-AUDIT absence of
  prompt token + `0x794000` margin). No tmp dependency ⇒ PASSes
  post-cleanup. Logs: `logs/phase-gcd2357-snapshot.log`,
  `-source.log`, `-test.log`, `-harness-postclean.log`.
- Seed: `--seed` writes `tmp/phase-gcd2357/seed/table.txt`, flips max
  entry end `0x1FCB00000 → 0x10000000000001000` (len `0xFFFFFFFEFA701000`,
  `≥2^64`): `logs/phase-gcd2357-seed.log` rc=1 `RESULT FAIL (seed expected)`;
  direct `--table-file` rerun rc=1 (`logs/phase-gcd2357-seed-table.log`,
  6 FAIL lines incl. overflow predicate). Feed sha unchanged.
- Cleanup: `tmp/phase-gcd2357/` removed (`logs/phase-gcd2357-cleanup.log`);
  harness re-run PASS after deletion (`-harness-postclean.log`, rc=0).
