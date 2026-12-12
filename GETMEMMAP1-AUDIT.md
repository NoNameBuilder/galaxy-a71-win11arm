# GETMEMMAP1 audit — GetMemoryMap body + callers

Lane GETMEMMAP1 (LIGHT, read-only). Python stdlib grep/read only,
`nice -n 10`, ≤45 s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-getmemmap1/` (seed copy there during seeded
run, deleted at end, verified absent). Logs
`logs/phase-getmemmap1-*.log`. Source trees read-only; sha256 spot
in every harness log.

**VERDICT: `GETMEMMAP-CALLERS-NAMED`** — body `MemoryMapLib.c:114-123`
MATCH MEMMAPTAIL1 (sha `3f4872e5…cbfde99` both scopes; return-by-
out-param: `*MemoryDescriptor = gMemoryDescriptor;` :121, `*MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);` :122 → 71,
`MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128` bound only);
prototype `MemoryMapLib.h:118-121`; scoped callers (MemoryInitPeiLib
+ Sec + Pei dirs): **1 unique bare call site**,
`MemoryInitPei.c:120` in `MemoryPeim`, Sec x0, Mu Pei dirs x0.
Out-of-scoped-scope cross-check (§4): 2 more bare calls in
`MemoryMapHelperLib`, 4 `gBS->GetMemoryMap` (BootServices, distinct).

## Read-first sources (quoted)

- `MEMMAPTAIL1-AUDIT.md`: post-array :114–:123 `GetMemoryMap` only;
  :121 `*MemoryDescriptor      = gMemoryDescriptor;`, :122
  `*MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);`;
  `Base.h:1411` `#define ARRAY_SIZE(Array)  (sizeof (Array) / sizeof ((Array)[0]))`;
  `MemoryMapLib.h:11` `#define MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128`;
  prototype `MemoryMapLib.h:119-121`.
- `HOBADD1-AUDIT.md`: `MemoryPeim` `MemoryInitPei.c:102-158`, loop
  :126–:143, call :120 `GetMemoryMap`, `ValidateMemoryMap` :123,
  `AddHob` :128 — consumer loop named in §2 below.

File identity (live spot):

| Scope | Path | Bytes | Lines | sha256 |
|---|---|---|---|---|
| uefi (a71) | `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | 9123 | 123 | `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` |
| hakios vendored | `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | 9123 | 123 | `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` MATCH |
| header | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h` | 4364 | 123 | `c60c4b80e81388d40148cc014a25f22a20a89a1722c6dd0f1e784efa3268816b` |
| caller | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` | 4891 | 158 | `dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb` |
| helper x-check | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c` | 1635 | 67 | `ec9c5e0f7b9a23fabb8ad7316906742139e0c8f8e49fec74f91a7822b41d5c79` |
| Sec x-check | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c` | 5158 | 184 | `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754` |

## §1 Task 1 — body live :114–:123 verbatim (MATCH MEMMAPTAIL1)

Live read `MemoryMapLib.c:114-123` full (return tokens verbatim):

```c
<blank :114>
VOID
GetMemoryMap (
  OUT EFI_MEMORY_REGION_DESCRIPTOR **MemoryDescriptor,
  OUT UINT8                         *MemoryDescriptorCount)
{
  // Pass Data
  *MemoryDescriptor      = gMemoryDescriptor;
  *MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);
}
```

Return shape: function returns `VOID` (:115) — no `return` statement;
descriptor pointer via out-param `*MemoryDescriptor` (:121 token
`gMemoryDescriptor`), count via out-param `*MemoryDescriptorCount`
(:122 token `ARRAY_SIZE (gMemoryDescriptor)`). Macro `Base.h:1411`
`sizeof (Array) / sizeof ((Array)[0])` → 71 counted entries
(MEMMAPTAIL1), no literal `71`; bound
`MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128` (`MemoryMapLib.h:11`)
enforced only at `MemoryInitPei.c:50` assert (HOBADD1 §1).

## §2 Task 2 — scoped callers (table)

Grep scopes (`GetMemoryMap`, `.c/.h/.inf/.dsc/.dec`, live counts):

| Scope | Dir(s) | Files | Bare hits |
|---|---|---|---|
| MemoryInitPeiLib | `SiliciumPkg/Library/MemoryInitPeiLib` | 2 | 1 (`MemoryInitPei.c:120`) |
| Sec (Silicium) | `SiliciumPkg/Sec` | 4 | 0 |
| Sec (Mu Arm) | `Mu_Basecore/ArmPlatformPkg/Sec` | 4 | 0 |
| Pei dirs (Silicium+a71Pkg, name~`*pei*`) | `SiliciumPkg/Library/MemoryInitPeiLib` only (= scope 1, overlap — not a 2nd site) | 2 | 1 (same :120) |
| Pei dirs (Mu ArmPlatformPkg) | `PlatformPei`, `MemoryInitPei`, `PeilessSec` (whole `ArmPlatformPkg` walk 62 files) | — | 0 |
| **Scoped unique bare callers** | | | **1 site** |

