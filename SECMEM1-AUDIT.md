# SECMEM1 audit — InitializeMemory heap-consumption trace (live deep read Sec.c)

Lane SECMEM1 (LIGHT, read-only). Python stdlib read/grep only, `nice -n 10`,
≤45 s/run. No builds, no device/flash, no QEMU/network. Scratch only
`tmp/phase-secmem1/` (seed copy there in `--seed` run, deleted in-run;
dir removed at end, verified absent). Logs: `logs/phase-secmem1-*.log`.
Trees read-only (Sec.c sha256 spot before/after in harness + cleanup log).

**VERDICT: `SECMEM-HEAPUSE-NAMED`** — `InitializeMemory` defined only at
Sec.c:53-89 (full span, 37 lines, quoted §1; sole call SecMain :118);
heap flow `DXE Heap`/`DXE_Heap` (:62-63, returns discarded) →
`UefiMemoryRegion.Address/.Length` (:58 out-struct, uninitialised) →
`UefiMemoryBase`/`UefiMemorySize` (:66-67) → `HobConstructor` (:76) +
`PrePeiSetHobList` (:77) + `MemoryPeim` (:80); `BuildStackHob` (:86) is
PCD-only, no heap vars. `&&` guard :70 fires only if *both* copies are 0;
guard-false falls through to :76-88 (see §3). Gaps in §4.

Live file: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`
sha256 before: `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754`
(matches SECFB1 pin `9977edb1…8754`); after: see
`logs/phase-secmem1-cleanup.log` (identical).

## Read-first sources (quoted)

- `SECFB1-AUDIT.md`: Sec.c sha `9977edb1…8754`; SecMain order
  `PlatformInitialize` (:100) → `PrintFirmwareVersion` (:110) →
  `InitializeMemory` (:118); heap pair :62-63 discarded returns,
  `&&` guard :70 (D1 latent); heap def quoted :53-89 partial (:76
  `HobConstructor`, :80 `MemoryPeim`).
- `SILICIUMBUG1-AUDIT.md` D1 row: `Sec.c:58-73` heap lookup pair,
  `UefiMemoryRegion` uninitialised, helper `EFI_NOT_FOUND` without
  writing out-param (`MemoryMapHelper.c:33`), `&&` guard (`== 0 && == 0`
  :70) passes on garbage if both lookups miss — latent MED, unreachable
  with FD16/FD17 `"DXE Heap"` x1 present; patch spec = zero-init +
  status check + `||` guard.
- `SECFIX1-AUDIT.md`: D1 patch target context — decl :58
  (`UefiMemoryRegion = {0}`), lookups :62-63 (`Status = Locate…` +
  `EFI_ERROR` fallback), guard :70 (`EFI_ERROR (Status) || … == 0 || … == 0`);
  validated on scratch copy only, `NOT-APPLIED` anywhere (live sha pin
  above confirms Sec.c still carries the unpatched `&&` form).

## §1 Definition — scoped grep (Task 1)

Scope quoted: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/`
plus `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/`
(the only Pei-named dir under `SiliciumPkg`, rglob `*pei*` dir scan),
files `.c/.h/.inf/.S`. Hits for `InitializeMemory`: **x2 only** —
definition `Sec/Sec.c:55`, call `Sec/Sec.c:118`; zero hits in Pei scope.

Function span stated: **Sec.c:53-89** (`STATIC` :53 → closing `}` :89;
next function `SecMain` header :91-93). Full span is 37 lines (< 40),
quoted whole:

```c
53: STATIC
54: EFI_STATUS
55: InitializeMemory (VOID)
56: {
57:   EFI_STATUS                    Status;
58:   EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion;
59:   EFI_HOB_HANDOFF_INFO_TABLE   *HobList;
60:
61:   // Locate "DXE Heap" Memory Region
62:   LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);
63:   LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);
64:
65:   // Save UEFI Memory Details
66:   UINTN UefiMemoryBase = UefiMemoryRegion.Address;
67:   UINTN UefiMemorySize = UefiMemoryRegion.Length;
68:
69:   // Verify UEFI Memory Base
70:   if (UefiMemoryBase == 0 && UefiMemorySize == 0) {
71:     DEBUG ((EFI_D_ERROR, "Failed to Locate \"DXE Heap\" Memory Region!\n"));
72:     return EFI_NOT_FOUND;
73:   }
74:
75:   // Initialize HOB List
76:   HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));
77:   PrePeiSetHobList (HobList);
78:
79:   // Initialize MMU & Memory HOBs
80:   Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);
81:   if (EFI_ERROR (Status)) {
82:     return Status;
83:   }
84:
85:   // Build Stack HOB
86:   BuildStackHob (FixedPcdGet64 (PcdCPUCoresStackBase), FixedPcdGet32 (PcdCPUCorePrimaryStackSize));
87:
88:   return EFI_SUCCESS;
89: }
```

Call site (SecMain, for boot order): :118 `Status = InitializeMemory ();`
:119-121 `if (EFI_ERROR (Status)) { return; }` — unconditional (after
`#endif` :115, per SECFB1), so heap consumption gates all later HOB work.

## §2 Heap-region flow inside definition (Task 2)

No heap consumer is *defined* in Sec.c (`HobConstructor`,
`PrePeiSetHobList`, `MemoryPeim` are external callees; whole-file read
shows defs only for `ClearFrameBuffer`/`PrintFirmwareVersion`/
`InitializeMemory`/`SecMain`/`SecEntry`). Flow therefore stops at the
call boundary inside the definition. Variable flow (10 token lines):

