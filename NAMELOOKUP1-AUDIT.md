# NAMELOOKUP1 audit — consumers of `DRAM Above Kernel` / `DRAM Above Payload` names

Lane NAMELOOKUP1 (LIGHT, read-only). Host-only static grep/read, Python
stdlib, `nice -n 10`, ≤45 s/run. No builds, no QEMU/emulation, no
device/flash, no network. Scratch only `tmp/phase-namelookup1/` (seed
copy there during seeded run, deleted at end, verified absent). Logs:
`logs/phase-namelookup1-*.log`. Scoped trees read-only (hash spot
before/after in harness; never written).

**VERDICT: `NAMELOOKUP-NO-CONSUMERS`** — no runtime consumer in any
scoped tree looks up `DRAM Above Kernel` or `DRAM Above Payload` by
name. Zero `LocateMemoryRegionByName` call sites pass either name
(literal or enumerated-variable). The only lookup mechanism,
`MemoryMapHelper.c:21-31`, is first-match-return, so a *future* lookup
of either bare name would truncate to segment 1 — but no such lookup
exists today, and no consumer expects the D3 distinct names
(`DRAM Above Kernel 2`..`5`, `DRAM Above Payload 2`: x0 in every
scoped tree). Segments 2-5 are mapped by index iteration, not by name.

## Read-first sources (quoted)

- `D3FD17CHECK1-AUDIT.md:49-65,74-82`: live FD17 table (89 desc,
  distinct=84) has `DRAM Above Kernel` x5 (idx3,5,8,10,12; bases
  `0xa2b00000,0xa4c00000,0xb0400000,0xc0000000,0xe7800000`) +
  `DRAM Above Payload` x2 (idx14,16; `0xf4000000,0x105900000`);
  reserved2 names all present; D3 new names x0 (renames NOT applied).
- `SILICBUG3-AUDIT.md:48-55`: "first `AsciiStriCmp` match (`:23`) is
  copied out and returned (`:28-30`); duplicates silently truncate any
  future lookup to segment 1" and "No in-tree lookup exists: uefi-tree
  grep for `DRAM Above` hits only `MemoryMapLib.c:36,43` and a comment
  at `HakiShim.c:392`; the full `LocateMemoryRegionByName` call-site
  list contains neither name." — independently re-verified below (Task 1/2).
- `SILICIUMBUG1-AUDIT.md:87` D3 row: duplicate names, "first-match
  lookup returns only the lowest-address segment (post-sort)"; "No
  in-tree lookup of either name exists … → unreachable today; trap for
  any future lookup of these names."
- `SECFIX1-AUDIT.md:62-73` + `SILICIUMBUG1-AUDIT.md:85` D1 precedent:
  `Sec.c:62-63` heap search `LocateMemoryRegionByName ("DXE Heap", …)`
  / `("DXE_Heap", …)` is the name-lookup pattern used at runtime;
  helper "writes the out-param only on success" (MemoryMapHelper.c:33
  return `EFI_NOT_FOUND` path writes nothing).

## Scopes (exact, read-only)

Walk prunes dirs named `.git`, `Build`, `out` at any level. A file is
text-searched unless a NUL occurs in its first 8192 bytes (binary
skip); `files_scanned` counts every file walked.

| Scope | Root | files_scanned |
|---|---|---|
| hakios clone | `/home/signalss/a71/hakios-devices` | 1742 |
| uefi build tree (hakios-copy + Mu/Silicium original) | `/home/signalss/a71/uefi` | 19064 |
| feed (Mu basecore) | `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb` | 11280 |

Hash spot (sha256, pinned = SILICIUMBUG1-AUDIT.md:41-46):

| File | sha256 |
|---|---|
| uefi + hakios `a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` (both) | `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` |
| uefi `SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c` | `ec9c5e0f7b9a23fabb8ad7316906742139e0c8f8e49fec74f91a7822b41d5c79` |
| uefi `SiliciumPkg/Sec/Sec.c` | `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754` |
| uefi `a71Pkg/Application/HakiShim/HakiShim.c` | `d651109ce13d4c39b463476aef0bd62bab366c0841711b7d088f23708497a7a5` |

## Task 1 — name occurrences, classified

Line counts (a line counts once per term it contains):

| Scope | `"DRAM Above Kernel"` | `"DRAM Above Payload"` | each D3 new name x5 terms | `DRAM Above` lines | definition sites | consumer sites (`Locate…`+`DRAM Above` same line) |
|---|---|---|---|---|---|---|
| hakios-devices (1742) | 2 | 1 | 0 each | 9 | 2 | 0 |
| uefi (19064) | 2 | 1 | 0 each | 3 | 2 | 0 |
| feed 89034cbb (11280) | 0 | 0 | 0 each | 0 | 0 | 0 |

Definition site = line matching `^\s*\{"DRAM Above (Kernel|Payload)",`
(descriptor initializer). Consumer site = same line contains
`LocateMemoryRegionByName` and `DRAM Above`. All hits (≤20/group):

