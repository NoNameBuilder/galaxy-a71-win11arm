# MEMMAPTAIL1 audit — MemoryMapLib.c descriptor array tail read

Lane MEMMAPTAIL1 (LIGHT, read-only). Python stdlib read/grep only,
`nice -n 10`, ≤30 s/run. No builds, no device/flash, no QEMU/network.
Scratch only `tmp/phase-memmaptail1/` (seed copy there during seeded
run, deleted at end, verified absent). Logs `logs/phase-memmaptail1-*.log`.
Source trees read-only; file sha256 spot in every harness log.

**VERDICT: `MEMMAPTAIL-TAIL-NAMED`** — live tail :100–:123 MATCH
MEMMAPLIB1 tail rows/headline: last 3 named entries
`APSS_ACTPM_WRAP`:106, `MDSS`:107, `SMMU`:108; terminator :109–:113
(`};` :113); count derived by `ARRAY_SIZE (gMemoryDescriptor)`
(`sizeof (Array) / sizeof ((Array)[0])`), no literal `71`; post-array
:114–:123 is one function definition only, `GetMemoryMap`.

## §1 Sources read first + file identity (live spot)

- MEMMAPLIB1-AUDIT.md §1b/§2 (read first): file sha
  `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`,
  9123 B, 123 lines, array span :18–:113, 71 entries, first :22
  `SEC DEBUG/LOG`, last :108 `SMMU`; tail rows idx67 QTIMER :104,
  idx70 MDSS :107, idx68 APSS_WDT_TMR1 :105, idx71 SMMU :108.

| Scope | Path | Bytes | Lines | sha256 spot |
|---|---|---|---|---|
| uefi (a71) | `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | 9123 | 123 | `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` MATCH |
| hakios vendored | `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | 9123 | 123 | `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` MATCH |

Both scopes byte-identical (`3f4872e5…cbfde99` MATCH, headline match).

## §2 Task 1 — live :100–:123 quoted full segment (MATCH MEMMAPLIB1)

Live read, `:100`–`:123` verbatim (uefi scope; hakios identical):

```c
  {"L3_CLK_CTL", 0x18284000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
  {"APSS_RSC_RSCCR", 0x18200000, 0x00030000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
  {"APSS_GIC500_GICD", 0x17A00000, 0x00010000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
  {"APSS_GIC500_GICR", 0x17A60000, 0x00100000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
  {"QTIMER", 0x17C00000, 0x00110000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
  {"APSS_WDT_TMR1", 0x17C10000, 0x00001000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
  {"APSS_ACTPM_WRAP", 0x18300000, 0x000B0000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
  {"MDSS", 0x0AE00000, 0x00134000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},
  {"SMMU", 0x15000000, 0x000D0000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},

  // Device Regions (AddDev entries above)

  // Register Regions (AddDev MMAP_IO entries above)
};
```

Lines :114–:123 continuation quoted in §4 (verbatim there).

Last 3 named entries + terminator (MATCH MEMMAPLIB1 §2 rows idx69–71):

| Line | Name | Base | Size | MEMMAPLIB1 |
|---|---|---|---|---|
| 106 | APSS_ACTPM_WRAP | 0x18300000 | 0x000B0000 | idx69 MATCH |
| 107 | MDSS | 0x0AE00000 | 0x00134000 | idx70 MATCH (headline) |
| 108 | SMMU | 0x15000000 | 0x000D0000 | idx71 MATCH (last) |

Terminator lines verbatim: `:109` ``, `:110`
`  // Device Regions (AddDev entries above)`, `:111` ``, `:112`
`  // Register Regions (AddDev MMAP_IO entries above)`, `:113` `};`
(array close). Headline in-segment: QTIMER :104
`0x17C00000`+`0x00110000` MATCH MEMMAPLIB1 idx67 (boot priority).

## §3 Task 2 — count macro (grep scopes quoted, ≤8 definition lines)

Grep scopes: a71 uefi tree `/home/signalss/a71/uefi` for
`MemoryDescriptorCount` / `ARRAY_SIZE` / `MAX_ARM_MEMORY_REGION`
(.c/.h); definitions pinned live below (path + verbatim):

1. `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:122`: `  *MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);`
2. `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:118`: `  OUT UINT8                         *MemoryDescriptorCount)`
3. `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:121`: `  *MemoryDescriptor      = gMemoryDescriptor;`
4. `/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Base.h:1411`: `#define ARRAY_SIZE(Array)  (sizeof (Array) / sizeof ((Array)[0]))`
5. `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h:11`: `#define MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128`
6. `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h:116`: `  @param[out] MemoryDescriptorCount        - The Number of Entries in the Memory Map.`
7. `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h:121`: `  OUT UINT8                         *MemoryDescriptorCount);`
8. `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:50`: `  ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);`

How 71 derived: count is computed, not a literal. `:122` assigns
`ARRAY_SIZE (gMemoryDescriptor)`; Base.h:1411 expands that to
`sizeof (Array) / sizeof ((Array)[0])` — `sizeof` whole array divided
by `sizeof` element [0] — i.e. element count of `gMemoryDescriptor[]`
(:18–:113). Live entry parse over that span = **71** entries, so the
macro yields 71 at compile time. No standalone literal `71` token in
MemoryMapLib.c (harness asserts none). `MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT`
128 (MemoryMapLib.h:11) is an upper bound only, enforced by the
MemoryInitPei.c:50 assert — not the derivation.

## §4 Task 3 — post-array content :114–:123 class

Live lines :114–:123 verbatim:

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

Class: exactly one function definition follows the array — no other
data/code in :114–:123. Function names (≤6): `GetMemoryMap` (:116)
only. It is the accessor pairing the descriptor pointer (:121) with
the derived count (:122) declared in MemoryMapLib.h:119–121.

## Harness

`scripts/test-memmaptail1.py` (stdlib, read-only): live re-read both
scopes — sha pin `3f4872e5…cbfde99`, 9123 B, 123 lines, :100–:123
verbatim (24 lines), terminator :109–:113, last-3 (:106–:108),
71-entry count, QTIMER :104 headline, the 8 count-macro lines above
(`sizeof`/`[0]` tokens, no literal `71`), post-array
`[GetMemoryMap]` only, MEMMAPLIB1 + this-audit tokens. `--seed`:
scratch copy `tmp/phase-memmaptail1/seed-MemoryMapLib.c`,
`"SMMU"`→`"SMMUx"` flip, must FAIL rc1.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-memmaptail1.py` | PASS rc0 (pre-cleanup) | `logs/phase-memmaptail1-harness.log` |
| `nice -n 10 python3 scripts/test-memmaptail1.py --seed` | FAIL as required rc1 | `logs/phase-memmaptail1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-memmaptail1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-memmaptail1-seed-postcleanup.log` |

Cleanup: `tmp/phase-memmaptail1/` deleted entirely, verified absent
(`logs/phase-memmaptail1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-memmaptail1.py`,
`logs/phase-memmaptail1-*.log`. No builds/device/flash/QEMU tested
(static source evidence only).

## Verdict

`MEMMAPTAIL-TAIL-NAMED` — sha `3f4872e5…cbfde99` MATCH both scopes;
tail :100–:123 MATCH MEMMAPLIB1 (last 3 `APSS_ACTPM_WRAP`:106 /
`MDSS`:107 / `SMMU`:108, terminator `};` :113); count =
`ARRAY_SIZE (gMemoryDescriptor)` = `sizeof(Array)/sizeof((Array)[0])`
→ 71 counted entries, no literal; post-array = `GetMemoryMap` only.
