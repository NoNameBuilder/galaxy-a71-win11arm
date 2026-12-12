# HOBCHAIN1 audit — HobConstructor + PrePeiSetHobList + MemoryPeim chain

Lane HOBCHAIN1 (LIGHT, read-only). Python stdlib grep/read only,
`nice -n 10`, ≤45 s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-hobchain1/` (seed copy there in `--seed` run,
deleted in-run; dir removed at end, verified absent). Logs:
`logs/phase-hobchain1-*.log`. Trees read-only (Sec.c sha256 spot
before/after in harness + cleanup log).

**VERDICT: `HOBCHAIN-LINKS-NAMED`** — chain named end-to-end (def +
caller table §4): `Sec/Sec.c:76` `HobConstructor(UefiMemoryBase,
UefiMemorySize, UefiMemoryBase, UefiMemoryBase+UefiMemorySize)`
→ def outside S1 at `Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c:67-99`
(HANDOFF+END list at `EfiFreeMemoryBottom`, `return Hob` :98);
`Sec.c:77` `PrePeiSetHobList(HobList)` → def outside S1 at
`Mu_Basecore/ArmPlatformPkg/Library/PrePiHobListPointerLib/PrePiHobListPointer.c:37-46`
(`ArmWriteTpidrurw((UINTN)HobList)` :43, publishes in TPIDRURW, no
memory global); `Sec.c:80` `MemoryPeim(UefiMemoryBase,
UefiMemorySize)` → def **in S1** at
`SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:102-158`,
which never names `GetHobList`/`HobList` and never uses its two
heap params in the body — it consumes the published list indirectly
via `AddHob`→`BuildResourceDescriptorHob`/`BuildMemoryAllocationHob`
→`CreateHob`→`GetHobList`→`PrePeiGetHobList`→`ArmReadTpidrurw`.
`BuildStackHob` (`Sec.c:86`, PCD args) is after `MemoryPeim`, same
`CreateHob` path, not inside `MemoryPeim`. Gaps per link in §4.

Live files: Sec.c `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`
sha256 `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754`
(matches SECMEM1/SECFB1 pin); upstream tree
`/home/signalss/a71/uefi/Mu_Basecore/`.

## Read-first sources (quoted)

- `SECMEM1-AUDIT.md`: Sec.c:53-89 `InitializeMemory`, heap :62-63 →
  `UefiMemoryBase`/`UefiMemorySize` :66-67 → `HobConstructor` :76 +
  `PrePeiSetHobList` :77 + `MemoryPeim` :80; `BuildStackHob` :86
  PCD-only; verdict `SECMEM-HEAPUSE-NAMED`; §4 callee internals
  explicitly out of scope there (this lane traces them).
- `SECFB1-AUDIT.md`: SecMain order `PlatformInitialize` (:100) →
  `PrintFirmwareVersion` (:110) → `InitializeMemory` (:118);
  verdict `SECFB-SECC-NAMED`, same sha pin.

## Scopes (quoted)

- **S1 (task scope):** `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/`
  + `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/`
  (the only Pei-named dir under SiliciumPkg per SECMEM1), files
  `.c/.h/.inf/.S`.
- **S2 (linked upstream, resolved from Sec.inf + DSC, §4):**
  `Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/` (`Hob.c`),
  `Mu_Basecore/ArmPlatformPkg/Library/PrePiHobListPointerLib/`
  (`PrePiHobListPointer.c`), headers
  `Mu_Basecore/EmbeddedPkg/Include/Library/PrePiLib.h` +
  `.../PrePiHobListPointerLib.h`. S1-only counts below; S2 sites
  named separately so counts never mix scopes silently.

## §1 HobConstructor (Task 1)

S1 grep: **`HobConstructor` x1 — caller only** `Sec/Sec.c:76`:
`HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));`
Definition x0 in S1; `CreateHobList` x0 in S1 and in S2 `Hob.c`
(creation token is `HobConstructor` + `CreateHob`, no `CreateHobList`
symbol). Proto (S2): `EmbeddedPkg/Include/Library/PrePiLib.h:273-279`
(`EFI_HOB_HANDOFF_INFO_TABLE *` :273, `HobConstructor (` :274).

Definition (S2): `EmbeddedPkg/Library/PrePiHobLib/Hob.c:67-99`
(33 lines; creation tokens ≤15 quoted):

```c
67: EFI_HOB_HANDOFF_INFO_TABLE *
68: HobConstructor (
69:   IN VOID   *EfiMemoryBegin,
70:   IN UINTN  EfiMemoryLength,
71:   IN VOID   *EfiFreeMemoryBottom,
72:   IN VOID   *EfiFreeMemoryTop
74: {
78:   Hob    = EfiFreeMemoryBottom;
79:   HobEnd = (EFI_HOB_GENERIC_HEADER *)(Hob+1);
81:   Hob->Header.HobType   = EFI_HOB_TYPE_HANDOFF;
82:   Hob->Header.HobLength = sizeof (EFI_HOB_HANDOFF_INFO_TABLE);
85:   HobEnd->HobType   = EFI_HOB_TYPE_END_OF_HOB_LIST;
92:   Hob->EfiMemoryTop        = (UINTN)EfiMemoryBegin + EfiMemoryLength;
93:   Hob->EfiMemoryBottom     = (UINTN)EfiMemoryBegin;
94:   Hob->EfiFreeMemoryTop    = (UINTN)EfiFreeMemoryTop;
95:   Hob->EfiFreeMemoryBottom = (EFI_PHYSICAL_ADDRESS)(UINTN)(HobEnd+1);
96:   Hob->EfiEndOfHobList     = (EFI_PHYSICAL_ADDRESS)(UINTN)HobEnd;
98:   return Hob;
99: }
```

Caller mapping at Sec.c:76: `EfiMemoryBegin = EfiFreeMemoryBottom =
UefiMemoryBase`, `EfiMemoryLength = UefiMemorySize`,
`EfiFreeMemoryTop = UefiMemoryBase + UefiMemorySize` — so the
HANDOFF table (sizeof :82) + END header (:85-87) are written at the
heap base itself, free memory starts at `HobEnd+1` (:95), and the
returned pointer is exactly `UefiMemoryBase`. No allocation, no
`CreateHobList` call.

## §2 PrePeiSetHobList (Task 2)

S1 grep: **`PrePeiSetHobList` x1 — caller only** `Sec/Sec.c:77`
`PrePeiSetHobList (HobList);` Definition x0 in S1. S2 sites (≤10):

| # | Site | Kind |
|---|---|---|
| 1 | `Sec/Sec.c:77` `PrePeiSetHobList (HobList);` | S1 caller (only S1 site) |
| 2 | `ArmPlatformPkg/Library/PrePiHobListPointerLib/PrePiHobListPointer.c:39` | S2 definition |
| 3 | `EmbeddedPkg/Include/Library/PrePiHobListPointerLib.h:33` `PrePeiSetHobList (` | S2 proto |
| 4 | `EmbeddedPkg/Library/PrePiHobLib/Hob.c:60` `return PrePeiSetHobList (HobList);` | S2 caller (in `SetHobList` wrapper :54-61) |

Definition span `PrePiHobListPointer.c:37-46` (whole body):

```c
37: EFI_STATUS
38: EFIAPI
39: PrePeiSetHobList (
40:   IN  VOID  *HobList
41:   )
42: {
43:   ArmWriteTpidrurw ((UINTN)HobList);
44:
45:   return EFI_SUCCESS;
46: }
```

Get counterpart (same file :22-29): `PrePeiGetHobList (` :24 →
`return (VOID *)ArmReadTpidrurw ();` :28. And
`EmbeddedPkg/Library/PrePiHobLib/Hob.c:41-46` `GetHobList (VOID)`
→ `return PrePeiGetHobList ();` :45. So "publish" = write the
pointer into the TPIDRURW CPU register; "consume" = read it back.
There is no `HobList` memory variable in either tree.

## §3 MemoryPeim consumer (Task 3)

S1 grep: **`MemoryPeim` x3** — caller `Sec/Sec.c:80`
`Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);`, proto
`Sec/Sec.h:25` `MemoryPeim (`, definition
`Library/MemoryInitPeiLib/MemoryInitPei.c:104`. Definition ±8
(:96-112; :96-100 is the tail of helper `AddHob`):

```c
96:   // Build Memory Allocation HOB
97:   if (MemoryRegion.ResourceType == EFI_RESOURCE_SYSTEM_MEMORY || MemoryRegion.MemoryType == EfiRuntimeServicesData) {
98:     BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType);
99:   }
100: }
101:
102: EFI_STATUS
103: EFIAPI
104: MemoryPeim (
105:   IN EFI_PHYSICAL_ADDRESS UefiMemoryBase,
106:   IN UINT64               UefiMemorySize)
107: {
108:   EFI_STATUS                    Status                                              = EFI_SUCCESS;
109:   ARM_MEMORY_REGION_DESCRIPTOR  MemoryTable[MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT] = {0};
110:   EFI_MEMORY_REGION_DESCRIPTOR *MemoryDescriptor                                    = NULL;
111:   VOID                         *TranslationTableBase                                = NULL;
112:   UINTN                         TranslationTableSize                                = 0;
```

Body first tokens (live re-verified, :117-158):

| Line | Token | Role |
|---|---|---|
| :120 | `GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);` | descriptor source (not heap args) |
| :123 | `ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);` | sort/overlap check |
| :128 | `AddHob (MemoryDescriptor[i]);` | per-region HOB build (def :86) |
| :146 | `Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);` | MMU from same descriptors |
| :154 | `BuildMemoryTypeInformationHob ();` | gated by `FeaturePcdGet (PcdPrePiProduceMemoryTypeInformationHob)` :153 |
| :157 | `return EFI_SUCCESS;` | (error early-return only from MMU :147-150) |

HOB-consumption relation (the SECMEM1 question): inside
`MemoryInitPei.c`, `GetHobList` x0, `BuildStackHob` x0, `HobList`
x0, and `UefiMemoryBase`/`UefiMemorySize` occur **only** at
signature :105/:106 (x1 each in file) — the heap params are dead
in the body. Consumption is indirect via `AddHob` (:86-100):
:93 `BuildResourceDescriptorHob (MemoryRegion.ResourceType, …)`
and :98 `BuildMemoryAllocationHob (MemoryRegion.Address,
MemoryRegion.Length, MemoryRegion.MemoryType);` — both defined in
S2 `PrePiHobLib/Hob.c` (`BuildResourceDescriptorHob (` :160 →
`Hob = CreateHob (EFI_HOB_TYPE_RESOURCE_DESCRIPTOR, …)` :169;
`BuildMemoryAllocationHob (` :853 → `CreateHob
(EFI_HOB_TYPE_MEMORY_ALLOCATION, …)` :866), and `CreateHob`
(`Hob.c:102`) starts `HandOffHob = GetHobList ();` :112. Hence
`MemoryPeim` depends on Sec.c:77 having published the list —
otherwise `ArmReadTpidrurw()` at `CreateHob` time returns whatever
TPIDRURW held before. `BuildStackHob` (SECMEM1 :86, S2 def
`Hob.c:774` → `CreateHob (EFI_HOB_TYPE_MEMORY_ALLOCATION, …`
:786) runs in Sec.c **after** `MemoryPeim` returns, same path,
PCD stack args — not a `MemoryPeim` internal.

## §4 Def + caller table, linkage, gaps per link

| Link | Caller site | Definition site | Linked instance (text proof) |
|---|---|---|---|
| `HobConstructor` | `Sec/Sec.c:76` (S1 x1) | `Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c:67-99`; proto `PrePiLib.h:274` | `Sec.inf:35 PrePiLib`, `:48 HobLib`; `SiliciumPkg.dsc.inc:196 PrePiLib\|EmbeddedPkg/.../PrePiLib.inf`, SEC section `:344-345 HobLib\|EmbeddedPkg/Library/PrePiHobLib/PrePiHobLib.inf` |
| `PrePeiSetHobList` | `Sec/Sec.c:77` (S1 x1); wrapper `Hob.c:60` | `Mu_Basecore/ArmPlatformPkg/Library/PrePiHobListPointerLib/PrePiHobListPointer.c:37-46`; proto `PrePiHobListPointerLib.h:33` | `Sec.inf:40 PrePiHobListPointerLib`; `dsc.inc:348` (SEC) `PrePiHobListPointerLib\|ArmPlatformPkg/.../PrePiHobListPointerLib.inf` |
| `MemoryPeim` | `Sec/Sec.c:80` (S1 x1 of x3) | `SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:102-158`; proto `Sec/Sec.h:23-28` | `Sec.inf:43 MemoryInitPeiLib`; `dsc.inc:176 MemoryInitPeiLib\|SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPeiLib.inf` |

Gaps per link:

- **HobConstructor:** named, but S1 contains no definition — a
  Sec/Pei-trees-only read stops at the call boundary (gap closed
  only by following Sec.inf/DSC into Mu_Basecore S2). Linkage is
  DSC/INF text only; no build map/binary proof in this lane (no
  builds cap), so a different SEC `HobLib` override upstream of
  `dsc.inc` would not be seen. `EfiMemoryBegin`/`Length` fields
  (:92-93) come from the caller, not re-validated here.
- **PrePeiSetHobList:** named def+proto+wrapper caller. Gaps:
  publish target is TPIDRURW register state, whose pre-Sec.c:77
  value is untraced (out of scope); the `SetHobList` wrapper
  caller (`Hob.c:60`) has no S1 caller (S1 `SetHobList` hits are
  only the `PrePeiSetHobList` substring at Sec.c:77); return
  `EFI_SUCCESS` is ignored by the Sec.c:77 caller (bare statement,
  per SECMEM1).
- **MemoryPeim:** def in S1, but body ignores its
  `UefiMemoryBase`/`UefiMemorySize` params (:105-106 only
  occurrences) — HOB contents derive from `GetMemoryMap`
  descriptors (:120), so the heap region enters `MemoryPeim`
  only nominally; real HOB-list coupling is the implicit
  TPIDRURW publish at Sec.c:77, two calls earlier. `GetHobList`
  is reached only inside S2 `CreateHob` (:112), not in S1 text.
  `BuildMemoryTypeInformationHob` body not traced (decl
  `MemoryInitPei.c:14-15` + `Hob.c:26-29`, call :154);
  `ArmConfigureMmu` internals out of scope. No runtime claim:
  order 76<77<80<86 is static call order in `InitializeMemory`.

## Harness

`scripts/test-hobchain1.py` (stdlib only, `nice -n 10`, ≤30 s):
live re-read asserts Sec.c sha pin before/after, S1 scoped-grep
actuals (`HobConstructor`=[Sec.c:76], `PrePeiSetHobList`=[Sec.c:77],
`MemoryPeim`=[Sec.c:80, Sec.h:25, MemoryInitPei.c:104],
`GetHobList`/`CreateHobList`=[], `BuildStackHob`=[Sec.c:86]),
Sec.c chain lines :66/:76/:77/:80/:86 + order, HobConstructor def
:67-99 tokens + proto `PrePiLib.h:274`, `GetHobList`/`CreateHob`
:41/:45/:112, `SetHobList` wrapper :60, PrePei def :24/:28/:39/
:43/:45/:46 + proto `PrePiHobListPointerLib.h:21/:33`, Sec.inf
:35/:40/:43/:48 + DSC :176/:196/:344/:345/:348 linkage,
`MemoryPeim` def :102-107 + body :120/:123/:128/:146/:154/:157
+ `AddHob` :86/:93/:98 + absences (`GetHobList`/`BuildStackHob`/
`HobList` x0, params x1 each), `Build*`→`CreateHob` :169/:786/:866,
prior-audit tokens (SECMEM1/SECFB1), this verdict token.
`--seed`: copies Sec.c into `tmp/phase-hobchain1/`, flips
`PrePeiSetHobList` → `PrePeiSetHobListX` (:77), same pinned check
on seed copy must FAIL rc1; seed + scratch dir deleted in-run.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-hobchain1.py` | PASS rc0 | `logs/phase-hobchain1-harness.log` |
| `nice -n 10 python3 scripts/test-hobchain1.py --seed` | FAIL rc1 (by design) | `logs/phase-hobchain1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-hobchain1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL rc1 (by design) | `logs/phase-hobchain1-seed-postcleanup.log` |

Cleanup: `tmp/phase-hobchain1/` deleted entirely at end, verified
absent (`logs/phase-hobchain1-cleanup.log`, written after deletion;
Sec.c sha after recorded there).
Deliverables ONLY: this audit, `scripts/test-hobchain1.py`,
`logs/phase-hobchain1-*.log`. No other files changed.