hakios-devices — definitions (2):
- `a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:36`: `{"DRAM Above Kernel", 0xA2B00000, 0x04D500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},`
- `a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:43`: `{"DRAM Above Payload", 0xF4000000, 0x0108B00000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},`

hakios-devices — other/comment/doc (7), not consumers:
- `a71/uefi/Platforms/Samsung/a71Pkg/Application/HakiShim/HakiShim.c:392`: `// "DRAM Above Kernel" (0xA2B00000..0x1FCB00000, conventional), clear of the` (comment above fixed `Base = 0xC0000000ULL` + `AllocatePages`, HakiShim.c:396-399; no name lookup)
- `a71/dts/a71.dts:18`: `// 0x140000000+0xBCB00000, which ends here; the stock XBL map's "DRAM Above` + `:19` `// Kernel" has the same 0x15A000000 length.` (comment)
- `a71/docs/hardware-baseline.md:47,50,51,84`: backticked doc mentions of `DRAM Above Kernel` / `DRAM Above Payload` (stock-map description, no code)
- `a71/docs/bringup.md:173`: backticked doc mention "`DRAM Above Kernel` / `Payload` split …"

uefi — definitions (2): identical lines at
`Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:36,43`
(same sha `3f4872e5…de99` as hakios copy).
uefi — other/comment (1):
`Platforms/Samsung/a71Pkg/Application/HakiShim/HakiShim.c:392` (same comment as above).
uefi — consumers (0); feed — all (0).

`LocateMemoryRegionByName` census (lines, same walk): hakios-devices
0, feed 0, uefi 90 — of which definition `MemoryMapHelper.c:5` x1 +
declaration `MemoryMapHelperLib.h:18` x1 + function-pointer assignment
`QcomPkg/Library/PlatformPeiLib/ShimLoader.c:18` x1 + 87 call sites.
a71-relevant subset: `Platforms/Samsung/a71Pkg` 0; `Silicon/Silicium/SiliciumPkg`
10 (Sec.c x4 `Display Reserved`/`Display_Reserved`/`DXE Heap`/`DXE_Heap`,
SimpleFb.c x2 + FrameBufferSerialPortLib.c x2 `Display Reserved` variants,
helper def + header decl); `Silicon/Qualcomm/MooreaPkg` 4
(`MPSS_EFS`/`ADSP_EFS`/`TGCM`/`APSS_WDT_TMR1`). **No line pairs
`LocateMemoryRegionByName` with `DRAM Above` in any scope (0).**

## Task 2 — consumer semantics (per site)

The sole descriptor name-lookup loop, `MemoryMapHelper.c:21-31`
(quoted with ±5 context, lines 18-33):

```c
  GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);

  // Go thru each Memory Region
  for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {
    // Compare Memory Region Names
    if (AsciiStriCmp (RegionName, MemoryDescriptor[i].Name)) {
      continue;
    }

    // Pass Memory Region
    *MemoryRegionDescriptor = MemoryDescriptor[i];

    return EFI_SUCCESS;
  }

  return EFI_NOT_FOUND;
```

| Site | Kind | Semantics (quoted evidence) | Verdict for DRAM names |
|---|---|---|---|
| `SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c:21-31` | lookup mechanism (definition) | mismatch `continue` (:23-25); first match copied (`:28`) and `return EFI_SUCCESS` (`:30`) inside loop; no count/all-match path | **first-match-break** (return-on-first-match). Hypothetical only for DRAM names: no caller passes them |
| `SiliciumPkg/Sec/Sec.c:62-63` | consumer (precedent, `DXE Heap`/`DXE_Heap`) | `LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);` then `("DXE_Heap", …)`; SECFIX1 pattern | consumer of helper, **not** of DRAM names; `DXE Heap` unique x1 (D3FD17CHECK1 heap idx28) so first-match is exact |
| `SiliciumPkg/Sec/Sec.c:29-30`, `SimpleFb.c:97-98`, `FrameBufferSerialPortLib.c:228-229` | consumers (`Display Reserved` variants) | literal args, no DRAM string | not DRAM consumers |
| `SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:71` | field reader, not lookup | `DEBUG (… "\"%a\" (0x%llx) and \"%a\" (0x%llx) Overlap!\n", CurrentRegion->Name, …, NextRegion->Name, …)` on address-sorted adjacent pair (:56-59, sort :53) | **not a name lookup**: no compare-by-name, no early exit on name; duplicates could only make an overlap debug print ambiguous (0 overlaps ≥0x80000000, SILICIUMBUG1 C3) |
| `SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c:126-143` | descriptor indexer (boot mapping) | `for (i …) { AddHob (MemoryDescriptor[i]); … MemoryTable[Index]… }` — every descriptor by index | **all-descriptors, count/index based**: segments 2-5 mapped regardless of duplicate names |
| `QcomPkg/Drivers/IortDtDxe/IortDtDxe.c:50` | variable-arg consumer | `LocateMemoryRegionByName (XblDtMemoryName[i], …)`, array `:9` = `{"DT BLOB", "XBL DT", "XBL_DT"}` | enumerated values, none DRAM |
| `MediaTekPkg/Drivers/MsdcDxe/MsdcDxe.c:1394,1405` | variable-arg consumer | `AsciiSPrint(MsdcName, …, "MSDC-%u", i)` / `"MSDC Top-%u"` then lookup | constructed values, none DRAM |
| `S5E7885Pkg/Library/PlatformMshcLib/BoardInit.c:298-300` | variable-arg consumer | `RegionName = (Index == MSHC_CTRL_EMMC) ? "MSHC" : "MSHC2";` then lookup | enumerated values, none DRAM |
| `QcomPkg/Library/PlatformPeiLib/ShimLoader.c:18` | function-pointer assignment | `LocateMemoryRegionByName,` in `ConfigLib` struct | indirect export, no DRAM argument at this site; any caller still must name DRAM literally (grep x0) |
| `a71Pkg/Application/HakiShim/HakiShim.c:392` | comment only | quoted Task 1; code at :396-399 uses fixed `0xC0000000ULL` + `gBS->AllocatePages` | **not a lookup** |