Caller `MemoryInitPei.c` returned-pointer use (8 lines quoted):

```c
110:   EFI_MEMORY_REGION_DESCRIPTOR *MemoryDescriptor                                    = NULL;
113:   UINT8                         MemoryDescriptorCount                               = 0;
120:   GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);
123:   ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);
126:   for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {
128:     AddHob (MemoryDescriptor[i]);
131:     if (MemoryDescriptor[i].HobOption == HobOnlyNoCacheSetting) {
136:     MemoryTable[Index].PhysicalBase = MemoryDescriptor[i].Address;
```

Role: `:120` fills both outs; count bounds validate :123 and the
`MemoryDescriptor[i]` loop :126; pointer dereferenced at :128/:131/
:136 (HOBADD1 loop :126-143). Sec caller indirect only:
`Sec.c:80` `Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);`
→ `MemoryPeim` → :120 (SECMEM1/HOBADD1).

## §3 Task 3 — prototype

Declaration (header, 1 hit in `Include/Library` walk, 17 files):

```c
118: VOID
119: GetMemoryMap (
120:   OUT EFI_MEMORY_REGION_DESCRIPTOR **MemoryDescriptor,
121:   OUT UINT8                         *MemoryDescriptorCount);
```

Path: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h:118-121`
(doc :112-116 `This Function returns the Memory Map Data.` /
`@param[out] MemoryDescriptorCount        - The Number of Entries in the Memory Map.`;
`;` :121 vs `{` body :119 def). Caller includes it:
`MemoryInitPei.c:10` `#include <Library/MemoryMapLib.h>`.

## §4 Cross-check outside scoped dirs (gap guard, not scoped count)

Wider walk `SiliciumPkg` (93 files, 8 `GetMemoryMap` hits): bare
library calls = 3 — §2 :120 plus `MemoryMapHelperLib` x2 (quoted
tokens only): `MemoryMapHelper.c:18` / `:51`
`GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);`, loops
`:21` / `:54` `for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {`,
uses `MemoryDescriptor[i].Name` :23 / `.Address` :56. Plus 4 distinct
BootServices hits `gBS->GetMemoryMap` (`SmBiosTable.c:326,343`,
`RamManager.c:161,178`) — different API, excluded from bare count.
`a71Pkg` walk (18 files): only definition :116.

Gaps: any caller outside `a71/uefi` Silicium+a71Pkg+ArmPlatformPkg
walks (e.g. other Platforms' `MemoryMapLib` copies) out of scope;
DSC `MemoryMapLib` class resolution for helper/Pei not traced;
no build/runtime proof (no-builds cap).

## Harness

`scripts/test-getmemmap1.py` (stdlib, read-only): live re-read
both `MemoryMapLib.c` scopes (sha pin, 9123 B, 123 lines, :114–:123
verbatim, :121/:122 return tokens, `ARRAY_SIZE`/71/no-literal,
`Base.h:1411`, MAX128), header :118–:121, scoped-grep actuals
(MemoryInitPeiLib 1@ :120, Sec-Silicium 0, Sec-Mu 0, Mu Pei 0,
SiliciumPkg-wide bare 3 + `gBS->` 4, Helper :18/:51), caller 8
quoted lines + HOBADD tokens, prior-audit tokens. `--seed`: scratch
copy `tmp/phase-getmemmap1/seed-MemoryMapLib.c`,
`*MemoryDescriptor      = gMemoryDescriptor;` →
`gMemoryDescriptorX;` flip, must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-getmemmap1.py` | PASS rc0 (pre-cleanup) | `logs/phase-getmemmap1-harness.log` |
| `nice -n 10 python3 scripts/test-getmemmap1.py --seed` | FAIL as required rc1 | `logs/phase-getmemmap1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-getmemmap1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-getmemmap1-seed-postcleanup.log` |

Cleanup: `tmp/phase-getmemmap1/` deleted entirely, verified absent
(`logs/phase-getmemmap1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-getmemmap1.py`,
`logs/phase-getmemmap1-*.log`. No builds/device/flash/QEMU tested
(static source evidence only).

## Verdict

`GETMEMMAP-CALLERS-NAMED` — body :114–:123 `VOID GetMemoryMap`
out-params `*MemoryDescriptor = gMemoryDescriptor;` /
`*MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);` (71,
MAX128 bound); prototype `MemoryMapLib.h:118-121`; scoped unique
caller 1 site `MemoryInitPei.c:120` (`MemoryPeim` loop :126),
Sec/Pei-Mu x0; gaps §4.
