# HOBADD1 audit — MemoryInitPei AddHob/CreateHob sequence

Lane HOBADD1 (LIGHT, read-only). Python stdlib grep/read only,
`nice -n 10`, ≤45 s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-hobadd1/` (seed copy there in `--seed` run,
deleted in-run; dir removed at end, verified absent). Logs:
`logs/phase-hobadd1-*.log`. Trees read-only (sha256 spot in harness).

**VERDICT: `HOBADD-SEQUENCE-NAMED`** — `MemoryPeim` span
`SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:102-158`
**MATCH** HOBCHAIN1 (file 158 lines, closing `}` :158); descriptor
loop :126-143 calls `AddHob(MemoryDescriptor[i])` :128 per region.
`AddHob` :86-100 (in-scope def) → `BuildResourceDescriptorHob` :93 /
`BuildMemoryAllocationHob` :98 → (outside scope, `HobLib`)
`CreateHob (EFI_HOB_TYPE_RESOURCE_DESCRIPTOR, …)` `Hob.c:169` /
`CreateHob (EFI_HOB_TYPE_MEMORY_ALLOCATION, …)` `Hob.c:866` →
`CreateHob` `Hob.c:101-144` starts `HandOffHob = GetHobList ();` :112.
Overlap: HOB loop itself `LINEAR-NO-CHECK` (no skip/merge in
:126-143 or :86-100); pre-loop `ValidateMemoryMap` :41-82 checks
adjacency but skips pairs with `Address < PcdSystemMemoryBase`
(:65-67), which covers all 4 FD18 overlaps (bases < `0x80000000`,
`a71.dsc:68`). Gaps per item §4. No `MaxMemMapCount` symbol live
(x0 in scope) — actual guard tokens are `MemoryDescriptorCount`
+ `MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT` (§1).

Live files (sha256): `MemoryInitPei.c`
`dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb`;
`Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c`
`93ef2e5e5ae3d9dcec6afc9f9cb7235a4e5aeefbb3a4151a84c06eb34ee66b62`;
`Platforms/Samsung/a71Pkg/a71.dsc`
`ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53`.

## Read-first sources (quoted)

- `HOBCHAIN1-AUDIT.md`: `MemoryPeim` def
  `MemoryInitPei.c:102-158`, params dead (`UefiMemoryBase`/
  `UefiMemorySize` only :105/:106), body tokens :120 `GetMemoryMap`,
  :123 `ValidateMemoryMap`, :128 `AddHob`, :146 `ArmConfigureMmu`,
  :154 `BuildMemoryTypeInformationHob`; `AddHob` :86-100 via
  :93/:98 → `CreateHob` `Hob.c:102`→`GetHobList` :112;
  `HobConstructor` `Hob.c:67-99`, S1 caller only `Sec.c:76`.
- `SECMEM1-AUDIT.md`: `InitializeMemory` `Sec.c:53-89` flow
  `HobConstructor` :76 → `PrePeiSetHobList` :77 →
  `MemoryPeim(UefiMemoryBase, UefiMemorySize)` :80 →
  `BuildStackHob` :86 (PCD-only, after `MemoryPeim`).
- `FD18DESC1-AUDIT.md`: FD18 descriptors count 89, `overlaps=4`
  (GPU_CC/GPU_CPR, MDSS/DISP_CC, IMEM pair, QTIMER pair `0xf0000`).

## §1 MemoryPeim live span + descriptor→HOB loop (Task 1)

Live re-read `MemoryInitPei.c:102-158` — **MATCH** HOBCHAIN1 span
(`MemoryPeim (` :104, params :105-106, close :158). Loop lines
(≤15 quoted):

```c
126:   for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {
128:     AddHob (MemoryDescriptor[i]);
131:     if (MemoryDescriptor[i].HobOption == HobOnlyNoCacheSetting) {
132:       continue;
136:     MemoryTable[Index].PhysicalBase = MemoryDescriptor[i].Address;
138:     MemoryTable[Index].Length       = MemoryDescriptor[i].Length;
142:     Index++;
143:   }
```

| Line | Token | Role |
|---|---|---|
| :109 | `MemoryTable[MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT] = {0};` | MMU table cap (no `MaxMemMapCount` symbol anywhere in lib, x0) |
| :113-114 | `MemoryDescriptorCount = 0;` / `Index = 0;` | count + MMU index init |
| :120 | `GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);` | descriptor source |
| :123 | `ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);` | pre-loop sort/overlap (§3) |
| :126 | `for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {` | **loop guard** (UINT8 i/count, no cap re-check in loop) |
| :128 | `AddHob (MemoryDescriptor[i]);` | per-region HOB build, **before** :131 continue |
| :131-133 | `HobOption == HobOnlyNoCacheSetting` → `continue;` | skips only MMU `MemoryTable` entry (:136-142), **not** the `AddHob` at :128 |
| :146 | `ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);` | after loop |
| :153-154 | `FeaturePcdGet (PcdPrePiProduceMemoryTypeInformationHob)` → `BuildMemoryTypeInformationHob ();` | gated other-class HOB |
| :157 | `return EFI_SUCCESS;` | dead params x1 each at :105/:106 only |

Cap assert lives in validator, not loop: :50
`ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);`

## §2 AddHob + CreateHob definitions (Task 2)

Scoped grep `MemoryInitPeiLib/` (`.c/.inf` only; 2 files):

| Token | Hits (live) |
|---|---|
| `AddHob` | `MemoryInitPei.c:86` def, `:128` call |
| `CreateHob` | **x0 in scope** (def outside, below) |
| `GetHobList` | **x0 in scope** |
| `BuildResourceDescriptorHob` | `:93` x1 |
| `BuildMemoryAllocationHob` | `:98` x1 |
| `BuildStackHob` | **x0 in scope** |
| `MemoryPeim` | `:104` x1 (def; Sec caller per HOBCHAIN1) |

`AddHob` definition :86-100 (whole, 15 lines):

```c
86: AddHob (IN EFI_MEMORY_REGION_DESCRIPTOR MemoryRegion)
89:   EFI_MEMORY_HOB_OPTION HobOption = MemoryRegion.HobOption;
92:   if (HobOption == AddMem || HobOption == AddDev || HobOption == HobOnlyNoCacheSetting) {
93:     BuildResourceDescriptorHob (MemoryRegion.ResourceType, MemoryRegion.ResourceAttribute, MemoryRegion.Address, MemoryRegion.Length);
97:   if (MemoryRegion.ResourceType == EFI_RESOURCE_SYSTEM_MEMORY || MemoryRegion.MemoryType == EfiRuntimeServicesData) {
98:     BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType);
100: }
```

Two **independent** `if`s, no `else`: both may fire for one region.

`CreateHob` definition — x0 in `MemoryInitPeiLib`, in
`Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c:101-144`
(`VOID *` :101), first 30 lines :101-130:

```c
101: VOID *
102: CreateHob (
103:   IN  UINT16  HobType,
104:   IN  UINT16  HobLength
106: {
112:   HandOffHob = GetHobList ();
117:   if (HobLength > MAX_UINT16 - 0x7) {
118:     return NULL;
121:   HobLength = (UINT16)((HobLength + 0x7) & (~0x7));
125:   if (FreeMemory < HobLength) {
126:     return NULL;
130:   ((EFI_HOB_GENERIC_HEADER *)Hob)->HobType   = HobType;
```

Rest :131-144 sets `HobLength`/`Reserved`, writes END header
`EFI_HOB_TYPE_END_OF_HOB_LIST` :137, advances
`EfiEndOfHobList`/`EfiFreeMemoryBottom`, `return Hob;` :143.
`GetHobList` def `Hob.c:41-45` → `return PrePeiGetHobList ();` :45.

HOB-type tokens per call class (AddHob path → `CreateHob`):

| Region class (AddHob guard) | Builder call | `CreateHob` type token | Class |
|---|---|---|---|
| `HobOption == AddMem \|\| AddDev \|\| HobOnlyNoCacheSetting` :92 | `BuildResourceDescriptorHob` :93 → def `Hob.c:160` | `EFI_HOB_TYPE_RESOURCE_DESCRIPTOR` `Hob.c:169` | ResourceDescriptor |
| `ResourceType == EFI_RESOURCE_SYSTEM_MEMORY \|\| MemoryType == EfiRuntimeServicesData` :97 | `BuildMemoryAllocationHob` :98 → def `Hob.c:853` | `EFI_HOB_TYPE_MEMORY_ALLOCATION` `Hob.c:866` (struct `EFI_HOB_MEMORY_ALLOCATION`) | Other (memory-alloc, **not stack**) |
| Stack | **none in AddHob/MemoryPeim** (`BuildStackHob` x0 in lib) | `EFI_HOB_TYPE_MEMORY_ALLOCATION` + `..._STACK` `Hob.c:786` via `BuildStackHob` `Hob.c:774` | Stack — only `Sec.c:86` after `MemoryPeim` (SECMEM1/HOBCHAIN1) |
| `FeaturePcdGet(...)` :153 | `BuildMemoryTypeInformationHob` :154 | proto only `Hob.c:26-29` in this read | Other (body untraced, gap) |

## §3 Overlap handling (Task 3)

FD18: `overlaps=4` (FD18DESC1). Two layers, opposite results:

**Pre-loop check exists** — `ValidateMemoryMap` :41-82, called :123
before loop :126 (quoted tokens):

```c
50:   ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);
53:   PerformQuickSort (MemoryDescriptor, MemoryDescriptorCount, sizeof (EFI_MEMORY_REGION_DESCRIPTOR), CompareMemoryRegions);
56:   for (UINT8 i = 0; i < MemoryDescriptorCount - 1; i++) {
62:     EFI_PHYSICAL_ADDRESS EndAddress = CurrentRegion->Address + CurrentRegion->Length;
65:     if (CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)) {
66:       continue;
70:     if (EndAddress > NextRegion->Address) {
74:       IsInvalid = TRUE;
79:   if (IsInvalid) {
80:     CpuDeadLoop ();
```

Adjacent-after-sort only (`[i]`/`[i+1]` :58-59); overlap →
`DEBUG ... Overlap!` :71 + `IsInvalid` → `CpuDeadLoop` :80
(before any `AddHob`). **But** :65-67 `continue` skips the check
entirely for `CurrentRegion->Address < PcdSystemMemoryBase`.
Live PCD: `a71.dsc:68`
`gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000`.
FD18 pair bases (FD18DESC1 parse log, harness-checked):
GPU_CC `0x05090000`, MDSS `0x0ae00000`, IMEM Base `0x14680000`,
QTIMER `0x17c00000` — all `< 0x80000000`, so all 4 FD18 overlaps
take the :66 skip and never reach :70.

**HOB loop + AddHob: `LINEAR-NO-CHECK`** — lines :126-143 and
:86-100 contain no `Overlap`/`IsInvalid`/`CpuDeadLoop`/`EndAddress`
token (harness asserts): every descriptor gets `AddHob` :128
unconditionally (even `HobOnlyNoCacheSetting`, whose :131
`continue` is after the call); no skip, merge, clamp, or dedup.
Consequence (static read, no runtime claim): FD18 MMIO overlaps
pass validation via the register skip, then `AddHob` emits a
per-descriptor HOB pair check per §2 guards for both members of
each pair. A ≥`0x80000000` adjacent overlap would dead-loop in
validation before the loop — opposite path, same quoted lines.

## §4 Gaps

- `CreateHob`/`GetHobList`: x0 in `MemoryInitPeiLib` scope; defs
  in Mu_Basecore `Hob.c` reached via `HobLib` (`MemoryInitPeiLib.inf`
  `[LibraryClasses] HobLib`, `#include <Library/HobLib.h>` :12).
  No build map/binary proof (no-builds cap); a DSC override of
  `HobLib` for this lib would not be seen here.
- `MaxMemMapCount`: token x0 live — any HOBCHAIN1-era name for the
  cap does not match live text; actuals are
  `MemoryDescriptorCount` (UINT8 :113/:126) +
  `MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT` (:50/:109). UINT8
  count + :56 `Count - 1` / :50 `Count - 1` underflow behaviour
  at count 0 not traced (no runtime claim).
- `GetMemoryMap` source, `BuildMemoryTypeInformationHob` body
  (proto `Hob.c:26-29` only), `ArmConfigureMmu` internals: out of
  scope, not traced. `HobOption` enum values beyond :92/:131
  tokens not expanded.
- Overlap⇒HOB consequence is static: whether downstream PEIM/DXE
  tolerates duplicate overlapping ResourceDescriptor/MemoryAlloc
  HOBs for the 4 MMIO pairs is not proven here.

## Harness

`scripts/test-hobadd1.py` (stdlib only, `nice -n 10`, ≤30 s):
live re-read asserts shas before/after, `MemoryPeim` :102-158 +
loop :120/:123/:126/:128/:131-142/:146/:153-157, dead params
x1 each, `AddHob` :86/:89/:92/:93/:97/:98 exact, scoped-grep
actuals (§2 table), `ValidateMemoryMap` :50/:53/:56/:62/:65-66/
:70/:74/:80, `LINEAR-NO-CHECK` token absence in :126-143+:86-100,
`CreateHob` `Hob.c:102/:112/:117/:125/:130` + class tokens
:169/:786/:866, `a71.dsc:68` PCD, FD18 pair bases
`<0x80000000`+`overlaps count 4`, prior-audit tokens, verdict
token. `--seed`: copies `MemoryInitPei.c` to
`tmp/phase-hobadd1/`, flips `AddHob (` → `AddHobX (` (:128),
same checks on seed copy must FAIL rc1; seed + scratch deleted
in-run.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-hobadd1.py` | PASS rc0 | `logs/phase-hobadd1-harness.log` |
| `nice -n 10 python3 scripts/test-hobadd1.py --seed` | FAIL rc1 (by design) | `logs/phase-hobadd1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-hobadd1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL rc1 (by design) | `logs/phase-hobadd1-seed-postcleanup.log` |

Cleanup: `tmp/phase-hobadd1/` deleted entirely at end, verified
absent (`logs/phase-hobadd1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-hobadd1.py`,
`logs/phase-hobadd1-*.log`. No other files changed.
