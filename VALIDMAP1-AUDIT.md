# VALIDMAP1 audit — ValidateMemoryMap function read

Lane VALIDMAP1 (LIGHT, read-only). Python stdlib grep/read only,
`nice -n 10`, ≤45 s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-validmap1/` (seed copy there in `--seed` run,
deleted in-run; dir removed at end, verified absent). Logs:
`logs/phase-validmap1-*.log`. Trees read-only (sha256 spot in harness).

**VERDICT: `VALIDMAP-CALLER-NAMED`** — `ValidateMemoryMap`
`SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:41-82` (live,
below) is called x1 in scoped dirs, at `:123` inside `MemoryPeim`
(102-158), before the HOB loop `for` :126 / `AddHob` :128
(`called-before-AddHob-loop = Y`). Entry guard :65 skips
`Address < FixedPcdGet64 (PcdSystemMemoryBase)` (`continue` :66) —
dead-loop path only reachable at/above base: overlap `if :70` →
`IsInvalid = TRUE` :74 → `CpuDeadLoop ()` :80. Live PCD
`a71.dsc:68` `gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000`;
all 4 FD18 HOBADD1 overlap bases `0x05090000`/`0x0ae00000`/
`0x14680000`/`0x17c00000` `< 0x80000000` (§3 arithmetic).

Live files (sha256): `MemoryInitPei.c`
`dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb`
(matches HOBADD1 pin); `a71.dsc`
`ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`;
`a71.dec` empty (`e3b0c442…b855`, 0 B); `Sec/Sec.c`
`9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754`
(SECMEM1 pin).

## Read-first sources (quoted)

- `HOBADD1-AUDIT.md`: `ValidateMemoryMap` :41-82 called :123
  before loop :126; guard `Address < PcdSystemMemoryBase` :65-67,
  overlap `EndAddress >` :70, `IsInvalid` :74, `CpuDeadLoop` :80;
  HOB loop :126 `AddHob` :128 `LINEAR-NO-CHECK`; live PCD
  `a71.dsc:68` `|0x80000000`; FD18 bases GPU_CC `0x05090000`,
  MDSS `0x0ae00000`, IMEM Base `0x14680000`, QTIMER `0x17c00000`.
- `SECMEM1-AUDIT.md`: `InitializeMemory` `Sec.c:53-89` flow
  `HobConstructor` :76 → `MemoryPeim (UefiMemoryBase,
  UefiMemorySize)` :80 → `BuildStackHob` :86; Sec/+MemoryInitPeiLib/
  is the only Pei-named dir scope (rglob `*pei*`).

## §1 Definition live span 41-82 (Task 1)

Path: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`
(file 158 lines; span **41-82**, `STATIC` :41 → closing `}` :82,
next fn `AddHob` `STATIC` :84). Entry guard :65 ±8 = :57-73;
dead-loop overlap :70 ±8 = :62-78; `CpuDeadLoop` :80 ±8 =
:72-88 (next fn header :84-86 included). Quoted:

```c
57:     // Get Current & Next Memory Region
58:     EFI_MEMORY_REGION_DESCRIPTOR *CurrentRegion = &MemoryDescriptor[i];
59:     EFI_MEMORY_REGION_DESCRIPTOR *NextRegion    = &MemoryDescriptor[i + 1];
61:     // Calculate Current End Address
62:     EFI_PHYSICAL_ADDRESS EndAddress = CurrentRegion->Address + CurrentRegion->Length;
64:     // Skip Register Regions
65:     if (CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)) {
66:       continue;
67:     }
69:     // Check for Overlap
70:     if (EndAddress > NextRegion->Address) {
71:       DEBUG ((EFI_D_ERROR, "\"%a\" (0x%llx) and \"%a\" (0x%llx) Overlap!\n", CurrentRegion->Name, CurrentRegion->Address, NextRegion->Name, NextRegion->Address));
73:       // Set Memory Map State
74:       IsInvalid = TRUE;
78:   // Check Memory Map State
79:   if (IsInvalid) {
80:     CpuDeadLoop ();
81:   }
82: }
```

Full-span frame (lines not in blocks above): :41 `STATIC`,
:42 `VOID`, :43 `ValidateMemoryMap (`, :44-45 params
(`IN OUT EFI_MEMORY_REGION_DESCRIPTOR *MemoryDescriptor` /
`IN UINT8 MemoryDescriptorCount`), :46 `{`, :47
`BOOLEAN IsInvalid = FALSE;`, :50
`ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);`,
:53 `PerformQuickSort (..., CompareMemoryRegions);`, :56
`for (UINT8 i = 0; i < MemoryDescriptorCount - 1; i++) {`.

Return/exit tokens in 41-82: **no `return`** (VOID fn, harness
asserts x0); exits are exactly `continue;` x1 (:66, skips the
:70 check for that pair) and `CpuDeadLoop ();` x1 (:80, after
loop, harness count x1) — otherwise fall-through to `}` :82.
`CpuDeadLoop` noreturn-ness not proven here (token only).

Guard semantics (static): pair reaches :70 only when
`CurrentRegion->Address >= PcdSystemMemoryBase` (guard-true at
:65 takes `continue` :66). Note guard tests **current** region
address only; overlap = `EndAddress :62 > NextRegion->Address :70`.

## §2 Callers (Task 2)