| Sec.c line | Token (quoted) | Flow role |
|---|---|---|
| :58 | `EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion;` | out-struct (uninitialised, no `= {0}`) |
| :62 | `LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);` | space-name lookup, return discarded |
| :63 | `LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);` | underscore lookup, return discarded |
| :66 | `UINTN UefiMemoryBase = UefiMemoryRegion.Address;` | heap base copy-out |
| :67 | `UINTN UefiMemorySize = UefiMemoryRegion.Length;` | heap length copy-out |
| :70 | `if (UefiMemoryBase == 0 && UefiMemorySize == 0) {` | guard (see §3) |
| :76 | `HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));` | HOB-list creation over [Base, Base+Size) |
| :77 | `PrePeiSetHobList (HobList);` | publish HOB list pointer |
| :80 | `Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);` | MMU + memory HOBs over same region |
| :86 | `BuildStackHob (FixedPcdGet64 (PcdCPUCoresStackBase), …);` | **not heap-derived** — PCD stack region |

HOB creation tokens in-file: `HobConstructor` x1 (:76), `PrePeiSetHobList`
x1 (:77), `MemoryPeim` x1 (:80) — all consume the same
`UefiMemoryBase`/`UefiMemorySize` pair copied at :66-67. Nothing else in
the definition touches the heap region (no `ZeroMem`, no arithmetic on
base/size besides `Base + Size` top at :76).

## §3 Guard semantics live (Task 3)

Sec.c:70 ±6 lines (:64-76), re-quoted live — **MATCH** SECFB1 §1/D1
(`== 0 && == 0` at :70, body :71-72, fallthrough :76):

```c
64:
65:   // Save UEFI Memory Details
66:   UINTN UefiMemoryBase = UefiMemoryRegion.Address;
67:   UINTN UefiMemorySize = UefiMemoryRegion.Length;
68:
69:   // Verify UEFI Memory Base
70:   if (UefiMemoryBase == 0 && UefiMemorySize == 0) {
71:     DEBUG ((EFI_D_ERROR, "Failed to Locate \"DXE Heap\" Memory Region!\n"));
72:     return EFI_NOT_FOUND;
73:   }
74:
75:   // Initialize HOB List
76:   HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));
```

- **Guard-true** (`Base == 0 && Size == 0`, both): DEBUG :71 +
  `return EFI_NOT_FOUND;` :72; SecMain :119-121 sees `EFI_ERROR` and
  returns — no HOBs built.
- **Guard-false** (skip token: nothing — no `else`, no error path):
  control falls through :74 → executes §2 lines :76 `HobConstructor`,
  :77 `PrePeiSetHobList`, :80 `MemoryPeim`, :86 `BuildStackHob`, then
  `return EFI_SUCCESS;` :88; SecMain proceeds past :118. The only
  guard-false early exit is a `MemoryPeim` error at :81-83
  (`return Status;`).
- Guard-false means `NOT(Base==0 && Size==0)` = `Base != 0 || Size != 0`:
  valid heap passes, but so does (a) both-lookups-failed garbage
  (uninitialised :58 copies at :66-67, helper writes nothing on
  `EFI_NOT_FOUND` per D1) whenever garbage is not both-zero, and
  (b) either field alone zero. D1 latent exactly; SECFIX1 `||` +
  `EFI_ERROR (Status)` form is patched-spec only, not live.

## §4 Gaps

- Callee internals out of scope and not traced: `HobConstructor`
  (PHIT layout), `PrePeiSetHobList`, `MemoryPeim` (MMU/HOB build) live
  in external libs (PrePiLib / MemoryInitPeiLib); only their Sec.c call
  tokens + args above are named. Pei-scope grep found no
  `InitializeMemory` there, no callee text quoted.
- “Helper writes nothing on failure” rests on SILICIUMBUG1 D1 quote
  (`MemoryMapHelper.c:33`); that file is outside Sec/Pei scope, not
  re-read this lane.
- No runtime claim: both-miss garbage values are indeterminate by
  construction; unreachable today per D1 (FD16/FD17 `"DXE Heap"` x1).

## Harness

`scripts/test-secmem1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-read asserts Sec.c sha pin before/after, scoped-grep hits exactly
`Sec/Sec.c:55` + `:118` (Sec/ + MemoryInitPeiLib/, only Pei dir), def
span :53-89 tokens, heap-flow tokens :58/:62/:63/:66/:67/:70/:76/:77/
:80/:86 + order, guard ±6 :64-76 exact lines, guard-false tokens
:81-83/:88 + SecMain :119-121, prior-audit tokens (SECFB1/D1/SECFIX1),
this verdict token. `--seed`: copies Sec.c into `tmp/phase-secmem1/`,
flips guard `&&` → `||` (:70), same pinned check on seed copy must
FAIL rc1; seed + scratch dir deleted in-run.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-secmem1.py` | PASS rc0 | `logs/phase-secmem1-harness.log` |
| `nice -n 10 python3 scripts/test-secmem1.py --seed` | FAIL rc1 (by design) | `logs/phase-secmem1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-secmem1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL rc1 (by design) | `logs/phase-secmem1-seed-postcleanup.log` |

Cleanup: `tmp/phase-secmem1/` deleted entirely at end, verified absent
(`logs/phase-secmem1-cleanup.log`, written after deletion; Sec.c sha
after == before recorded there).
Deliverables ONLY: this audit, `scripts/test-secmem1.py`,
`logs/phase-secmem1-*.log`. No other files changed.