No other name-compare of descriptors exists in a71-relevant scope:
in `a71Pkg` + `SiliciumPkg` + `MooreaPkg`, `AsciiStriCmp` against a
descriptor `.Name` occurs only at `MemoryMapHelper.c:23`
(`Winload.c:163` compares an export name to `"winload.sys"`, unrelated).

## Task 3 — segment 2-5 / distinct-name impact

Consumers expecting distinct `DRAM Above Kernel 2/3/4/5` or
`DRAM Above Payload 2` in the pristine trees: **none — counts x0 each**
in hakios-devices, uefi, and feed (Task 1 table). The only tree-external
occurrences are the D3 patch `patches/silicbug1-d3-dram-unique.patch`
`+` lines (each new quoted name x1; patch NOT-APPLIED per D3FD17CHECK1
and SILICBUG3), i.e. definitions-to-be, not lookups.

Answer to "does first-match break segments 2-5?": **No — today
nothing looks these names up**, and boot mapping iterates all
descriptors by index (`MemoryInitPei.c:126-143` above), so segments
2-5 (FD17 idx5,8,10,12) + Payload 2 (idx16) enter HOBs/MMU like
segment 1. First-match truncation is latent only: *if* a future
caller passed `"DRAM Above Kernel"`, `MemoryMapHelper.c:21-31` would
return segment 1 (idx3 `0xa2b00000`, lowest post-sort — sort
`MemoryInitPei.c:53`) and silently hide segments 2-5; likewise
`"DRAM Above Payload"` → idx14 only. D3 renames (segment 1 keeps bare
name) preserve today's (nonexistent) lookup behavior exactly, per
SILICBUG3-AUDIT.md:59-60 — renaming cannot break any existing
consumer because the consumer set for these names is empty.

## Verdict

`NAMELOOKUP-NO-CONSUMERS` — basis: consumer sites 0 in all scopes
(hakios 1742 files / uefi 19064 / feed 11280; definition sites 2 per
hakios+uefi tree, same sha `3f4872e5…de99`; `Locate…`+`DRAM Above`
same-line x0; uefi `LocateMemoryRegionByName` lines 90, none DRAM);
first-match semantics live only in the unused-for-these-names helper
`MemoryMapHelper.c:21-31`; D3 new names x0 in pristine trees.
Not `NAMELOOKUP-CONSUMERS-NAMED`: no per-site DRAM consumer table
exists to name.

## Harness

`scripts/test-namelookup1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-grep of the three scoped trees — pinned `files_scanned`
1742/19064/11280, quoted old/new per-term line counts exact (new x0),
definition/consumer classification, uefi `LocateMemoryRegionByName`
line census 90 with x0 DRAM pairing, variable-arg value tokens
(`DT BLOB`/`XBL DT`/`XBL_DT`, `MSDC-%u`, `MSHC`/`MSHC2`), helper
first-match token order (`AsciiStriCmp` < `continue` < copy <
`return EFI_SUCCESS`), Sec.c:62-63 precedent lines, MemoryInitPei
index-iteration + overlap-print tokens, pinned sha256 of
MemoryMapLib.c (both trees)/MemoryMapHelper.c/Sec.c/HakiShim.c with
before/after spot stability, D3 patch new-name tokens, audit tokens.
Seed `--seed`: scratch consumer file with
`LocateMemoryRegionByName ("DRAM Above Kernel", &R);` under
`tmp/phase-namelookup1/seedtree/` → classified consumer x1 vs expected
0 → FAIL rc1 by design; production hashes untouched, scratch removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-namelookup1.py` | PASS rc0 (pre-cleanup) | `logs/phase-namelookup1-harness.log` |
| `python3 scripts/test-namelookup1.py --seed` | FAIL as required rc1 | `logs/phase-namelookup1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-namelookup1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-namelookup1-seed-postcleanup.log` |

Cleanup: `tmp/phase-namelookup1/` deleted entirely at end, verified
absent (`logs/phase-namelookup1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-namelookup1.py`,
`logs/phase-namelookup1-*.log`. No other files changed; no
flash/device test performed (static grep evidence only, not hardware
proof). Boots priority: closed — D3 rename is behavior-neutral today;
first-match risk is future-lookup latent only.