Scopes quoted: `SiliciumPkg/Library/MemoryInitPeiLib/` (2 files:
`MemoryInitPei.c`, `MemoryInitPeiLib.inf`) + `SiliciumPkg/Sec/`
(`Sec.c/.h/.inf`, `AArch64/*.{c,S}`), files `.c/.h/.inf/.S`.
`*pei*` dir scan under `SiliciumPkg`: exactly 1 dir =
`Library/MemoryInitPeiLib` (harness recomputes). Token
`ValidateMemoryMap` hits: Lib x2, Sec x0 (total ≤5 sites, all):

| Site | Line (quoted) | Role |
|---|---|---|
| `Library/MemoryInitPeiLib/MemoryInitPei.c:43` | `ValidateMemoryMap (` | definition |
| `Library/MemoryInitPeiLib/MemoryInitPei.c:123` | `ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);` | **sole call** |

Called-before-AddHob-loop: **Y** — in caller fn `MemoryPeim`
:102-158 line order: :120 `GetMemoryMap (&MemoryDescriptor,
&MemoryDescriptorCount);` → :123 `ValidateMemoryMap (...)` →
:126 `for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {` →
:128 `AddHob (MemoryDescriptor[i]);` (120 < 123 < 126 < 128,
harness-asserted exact lines). So a ≥base adjacent overlap
dead-loops at :80 before any `AddHob` of that call; a <base
pair never reaches :70 and reaches `AddHob` :128 via the loop
(HOBADD1 `LINEAR-NO-CHECK` there, not re-litigated).

Boot context (SECMEM1, quoted): `Sec.c:80` `MemoryPeim
(UefiMemoryBase, UefiMemorySize)` is the entry into `:123`;
no other scoped caller exists.

## §3 PcdSystemMemoryBase + FD18 bases (Task 3)

Scope quoted: `Platforms/Samsung/a71Pkg/` recursive `.dec/.dsc`
(`a71.dec`, `a71.dsc`). Hits for `PcdSystemMemoryBase`: **x1
only** — `a71.dsc:68` (DEC x0, `a71.dec` is 0-byte/empty):

```dsc
68:   gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000
```
(under `# DDR Memory` comment :66; harness asserts :66 + :68.)

Value literal: `0x80000000` (decimal 2147483648).

FD18 bases-below basis — HOBADD1 quoted overlap pair bases
(HOBADD1 §3, harness re-checks vs `logs/phase-fd18desc1-parse.log`
actual addrs + `overlaps count 4`):

| Pair base (HOBADD1) | Value | `< 0x80000000`? | Margin `0x80000000 - base` |
|---|---|---|---|
| GPU_CC `0x05090000` | 84934656 | Y | 2063007744 |
| MDSS `0x0ae00000` | 182452224 | Y | 1965031424 |
| IMEM Base `0x14680000` | 343932928 | Y | 1805123584 |
| QTIMER `0x17c00000` | 399114240 | Y | 1749024768 |

Arithmetic: each base `< 0x80000000`, so `CurrentRegion->Address
< FixedPcdGet64 (PcdSystemMemoryBase)` :65 is true for all 4
current-region bases → `continue` :66 skips :70 → never sets
`IsInvalid` :74 → no `CpuDeadLoop` :80 from these pairs
(static read only; assumes pair's current = lower member after
sort :53, per HOBADD1 FD18 pair naming). ≥base pairs are the
only ones that can reach :70/:80.

## §4 Gaps

- Scope-bound: callers outside `MemoryInitPeiLib`+`Sec` (the
  only `*pei*` dir) not grepped; a non-static-external alias or
  function-pointer use elsewhere would not be seen. Def is
  `STATIC` :41, so any real call must be in this TU — sole
  in-TU call is :123 by line count.
- `CpuDeadLoop` body / noreturn property, `GetMemoryMap` source,
  sort comparator beyond :53 token: not traced this lane.
- PCD default in `ArmPkg` DEC (token-space owner) outside
  Platform DEC/DSC scope: not grepped; live effective value
  here is the `a71.dsc:68` override literal only.
- Runtime claim: none — whether :80 ever fires on-device
  depends on sorted descriptors ≥`0x80000000` overlapping,
  not proven (HOBADD1 static consequence only).

## Harness

`scripts/test-validmap1.py` (stdlib only, `nice -n 10`, ≤30 s):
live re-read asserts shas before/after (MEM/DSC/DEC/Sec.c),
`ValidateMemoryMap` 41-82 exact lines + ±8 tokens (:57/:61/:64/
:65-67/:69-71/:73-74/:78-80/:82), no-`return` + `CpuDeadLoop` x1
+ `continue` x1 in span, caller order :120/:123/:126/:128,
scoped grep Lib x2 (:43 def, :123 call) / Sec x0, `*pei*` dirs
== [`Library/MemoryInitPeiLib`], Pcd hits == `a71.dsc:68`
only + DEC empty, FD18 bases from parse log all `<0x80000000`
+ overlaps count 4, prior-audit tokens, verdict token.
`--seed`: copies `MemoryInitPei.c` to `tmp/phase-validmap1/`,
flips :65 `< FixedPcdGet64` → `> FixedPcdGet64`, same checks
on seed copy must FAIL rc1; seed + scratch deleted in-run.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-validmap1.py` | PASS rc0 | `logs/phase-validmap1-harness.log` |
| `nice -n 10 python3 scripts/test-validmap1.py --seed` | FAIL rc1 (by design) | `logs/phase-validmap1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-validmap1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL rc1 (by design) | `logs/phase-validmap1-seed-postcleanup.log` |

Cleanup: `tmp/phase-validmap1/` deleted entirely at end, verified
absent (`logs/phase-validmap1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-validmap1.py`,
`logs/phase-validmap1-*.log`. No other files changed.
